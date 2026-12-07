#!/usr/bin/env python3
"""Legacy CLI for the shared research call ledger.

Caps, counters, request identity, deduplication and stale-sent handling are
implemented by research_runtime.py and sourced from .research/state.json.
"""
import json
import sys
from pathlib import Path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from research_runtime import budget_caps, counters, finish_call, reserve_call

ROOT = SCRIPT_DIR.parent


def cmd_sent(kind, tool, intent, query=None, n=None, url=None, variant=None):
    identity = url or {"query": query, "n": n, "variant": variant}
    metadata = {"n": n, "variant": variant}
    decision, cid, count = reserve_call(kind, tool, intent, identity,
                                        url=url, query=query, metadata=metadata, root=ROOT)
    if decision == "reused":
        print(f"REUSED\\t{cid}\\t{json.dumps(count, ensure_ascii=False)}")
        return
    if decision == "refused_unclosed":
        print(f"REFUSE_UNCLOSED {cid}")
        sys.exit(3)
    if decision == "refused_budget":
        print(f"REFUSE_BUDGET {count}")
        sys.exit(4)
    print(f"OK_SENT\\t{cid}\\t{json.dumps(count, ensure_ascii=False)}")


def cmd_result(cid, status, note=""):
    count = finish_call(cid, status, note, root=ROOT)
    print(f"OK_RESULT\\t{cid}\\t{status}\\t{json.dumps(count, ensure_ascii=False)}")


def cmd_counters():
    caps = budget_caps(ROOT)
    count = counters(root=ROOT)
    print(json.dumps({"used": count, "caps": caps,
                      "remaining": {key: max(0, caps[key] - count[key]) for key in caps}},
                     ensure_ascii=False))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "sent":
        args = sys.argv[2:]
        get = lambda f: (args[args.index(f) + 1] if f in args else None)
        cmd_sent(get("--kind"), get("--tool"), get("--intent"), get("--query"),
                 get("--n"), get("--url"), get("--variant"))
    elif cmd == "result":
        cmd_result(sys.argv[2], sys.argv[3], " ".join(sys.argv[4:]) if len(sys.argv) > 4 else "")
    elif cmd == "counters":
        cmd_counters()
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
