"""Verify a candidate batch and fail if any hard eligibility gate fails.

Each DOI call is logged by crossref.py. The result is a machine-readable report;
verification of DOI metadata is kept distinct from the human topical relevance
judgment stored in the selection item.
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import quote

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from candidate_validation import validate_candidate
from discovery_provenance import validate_provenance
from research_runtime import terminal_request

ROOT = SCRIPT_DIR.parent
DRIVER = ROOT / "scripts" / "crossref.py"
batch_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / ".research" / "expand1000_batch1.json"
items = json.loads(batch_path.read_text(encoding="utf-8"))["items"]
preflight = []
seen_batch = set()
for index, item in enumerate(items):
    doi = (item.get("doi") or "").lower().strip()
    missing = [key for key in ("doi", "title", "year", "direction", "decision", "relevance",
                               "reviewer_note", "source_query_ids", "discovery_rank")
               if item.get(key) in (None, "", [])]
    if missing:
        preflight.append({"index": index, "doi": doi, "issues": ["missing reviewed fields: " + ",".join(missing)]})
        continue
    if item["decision"] != "include" or int(item["relevance"]) != 2:
        preflight.append({"index": index, "doi": doi, "issues": ["not adjudicated direct relevance=2 include"]})
    if doi in seen_batch:
        preflight.append({"index": index, "doi": doi, "issues": ["duplicate DOI within batch"]})
    seen_batch.add(doi)
    if not item["source_query_ids"] or int(item["discovery_rank"]) < 1:
        preflight.append({"index": index, "doi": doi, "issues": ["missing query provenance/rank"]})
        continue
    provenance_issues = validate_provenance(item, ROOT)
    if provenance_issues:
        preflight.append({"index": index, "doi": doi, "issues": provenance_issues})

if preflight:
    print(json.dumps({"preflight_failed": len(preflight), "problems": preflight}, ensure_ascii=False, indent=1))
    sys.exit(2)

corpora = []
for rel in ("data/papers.json", "data/math-modeling-papers.json", "data/cybersecurity-papers.json"):
    corpora.extend(json.loads((ROOT / rel).read_text(encoding="utf-8"))["papers"])
directions = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["directions"]

results = []
for item in items:
    doi = item["doi"].lower().strip()
    proc = subprocess.run([sys.executable, "-X", "utf8", str(DRIVER), "doi", "batch verify", doi],
                          capture_output=True, text=True, encoding="utf-8")
    output = (proc.stdout or proc.stderr).strip()
    line = output.splitlines()[-1] if output else ""
    raw = ROOT / ".research" / "raw" / ("crossref_doi_" + hashlib.sha1(doi.encode()).hexdigest()[:10] + ".json")
    row = {"doi": doi, "direction": item.get("direction"),
           "source_query_ids": item.get("source_query_ids", []),
           "discovery_rank": item.get("discovery_rank"), "call_result": line}
    call = terminal_request("verify", "crossref_doi",
                            "https://api.crossref.org/works/" + quote(doi), root=ROOT)
    if not call or call.get("status") != "ok":
        row["issues"] = ["successful DOI verification ledger entry missing"]
    elif not raw.is_file():
        row["issues"] = ["raw DOI response missing"]
    else:
        message = json.loads(raw.read_text(encoding="utf-8"))["message"]
        checked = validate_candidate(doi, item, message, corpora, allowed_directions=directions,
                                     year_range=(2021, 2026), require_expected_title=True)
        row.update({"title": checked["title"], "year": checked["year"],
                    "type": checked["type_raw"], "author_count": len(checked["authors"]),
                    "abstract_basis": "摘要" if checked["abstract"] else "书目",
                    "issues": checked["issues"]})
    row["review_decision"] = item["decision"]
    row["relevance"] = item["relevance"]
    row["reviewer_note"] = item["reviewer_note"]
    row["source_query_ids"] = item["source_query_ids"]
    row["discovery_rank"] = item["discovery_rank"]
    results.append(row)

problems = [r for r in results if r.get("issues")]
report = {"batch": str(batch_path.relative_to(ROOT)) if batch_path.is_relative_to(ROOT) else str(batch_path),
          "checked_at": datetime.now().astimezone().isoformat(timespec="seconds"),
          "candidate_count": len(items), "passed": len(results) - len(problems),
          "failed": len(problems), "items": results}
out = ROOT / ".research" / (batch_path.stem + "_verification_report.json")
out.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"report": str(out.relative_to(ROOT)), "passed": report["passed"],
                  "failed": report["failed"], "problems": [{"doi": r["doi"], "issues": r["issues"]}
                                                             for r in problems]}, ensure_ascii=False, indent=1))
sys.exit(1 if problems else 0)
