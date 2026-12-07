"""Run gap-directed Crossref discovery for the directions that failed coverage.

Reads .research/gap_discovery_queries.json and invokes the existing crossref.py
driver once per query (each call is logged and counted against the authorized
discovery cap). It never calls Exa. Optional: pass an intent prefix to run a
subset, e.g. `python -X utf8 run_gap_discovery.py gap_sp`.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUERIES = ROOT / ".research" / "gap_discovery_queries.json"
DRIVER = ROOT / "scripts" / "crossref.py"


def main():
    prefix = sys.argv[1] if len(sys.argv) > 1 else ""
    plan = json.loads(QUERIES.read_text(encoding="utf-8"))
    queries = [q for q in plan["queries"] if q["intent"].startswith(prefix)]
    done = reused = failed = 0
    for q in queries:
        cmd = [sys.executable, "-X", "utf8", str(DRIVER), "discovery",
               q["intent"], q["query"], "--recent", "--rows", "40",
               "--direction", q["direction"], "--query-id", q["intent"]]
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
        output = (res.stdout or res.stderr).strip()
        line = output.splitlines()[-1] if output else ""
        if line.startswith("DONE"):
            done += 1
        elif line.startswith("SKIP_FINAL_EXISTS"):
            reused += 1
        else:
            failed += 1
        print(f"{q['intent']}\t{line[:150]}")
    print(f"SUMMARY new={done} reused={reused} failed={failed} query_intents={len(queries)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())