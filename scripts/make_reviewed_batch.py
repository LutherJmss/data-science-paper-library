"""Build a batch only from explicit human relevance/scope decisions.

Input JSON items must include doi, title, year, direction, decision
('include' or 'exclude'), relevance (0/1/2), reviewer_note, and at least one
source_query_id plus discovery_rank. Citation count is intentionally ignored.
Only relevance=2 and decision=include are emitted. DOI/source/author/type/year
integrity is enforced later by verify_expand_batch.py and append_expand_batch.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = set(json.loads((ROOT / ".research/coverage_target.json").read_text(encoding="utf-8"))["directions"])


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: make_reviewed_batch.py reviewed-input.json output-batch.json")
    src = Path(sys.argv[1]); dst = Path(sys.argv[2])
    data = json.loads(src.read_text(encoding="utf-8"))
    items = data.get("items", [])
    out, seen = [], set()
    problems = []
    for idx, item in enumerate(items):
        decision = item.get("decision")
        if decision == "exclude":
            continue
        required = ("doi", "title", "year", "direction", "relevance", "reviewer_note",
                    "source_query_ids", "discovery_rank")
        missing = [k for k in required if k not in item or item[k] in (None, "", [])]
        if missing:
            problems.append((idx, "missing " + ",".join(missing))); continue
        doi = item["doi"].strip().lower().replace("https://doi.org/", "")
        if doi in seen:
            problems.append((idx, f"duplicate DOI {doi}")); continue
        seen.add(doi)
        if decision != "include":
            problems.append((idx, "decision must be include or exclude")); continue
        if int(item["relevance"]) != 2:
            problems.append((idx, "only direct relevance=2 may be included")); continue
        if item["direction"] not in ALLOWED:
            problems.append((idx, f"unknown direction {item['direction']}")); continue
        if not 2021 <= int(item["year"]) <= 2026:
            problems.append((idx, f"year outside recent window: {item['year']}")); continue
        if int(item["discovery_rank"]) < 1:
            problems.append((idx, "discovery_rank must be >= 1")); continue
        out.append({"doi": doi, "title": item["title"], "year": int(item["year"]),
                    "direction": item["direction"], "recent": True,
                    "source_query_ids": item["source_query_ids"],
                    "discovery_rank": int(item["discovery_rank"]),
                    "decision": "include", "relevance": 2,
                    "reviewer_note": item["reviewer_note"]})
    if problems:
        print(json.dumps({"problems": problems}, ensure_ascii=False, indent=1))
        return 1
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps({"note": "Human-reviewed direct-relevance candidates only; citation counts are not used for eligibility or ranking.",
                               "items": out}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"written": len(out), "output": str(dst)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
