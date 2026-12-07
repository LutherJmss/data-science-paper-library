"""Record the 2026-11-27 authorization: expand to 1000 papers.

Decisions confirmed by the user:
  * all 366 net-new slots go to the six coverage-gap directions; ML and
    industry applications are frozen at their current size
  * the 50% per-direction coverage rule is kept
  * verification cap rises 1600 -> 2000 (378 left was not enough for 366 adds)
  * discovery cap rises 820 -> 1000 (60 searches produced 63 verified papers
    last round, so ~366 papers need roughly 330-380 searches)

Feasibility: freezing ML+AP at 321 leaves 679 slots for six directions. Under
the 50% rule at least 89 of those must be recent papers to make every direction
complete; the remaining 590 may also be recent, which only improves the ratio.
So 1000 total and full coverage are simultaneously reachable PROVIDED all
net-new papers are 2021-2026.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".research/state.json"

state = json.loads(STATE.read_text(encoding="utf-8"))
calls = json.loads((ROOT / ".research/call_history.json").read_text(encoding="utf-8"))["calls"]
final = [c for c in calls if c.get("status") in ("ok", "empty", "fail", "timeout", "unknown")]
used = {
    "discovery_total": sum(1 for c in final if c["kind"] in ("exa", "discovery")),
    "verify_external": sum(1 for c in final if c["kind"] in ("verify", "download")),
    "exa_search": sum(1 for c in final if c["kind"] in ("exa", "discovery") and c["tool"].startswith("exa")),
}
NEW_DISCOVERY, NEW_VERIFY = 1000, 2000

ext = {
    "authorized_by_user": True,
    "date": "2026-11-27",
    "authorization_basis": "user said '授权，并且这一次直接扩容到1000篇' and then chose: gap directions only, keep the 50% rule, raise verify cap to 2000",
    "target": "expand main library from 634 to 1000 papers (net +366)",
    "allocation": "all new slots go to the six coverage-gap directions; ML and 行业应用 are frozen",
    "coverage_rule": "unchanged: recent >= 50% of direction size AND >= 15",
    "feasibility": "ML+AP frozen at 321 leaves 679 slots; >=89 must be recent to complete all six directions; remaining 590 recent only improves ratios",
    "hard_constraint": "every net-new paper must be 2021-2026, otherwise the 50% rule cannot be met at 1000",
    "old_caps": dict(state["budget_caps"]),
    "new_caps": {"exa_search": 24, "discovery_total": NEW_DISCOVERY, "verify_external": NEW_VERIFY},
    "usage_at_extension": used,
    "remaining_this_round": {
        "discovery_total": NEW_DISCOVERY - used["discovery_total"],
        "verify_external": NEW_VERIFY - used["verify_external"],
        "exa_search": 0,
    },
    "exa_policy": "No new Exa calls; historical 32/24 remains disclosed.",
    "stop_condition": "stop at 1000 papers, or when all eight directions meet coverage, or when caps are exhausted",
}
state["budget_extensions"].append(ext)
state["budget_caps"] = dict(ext["new_caps"])
state["notes"].append(
    "2026-11-27 user authorized expansion to 1000 papers: +366 net-new, all to the six gap directions "
    "(ML/AP frozen); 50% coverage rule kept; caps discovery 820->1000, verify 1600->2000; no Exa. "
    "Hard constraint: every net-new paper must be 2021-2026."
)
STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"old": ext["old_caps"], "new": ext["new_caps"], "used": used,
                  "remaining": ext["remaining_this_round"]}, ensure_ascii=False, indent=1))