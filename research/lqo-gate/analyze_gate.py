#!/usr/bin/env python3
"""Analyze the DuckDB configuration-selection pilot.

Train on one scale factor, test on another. Compare:
  default, always-learned (no gate), gated with a global margin,
  gated with the best test margin (upper bound), oracle best config.

The gate: pick the config with the largest predicted log-gain only when its
lower confidence bound (pred - z * sd) clears a margin; otherwise default.

Usage:
    python -I -X utf8 research/lqo-gate/analyze_gate.py
"""
import argparse
import csv
import json
import math
import random
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
Z = 1.0
K = 5
MARGINS = [round(x, 3) for x in [i / 100 for i in range(-5, 26)]]


def load_matrix(path):
    with Path(path).open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        row["sf"] = float(row["sf"])
        row["median_s"] = float(row["median_s"])
    return rows


def features_from_sql(sql):
    low = sql.lower()
    joins = low.count(" join ")
    tables = low.count(" from ") + joins
    filters = (low.count(" where ") + low.count(" and ") + low.count(" between ")
               + low.count(" like "))
    aggs = sum(low.count(x) for x in ("sum(", "avg(", "count(", "min(", "max("))
    return {
        "joins": joins,
        "tables": tables,
        "filters": filters,
        "aggs": aggs,
        "group": 1.0 if "group by" in low else 0.0,
        "order": 1.0 if "order by" in low else 0.0,
        "subquery": float(max(0, low.count("select") - 1)),
        "limit": 1.0 if " limit " in low else 0.0,
    }


def load_queries(path=None):
    if path:
        items = json.loads(Path(path).read_text(encoding="utf-8"))
        return {str(item["nr"]): features_from_sql(item["sql"]) for item in items}
    import duckdb
    con = duckdb.connect()
    con.execute("LOAD tpch")
    rows = con.execute("select query_nr, query from tpch_queries() order by query_nr").fetchall()
    con.close()
    return {str(qid): features_from_sql(sql) for qid, sql in rows}


def build_tables(rows):
    # (sf, config, query) -> median seconds
    table = {}
    for row in rows:
        table[(row["sf"], row["config"], row["query"])] = row["median_s"]
    return table


def standardize(features):
    keys = list(next(iter(features.values())).keys())
    mean = {k: sum(f[k] for f in features.values()) / len(features) for k in keys}
    sd = {}
    for k in keys:
        var = sum((f[k] - mean[k]) ** 2 for f in features.values()) / max(1, len(features) - 1)
        sd[k] = math.sqrt(var) or 1.0
    return {qid: {k: (f[k] - mean[k]) / sd[k] for k in keys} for qid, f in features.items()}, keys


def predict(train_qids, test_qid, features, keys, gains):
    """kNN over training queries; returns {config: (mean, sd)}."""
    distances = []
    for qid in train_qids:
        if qid == test_qid:
            continue
        dist = math.sqrt(sum((features[qid][k] - features[test_qid][k]) ** 2 for k in keys))
        distances.append((dist, qid))
    distances.sort()
    neighbours = distances[:K]
    if not neighbours:
        return {}
    weight = [(1.0 / (d + 1e-6), qid) for d, qid in neighbours]
    total = sum(w for w, _ in weight)
    result = {}
    for config in gains[neighbours[0][1]]:
        values = [(w, gains[qid][config]) for w, qid in weight]
        mean = sum(w * v for w, v in values) / total
        var = sum(w * (v - mean) ** 2 for w, v in values) / total
        result[config] = (mean, math.sqrt(var))
    return result


def choose(prediction, margin):
    best = None
    for config, (mean, sd) in prediction.items():
        lower = mean - Z * sd
        if lower <= margin:
            continue
        if best is None or mean > prediction[best][0]:
            best = config
    return best or "default"


def evaluate(qids, table, sf, selector):
    per_query = []
    for qid in qids:
        default = table[(sf, "default", qid)]
        config = selector(qid)
        chosen = table[(sf, config, qid)]
        per_query.append({
            "query": qid,
            "config": config,
            "default_s": default,
            "chosen_s": chosen,
            "speedup": default / chosen,
            "log_gain": math.log(default / chosen),
        })
    n = len(per_query)
    regressions = sum(1 for r in per_query if r["chosen_s"] > 1.10 * r["default_s"])
    worst = max(r["chosen_s"] / r["default_s"] for r in per_query)
    return {
        "n": n,
        "geomean_speedup": math.exp(sum(r["log_gain"] for r in per_query) / n),
        "mean_log_gain": sum(r["log_gain"] for r in per_query) / n,
        "regression_rate": regressions / n,
        "worst_slowdown": worst,
        "per_query": per_query,
    }


def bootstrap_ci(values, iterations=2000):
    random.seed(7)
    means = []
    for _ in range(iterations):
        sample = [random.choice(values) for _ in values]
        means.append(sum(sample) / len(sample))
    means.sort()
    return means[int(0.025 * len(means))], means[int(0.975 * len(means))]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--matrix", default=str(RESULTS / "runtime_matrix.csv"))
    parser.add_argument("--queries", default=None)
    parser.add_argument("--outdir", default=str(RESULTS))
    parser.add_argument("--label", default="DuckDB")
    args = parser.parse_args()
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    rows = load_matrix(args.matrix)
    table = build_tables(rows)
    features_raw = load_queries(args.queries)
    sfs = sorted({row["sf"] for row in rows})
    sf_train, sf_test = sfs[0], sfs[-1]
    qids = sorted({row["query"] for row in rows})
    features, keys = standardize({q: features_raw[q] for q in qids})

    configs = [c for c in {row["config"] for row in rows}]
    gains = {}
    for qid in qids:
        default = table[(sf_train, "default", qid)]
        gains[qid] = {c: math.log(default / table[(sf_train, c, qid)]) for c in configs}

    # LOO predictions on the training scale, used to tune one global margin.
    def train_score(margin):
        result = evaluate(qids, table, sf_train,
                          lambda qid: choose(predict(qids, qid, features, keys, gains), margin))
        # Prefer gain, but keep training regressions at or below 10%.
        penalty = max(0.0, result["regression_rate"] - 0.10) * 5.0
        return result["mean_log_gain"] - penalty, result

    scored = [(train_score(m)[0], m, train_score(m)[1]) for m in MARGINS]
    scored.sort(reverse=True)
    _, global_margin, train_result = scored[0]

    # Test-scale selectors.
    def pred_for(qid):
        return predict(qids, qid, features, keys, gains)

    def sel_always(qid):
        prediction = pred_for(qid)
        return max(prediction, key=lambda c: prediction[c][0]) if prediction else "default"

    def sel_gated(qid, margin=global_margin):
        return choose(pred_for(qid), margin)

    def oracle(qid):
        return max(configs, key=lambda c: table[(sf_test, c, qid)] and
                   math.log(table[(sf_test, "default", qid)] / table[(sf_test, c, qid)]))

    results = {
        "default": evaluate(qids, table, sf_test, lambda q: "default"),
        "always_learned": evaluate(qids, table, sf_test, sel_always),
        "gated_global": evaluate(qids, table, sf_test, sel_gated),
        "oracle": evaluate(qids, table, sf_test, oracle),
    }

    # Best test-only margin, as an upper bound for a per-scale tuned gate.
    test_margins = []
    for margin in MARGINS:
        result = evaluate(qids, table, sf_test, lambda q, m=margin: choose(pred_for(q), m))
        test_margins.append((result["mean_log_gain"], margin, result))
    test_margins.sort(reverse=True)
    _, test_margin, results["gated_test_tuned"] = test_margins[0]

    oracle_gain = sum(max(0.0, math.log(table[(sf_test, "default", q)] /
                                        min(table[(sf_test, c, q)] for c in configs)))
                      for q in qids)
    gated_gain = sum(max(0.0, r["log_gain"]) for r in results["gated_global"]["per_query"])
    capture = gated_gain / oracle_gain if oracle_gain else 0.0

    lo, hi = bootstrap_ci([r["log_gain"] for r in results["gated_global"]["per_query"]])

    report = {
        "train_sf": sf_train,
        "test_sf": sf_test,
        "queries": len(qids),
        "configs": configs,
        "global_margin": global_margin,
        "test_tuned_margin": test_margin,
        "oracle_capture": round(capture, 4),
        "gated_bootstrap_ci_mean_log_gain": [round(lo, 4), round(hi, 4)],
        "results": {k: {kk: vv for kk, vv in v.items() if kk != "per_query"}
                    for k, v in results.items()},
        "per_query": results["gated_global"]["per_query"],
    }
    (outdir / "gate_metrics.json").write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n",
                                               encoding="utf-8")

    lines = []
    add = lines.append
    add(f"# 学习型优化器可移植回退门控：{args.label} 试点")
    add("")
    add(f"- 训练尺度：SF {sf_train}；测试尺度：SF {sf_test}；查询数：{len(qids)}；重复：{rows[0]['runs']} 次取中位数。")
    add(f"- 动作空间：{', '.join(configs)}（引擎真实优化器/执行配置，作为计划选择的代理）。")
    add(f"- 全局门控 margin（在训练尺度 LOO 上调参）：{global_margin}；测试尺度最优 margin：{test_margin}。")
    add("")
    add("| 策略 | 几何平均加速 | 平均 log 增益 | 回退率(>10%) | 最差减速 |")
    add("| --- | ---: | ---: | ---: | ---: |")
    labels = {
        "default": "默认配置",
        "always_learned": "总是采用预测最优（无门控）",
        "gated_global": "门控（全局 margin）",
        "gated_test_tuned": "门控（测试尺度重调 margin，上界）",
        "oracle": "Oracle 最优配置（上界）",
    }
    for key in ["default", "always_learned", "gated_global", "gated_test_tuned", "oracle"]:
        result = results[key]
        add(f"| {labels[key]} | {result['geomean_speedup']:.4f} | {result['mean_log_gain']:+.4f} | "
            f"{result['regression_rate']:.1%} | {result['worst_slowdown']:.2f}x |")
    add("")
    add(f"- **Oracle 捕获率**：门控策略获得 oracle 正增益的 **{capture:.1%}**。")
    add(f"- **均值 log 增益 95% bootstrap CI**：[{lo:+.4f}, {hi:+.4f}]。")
    add("")
    add("## 判读（按预注册的证伪条件）")
    add("")
    gap = results["gated_test_tuned"]["mean_log_gain"] - results["gated_global"]["mean_log_gain"]
    safety = (results["gated_global"]["regression_rate"] <= 0.05
              and results["gated_global"]["worst_slowdown"] <= 1.10)
    utility = capture >= 0.25
    portable = abs(gap) <= 0.03
    add(f"- **安全性**：全局门控回退率 {results['gated_global']['regression_rate']:.1%}、"
        f"最差减速 {results['gated_global']['worst_slowdown']:.2f}x → {'成立' if safety else '不成立'}。")
    add(f"- **收益性**：oracle 捕获率 {capture:.1%} → {'成立' if utility else '不成立'}；"
        "若安全性成立而收益性不成立，瓶颈在预测器特征，而不在 margin 阈值。")
    add(f"- **门控是否必要**：无门控策略回退率 {results['always_learned']['regression_rate']:.1%}、"
        f"最差减速 {results['always_learned']['worst_slowdown']:.2f}x；门控后分别为 "
        f"{results['gated_global']['regression_rate']:.1%}、{results['gated_global']['worst_slowdown']:.2f}x。"
        "这直接量化了“总是采用预测最优”的代价。")
    add(f"- **综合**：{'门控可用' if safety and utility else ('门控安全但收益不足，瓶颈在预测器' if safety else '门控不安全')}。")
    add(f"- **margin 是否可移植**：训练尺度调出的 {global_margin} 与测试尺度最优 {test_margin} 的增益差为 "
        f"{gap:+.4f}（约 {abs(gap)*100:.1f} 个百分点）→ {'支持' if portable else '不支持'}“单一阈值可跨尺度迁移”。")
    add(f"- **原始增益上界**：oracle 几何平均加速 {results['oracle']['geomean_speedup']:.3f}x；"
        f"门控获得 {results['gated_global']['geomean_speedup']:.3f}x。")
    add("")
    add("## 逐查询决策（门控策略）")
    add("")
    add("| 查询 | 选用配置 | 默认(ms) | 选用(ms) | 加速 |")
    add("| ---: | --- | ---: | ---: | ---: |")
    for item in sorted(results["gated_global"]["per_query"],
                       key=lambda r: r["speedup"], reverse=True):
        add(f"| {item['query']} | {item['config']} | {item['default_s']*1000:.2f} | "
            f"{item['chosen_s']*1000:.2f} | {item['speedup']:.3f}x |")
    add("")
    add("## 收益来源")
    add("")
    from collections import Counter
    chosen_counts = Counter(item["config"] for item in results["gated_global"]["per_query"])
    switch_configs = {c for c in configs if c not in ("default", "single_thread", "four_threads")}
    switches_used = sum(count for name, count in chosen_counts.items() if name in switch_configs)
    add("- 门控选中的配置分布：" + "、".join(f"{name} {count} 次" for name, count in chosen_counts.most_common()))
    add(f"- 优化器开关类动作被选中 **{switches_used}** 次。")
    thread_used = sum(count for name, count in chosen_counts.items()
                      if name in ("single_thread", "four_threads"))
    if thread_used:
        add(f"- 线程数类动作被选中 **{thread_used}** 次。")
    if switches_used == 0:
        add("- **关键限定**：本轮全部增益来自非计划类设置，没有任何优化器开关被稳定选中。"
            "因此该试点验证的是“门控机制能拒绝低置信决策”，不是“计划级提示可跨引擎移植”。")
    elif capture < 0.25:
        add("- **关键限定**：门控确实选中了优化器开关，但只捕获了很少的 oracle 增益。"
            "说明在当前特征下，瓶颈是“预测哪个开关会赢”，而不是“阈值是否可移植”。")
    add("")
    add("## 限制")
    add("")
    add("- 动作是引擎优化器/执行配置，不是论文中的学习型计划提示；结论只对该动作空间成立。")
    add("- 22 条 TPC-H 查询、两个小尺度，样本小；kNN 预测器弱于论文中的学习模型。")
    add("- 时间测量受缓存与后台负载影响；已用中位数与 bootstrap，但仍非生产级基准。")
    add("")
    (outdir / "gate_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("global_margin", "test_tuned_margin",
                                             "oracle_capture", "gated_bootstrap_ci_mean_log_gain")},
                     ensure_ascii=False, indent=1))
    print(json.dumps(report["results"], ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()