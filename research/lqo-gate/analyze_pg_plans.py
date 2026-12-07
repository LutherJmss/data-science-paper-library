#!/usr/bin/env python3
"""Train/evaluate PostgreSQL planner gates with selective EXPLAIN strategies.

The policy first scores actions using SQL-only features. It may request candidate
EXPLAIN plans only after a train-tuned risk trigger; requested plans are then
scored using plan features. Costs are charged only for plans actually requested.
The same query IDs occur across scales, so this evaluates scale transfer only.
"""
import argparse
import csv
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from analyze_gate import MARGINS, Z, features_from_sql

RESULTS = HERE / "results"
PLAN_GROUPS = {
    "structure": ("plan_nodes", "plan_depth", "plan_relations", "plan_scans",
                  "plan_seq_scans", "plan_index_scans", "plan_joins", "plan_aggregates",
                  "plan_sorts", "plan_materialize", "plan_hash_nodes"),
    "estimates": ("plan_root_rows_est", "plan_root_width_est"),
    "costs": ("plan_total_cost_est", "plan_startup_cost_est", "plan_cost_per_est_row"),
}
PLAN_FEATURES = tuple(name for group in PLAN_GROUPS.values() for name in group)
FEATURE_MODES = {
    "sql_only": (),
    "plan_structure_only": PLAN_GROUPS["structure"],
    "plan_estimates_only": PLAN_GROUPS["estimates"],
    "plan_costs_only": PLAN_GROUPS["costs"],
    "sql_plus_structure": PLAN_GROUPS["structure"],
    "sql_plus_estimates": PLAN_GROUPS["estimates"],
    "sql_plus_costs": PLAN_GROUPS["costs"],
    "sql_plus_structure_estimates": PLAN_GROUPS["structure"] + PLAN_GROUPS["estimates"],
    "sql_plus_structure_costs": PLAN_GROUPS["structure"] + PLAN_GROUPS["costs"],
    "sql_plus_estimates_costs": PLAN_GROUPS["estimates"] + PLAN_GROUPS["costs"],
    "sql_plus_plan": PLAN_FEATURES,
}
SQL_MODES = {"sql_only", "sql_plus_structure", "sql_plus_estimates", "sql_plus_costs",
             "sql_plus_structure_estimates", "sql_plus_structure_costs",
             "sql_plus_estimates_costs", "sql_plus_plan"}
TIMEOUT_MARK = 999.0
TIMEOUT_GAIN = -math.log(10.0)
CONFIG_NAMES = ("default", "high_random_cost", "low_work_mem", "no_bitmapscan", "no_hashjoin",
                "no_indexscan", "no_mergejoin", "no_nestloop", "no_seqscan")


def load_plans(path):
    plans = {}
    with Path(path).open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            key = (float(row["sf"]), row["config"], str(row["query"]))
            if row.get("status") != "ok":
                continue
            feats = row.get("features") or {}
            clean = {}
            for name in PLAN_FEATURES:
                value = feats.get(name)
                if value is None:
                    continue
                if not isinstance(value, (int, float)) or not math.isfinite(float(value)):
                    raise ValueError(f"non-numeric plan feature {name} at JSONL line {line_no}")
                clean[name] = float(value)
            if key in plans:
                raise ValueError(f"duplicate plan key at JSONL line {line_no}: {key}")
            plans[key] = clean
    return plans


def load_plan_costs(path):
    """Load client-observed EXPLAIN timings by (sf, config, query)."""
    costs = {}
    with Path(path).open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            row = json.loads(line)
            if row.get("status") != "ok":
                continue
            statement_s = row.get("explain_statement_s")
            batch_s = row.get("query_candidate_batch_wall_s")
            if statement_s is None and batch_s is None:
                continue
            statement_s, batch_s = float(statement_s or 0.0), float(batch_s or 0.0)
            if any(not math.isfinite(v) or v < 0 for v in (statement_s, batch_s)):
                raise ValueError(f"invalid EXPLAIN timing at JSONL line {line_no}")
            key = (float(row["sf"]), row["config"], str(row["query"]))
            if key in costs:
                raise ValueError(f"duplicate EXPLAIN timing key at JSONL line {line_no}: {key}")
            costs[key] = {"statement_s": statement_s, "batch_wall_amortized_s": batch_s}
    return costs


def aggregate_plan_costs(plan_costs):
    by_query = defaultdict(lambda: {"statement_s": 0.0, "batch_wall_amortized_s": 0.0})
    for (sf, _config, query), times in plan_costs.items():
        by_query[(sf, query)]["statement_s"] += times["statement_s"]
        by_query[(sf, query)]["batch_wall_amortized_s"] = max(
            by_query[(sf, query)]["batch_wall_amortized_s"], times["batch_wall_amortized_s"])
    return dict(by_query)


def load_timing_matrix(path):
    rows = []
    with Path(path).open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            sf = float(row["sf"])
            timeout = str(row.get("timeout", "0")).strip() == "1"
            try:
                seconds = float(row["median_s"])
            except (TypeError, ValueError):
                seconds = TIMEOUT_MARK
            valid = not timeout and 0 < seconds < TIMEOUT_MARK
            rows.append({"sf": sf, "config": row["config"], "query": str(row["query"]),
                         "seconds": seconds, "valid": valid, "timeout": not valid})
    return rows


def fit_scaler(samples, feature_names):
    """Fit imputation/scaling parameters on training samples only."""
    means, stds = {}, {}
    for name in feature_names:
        observed = [float(s["x"].get(name, 0.0)) for s in samples]
        mean = sum(observed) / max(1, len(observed))
        var = sum((v - mean) ** 2 for v in observed) / max(1, len(observed) - 1)
        means[name] = mean
        stds[name] = math.sqrt(var) or 1.0
    return {"means": means, "stds": stds, "feature_names": list(feature_names)}


def transform(sample, scaler):
    return {name: (float(sample["x"].get(name, 0.0)) - scaler["means"][name]) / scaler["stds"][name]
            for name in scaler["feature_names"]}


def grouped_folds(samples):
    """Leave one query ID out; every action for a query stays in one fold."""
    for held_out in sorted({sample["query"] for sample in samples}):
        yield held_out, [s for s in samples if s["query"] != held_out], \
            [s for s in samples if s["query"] == held_out]


def make_action_samples(sf, timing_rows, plans, queries, feature_mode, allow_timeout=False,
                        plan_query_costs=None):
    if feature_mode not in FEATURE_MODES:
        raise ValueError(f"unknown feature mode: {feature_mode}")
    plan_names = FEATURE_MODES[feature_mode]
    uses_plan = bool(plan_names)
    times = {(r["sf"], r["config"], r["query"]): r for r in timing_rows}
    configs = sorted({r["config"] for r in timing_rows})
    sql_features = {str(q["nr"]): features_from_sql(q["sql"]) for q in queries}
    samples = []
    for query in sorted(sql_features):
        baseline = times.get((sf, "default", query))
        if not baseline or not baseline["valid"]:
            continue
        for config in configs:
            timing, plan = times.get((sf, config, query)), plans.get((sf, config, query))
            if not timing or (uses_plan and plan is None) or (not timing["valid"] and not allow_timeout):
                continue
            x = {}
            if feature_mode in SQL_MODES:
                x.update({f"sql_{k}": float(v) for k, v in sql_features[query].items()})
            if uses_plan:
                x.update({name: float(plan[name]) for name in plan_names if name in plan})
            for candidate in configs:
                x[f"action_{candidate}"] = float(config == candidate)
            gain = math.log(baseline["seconds"] / timing["seconds"]) if timing["valid"] else TIMEOUT_GAIN
            samples.append({"sf": sf, "query": query, "config": config,
                            "seconds": timing["seconds"], "valid": timing["valid"],
                            "timeout": timing["timeout"], "gain": gain, "x": x,
                            "plan_generation_s": (plan_query_costs or {}).get(
                                (sf, query), {"statement_s": 0.0, "batch_wall_amortized_s": 0.0}),
                            "uses_plan": uses_plan})
    return samples


def distance(a, b, names):
    return math.sqrt(sum((a[k] - b[k]) ** 2 for k in names))


def predict_one(train, test_sample, scaler, k=5):
    tx = transform(test_sample, scaler)
    ds = sorted((distance(transform(s, scaler), tx, scaler["feature_names"]), s["gain"]) for s in train)
    near = ds[:min(k, len(ds))]
    if not near:
        return 0.0, 0.0
    weights = [1.0 / (d + 1e-6) for d, _ in near]
    total = sum(weights)
    mean = sum(w * g for w, (_, g) in zip(weights, near)) / total
    var = sum(w * (g - mean) ** 2 for w, (_, g) in zip(weights, near)) / total
    return mean, math.sqrt(var)


def predictions_for_query(train, candidates, scaler):
    return {s["config"]: predict_one(train, s, scaler) for s in candidates}


def select_action(predictions, margin):
    choices = [(c, mean, sd) for c, (mean, sd) in predictions.items()
               if c != "default" and mean - Z * sd > margin]
    return max(choices, key=lambda row: row[1])[0] if choices else "default"


def fit_mode(train_samples, _mode):
    return fit_scaler(train_samples, sorted({k for s in train_samples for k in s["x"]}))


def grouped_loo_margin(samples, mode, margins=MARGINS):
    scores = []
    for margin in margins:
        gains, regressions = [], 0
        for _, fold_train, fold_test in grouped_folds(samples):
            if not fold_train:
                continue
            scaler = fit_mode(fold_train, mode)
            by_query = defaultdict(list)
            for sample in fold_test:
                by_query[sample["query"]].append(sample)
            for candidates in by_query.values():
                selected = select_action(predictions_for_query(fold_train, candidates, scaler), margin)
                chosen = next(s for s in candidates if s["config"] == selected)
                default = next(s for s in candidates if s["config"] == "default")
                gains.append(chosen["gain"])
                regressions += chosen["timeout"] or chosen["seconds"] > 1.10 * default["seconds"]
        rate = regressions / max(1, len(gains))
        score = sum(gains) / max(1, len(gains)) - max(0.0, rate - 0.05) * 5.0
        scores.append((score, margin, rate))
    scores.sort(reverse=True)
    return scores[0][1], scores


def evaluate_scale(train_samples, test_samples, margin, mode):
    scaler = fit_mode(train_samples, mode)
    by_query = defaultdict(list)
    for sample in test_samples:
        by_query[sample["query"]].append(sample)
    results = {name: [] for name in ("default", "always", "gated", "oracle")}
    for query, candidates in by_query.items():
        pred = predictions_for_query(train_samples, candidates, scaler)
        records = {s["config"]: s for s in candidates}
        default = records.get("default")
        if not default or default["timeout"]:
            continue
        always = max(pred, key=lambda c: pred[c][0])
        gated = select_action(pred, margin)
        oracle = max(records, key=lambda c: records[c]["gain"])
        for key, config in (("default", "default"), ("always", always), ("gated", gated), ("oracle", oracle)):
            sample = records[config]
            runtime = sample["seconds"] if sample["valid"] else default["seconds"] * 10
            cost = sample["plan_generation_s"]["statement_s"] if sample["uses_plan"] and key != "default" else 0.0
            end_to_end = runtime + cost
            results[key].append({"query": query, "config": config, "seconds": runtime,
                                 "default_s": default["seconds"], "log_gain": sample["gain"],
                                 "timeout": sample["timeout"], "speedup": math.exp(sample["gain"]),
                                 "plan_generation_s": cost,
                                 "plan_generation_timing": sample["plan_generation_s"],
                                 "e2e_seconds": end_to_end,
                                 "e2e_log_gain": math.log(default["seconds"] / end_to_end),
                                 "e2e_speedup": default["seconds"] / end_to_end})
    return results


def summarize(items, end_to_end=False):
    if not items:
        return {"n": 0, "geomean_speedup": 1.0, "mean_log_gain": 0.0,
                "regression_rate": 0.0, "timeout_rate": 0.0, "worst_slowdown": 1.0,
                "mean_charged_plan_generation_s": 0.0,
                "mean_candidate_explain_statement_s": 0.0,
                "mean_query_candidate_batch_wall_s": 0.0}
    n = len(items)
    gain_key, sec_key = (("e2e_log_gain", "e2e_seconds") if end_to_end else ("log_gain", "seconds"))
    regression = sum(x["timeout"] or x[sec_key] > 1.10 * x["default_s"] for x in items)
    return {"n": n, "geomean_speedup": math.exp(sum(x[gain_key] for x in items) / n),
            "mean_log_gain": sum(x[gain_key] for x in items) / n,
            "regression_rate": regression / n,
            "timeout_rate": sum(x["timeout"] for x in items) / n,
            "worst_slowdown": max(x[sec_key] / x["default_s"] for x in items),
            "mean_charged_plan_generation_s": sum(x["plan_generation_s"] for x in items) / n,
            "mean_candidate_explain_statement_s": sum(x["plan_generation_timing"]["statement_s"] for x in items) / n,
            "mean_query_candidate_batch_wall_s": sum(x["plan_generation_timing"]["batch_wall_amortized_s"] for x in items) / n}


def evaluate_mode(train_samples, test_samples, mode, margin=None):
    margin = grouped_loo_margin(train_samples, mode)[0] if margin is None else margin
    results = evaluate_scale(train_samples, test_samples, margin, mode)
    summary = {k: summarize(v) for k, v in results.items()}
    e2e = {k: summarize(v, True) for k, v in results.items()}
    oracle_gain = sum(max(0.0, x["log_gain"]) for x in results["oracle"])
    selected_gain = sum(max(0.0, x["log_gain"]) for x in results["gated"])
    return {"margin": margin, "summary": summary, "end_to_end_summary": e2e,
            "oracle_capture": selected_gain / oracle_gain if oracle_gain else 0.0,
            "per_query": results["gated"]}


def require_plan_costs(sf, query, configs, plan_costs):
    """Return summed candidate EXPLAIN time; missing measurements are not free."""
    keys = [(sf, config, query) for config in configs]
    missing = [key for key in keys if key not in plan_costs]
    if missing:
        raise ValueError(f"missing EXPLAIN cost records for requested plans: {missing}")
    return sum(plan_costs[key]["statement_s"] for key in keys)


def paired_decision_row(query, sql_choice, plan_choice, timing_by_config,
                        plan_cost_s, requested_configs):
    """Compare realized held-out outcomes for two selected actions."""
    default = timing_by_config["default"]
    sql = timing_by_config[sql_choice]
    planned = timing_by_config[plan_choice]
    default_s = default["seconds"]
    sql_s = sql["seconds"] if sql["valid"] else default_s * 10.0
    plan_s = planned["seconds"] if planned["valid"] else default_s * 10.0
    sql_gain = math.log(default_s / sql_s)
    plan_gain = math.log(default_s / plan_s)
    delta_s = sql_s - plan_s
    delta_gain = plan_gain - sql_gain
    e2e_plan_s = plan_s + plan_cost_s
    return {
        "query": str(query), "default_s": default_s,
        "sql_action": sql_choice, "explain_action": plan_choice,
        "selection_changed": sql_choice != plan_choice,
        "sql_runtime_s": sql_s, "explain_runtime_s": plan_s,
        "sql_log_gain_vs_default": sql_gain,
        "explain_log_gain_vs_default": plan_gain,
        "paired_delta_s_saved_by_explain": delta_s,
        "paired_delta_log_gain": delta_gain,
        "timeout_sql_action": sql["timeout"],
        "timeout_explain_action": planned["timeout"],
        "requested_plan_configs": list(requested_configs),
        "requested_plan_count": len(requested_configs),
        "full_candidate_plan_cost_s": plan_cost_s,
        "plan_gain_covers_cost": delta_s > plan_cost_s,
        "net_delta_s_after_plan_cost": delta_s - plan_cost_s,
        "explain_e2e_s": e2e_plan_s,
        "explain_e2e_speedup_vs_sql_only": sql_s / e2e_plan_s,
        "explain_e2e_log_delta_vs_sql_only": math.log(sql_s / e2e_plan_s),
    }


def decision_value_diagnostic(train_sql, train_plan, test_sql, test_plan,
                              plan_costs, sf, sql_margin=-0.04, plan_margin=-0.02):
    """Frozen-margin SQL-only vs full-EXPLAIN paired test, no test tuning."""
    train_sql_scaler = fit_mode(train_sql, "sql_only")
    train_plan_scaler = fit_mode(train_plan, "sql_plus_plan")
    sql_by_query, plan_by_query = defaultdict(list), defaultdict(list)
    for sample in test_sql:
        sql_by_query[sample["query"]].append(sample)
    for sample in test_plan:
        plan_by_query[sample["query"]].append(sample)
    if set(sql_by_query) != set(plan_by_query):
        raise ValueError("SQL-only and EXPLAIN test query sets differ")
    result = []
    for query in sorted(sql_by_query):
        sql_candidates = sql_by_query[query]
        plan_candidates = plan_by_query[query]
        if {s["config"] for s in sql_candidates} != {s["config"] for s in plan_candidates}:
            raise ValueError(f"action coverage differs for query {query}")
        configs = sorted(s["config"] for s in plan_candidates)
        if any(not all(name in s["x"] for name in PLAN_FEATURES) for s in plan_candidates):
            raise ValueError(f"incomplete EXPLAIN feature vector for query {query}")
        sql_pred = predictions_for_query(train_sql, sql_candidates, train_sql_scaler)
        plan_pred = predictions_for_query(train_plan, plan_candidates, train_plan_scaler)
        sql_choice = select_action(sql_pred, sql_margin)
        plan_choice = select_action(plan_pred, plan_margin)
        timing_by_config = {s["config"]: s for s in sql_candidates}
        cost = require_plan_costs(sf, query, configs, plan_costs)
        result.append(paired_decision_row(query, sql_choice, plan_choice,
                                          timing_by_config, cost, configs))
    return result


def summarize_decision_value(rows):
    if not rows:
        return {"n": 0, "changed_count": 0, "change_rate": 0.0,
                "mean_paired_delta_s": 0.0, "mean_paired_delta_log_gain": 0.0,
                "cost_covered_count": 0, "mean_plan_cost_s": 0.0,
                "mean_explain_e2e_speedup_vs_sql_only": 1.0,
                "explain_e2e_benefit_count": 0}
    n = len(rows)
    return {
        "n": n,
        "changed_count": sum(r["selection_changed"] for r in rows),
        "change_rate": sum(r["selection_changed"] for r in rows) / n,
        "changed_and_execution_better_count": sum(
            r["selection_changed"] and r["paired_delta_s_saved_by_explain"] > 0 for r in rows),
        "changed_and_execution_worse_count": sum(
            r["selection_changed"] and r["paired_delta_s_saved_by_explain"] < 0 for r in rows),
        "mean_paired_delta_s": sum(r["paired_delta_s_saved_by_explain"] for r in rows) / n,
        "mean_paired_delta_log_gain": sum(r["paired_delta_log_gain"] for r in rows) / n,
        "cost_covered_count": sum(r["plan_gain_covers_cost"] for r in rows),
        "mean_plan_cost_s": sum(r["full_candidate_plan_cost_s"] for r in rows) / n,
        "mean_explain_e2e_speedup_vs_sql_only": math.exp(
            sum(r["explain_e2e_log_delta_vs_sql_only"] for r in rows) / n),
        "explain_e2e_benefit_count": sum(r["explain_e2e_log_delta_vs_sql_only"] > 0 for r in rows),
        "timeout_sql_count": sum(r["timeout_sql_action"] for r in rows),
        "timeout_explain_count": sum(r["timeout_explain_action"] for r in rows),
    }


def sql_query_prediction(train_sql, candidates):
    return predictions_for_query(train_sql, candidates, fit_mode(train_sql, "sql_only"))


def risk_score(predictions, margin):
    """How far the best SQL-only lower confidence bound clears its margin."""
    return max((mean - Z * sd for c, (mean, sd) in predictions.items() if c != "default"),
               default=-math.inf) - margin


def preselect_configs(predictions, top_k):
    ranked = sorted(((c, mean) for c, (mean, _) in predictions.items() if c != "default"),
                    key=lambda row: row[1], reverse=True)
    return ["default"] + [c for c, _ in ranked[:top_k]]


def candidate_plan_cost(sf, query, configs, plan_costs):
    return sum(plan_costs.get((sf, c, query), {}).get("statement_s", 0.0) for c in configs)


def selective_query_result(train_sql, train_plan, sql_candidates, plan_candidates,
                           trigger_threshold, top_k, sql_margin, plan_margin, plan_costs, sf):
    sql_pred = sql_query_prediction(train_sql, sql_candidates)
    score = risk_score(sql_pred, sql_margin)
    triggered = score >= trigger_threshold
    sql_choice = select_action(sql_pred, sql_margin)
    if not triggered:
        chosen = next(s for s in sql_candidates if s["config"] == sql_choice)
        return {"selected": sql_choice, "triggered": False, "requested": [], "sample": chosen,
                "plan_cost_s": 0.0, "risk_score": score}
    requested = preselect_configs(sql_pred, top_k)
    by_config = {s["config"]: s for s in plan_candidates}
    available = [by_config[c] for c in requested if c in by_config]
    if "default" not in {s["config"] for s in available}:
        chosen = next(s for s in sql_candidates if s["config"] == sql_choice)
    else:
        pred = predictions_for_query(train_plan, available, fit_mode(train_plan, "sql_plus_plan"))
        selected = select_action(pred, plan_margin)
        chosen = by_config[selected]
    return {"selected": chosen["config"], "triggered": True, "requested": requested,
            "sample": chosen, "plan_cost_s": candidate_plan_cost(sf, chosen["query"], requested, plan_costs),
            "risk_score": score}


def evaluate_selective(train_sql, train_plan, test_sql, test_plan, trigger_threshold,
                       top_k, sql_margin, plan_margin, plan_costs, sf, cache_repeats=1):
    sql_by_query, plan_by_query = defaultdict(list), defaultdict(list)
    for s in test_sql:
        sql_by_query[s["query"]].append(s)
    for s in test_plan:
        plan_by_query[s["query"]].append(s)
    rows = []
    for query, candidates in sorted(sql_by_query.items()):
        outcome = selective_query_result(train_sql, train_plan, candidates, plan_by_query.get(query, []),
                                         trigger_threshold, top_k, sql_margin, plan_margin, plan_costs, sf)
        sample = outcome["sample"]
        default = next(s for s in candidates if s["config"] == "default")
        runtime = sample["seconds"] if sample["valid"] else default["seconds"] * 10.0
        amortized_cost = outcome["plan_cost_s"] / max(1, cache_repeats)
        end_to_end = runtime + amortized_cost
        rows.append({"query": query, "selected": outcome["selected"], "triggered": outcome["triggered"],
                     "requested": outcome["requested"], "risk_score": outcome["risk_score"],
                     "seconds": runtime, "default_s": default["seconds"], "log_gain": sample["gain"],
                     "timeout": sample["timeout"], "plan_cost_s": outcome["plan_cost_s"],
                     "amortized_plan_cost_s": amortized_cost, "e2e_seconds": end_to_end,
                     "e2e_log_gain": math.log(default["seconds"] / end_to_end)})
    return rows


def selective_summary(items):
    if not items:
        return {"n": 0, "trigger_rate": 0.0, "mean_requested_plans": 0.0,
                "mean_plan_cost_s": 0.0, "execution_geomean_speedup": 1.0,
                "e2e_geomean_speedup": 1.0, "e2e_regression_rate": 0.0,
                "e2e_worst_slowdown": 1.0, "e2e_mean_log_gain": 0.0}
    n = len(items)
    regressions = sum(x["timeout"] or x["e2e_seconds"] > 1.10 * x["default_s"] for x in items)
    return {"n": n, "trigger_rate": sum(x["triggered"] for x in items) / n,
            "mean_requested_plans": sum(len(x["requested"]) for x in items) / n,
            "mean_plan_cost_s": sum(x["amortized_plan_cost_s"] for x in items) / n,
            "execution_geomean_speedup": math.exp(sum(x["log_gain"] for x in items) / n),
            "e2e_geomean_speedup": math.exp(sum(x["e2e_log_gain"] for x in items) / n),
            "e2e_mean_log_gain": sum(x["e2e_log_gain"] for x in items) / n,
            "e2e_regression_rate": regressions / n,
            "e2e_timeout_rate": sum(x["timeout"] for x in items) / n,
            "e2e_worst_slowdown": max(x["e2e_seconds"] / x["default_s"] for x in items)}


def train_risk_threshold(samples_sql, sql_margin, quantile):
    """Estimate a SQL-only risk cutoff from grouped training LOO scores."""
    scores = []
    for _, fold_train, fold_test in grouped_folds(samples_sql):
        if fold_train and fold_test:
            scores.append(risk_score(sql_query_prediction(fold_train, fold_test), sql_margin))
    scores.sort()
    if not scores:
        return math.inf
    index = min(len(scores) - 1, int(quantile * (len(scores) - 1)))
    return scores[index]


def tune_selective_policy(samples_sql, samples_plan, plan_costs, sf):
    """Jointly tune SQL margin, trigger threshold, top-k and plan margin in grouped LOO."""
    folds = []
    for held_out, train_sql, held_sql in grouped_folds(samples_sql):
        train_plan = [s for s in samples_plan if s["query"] != held_out]
        held_plan = [s for s in samples_plan if s["query"] == held_out]
        if train_sql and held_sql:
            folds.append((train_sql, train_plan, held_sql, held_plan,
                          sql_query_prediction(train_sql, held_sql)))
    trials = []
    for sql_margin in (-0.05, -0.04, -0.03):
        scores = [risk_score(f[4], sql_margin) for f in folds]
        ordered = sorted(scores)
        thresholds = {ordered[min(len(ordered)-1, int(q * (len(ordered)-1)))]
                      for q in (0.0, 0.25, 0.5, 0.75, 1.0)} if ordered else {math.inf}
        if ordered:
            thresholds.add(math.nextafter(max(ordered), math.inf))
        for threshold in sorted(thresholds):
            for top_k in (1, 2, 4):
                for plan_margin in (-0.02, 0.0, 0.02):
                    gains, regressions, triggers = [], 0, 0
                    for train_sql, train_plan, held_sql, held_plan, pred in folds:
                        qid = held_sql[0]["query"]
                        outcome = selective_query_result(train_sql, train_plan, held_sql, held_plan,
                            threshold, top_k, sql_margin, plan_margin, plan_costs, sf)
                        chosen = outcome["sample"]
                        default = next(s for s in held_sql if s["config"] == "default")
                        runtime = chosen["seconds"] if chosen["valid"] else default["seconds"] * 10
                        end_to_end = runtime + outcome["plan_cost_s"]
                        gains.append(math.log(default["seconds"] / end_to_end))
                        regressions += chosen["timeout"] or end_to_end > 1.10 * default["seconds"]
                        triggers += outcome["triggered"]
                    mean_gain = sum(gains) / max(1, len(gains))
                    regression_rate = regressions / max(1, len(gains))
                    score = mean_gain - max(0.0, regression_rate - 0.05) * 5.0
                    trials.append({"score": score, "risk_threshold": threshold, "top_k": top_k,
                                   "sql_margin": sql_margin, "plan_margin": plan_margin,
                                   "regression_rate": regression_rate,
                                   "trigger_rate": triggers / max(1, len(gains))})
    trials.sort(key=lambda r: (r["score"], -r["risk_threshold"], -r["top_k"]), reverse=True)
    return {**trials[0], "trials": trials} if trials else {
        "risk_threshold": math.inf, "top_k": 1, "sql_margin": 0.0,
        "plan_margin": 0.0, "score": 0.0, "trials": []}


def cache_amortization(cost_s, repeats=(1, 2, 5, 10)):
    return {str(n): cost_s / n for n in repeats}


def cache_key(query_text, parameters, sf, stats_version, config):
    return (query_text, tuple(parameters), sf, stats_version, config)


def evaluate_mode(train_samples, test_samples, mode, margin=None):
    margin = grouped_loo_margin(train_samples, mode)[0] if margin is None else margin
    results = evaluate_scale(train_samples, test_samples, margin, mode)
    summary, e2e = ({k: summarize(v) for k, v in results.items()},
                    {k: summarize(v, True) for k, v in results.items()})
    oracle_gain = sum(max(0.0, x["log_gain"]) for x in results["oracle"])
    selected_gain = sum(max(0.0, x["log_gain"]) for x in results["gated"])
    return {"margin": margin, "summary": summary, "end_to_end_summary": e2e,
            "oracle_capture": selected_gain / oracle_gain if oracle_gain else 0.0,
            "per_query": results["gated"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plans", default=str(RESULTS / "pg" / "explain_plans.jsonl"))
    parser.add_argument("--plan-costs", default=None)
    parser.add_argument("--matrix", default=str(RESULTS / "pg" / "runtime_matrix.csv"))
    parser.add_argument("--queries", default=str(RESULTS / "pgdata" / "queries.json"))
    parser.add_argument("--outdir", default=str(RESULTS / "pg"))
    args = parser.parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    queries = json.loads(Path(args.queries).read_text(encoding="utf-8"))
    plans, plan_cost_rows = load_plans(args.plans), load_plan_costs(args.plan_costs or args.plans)
    plan_query_costs = aggregate_plan_costs(plan_cost_rows)
    timing_rows = load_timing_matrix(args.matrix)
    scales = sorted({r["sf"] for r in timing_rows})
    sf_train, sf_test = scales[0], scales[-1]
    expected_keys = {(r["sf"], r["config"], r["query"]) for r in timing_rows}
    plan_key_coverage = len(expected_keys & set(plans)) / max(1, len(expected_keys))
    cost_key_coverage = len(expected_keys & set(plan_cost_rows)) / max(1, len(expected_keys))

    report = {"train_sf": sf_train, "test_sf": sf_test, "query_count": len(queries),
              "plan_count": len(plans), "plan_key_coverage": plan_key_coverage,
              "plan_cost_key_coverage": cost_key_coverage,
              "timeout_rows": sum(r["timeout"] for r in timing_rows)}
    models, sample_sets = {}, {}
    for mode in FEATURE_MODES:
        train = make_action_samples(sf_train, timing_rows, plans, queries, mode,
                                    plan_query_costs=plan_query_costs)
        test = make_action_samples(sf_test, timing_rows, plans, queries, mode,
                                   allow_timeout=True, plan_query_costs=plan_query_costs)
        models[mode] = evaluate_mode(train, test, mode)
        sample_sets[mode] = (train, test)

    train_sql, test_sql = sample_sets["sql_only"]
    train_plan, test_plan = sample_sets["sql_plus_plan"]
    # Frozen training-derived margins from prior pilot; this diagnostic performs
    # no test-scale tuning or policy reselection.
    decision_rows = decision_value_diagnostic(
        train_sql, train_plan, test_sql, test_plan, plan_cost_rows, sf_test,
        sql_margin=-0.04, plan_margin=0.02)
    decision_summary = summarize_decision_value(decision_rows)
    policy = tune_selective_policy(train_sql, train_plan, plan_cost_rows, sf_train)
    selective = {}
    for quantile in (0.5, 0.75):
        threshold = train_risk_threshold(train_sql, policy["sql_margin"], quantile)
        for top_k in (1, 2, 4):
            rows = evaluate_selective(train_sql, train_plan, test_sql, test_plan,
                threshold, top_k, policy["sql_margin"], policy["plan_margin"],
                plan_cost_rows, sf_test)
            selective[f"risk_p{int(quantile * 100)}_top{top_k}"] = rows
    selective["risk_joint_tuned"] = evaluate_selective(train_sql, train_plan, test_sql, test_plan,
        policy["risk_threshold"], policy["top_k"], policy["sql_margin"], policy["plan_margin"],
        plan_cost_rows, sf_test)
    selective["risk_never_trigger"] = evaluate_selective(train_sql, train_plan, test_sql, test_plan,
        math.inf, policy["top_k"], policy["sql_margin"], policy["plan_margin"], plan_cost_rows, sf_test)
    selective["sql_only_baseline"] = evaluate_selective(train_sql, train_plan, test_sql, test_plan,
        math.inf, 0, -0.04, policy["plan_margin"], plan_cost_rows, sf_test)
    selective["all_candidates_always"] = evaluate_selective(train_sql, train_plan, test_sql, test_plan,
        -math.inf, len(CONFIG_NAMES) - 1, policy["sql_margin"], policy["plan_margin"],
        plan_cost_rows, sf_test)

    cache_scenarios = {}
    for n in (1, 2, 5, 10):
        rows = evaluate_selective(train_sql, train_plan, test_sql, test_plan, -math.inf,
            len(CONFIG_NAMES) - 1, policy["sql_margin"], policy["plan_margin"],
            plan_cost_rows, sf_test, cache_repeats=n)
        cache_scenarios[str(n)] = selective_summary(rows)

    report["decision_value_diagnostic"] = {
        "frozen_sql_margin": -0.04,
        "frozen_explain_margin": -0.02,
        "test_split": f"SF{sf_test}",
        "summary": decision_summary,
        "per_query": decision_rows,
        "interpretation": "paired held-out measurements; oracle is not a policy decision; full-candidate EXPLAIN cost charged",
    }
    report["feature_models"] = {name: {"global_margin": result["margin"],
        "execution": result["summary"], "end_to_end": result["end_to_end_summary"],
        "oracle_capture": result["oracle_capture"]} for name, result in models.items()}
    report["selective_policy_tuned_on_train_only"] = {
        "parameters": {k: v for k, v in policy.items() if k != "trials"},
        "train_loo_trials": policy.get("trials", []),
        "test": {name: selective_summary(rows) for name, rows in selective.items()},
        "cache_reuse_repeat_scenarios": cache_scenarios,
        "cache_assumptions": {"key_fields": ["exact_sql", "parameters", "scale_factor",
          "statistics_version", "planner_config"], "observed_hit_rate": None,
          "meaning": "scenario only; no request trace or observed cache hits"},
        "per_query": selective["risk_joint_tuned"]}
    report["models"] = report["feature_models"]
    report["candidate_plan_statement_s_by_query"] = {
        f"{sf}:{query}": values["statement_s"] for (sf, query), values in sorted(plan_query_costs.items())}
    (outdir / "plan_gate_metrics.json").write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n",
                                                  encoding="utf-8")

    diagnostic = decision_summary
    lines = ["# PostgreSQL LQO 门控：逐查询决策价值诊断", "",
        f"- Split：SF {sf_train} train → SF {sf_test} test；同 {len(queries)} 个查询 ID，仅代表 scale-transfer。",
        f"- Plan key coverage {plan_key_coverage:.1%}；cost key coverage {cost_key_coverage:.1%}；timeouts {report['timeout_rows']}.",
        "- SQL-only margin=-0.04、EXPLAIN margin=0.02 为冻结的训练侧配置；本诊断不在 SF0.05 调 margin/选策略。",
        f"- 在 {diagnostic['n']} 个配对查询中，EXPLAIN 改变动作 {diagnostic['changed_count']} 次；其中执行更快 {diagnostic['changed_and_execution_better_count']} 次、更慢 {diagnostic['changed_and_execution_worse_count']} 次。",
        f"- 配对平均 delta（SQL-only runtime − EXPLAIN-selected runtime）={diagnostic['mean_paired_delta_s']*1000:+.2f} ms；EXPLAIN 选中动作平均 log-gain delta={diagnostic['mean_paired_delta_log_gain']:+.4f}。",
        f"- 全候选 EXPLAIN 平均成本 {diagnostic['mean_plan_cost_s']*1000:.2f} ms/query；改选带来的执行节省覆盖成本 {diagnostic['cost_covered_count']}/{diagnostic['n']} queries；EXPLAIN/SQL-only E2E 几何平均比={diagnostic['mean_explain_e2e_speedup_vs_sql_only']:.3f}×。",
        "- 实际配对收益取自 held-out timing matrix，不使用预测 gain 或 oracle 决策；oracle 不参与本诊断。",
        "- EXPLAIN `Time:` 是 psql statement elapsed；Docker/psql query-session wall 单独记录，不解释成纯 server planning CPU。", "",
        "## 每查询决策与结果",
        "完整精度、timeout 标志和成本数据见 `plan_gate_metrics.json` 的 `decision_value_diagnostic.per_query`。成本列是为本次决策生成全部 9 个候选计划的费用；未实测动态早停子集成本，不能从此表声称按需早停已验证。",
        "",
        "| Query | SQL-only 动作 | EXPLAIN 动作 | 改变 | SQL-only runtime(ms) | EXPLAIN runtime(ms) | 配对节省(ms) | 全候选 EXPLAIN(ms) | 净节省(ms) |",
        "| ---: | --- | --- | :---: | ---: | ---: | ---: | ---: | ---: |"]
    for row in decision_rows:
        lines.append(f"| {row['query']} | {row['sql_action']} | {row['explain_action']} | "
            f"{'是' if row['selection_changed'] else '否'} | {row['sql_runtime_s']*1000:.2f} | "
            f"{row['explain_runtime_s']*1000:.2f} | {row['paired_delta_s_saved_by_explain']*1000:+.2f} | "
            f"{row['full_candidate_plan_cost_s']*1000:.2f} | {row['net_delta_s_after_plan_cost']*1000:+.2f} |")
    lines += ["", "## 风险触发与缓存敏感性（次级诊断）", "",
        "- 风险阈值、Top-k 和 margin 仅由 SF0.02 的 query-grouped LOO 决定；测试 SF 不调参。",
        "- 风险分数为 SQL-only 最佳候选下置信界超过门槛的幅度；只有触发后才读取候选计划。",
        "- cache 情景严格要求精确 SQL/参数、scale、统计信息版本和 planner 配置一致；无真实请求轨迹，重复次数仅做情景分析。", "",
        "| 策略 | 触发率 | 平均请求计划数 | 执行 speedup | E2E speedup | E2E回退率 | 最差慢化 | E2E计划成本(s/query) |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for name, rows in selective.items():
        s = selective_summary(rows)
        lines.append(f"| {name} | {s['trigger_rate']:.1%} | {s['mean_requested_plans']:.2f} | "
            f"{s['execution_geomean_speedup']:.4f}x | {s['e2e_geomean_speedup']:.4f}x | "
            f"{s['e2e_regression_rate']:.1%} | {s['e2e_worst_slowdown']:.3f}x | {s['mean_plan_cost_s']:.4f} |")
    lines += ["", "## 缓存复用摊销情景（全候选冷计划成本摊销）", "",
        "| 完全相同请求次数 | E2E speedup | E2E回退率 | 每请求计划成本(s) |",
        "| ---: | ---: | ---: | ---: |"]
    for n, s in cache_scenarios.items():
        lines.append(f"| {n} | {s['e2e_geomean_speedup']:.4f}x | {s['e2e_regression_rate']:.1%} | {s['mean_plan_cost_s']:.4f} |")
    lines += ["", "## 局限", "",
        "- 22 个固定 query template、两个小尺度、单一 PostgreSQL 实例；这不是 unseen-query 或跨引擎泛化验证。",
        "- 当前触发信号是未经概率校准的 kNN margin proximity；本轮调参只有 22 个训练折，触发策略选择可能过拟合。",
        "- 缓存只是完全重复请求的成本摊销模型，不是实现或实测命中率；任何数据/统计信息/参数/配置变化必须失效。",
        "- 对短查询，EXPLAIN 成本仍会压过收益；风险策略若训练为零触发，只能说明此小样本未提供值得调用计划的证据。", ""]
    (outdir / "plan_gate_report.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"coverage": [plan_key_coverage, cost_key_coverage],
        "policy": report["selective_policy_tuned_on_train_only"]["parameters"],
        "test": report["selective_policy_tuned_on_train_only"]["test"],
        "cache_scenarios": cache_scenarios}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
