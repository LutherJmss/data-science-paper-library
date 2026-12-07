"""Historical one-off updater for round 5. Do not run on the current state.

The live coverage state is maintained by scripts/update_state_coverage.py, which
reads .research/coverage_target.json and recomputes all current figures.
"""
raise SystemExit("Historical updater disabled; run scripts/update_state_coverage.py instead.")
import csv, hashlib, json, re, shutil, zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".research" / "state.json"
ZIP = ROOT / "dist" / "data-science-paper-library.zip"

state = json.loads(STATE.read_text(encoding="utf-8"))
papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
canon = json.loads((ROOT / ".research/canonical_identity_index.json").read_text(encoding="utf-8"))["records"]
math = json.loads((ROOT / "data/math-modeling-papers.json").read_text(encoding="utf-8"))["papers"]
cyber = json.loads((ROOT / "data/cybersecurity-papers.json").read_text(encoding="utf-8"))["papers"]
plan = json.loads((ROOT / ".research/main_expansion_plan_300.json").read_text(encoding="utf-8"))
manifest = json.loads((ROOT / ".research/mainplus300_records_manifest.json").read_text(encoding="utf-8"))
calls = json.loads((ROOT / ".research/call_history.json").read_text(encoding="utf-8"))["calls"]

final_calls = [c for c in calls if c.get("status") in ("ok", "empty", "fail", "timeout", "unknown")]
discovery_used = sum(1 for c in final_calls if c["kind"] in ("exa", "discovery"))
verify_used = sum(1 for c in final_calls if c["kind"] in ("verify", "download"))
exa_used = sum(1 for c in final_calls if c["kind"] in ("exa", "discovery") and c["tool"].startswith("exa"))

by_key = {p["key"]: p for p in papers}
added = [by_key[x["key"]] for x in manifest["items"] if x["key"] in by_key]
if len(added) != len(manifest["items"]):
    raise SystemExit(f"manifest mismatch: {len(added)} / {len(manifest['items'])} items map to main records")
if len({p["id"] for p in added}) != len(added):
    raise SystemExit("manifest maps multiple records to the same stable ID")

baseline = plan["baseline_main"]
net_new = len(papers) - baseline
recent = sum(1 for p in added if 2021 <= (p.get("year") or 0) <= 2026)
older = sum(1 for p in added if (p.get("year") or 0) < 2021)
if recent / net_new < 0.75 or older / net_new > 0.25:
    raise SystemExit(f"recency/older share failed: recent={recent}/{net_new}, older={older}/{net_new}")
actual_dir = Counter(p["direction"] for p in papers)
baseline_dir = plan["current_counts"]
quotas = plan["quotas"]
additions = {d: actual_dir.get(d, 0) - baseline_dir.get(d, 0) for d in quotas}
remaining = {d: max(0, quotas[d] - additions[d]) for d in quotas}

zip_bytes = ZIP.read_bytes()
sha = hashlib.sha256(zip_bytes).hexdigest()
size = len(zip_bytes)
extract_dir = ROOT / ".research" / "zip_verify_round5"
shutil.rmtree(extract_dir, ignore_errors=True)
with zipfile.ZipFile(ZIP) as zf:
    corrupt = zf.testzip()
    if corrupt:
        raise SystemExit(f"corrupt ZIP entry: {corrupt}")
    names = zf.namelist()
    zf.extractall(extract_dir)
ex_main = len(json.loads((extract_dir / "data/papers.json").read_text(encoding="utf-8"))["papers"])
ex_math = len(json.loads((extract_dir / "data/math-modeling-papers.json").read_text(encoding="utf-8"))["papers"])
ex_cyber = len(json.loads((extract_dir / "data/cybersecurity-papers.json").read_text(encoding="utf-8"))["papers"])
ex_csv = sum(1 for _ in csv.DictReader((extract_dir / "data/papers.csv").open(encoding="utf-8")))
ex_bib = len(re.findall(r"(?m)^@\w+\{", (extract_dir / "data/papers.bib").read_text(encoding="utf-8")))
has_research = any(n.startswith(".research") for n in names)
has_canonical = any("canonical" in n for n in names)
if not (len(names) == 19 and ex_main == len(papers) and ex_math == len(math) and ex_cyber == len(cyber)
        and ex_csv == len(papers) and ex_bib == len(papers) and not has_research and not has_canonical):
    raise SystemExit(json.dumps({"entries": len(names), "main": ex_main, "math": ex_math, "cyber": ex_cyber,
                                 "csv": ex_csv, "bib": ex_bib, "has_research": has_research,
                                 "has_canonical": has_canonical}, ensure_ascii=False))

state["stage"] = "main-plus300-round5-local-classics"
state["stages"]["main_plus300"] = "partial_completed_211_of_300_discovery_exhausted"
state["budget_final"]["discovery_used"] = discovery_used
state["budget_final"]["verify_used"] = verify_used
state["budget_final"]["exa_used"] = exa_used
state["budget_final"]["notes"] = (
    f"Main +300 partial: +{net_new} net-new DOI-verified papers ({baseline}->{len(papers)}), "
    f"{recent}/{net_new} (2021-2026); discovery exhausted {discovery_used}/760; "
    f"verification {verify_used}/1600; rounds 4-5 used local candidates only."
)
state["budget_remaining"]["discovery_total"] = max(0, 760 - discovery_used)
state["budget_remaining"]["verify_external"] = max(0, 1600 - verify_used)
state["budget_remaining"]["exa_search"] = max(0, 24 - exa_used)

m = state["main_expansion_300"]
m["accepted_net_new"] = net_new
m["current_main_total"] = len(papers)
m["remaining_net_new"] = 300 - net_new
m["recent_2021_2026"] = recent
m["recent_fraction"] = round(recent / net_new, 4)
m["older_than_2021_total"] = older
m["older_share"] = round(older / net_new, 4)
m["verification_used"] = verify_used
m["verification_remaining"] = 1600 - verify_used
m["direction_actual_additions"] = additions
m["direction_remaining_quotas"] = remaining
m["status"] = "partial_completed_211_of_300_discovery_exhausted"
m["round5"] = {
    "method": "local cached candidates only; per-DOI Crossref works verification; global DOI/title/first-author dedup; human scope review",
    "source_pool": ".research/main_bigdata_pool.json",
    "raw_discovery_caches": [
        ".research/raw/crossref_disc_bigdata_sigmod_09445c09.json",
        ".research/raw/crossref_disc_bigdata_tods_bac3866d.json",
        ".research/raw/crossref_disc_bigdata_vldbj_8b9fdda7.json",
    ],
    "verified_new_calls": 7,
    "accepted": 7,
    "direction_counts": {"数据挖掘": 2, "分布式存储与计算": 1, "流处理与实时分析": 2, "数据库与湖仓": 1, "数据工程与治理": 1},
    "years": {"1998": 1, "2009": 1, "2007": 1, "2005": 1, "2003": 1, "2015": 1, "2004": 1},
    "abstract_basis": {"摘要": 4, "书目": 3},
    "new_ids": "DM-082..DM-083, DC-044, SP-026..SP-027, DB-040, DE-033",
    "excluded": {
        "2021 IDS chapter": "single bulk-cache hit; authors empty and type missing; not verified or included",
        "dynamic itemset counting": "same-title / same-first-author alternate DOI ambiguity; held for disambiguation",
        "HadoopDB": "previous recorded title mismatch; not reused",
    },
}
state["review"]["static_checks"] = (
    f"PASS main{len(papers)} math{len(math)} cyber{len(cyber)} CSV/Bib{len(papers)}; "
    f"validate_topic.py passed with workspace canonical{len(canon)} (canonical file not in ZIP); node --check PASS"
)
state["review"]["package"] = (
    f"PASS {len(names)} entries; extract main{ex_main}/math{ex_math}/cyber{ex_cyber}/CSV{ex_csv}/BibTeX{ex_bib}; "
    f"canonical{len(canon)} workspace validator only (not in ZIP); {sha}"
)
state["review"]["zip_size_bytes"] = size
state["review"]["zip_sha256"] = sha
state["review"]["budget"] = f"discovery {discovery_used}/760; verify/download {verify_used}/1600; Exa historical {exa_used}/24, no new calls"
state["review"]["browser"] = (
    "PASS 571-paper state via local browser: desktop1280x720 total571, featured22, directions8, bilingual2; "
    "Industry Applications filter44 then reset571; search 'Semantic integration' returns one DE-033 record; "
    "mobile390x844 scrollWidth375<=390; desktop scrollWidth1265<=1280; restored desktop overview."
)
state["delivery"]["counts"] = {"main": len(papers), "math_modeling": len(math), "cybersecurity": len(cyber), "canonical": len(canon)}
state["delivery"]["zip_size_bytes"] = size
state["delivery"]["sha256"] = sha
state["delivery"]["zip_entries"] = len(names)
state["delivery"]["zip_check"] = (
    f"2026-11-26 round5 repack, extract verified inline: main{ex_main}/math{ex_math}/cyber{ex_cyber}/"
    f"CSV{ex_csv} records/BibTeX{ex_bib}/{len(names)} files, testzip PASS, "
    f"no .research={not has_research}, no canonical file={not has_canonical}; canonical{len(canon)} is workspace validator only"
)
state["delivery"]["canonical_identities"] = len(canon)
state["delivery"]["main_plus300"] = (
    f"partial: +{net_new}/300 net new; discovery cap exhausted; {recent}/{net_new} in 2021-2026; "
    "round 5 added 7 verified classics from local cache"
)
state["notes"] = [n for n in state.get("notes", []) if not n.startswith("2026-11-26 round5:")]
state["notes"].append(
    f"2026-11-26 round5: local-cache-only +7 Crossref DOI-verified classics "
    f"(DM-082..083, DC-044, SP-026..027, DB-040, DE-033) -> main {len(papers)} (+{net_new}/300), "
    f"canonical {len(canon)}, verification {verify_used}/1600; no discovery/Exa calls."
)
STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"main": len(papers), "canonical": len(canon), "net_new": net_new,
                  "recent": recent, "older": older, "directions": additions, "remaining": remaining,
                  "verify_used": verify_used, "discovery_used": discovery_used,
                  "zip_size": size, "zip_sha256": sha}, ensure_ascii=False, indent=1))