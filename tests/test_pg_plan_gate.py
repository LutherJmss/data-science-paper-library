import json
import math
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LQO = ROOT / "research" / "lqo-gate"
sys.path.insert(0, str(LQO))

from analyze_pg_plans import (FEATURE_MODES, PLAN_GROUPS, TIMEOUT_GAIN,
                              aggregate_plan_costs, cache_amortization, cache_key,
                              decision_value_diagnostic, evaluate_scale, fit_scaler,
                              grouped_folds, load_plan_costs, load_plans, make_action_samples,
                              paired_decision_row, require_plan_costs,
                              preselect_configs, risk_score, selective_query_result,
                              transform)
from extract_pg_plans import extract_features, run_psql_query_candidates


class ExplainFeatureTests(unittest.TestCase):
    def test_extracts_estimated_tree_features_not_actual_fields(self):
        explain = [{"Plan": {
            "Node Type": "Hash Join", "Plan Rows": 10, "Plan Width": 8,
            "Total Cost": 40.0, "Startup Cost": 2.0,
            "Actual Rows": 12345, "Actual Total Time": 99.0,
            "Plans": [
                {"Node Type": "Seq Scan", "Relation Name": "orders",
                 "Plan Rows": 10, "Plan Width": 8, "Actual Rows": 12345},
                {"Node Type": "Index Scan", "Relation Name": "customer",
                 "Plan Rows": 5, "Plan Width": 4},
            ],
        }}]
        features = extract_features(explain)
        self.assertEqual(features["plan_nodes"], 3)
        self.assertEqual(features["plan_depth"], 1)
        self.assertEqual(features["plan_joins"], 1)
        self.assertEqual(features["plan_seq_scans"], 1)
        self.assertEqual(features["plan_index_scans"], 1)
        self.assertEqual(features["plan_root_rows_est"], 10)
        self.assertNotIn("Actual Rows", features)
        self.assertNotIn("Actual Total Time", features)

    def test_candidate_plan_runner_parses_statement_time_and_candidate_keys(self):
        import unittest.mock as mock
        plan = [{"Plan": {"Node Type": "Seq Scan", "Plan Rows": 4,
                          "Plan Width": 8, "Total Cost": 1, "Startup Cost": 0}}]
        output = "__Q7_no_hashjoin__\n" + json.dumps(plan) + "\nTime: 12.500 ms\n"
        process = mock.Mock(returncode=0, stdout=output.encode(), stderr=b"")
        with mock.patch("extract_pg_plans.subprocess.run", return_value=process):
            plans, timings, wall = run_psql_query_candidates(
                "container", "db", {"nr": 7, "sql": "select 1"},
                {"no_hashjoin": ["SET enable_hashjoin=off"]}, 8)
        self.assertIn(("7", "no_hashjoin"), plans)
        self.assertAlmostEqual(timings[("7", "no_hashjoin")], 0.0125)
        self.assertGreaterEqual(wall, 0.0)

    def test_rejects_missing_plan_node(self):
        with self.assertRaises(ValueError):
            extract_features({"Plan": None})

    def test_load_plans_uses_allowlist_only(self):
        rows = [
            {"sf": 0.02, "config": "default", "query": "1", "status": "ok",
             "features": {"plan_nodes": 2, "Actual Rows": 1000,
                          "actual_runtime": 3.2, "plan_total_cost_est": 8}},
        ]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "plans.jsonl"
            path.write_text("\n".join(json.dumps(row) for row in rows), encoding="utf-8")
            loaded = load_plans(path)
        feats = loaded[(0.02, "default", "1")]
        self.assertEqual(feats, {"plan_nodes": 2.0, "plan_total_cost_est": 8.0})


class PlanGateLeakageTests(unittest.TestCase):
    def test_paired_decision_reports_actual_delta_and_full_plan_cost(self):
        timing = {
            "default": {"seconds": 1.0, "valid": True, "timeout": False},
            "sql_action": {"seconds": 0.8, "valid": True, "timeout": False},
            "plan_action": {"seconds": 0.6, "valid": True, "timeout": False},
        }
        row = paired_decision_row("7", "sql_action", "plan_action", timing,
                                  plan_cost_s=0.15,
                                  requested_configs=["default", "sql_action", "other"])
        self.assertTrue(row["selection_changed"])
        self.assertAlmostEqual(row["paired_delta_s_saved_by_explain"], 0.2)
        self.assertAlmostEqual(row["paired_delta_log_gain"], math.log(0.8 / 0.6))
        self.assertTrue(row["plan_gain_covers_cost"])
        self.assertAlmostEqual(row["net_delta_s_after_plan_cost"], 0.05)
        self.assertEqual(row["requested_plan_count"], 3)

    def test_missing_requested_plan_cost_is_not_treated_as_free(self):
        costs = {(0.05, "default", "1"): {"statement_s": 0.01}}
        with self.assertRaises(ValueError):
            require_plan_costs(0.05, "1", ["default", "other"], costs)

    def test_unchanged_action_does_not_create_execution_delta_but_cost_remains(self):
        timing = {"default": {"seconds": 1.0, "valid": True, "timeout": False},
                  "switch": {"seconds": 0.9, "valid": True, "timeout": False}}
        row = paired_decision_row("3", "switch", "switch", timing, 0.02, ["default", "switch"])
        self.assertFalse(row["selection_changed"])
        self.assertAlmostEqual(row["paired_delta_s_saved_by_explain"], 0.0)
        self.assertAlmostEqual(row["full_candidate_plan_cost_s"], 0.02)
        self.assertFalse(row["plan_gain_covers_cost"])

    def test_top_k_and_risk_score_are_deterministic(self):
        pred = {"default": (0.0, 0.0), "a": (0.4, 0.2), "b": (0.7, 0.1), "c": (0.2, 0.3)}
        self.assertAlmostEqual(risk_score(pred, 0.0), 0.6)
        self.assertEqual(preselect_configs(pred, 2), ["default", "b", "a"])

    def test_cache_key_invalidates_on_parameters_scale_stats_or_config(self):
        base = cache_key("select $1", (42,), 0.05, "stats-v1", "default")
        self.assertNotEqual(base, cache_key("select $1", (43,), 0.05, "stats-v1", "default"))
        self.assertNotEqual(base, cache_key("select $1", (42,), 0.1, "stats-v1", "default"))
        self.assertNotEqual(base, cache_key("select $1", (42,), 0.05, "stats-v2", "default"))
        self.assertNotEqual(base, cache_key("select $1", (42,), 0.05, "stats-v1", "no_hashjoin"))

    def test_cache_cost_amortizes_only_identical_repeated_requests(self):
        self.assertEqual(cache_amortization(0.16), {"1": 0.16, "2": 0.08,
                                                    "5": 0.032, "10": 0.016})

    def test_nontriggered_policy_does_not_read_or_charge_test_plans(self):
        sql_train = [
            {"query": "1", "config": "default", "gain": 0.0, "seconds": 1.0,
             "valid": True, "timeout": False, "x": {"f": 0.0, "action_default": 1.0, "action_switch": 0.0}},
            {"query": "2", "config": "default", "gain": 0.0, "seconds": 1.0,
             "valid": True, "timeout": False, "x": {"f": 0.0, "action_default": 1.0, "action_switch": 0.0}},
        ]
        sql_test = [
            {"query": "9", "config": "default", "gain": 0.0, "seconds": 1.0,
             "valid": True, "timeout": False, "x": {"f": 0.0, "action_default": 1.0, "action_switch": 0.0}},
            {"query": "9", "config": "switch", "gain": 0.2, "seconds": 0.8,
             "valid": True, "timeout": False, "x": {"f": 1.0, "action_default": 0.0, "action_switch": 1.0}},
        ]
        plan_train = [{**s, "x": {**s["x"], "plan_nodes": 1.0}} for s in sql_train]
        result = selective_query_result(sql_train, plan_train, sql_test, [],
                                        math.inf, 1, 0.0, 0.0, {}, 0.05)
        self.assertFalse(result["triggered"])
        self.assertEqual(result["requested"], [])
        self.assertEqual(result["plan_cost_s"], 0.0)
        self.assertEqual(result["selected"], "default")

    def test_ablation_modes_use_declared_feature_groups(self):
        self.assertEqual(FEATURE_MODES["plan_structure_only"], PLAN_GROUPS["structure"])
        self.assertEqual(FEATURE_MODES["sql_plus_costs"], PLAN_GROUPS["costs"])
        self.assertIn("plan_total_cost_est", FEATURE_MODES["sql_plus_plan"])
        self.assertNotIn("sql_joins", {f"sql_{k}" for k in FEATURE_MODES["plan_costs_only"]})

    def test_plan_costs_load_and_sum_all_candidate_plans_per_query(self):
        rows = [
            {"sf": 0.05, "config": "default", "query": "1", "status": "ok",
             "explain_statement_s": 0.02, "query_candidate_batch_wall_s": 0.2},
            {"sf": 0.05, "config": "no_hashjoin", "query": "1", "status": "ok",
             "explain_statement_s": 0.03, "query_candidate_batch_wall_s": 0.2},
            {"sf": 0.05, "config": "default", "query": "2", "status": "fail"},
        ]
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "plans.jsonl"
            path.write_text("\n".join(json.dumps(row) for row in rows), encoding="utf-8")
            costs = load_plan_costs(path)
        totals = aggregate_plan_costs(costs)
        self.assertAlmostEqual(totals[(0.05, "1")]["statement_s"], 0.05)
        self.assertAlmostEqual(totals[(0.05, "1")]["batch_wall_amortized_s"], 0.2)
        self.assertNotIn((0.05, "2"), totals)

    def test_action_samples_attach_query_plan_cost_to_plan_modes_only(self):
        queries = [{"nr": 1, "sql": "select * from orders"}]
        rows = [{"sf": 0.05, "config": "default", "query": "1", "seconds": 1.0,
                 "valid": True, "timeout": False}]
        costs = {(0.05, "1"): 0.25}
        sql = make_action_samples(0.05, rows, {}, queries, "sql_only", plan_query_costs=costs)
        plan = make_action_samples(0.05, rows,
                                   {(0.05, "default", "1"): {name: 1 for name in PLAN_GROUPS["structure"]}},
                                   queries, "plan_structure_only", plan_query_costs=costs)
        self.assertEqual(sql[0]["plan_generation_s"], 0.25)
        self.assertFalse(sql[0]["uses_plan"])
        self.assertTrue(plan[0]["uses_plan"])

    def test_evaluate_scale_charges_plan_modes_but_not_sql_only_or_default(self):
        def sample(config, gain, uses_plan, plan_time):
            return {"query": "1", "config": config, "seconds": 0.1 / math.exp(gain),
                    "valid": True, "timeout": False, "gain": gain,
                    "uses_plan": uses_plan,
                    "plan_generation_s": {"statement_s": plan_time,
                                          "batch_wall_amortized_s": 0.0},
                    "x": {"f": float(config == "switch")}}

        train = [sample("default", 0.0, False, 0.0), sample("switch", 0.2, True, 0.0),
                 sample("default", 0.0, False, 0.0), sample("switch", 0.2, True, 0.0)]
        test = [sample("default", 0.0, False, 0.0), sample("switch", 0.2, True, 0.2)]
        sql_train = [{**s, "uses_plan": False} for s in train]
        sql_test = [{**s, "uses_plan": False} for s in test]
        sql = evaluate_scale(sql_train, sql_test, margin=-1.0, mode="sql_only")
        plan = evaluate_scale(train, test, margin=-1.0, mode="plan_structure_only")
        self.assertEqual(sql["gated"][0]["plan_generation_s"], 0.0)
        self.assertEqual(plan["gated"][0]["plan_generation_s"], 0.2)
        self.assertLess(plan["gated"][0]["e2e_speedup"], plan["gated"][0]["speedup"])
        self.assertEqual(plan["default"][0]["plan_generation_s"], 0.0)

    def test_timeout_action_is_excluded_from_train_but_bounded_in_test(self):
        queries = [{"nr": 1, "sql": "select * from orders"}]
        rows = [
            {"sf": 0.02, "config": "default", "query": "1", "seconds": 1.0,
             "valid": True, "timeout": False},
            {"sf": 0.02, "config": "bad", "query": "1", "seconds": 999.0,
             "valid": False, "timeout": True},
        ]
        train = make_action_samples(0.02, rows, {}, queries, "sql_only")
        test = make_action_samples(0.02, rows, {}, queries, "sql_only", allow_timeout=True)
        self.assertEqual([s["config"] for s in train], ["default"])
        bad = next(s for s in test if s["config"] == "bad")
        self.assertEqual(bad["gain"], TIMEOUT_GAIN)
        self.assertTrue(bad["timeout"])

    def test_scaler_uses_only_provided_training_samples(self):
        train = [{"x": {"f": 1.0}}, {"x": {"f": 3.0}}]
        scaler = fit_scaler(train, ["f"])
        self.assertEqual(scaler["means"]["f"], 2.0)
        heldout = {"x": {"f": 1000.0}}
        self.assertAlmostEqual(transform(heldout, scaler)["f"], (1000.0 - 2.0) / math.sqrt(2.0))

    def test_grouped_loo_holds_out_every_action_for_query(self):
        samples = [
            {"query": "1", "config": "default"},
            {"query": "1", "config": "switch"},
            {"query": "2", "config": "default"},
        ]
        folds = list(grouped_folds(samples))
        held_one = next(f for f in folds if f[0] == "1")
        self.assertEqual({s["config"] for s in held_one[2]}, {"default", "switch"})
        self.assertTrue(all(s["query"] != "1" for s in held_one[1]))


if __name__ == "__main__":
    unittest.main()
