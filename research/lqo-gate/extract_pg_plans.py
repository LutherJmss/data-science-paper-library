#!/usr/bin/env python3
"""Collect PostgreSQL EXPLAIN (FORMAT JSON) plans before execution.

Only planner estimates and plan-tree structure are retained. This script never
uses EXPLAIN ANALYZE, actual rows, or runtime values as model features.
"""
import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from run_pg_pilot import CONFIGS, DATA, OUT

CONTAINER_DEFAULT = "lqo-pg"
DBS = ((0.02, "tpch_s002"), (0.05, "tpch_s005"))


def walk_plan(node, depth=0):
    yield node, depth
    for child in node.get("Plans", []) or []:
        yield from walk_plan(child, depth + 1)


def extract_features(explain_json):
    """Extract estimated-only numeric features from EXPLAIN JSON."""
    if isinstance(explain_json, str):
        explain_json = json.loads(explain_json)
    if isinstance(explain_json, list):
        if not explain_json:
            raise ValueError("empty EXPLAIN JSON")
        explain_json = explain_json[0]
    root = explain_json.get("Plan", explain_json)
    if not isinstance(root, dict):
        raise ValueError("EXPLAIN JSON has no Plan object")
    nodes = list(walk_plan(root))
    if not nodes:
        raise ValueError("EXPLAIN plan tree is empty")
    types = [node.get("Node Type", "Unknown") for node, _ in nodes]
    scans = sum("Scan" in typ for typ in types)
    joins = sum("Join" in typ for typ in types)
    aggregates = sum("Aggregate" in typ or "Group" in typ for typ in types)
    sorts = sum("Sort" in typ for typ in types)
    materialize = sum("Materialize" in typ or "Memoize" in typ for typ in types)
    hash_nodes = sum("Hash" in typ for typ in types)
    index_scans = sum("Index" in typ or "Bitmap" in typ for typ in types)
    seq_scans = sum("Seq Scan" in typ for typ in types)
    rels = {node.get("Relation Name") for node, _ in nodes if node.get("Relation Name")}
    root_rows = float(root.get("Plan Rows", 0) or 0)
    root_width = float(root.get("Plan Width", 0) or 0)
    total_cost = float(root.get("Total Cost", 0) or 0)
    startup_cost = float(root.get("Startup Cost", 0) or 0)
    return {
        "plan_nodes": len(nodes),
        "plan_depth": max((depth for _, depth in nodes), default=0),
        "plan_relations": len(rels),
        "plan_scans": scans,
        "plan_seq_scans": seq_scans,
        "plan_index_scans": index_scans,
        "plan_joins": joins,
        "plan_aggregates": aggregates,
        "plan_sorts": sorts,
        "plan_materialize": materialize,
        "plan_hash_nodes": hash_nodes,
        "plan_root_rows_est": root_rows,
        "plan_root_width_est": root_width,
        "plan_total_cost_est": total_cost,
        "plan_startup_cost_est": startup_cost,
        "plan_cost_per_est_row": total_cost / max(1.0, root_rows),
        "plan_types": types,
    }


TIME_RE = re.compile(r"^Time:\s+([0-9.]+)\s+ms", re.M)
MARK_RE = re.compile(r"^__Q(\d+)__$", re.M)


def run_psql_query_candidates(container, db, query, configs, timeout):
    """Time the online decision contract: one session, all candidate EXPLAINs."""
    statements = ["\\pset pager off", "\\timing on"]
    for config_name, config in configs.items():
        statements += ["RESET ALL;", f"SET statement_timeout='{timeout}s';"]
        statements.extend(line if line.rstrip().endswith(";") else line + ";" for line in config)
        statements.append(f"\\echo __Q{query['nr']}_{config_name}__")
        statements.append("EXPLAIN (FORMAT JSON) " + query["sql"].strip().rstrip(";") + ";")
    started = time.perf_counter()
    proc = subprocess.run(
        ["docker", "exec", "-i", container, "psql", "-U", "postgres", "-d", db,
         "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1", "-f", "-"],
        input=("\n".join(statements) + "\n").encode("utf-8"),
        capture_output=True, timeout=300,
    )
    query_batch_wall = time.perf_counter() - started
    if proc.returncode:
        raise RuntimeError(proc.stderr.decode("utf-8", errors="replace")[:500])
    text = proc.stdout.decode("utf-8", errors="replace")
    plans, timings = {}, {}
    pieces = re.split(r"^__Q(\d+)_([A-Za-z0-9_]+)__$", text, flags=re.M)
    for index in range(1, len(pieces), 3):
        query_id, config_name = pieces[index], pieces[index + 1]
        body = pieces[index + 2] if index + 2 < len(pieces) else ""
        key = (query_id, config_name)
        time_match = TIME_RE.search(body)
        if time_match:
            timings[key] = float(time_match.group(1)) / 1000.0
        json_start = body.find("[")
        if json_start >= 0:
            json_end = body.rfind("]")
            if json_end >= json_start:
                plans[key] = json.loads(body[json_start:json_end + 1])
    return plans, timings, query_batch_wall


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--container", default=CONTAINER_DEFAULT)
    parser.add_argument("--timeout", type=float, default=8.0)
    args = parser.parse_args()

    queries = json.loads((DATA / "queries.json").read_text(encoding="utf-8"))
    records = []
    expected = set()
    for sf, db in DBS:
        for query in queries:
            query_id = str(query["nr"])
            try:
                query_plans, query_times, query_batch_wall = run_psql_query_candidates(
                    args.container, db, query, CONFIGS, args.timeout)
            except Exception as exc:
                query_plans, query_times, query_batch_wall = {}, {}, None
                batch_error = f"{type(exc).__name__}: {str(exc)[:300]}"
            else:
                batch_error = None
            for config_name in CONFIGS:
                expected.add((sf, config_name, query_id))
                plan = query_plans.get((query_id, config_name))
                try:
                    if plan is None:
                        raise ValueError(batch_error or "missing plan/timing marker")
                    features = extract_features(plan)
                    records.append({"sf": sf, "config": config_name,
                                    "query": query_id, "status": "ok",
                                    "features": features,
                                    "explain_statement_s": query_times.get((query_id, config_name)),
                                    "query_candidate_batch_wall_s": query_batch_wall,
                                    "timing_scope": "one_psql_session_per_query_all_candidate_EXPLAINs"})
                except Exception as exc:  # Keep collection failures explicit.
                    records.append({"sf": sf, "config": config_name,
                                    "query": query_id, "status": "fail",
                                    "error": f"{type(exc).__name__}: {str(exc)[:300]}"})
            print(f"plans sf={sf} query={query_id}", flush=True)

    actual = [(r["sf"], r["config"], r["query"]) for r in records]
    if len(actual) != len(set(actual)) or set(actual) != expected:
        raise RuntimeError("collector produced duplicate or missing plan keys")
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "explain_plans.jsonl"
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    ok = sum(r["status"] == "ok" for r in records)
    failed = len(records) - ok
    print(json.dumps({"plans": len(records), "ok": ok, "failed": failed,
                      "keys_complete": True, "out": str(path)}, ensure_ascii=False))
    if failed:
        raise SystemExit(f"{failed} EXPLAIN plans failed; inspect {path}")


if __name__ == "__main__":
    main()
