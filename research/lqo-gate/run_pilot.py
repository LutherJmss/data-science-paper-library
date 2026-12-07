#!/usr/bin/env python3
"""Pilot harness: per-query configuration selection on DuckDB TPC-H.

The action space is a set of real DuckDB optimizer switches and execution
settings. This is a *proxy* for plan selection in a learned query optimizer:
the gate logic under test (normalized predicted gain + conservative margin)
is engine-agnostic, but the actions are configurations, not PostgreSQL hints.

`no_join_order` is deliberately excluded: disabling join reordering produces
cartesian-product plans on multi-table TPC-H queries and is not a sane action.

Each execution runs under a watchdog; a query slower than --timeout is
interrupted and recorded as a timeout rather than blocking the pilot.

Usage:
    python -I -X utf8 research/lqo-gate/run_pilot.py --repeats 7
"""
import argparse
import json
import threading
import time
from pathlib import Path

import duckdb

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"

CONFIGS = {
    "default": {},
    "no_filter_pushdown": {"disabled_optimizers": "filter_pushdown"},
    "no_stat_prop": {"disabled_optimizers": "statistics_propagation"},
    "no_late_mat": {"disabled_optimizers": "late_materialization"},
    "no_topn_limit": {"disabled_optimizers": "top_n,limit_pushdown"},
    "single_thread": {"threads": 1},
    "four_threads": {"threads": 4},
}
TIMEOUT_MARK = 999.0


def load_tpch(sf):
    con = duckdb.connect()
    con.execute("LOAD tpch")
    con.execute(f"CALL dbgen(sf={sf})")
    queries = con.execute(
        "select query_nr, query from tpch_queries() order by query_nr"
    ).fetchall()
    return con, queries


def apply_config(con, config):
    for key, value in config.items():
        con.execute(f"SET {key}='{value}'" if isinstance(value, str) else f"SET {key}={value}")


def run_once(con, sql, timeout):
    box = {}

    def worker():
        start = time.perf_counter()
        try:
            con.execute(sql).fetchall()
            box["s"] = time.perf_counter() - start
        except Exception as exc:  # interrupted or engine error
            box["err"] = f"{type(exc).__name__}: {str(exc)[:80]}"

    thread = threading.Thread(target=worker, daemon=True)
    thread.start()
    thread.join(timeout)
    if thread.is_alive():
        con.interrupt()
        thread.join(2)
        return None
    return box.get("s")


def measure(con, sql, repeats, timeout):
    warm = run_once(con, sql, timeout)
    if warm is None:
        return {"median_s": TIMEOUT_MARK, "min_s": TIMEOUT_MARK, "max_s": TIMEOUT_MARK,
                "timeout": 1}
    samples = []
    for _ in range(repeats):
        value = run_once(con, sql, timeout)
        if value is None:
            return {"median_s": TIMEOUT_MARK, "min_s": TIMEOUT_MARK, "max_s": TIMEOUT_MARK,
                    "timeout": 1}
        samples.append(value)
    samples.sort()
    return {"median_s": samples[len(samples) // 2], "min_s": samples[0],
            "max_s": samples[-1], "timeout": 0}


def run_scale(sf, repeats, timeout, out_rows):
    _, queries = load_tpch(sf)
    for name, config in CONFIGS.items():
        con, _ = load_tpch(sf)
        apply_config(con, config)
        for qid, sql in queries:
            stats = measure(con, sql, repeats, timeout)
            out_rows.append({
                "sf": sf,
                "config": name,
                "query": qid,
                "median_s": stats["median_s"],
                "min_s": stats["min_s"],
                "max_s": stats["max_s"],
                "timeout": stats["timeout"],
                "runs": repeats,
            })
        con.close()
        print(f"  sf={sf} {name} done", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sf-train", type=float, default=0.02)
    parser.add_argument("--sf-test", type=float, default=0.05)
    parser.add_argument("--repeats", type=int, default=7)
    parser.add_argument("--timeout", type=float, default=4.0)
    args = parser.parse_args()

    RESULTS.mkdir(parents=True, exist_ok=True)
    rows = []
    for sf in (args.sf_train, args.sf_test):
        print(f"running SF={sf} ...", flush=True)
        run_scale(sf, args.repeats, args.timeout, rows)

    csv = RESULTS / "runtime_matrix.csv"
    with csv.open("w", encoding="utf-8", newline="") as handle:
        import csv as csvmod
        writer = csvmod.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({"out": str(csv.relative_to(HERE)), "rows": len(rows),
                      "timeouts": sum(r["timeout"] for r in rows),
                      "configs": list(CONFIGS)}, ensure_ascii=False))


if __name__ == "__main__":
    main()