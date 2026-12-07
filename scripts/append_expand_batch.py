"""Append a verified expansion batch to the consolidated expansion source.

Requires a successful Crossref DOI ledger entry, matching reviewed title/year,
known scholarly Crossref type, author metadata, in-scope direction, and global
DOI/title-author uniqueness. Citation count is stored only as metadata.
"""
import hashlib
import html
import json
import re
import sys
import urllib.parse
from collections import Counter
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from candidate_validation import validate_candidate
from discovery_provenance import validate_provenance
from research_runtime import terminal_request

ROOT = SCRIPT_DIR.parent
EXP = ROOT / ".research" / "expansion_final_records.json"
NOTES_FILE = ROOT / ".research" / "notes_zh.json"
MAN = ROOT / ".research" / "mainplus300_records_manifest.json"
BATCH_LABEL = sys.argv[2] if len(sys.argv) > 2 else "expand1000-batch"
batch_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / ".research" / "expand1000_batch1.json"
items = json.loads(batch_path.read_text(encoding="utf-8"))["items"]
exp = json.loads(EXP.read_text(encoding="utf-8"))
nt = json.loads(NOTES_FILE.read_text(encoding="utf-8"))

main_data = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
allowed_directions = set(main_data["directions"])
known = {r["key"] for r in exp["records"]}

def strip_jats(s):
    return re.sub(r"<[^>]+>", " ", html.unescape(s or "")).strip()

def make_note(title, abstract):
    t = title.strip().rstrip(".")
    if abstract:
        body = re.sub(r"\s+", " ", strip_jats(abstract))
        return (f"Crossref 摘要显示该文围绕“{t}”展开，主要讨论{body[:120]}……；"
                "此为摘要依据短注，具体假设、数据与结论需读原文核对。")
    return (f"书目信息确认该文题名与来源为“{t}”；本地未取得摘要/全文，"
            "方法与效果需核对原文，不从题名推定结论。")

accepted, skipped = [], []
for item in items:
    d = item["doi"].lower().strip()
    key = "exp-" + d
    if item.get("decision") != "include" or int(item.get("relevance", 0)) != 2 or not item.get("reviewer_note"):
        skipped.append((d, "missing human direct-relevance decision/reviewer note")); continue
    if not item.get("source_query_ids") or not item.get("discovery_rank"):
        skipped.append((d, "missing query provenance/rank")); continue
    provenance_issues = validate_provenance(item, ROOT)
    if provenance_issues:
        skipped.append((d, "; ".join(provenance_issues))); continue
    if key in known:
        skipped.append((d, "already present in consolidated expansion source")); continue
    rawname = "crossref_doi_" + hashlib.sha1(d.encode()).hexdigest()[:10] + ".json"
    raw = ROOT / ".research" / "raw" / rawname
    if not raw.is_file():
        skipped.append((d, "missing DOI raw evidence")); continue
    doi_url = "https://api.crossref.org/works/" + urllib.parse.quote(d)
    call = terminal_request("verify", "crossref_doi", doi_url, root=ROOT)
    if not call or call.get("status") != "ok":
        skipped.append((d, f"no successful DOI verification ledger entry: {call.get('status') if call else 'missing'}")); continue
    message = json.loads(raw.read_text(encoding="utf-8"))["message"]
    checked = validate_candidate(d, item, message, allp + accepted, allowed_directions=allowed_directions,
                                 year_range=(2021, 2026), require_expected_title=True)
    if checked["issues"]:
        skipped.append((d, "; ".join(checked["issues"])))
        continue
    title = checked["title"]
    record = {
        "key": key,
        "title": title,
        "authors": checked["authors"],
        "year": checked["year"],
        "venue": checked["venue"],
        "doi": d,
        "url": checked["url"],
        "type": checked["type_label"],
        "genre": "综述" if re.search(r"\b(survey|review)\b", title, re.I) else "近期研究",
        "direction": item["direction"],
        "abstract_basis": "摘要" if checked["abstract"] else "书目",
        "cites": checked["cites"],
        "verified_at": "2026-11-27",
        "verified_via": "Crossref DOI 逐条核验（扩容至1000批次）",
        "source_evidence_file": f".research/raw/{rawname}",
        "source_query_ids": item["source_query_ids"],
        "discovery_rank": item["discovery_rank"],
        "relevance_judgment": item["relevance"],
        "reviewer_note": item["reviewer_note"],
        "expansion_batch": BATCH_LABEL,
        "recent": True,
    }
    exp["records"].append(record)
    nt["notes"][key] = make_note(title, checked["abstract"])
    accepted.append(record)
    known.add(key)

if not accepted:
    print(json.dumps({"accepted": 0, "rejected": skipped}, ensure_ascii=False, indent=1))
    sys.exit("nothing accepted")

batch = {
    "batch": BATCH_LABEL,
    "items": [{"key": r["key"], "doi": r["doi"], "title": r["title"], "year": r["year"],
               "direction": r["direction"], "evidence": r["source_evidence_file"],
               "source_query_ids": r["source_query_ids"], "discovery_rank": r["discovery_rank"],
               "relevance": r["relevance_judgment"], "decision": "include",
               "reviewer_note": r["reviewer_note"]}
              for r in accepted],
    "rejected": skipped,
    "method": "relevance-ordered gap-directed Crossref search; per-DOI verification; shared hard gates",
}
mm = json.loads(MAN.read_text(encoding="utf-8"))
mm.setdefault("batches", []).append(batch)
mm.setdefault("items", []).extend(batch["items"])
EXP.write_text(json.dumps(exp, ensure_ascii=False, indent=1), encoding="utf-8")
NOTES_FILE.write_text(json.dumps(nt, ensure_ascii=False, indent=1), encoding="utf-8")
MAN.write_text(json.dumps(mm, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"accepted": len(accepted),
                  "direction_counts": dict(Counter(x["direction"] for x in accepted)),
                  "years": dict(sorted(Counter(x["year"] for x in accepted).items())),
                  "abstract_basis": dict(Counter(x["abstract_basis"] for x in accepted)),
                  "rejected": skipped,
                  "records_total": len(exp["records"])}, ensure_ascii=False, indent=1))
