#!/usr/bin/env python3
"""Run the TPC-H query matrix on PostgreSQL with planner-switch actions.

Each (database, config, repetition) is one psql session: timing happens inside
the container so process startup is not charged to each query. A 2.5s
statement_timeout turns catastrophic plans into recorded timeouts instead of
blocking the pilot.

Usage:
    python -I -X utf8 research/lqo-gate/run_pg_pilot.py --repeats 5
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "results" / "pgdata"
OUT = HERE / "results" / "pg"
TIMEOUT_MARK = 999.0

CONFIGS = {
    "default": [],
    "no_hashjoin": ["SET enable_hashjoin=off"],
    "no_mergejoin": ["SET enable_mergejoin=off"],
    "no_nestloop": ["SET enable_nestloop=off"],
    "no_seqscan": ["SET enable_seqscan=off"],
    "no_indexscan": ["SET enable_indexscan=off"],
    "no_bitmapscan": ["SET enable_bitmapscan=off"],
    "low_work_mem": ["SET work_mem='64kB'"],
    "high_random_cost": ["SET random_page_cost=8"],
}

TIME_RE = re.compile(r"^Time:\s+([0-9.]+)\s+ms", re.M)
MARK_RE = re.compile(r"^__Q(\d+)__$", re.M)


def build_script(queries, config, timeout):
    lines = ["\\pset pager off", "\\timing on", "\\o /dev/null",
             f"SET statement_timeout='{timeout}s';"]
    lines.extend(line if line.rstrip().endswith(';') else line + ';' for line in config)
    for nr, sql in queries:
        lines.append(f"\\echo __Q{nr}__")
        lines.append(sql.strip().rstrip(";") + ";")
    return "\n".join(lines) + "\n"


def parse_output(text, qids=None):
    """Map each marker block to the first Time line inside it."""
    result = {}
    pieces = MARK_RE.split(text)
    for index in range(1, len(pieces), 2):
        nr = pieces[index]
        body = pieces[index + 1] if index + 1 < len(pieces) else ""
        match = TIME_RE.search(body)
        result[nr] = float(match.group(1)) / 1000.0 if match else None
    return result


def run_session(db, queries, config, timeout):
    script = build_script(queries, config, timeout)
    proc = subprocess.run(
        ["docker", "exec", "-i", "lqo-pg", "psql", "-U", "postgres", "-d", db,
         "-X", "-q", "-A", "-t", "-v", "ON_ERROR_STOP=1", "-f", "-"],
        input=script.encode("utf-8"), capture_output=True, timeout=300,
    )
    return parse_output(proc.stdout.decode("utf-8", errors="replace"), [nr for nr, _ in queries])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeats", type=int, default=5)
    parser.add_argument("--timeout", type=float, default=2.5)
    args = parser.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    queries = [(str(item["nr"]), item["sql"])
               for item in json.loads((DATA / "queries.json").read_text(encoding="utf-8"))]
    raw = []
    for sf, db in [(0.02, "tpch_s002"), (0.05, "tpch_s005")]:
        for name, config in CONFIGS.items():
            for run in range(1, args.repeats + 1):
                timings = run_session(db, queries, config, args.timeout)
                for nr, seconds in timings.items():
                    raw.append({"sf": sf, "config": name, "query": nr,
                                "run": run, "seconds": seconds})
                print(f"  {db} {name} run {run}/{args.repeats}", flush=True)

    (OUT / "raw_timings.json").write_text(json.dumps(raw, ensure_ascii=False, indent=1) + "\n",
                                          encoding="utf-8")

    grouped = {}
    for row in raw:
        grouped.setdefault((row["sf"], row["config"], row["query"]), []).append(row["seconds"])
    rows = []
    for (sf, config, query), values in sorted(grouped.items()):
        clean = sorted(v for v in values if v is not None)
        timed_out = any(v is None for v in values)
        if timed_out or len(clean) < 3:
            median = min_s = max_s = TIMEOUT_MARK
            flag = 1
        else:
            median = clean[len(clean) // 2]
            min_s, max_s = clean[0], clean[-1]
            flag = 0
        rows.append({"sf": sf, "config": config, "query": query,
                     "median_s": median, "min_s": min_s, "max_s": max_s,
                     "timeout": flag, "runs": args.repeats})
    import csv as csvmod
    with (OUT / "runtime_matrix.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csvmod.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({"rows": len(rows), "timeouts": sum(r["timeout"] for r in rows)},
                     ensure_ascii=False))


if __name__ == "__main__":
    main()