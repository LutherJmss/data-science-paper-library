"""Record the user's 2026-11-26 authorization for gap-directed discovery.

Scope: ONLY the directions that failed the coverage target. The proportional
+300 target is retired; discovery is now allocated per coverage gap, not per
existing library share, so the previous imbalance is not repeated.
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
NEW_DISCOVERY_CAP = 820  # 760 used + 60 gap-directed searches

ext = {
    "authorized_by_user": True,
    "date": "2026-11-26",
    "authorization_basis": "user replied '授权，你直接开始吧' after being shown the per-direction coverage gap and asked to authorize gap-directed discovery",
    "scope": "New Crossref discovery limited to the directions that failed the per-direction coverage target (data mining, distributed systems, stream processing, databases/lakehouse, data engineering/governance, visualization)",
    "allocation_rule": "discovery budget is allocated by coverage gap, NOT by existing library share; the proportional +300 rule is retired",
    "planned_searches": {
        "分布式存储与计算": 12, "数据挖掘": 12, "流处理与实时分析": 12,
        "数据库与湖仓": 12, "数据工程与治理": 8, "可视化与分析": 4,
    },
    "old_caps": dict(state["budget_caps"]),
    "new_caps": {"exa_search": 24, "discovery_total": NEW_DISCOVERY_CAP, "verify_external": 1600},
    "usage_at_extension": used,
    "remaining_this_round": {
        "discovery_total": NEW_DISCOVERY_CAP - used["discovery_total"],
        "verify_external": 1600 - used["verify_external"],
        "exa_search": 0,
    },
    "exa_policy": "No new Exa calls; historical 32/24 remains disclosed.",
    "stop_condition": "stop when every direction meets coverage (recent >= 50% of size AND >= 15) or the 60 searches are exhausted",
}
state["budget_extensions"].append(ext)
state["budget_caps"] = dict(ext["new_caps"])
state["notes"].append(
    "2026-11-26 user authorized gap-directed discovery: cap 760->820 (+60), verify stays 1600, no Exa. "
    "Allocation is by per-direction coverage gap, not by existing share."
)
STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"old_caps": ext["old_caps"], "new_caps": ext["new_caps"],
                  "usage": used, "remaining": ext["remaining_this_round"]}, ensure_ascii=False, indent=1))