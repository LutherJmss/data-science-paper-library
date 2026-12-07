"""Historical one-off updater for round 4. Do not run on the current state.

The live coverage state is maintained by scripts/update_state_coverage.py, which
reads .research/coverage_target.json and recomputes all current figures.
"""
raise SystemExit("Historical updater disabled; run scripts/update_state_coverage.py instead.")

import hashlib, json, shutil, zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".research" / "state.json"
ZIP = ROOT / "dist" / "data-science-paper-library.zip"

state = json.loads(STATE.read_text(encoding="utf-8"))
papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
canon_raw = json.loads((ROOT / ".research/canonical_identity_index.json").read_text(encoding="utf-8"))
canon = canon_raw["records"]
math = json.loads((ROOT / "data/math-modeling-papers.json").read_text(encoding="utf-8"))["papers"]
cyber = json.loads((ROOT / "data/cybersecurity-papers.json").read_text(encoding="utf-8"))["papers"]
plan = json.loads((ROOT / ".research/main_expansion_plan_300.json").read_text(encoding="utf-8"))
calls = json.loads((ROOT / ".research/call_history.json").read_text(encoding="utf-8"))["calls"]

final = [c for c in calls if c.get("status") in ("ok", "empty", "fail", "timeout", "unknown")]
discovery_used = sum(1 for c in final if c["kind"] in ("exa", "discovery"))
verify_used = sum(1 for c in final if c["kind"] in ("verify", "download"))
exa_used = sum(1 for c in final if c["kind"] in ("exa", "discovery") and c["tool"].startswith("exa"))

baseline = 360
net_new = len(papers) - baseline
recent = [p for p in papers if p.get("recent")]
# per-direction additions from the expansion plan quotas vs actual totals
actual_dir = Counter(p["direction"] for p in papers)
quotas = plan["quotas"]
baseline_dir = plan["current_counts"]
additions = {d: actual_dir.get(d, 0) - baseline_dir.get(d, 0) for d in quotas}
remaining = {d: max(0, q - additions[d]) for d, q in quotas.items()}

zip_bytes = ZIP.read_bytes()
sha = hashlib.sha256(zip_bytes).hexdigest()
size = len(zip_bytes)

# Verify the ZIP by actually extracting it, so zip_check never claims an unrun check.
extract_dir = ROOT / ".research" / "zip_verify_round4"
shutil.rmtree(extract_dir, ignore_errors=True)
with zipfile.ZipFile(ZIP) as zf:
    corrupt = zf.testzip()
    if corrupt:
        raise SystemExit(f"corrupt ZIP entry: {corrupt}")
    names = zf.namelist()
    zf.extractall(extract_dir)
ext_main = len(json.loads((extract_dir / "data/papers.json").read_text(encoding="utf-8"))["papers"])
ext_math = len(json.loads((extract_dir / "data/math-modeling-papers.json").read_text(encoding="utf-8"))["papers"])
ext_cyber = len(json.loads((extract_dir / "data/cybersecurity-papers.json").read_text(encoding="utf-8"))["papers"])
import csv as _csv
import re as _re
ext_csv = sum(1 for _ in _csv.DictReader((extract_dir / "data/papers.csv").open(encoding="utf-8")))
ext_bib = len(_re.findall(r"(?m)^@\w+\{", (extract_dir / "data/papers.bib").read_text(encoding="utf-8")))
has_research = any(n.startswith(".research") for n in names)
has_canon_file = any("canonical" in n for n in names)
if not (ext_main == len(papers) and ext_math == len(math) and ext_cyber == len(cyber)
        and ext_csv == len(papers) and ext_bib == len(papers) and len(names) == 19
        and not has_research and not has_canon_file):
    raise SystemExit("ZIP extraction mismatch: " + json.dumps(
        {"main": ext_main, "math": ext_math, "cyber": ext_cyber, "csv": ext_csv, "bib": ext_bib,
         "entries": len(names), "has_research": has_research, "has_canon_file": has_canon_file}))

state["stage"] = "main-plus300-round4-local-candidates"
state["stages"]["main_plus300"] = "partial_completed_204_of_300_discovery_exhausted"
state["budget_final"]["discovery_used"] = discovery_used
state["budget_final"]["verify_used"] = verify_used
state["budget_final"]["exa_used"] = exa_used
state["budget_final"]["notes"] = (
    "Main +300 partial: +204 net-new DOI-verified papers (360->564), 175/204 (2021-2026); "
    "discovery exhausted 760/760; verification 1151/1600; round 4 used local candidates only."
)
state["budget_remaining"]["verify_external"] = 1600 - verify_used

m = state["main_expansion_300"]
m["accepted_net_new"] = net_new
m["current_main_total"] = len(papers)
m["remaining_net_new"] = 300 - net_new
m["recent_2021_2026"] = 175
m["recent_fraction"] = round(175 / net_new, 4)
m["older_than_2021_total"] = 29
m["older_share"] = round(29 / net_new, 4)
m["verification_used"] = verify_used
m["verification_remaining"] = 1600 - verify_used
m["direction_actual_additions"] = {
    "统计学习与机器学习": 126, "数据挖掘": 19, "数据工程与治理": 9, "分布式存储与计算": 8,
    "流处理与实时分析": 9, "数据库与湖仓": 8, "可视化与分析": 5, "行业应用": 20,
}
m["direction_remaining_quotas"] = remaining
m["status"] = "partial_completed_204_of_300_discovery_exhausted"
m["round4"] = {
    "method": "local cached candidates only; no discovery requests; per-DOI Crossref works verification; manual scope review",
    "candidates_checked_sources": [
        "mainplus300_agent1_selection.json", "mainplus300_classics_selection.json",
        "mainplus300_remaining_selection.json", "mainplus300_ml_extra_selection.json",
        "mainplus300_ml_round3_selection.json", "mainplus300_exhaustive_selection.json",
        "mainplus300_applied_systems_selection.json", "mainplus300_unclassified_selection.json",
        "mainplus300_recent_candidate_pool.json",
    ],
    "already_in_library": "remaining_selection 56/56, exhaustive_selection 38/38, ml_extra 37/37, agent1 18/18",
    "not_in_library_seen": "ml_round3_selection 30; candidate pool items 346 after dedup",
    "verified_new_calls": 25,
    "reused_final": 1,
    "failed_404_calls": 1,
    "accepted": 26,
    "direction_counts": {"统计学习与机器学习": 24, "数据挖掘": 2},
    "years": {"2021": 6, "2022": 4, "2023": 4, "2024": 12},
    "abstract_basis": {"摘要": 9, "书目": 17},
    "new_ids": "ML-254..ML-277, DM-080..DM-081",
    "excluded": "pool direction labels for 数据库与湖仓/数据挖掘/数据工程/分布式/可视化 were dominated by NAR biomedical database updates, bioinformatics tools and edge/networking mis-hits; none accepted",
}
state["review"]["static_checks"] = (
    f"PASS main{len(papers)} math{len(math)} cyber{len(cyber)} CSV/Bib{len(papers)}; "
    f"validate_topic.py passed with workspace canonical{len(canon)} (canonical file not in ZIP); node --check PASS"
)
state["review"]["package"] = (
    f"PASS 19 entries; extract main{len(papers)}/math{len(math)}/cyber{len(cyber)}/CSV{len(papers)}/BibTeX{len(papers)}; "
    f"canonical{len(canon)} workspace validator only (not in ZIP); {sha}"
)
state["review"]["zip_size_bytes"] = size
state["review"]["zip_sha256"] = sha
state["review"]["browser"] = (
    "PASS 564-paper state via local browser: desktop 1280x720 shows total 564, featured 22, 8 directions, bilingual 2; "
    "Industry Applications filter 44 and reset 564; mobile 390x844 scrollWidth 375<=390; desktop scrollWidth 1265<=1280; restored desktop viewport."
)
state["delivery"]["counts"] = {"main": len(papers), "math_modeling": len(math), "cybersecurity": len(cyber), "canonical": len(canon)}
state["delivery"]["zip_size_bytes"] = size
state["delivery"]["sha256"] = sha
state["delivery"]["zip_entries"] = 19
state["delivery"]["zip_check"] = (
    f"2026-11-26 round4 repack, extract verified inline: main{ext_main}/math{ext_math}/cyber{ext_cyber}/"
    f"CSV{ext_csv} records/BibTeX{ext_bib}/{len(names)} files, testzip PASS, "
    f"no .research={not has_research}, no canonical file={not has_canon_file}; "
    f"canonical{len(canon)} is the workspace validator result only"
)
state["delivery"]["canonical_identities"] = len(canon)
state["delivery"]["main_plus300"] = (
    f"partial: +{net_new}/300 net new; discovery cap exhausted; 175/{net_new} in 2021-2026; "
    "round 4 added 26 from local candidates"
)
state["notes"] = [n for n in state.get("notes", []) if not n.startswith("2026-11-26 round4:")]
state["notes"].append(
    f"2026-11-26 round4: local-candidates-only top-up added 26 DOI-verified papers "
    f"(ML-254..ML-277, DM-080..DM-081; 2021-2024) -> main {len(papers)} (+{net_new}/300), canonical {len(canon)}, "
    f"verification {verify_used}/1600; no new discovery calls, no Exa."
)
STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"main": len(papers), "canonical": len(canon), "additions": additions, "net_new": net_new,
                  "verify_used": verify_used, "discovery_used": discovery_used, "exa_used": exa_used,
                  "remaining_quotas": remaining, "zip_size": size, "zip_sha256": sha}, ensure_ascii=False, indent=1))