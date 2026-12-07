"""Run the 1000-paper expansion discovery batch.

Reads .research/expand1000_queries.json and invokes crossref.py per query with
rows=100 to raise yield. Relevance ordering is the driver default. Never calls
Exa. Optional intent prefix argument runs a subset.
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUERIES = ROOT / ".research" / "expand1000_queries.json"
DRIVER = ROOT / "scripts" / "crossref.py"


def main():
    prefix = sys.argv[1] if len(sys.argv) > 1 else ""
    plan = json.loads(QUERIES.read_text(encoding="utf-8"))
    queries = [q for q in plan["queries"] if q["intent"].startswith(prefix)]
    done = reused = failed = 0
    for q in queries:
        res = subprocess.run([sys.executable, "-X", "utf8", str(DRIVER), "discovery",
                              q["intent"], q["query"], "--recent", "--rows", "100",
                              "--direction", q["direction"], "--query-id", q["intent"]],
                             capture_output=True, text=True, encoding="utf-8")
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