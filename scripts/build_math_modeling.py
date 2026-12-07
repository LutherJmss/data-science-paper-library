#!/usr/bin/env python3
"""Build the standalone math-modeling corpus from a persistent manifest.

The manifest is research metadata under .research/ and is not packaged. Main
library IDs are reused for overlapping works; MM-### IDs are append-only for
math-only works. This builder never changes data/papers.json IDs.
"""
import json, re, html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / ".research" / "math_modeling_manifest.json"
MAIN = ROOT / "data" / "papers.json"
OUT = ROOT / "data" / "math-modeling-papers.json"
TODAY = "2026-11-25"


def norm_doi(value):
    return (value or "").strip().lower().replace("https://doi.org/", "") or None


def title_key(title):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", (title or "").lower())


def first_author(authors):
    return title_key((authors or [""])[0].split(",")[0])


def evidence_path(doi):
    for p in (ROOT / ".research" / "raw").glob("crossref_doi_*.json"):
        try:
            msg = json.loads(p.read_text(encoding="utf-8")).get("message", {})
            if norm_doi(msg.get("DOI")) == doi:
                return f".research/raw/{p.name}"
        except Exception:
            continue
    return None


def main():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    main_data = json.loads(MAIN.read_text(encoding="utf-8"))
    main_papers = main_data["papers"]
    by_id = {p["id"]: p for p in main_papers}
    by_doi = {norm_doi(p.get("doi")): p for p in main_papers if norm_doi(p.get("doi"))}
    by_title = {(title_key(p.get("title")), first_author(p.get("authors"))): p for p in main_papers}

    records = []
    used_ids = set()
    used_keys = set()
    used_titles = set()
    mm_next = 1
    for item in manifest["items"]:
        doi = norm_doi(item.get("doi"))
        main_id = item.get("main_id")
        main_paper = by_id.get(main_id) if main_id else by_doi.get(doi)
        if main_paper:
            main_id = main_paper["id"]
            if doi and norm_doi(main_paper.get("doi")) != doi:
                raise ValueError(f"main_id/doi mismatch: {main_id} {doi}")
            rec_id = main_id
            title = main_paper["title"]
            authors = main_paper["authors"]
            year = main_paper["year"]
            venue = main_paper["venue"]
            url = main_paper.get("url")
            verified_via = main_paper.get("verified_via")
            source = "main-library"
            evidence = "main-library verified record"
        else:
            main_id = None
            rec_id = item.get("id")
            if not rec_id:
                while f"MM-{mm_next:03d}" in used_ids:
                    mm_next += 1
                rec_id = f"MM-{mm_next:03d}"
                mm_next += 1
            if not rec_id.startswith("MM-"):
                raise ValueError(f"math-only record must use MM-###: {rec_id}")
            title = html.unescape(item["title"])
            authors = item["authors"]
            year = item["year"]
            venue = item["venue"]
            url = item.get("url") or (f"https://doi.org/{doi}" if doi else None)
            verified_via = item.get("verified_via", "Crossref DOI 逐条核验（数学建模批次）")
            source = "math-modeling-only"
            evidence = item.get("source_evidence_file") or evidence_path(doi)
            if not evidence:
                raise ValueError(f"missing evidence file for {rec_id}: {doi}")
        key = ("doi", doi) if doi else ("title", title_key(title), first_author(authors))
        if key in used_keys:
            raise ValueError(f"duplicate canonical identity: {key}")
        used_keys.add(key)
        title_author_key = (title_key(title), first_author(authors))
        if title_author_key in used_titles:
            raise ValueError(f"duplicate normalized title/first-author identity: {title_author_key}")
        used_titles.add(title_author_key)
        used_ids.add(rec_id)
        records.append({
            "id": rec_id,
            "paper_id": main_id,
            "title": title,
            "authors": authors,
            "year": year,
            "venue": venue,
            "doi": doi,
            "url": url,
            "language": "zh" if re.search(r"[\u4e00-\u9fff]", title) else "en",
            "methodType": item.get("methodType", "数学建模方法"),
            "model_role": item.get("model_role", "模型分析"),
            "problem_domain": item.get("problem_domain", item.get("category", "数学建模")),
            "evidence_level": item.get("evidence_level", "L1"),
            "note_zh": item.get("note_zh", ""),
            "verified_at": item.get("verified_at", TODAY),
            "verified_via": verified_via,
            "source": source,
            "source_evidence_file": evidence,
            "status": "verified",
            **{field: item[field] for field in ("contest_name", "contest_year", "contest_problem", "contest_team_code", "contest_selection", "award_status", "cover_evidence_file", "added_round") if field in item},
        })

    overlap = sum(1 for r in records if r["paper_id"])
    math_only = len(records) - overlap
    baseline_dois = set(manifest.get("baseline_dois", []))
    new_this_round = sum(1 for r in records if r.get("doi") and norm_doi(r.get("doi")) not in baseline_dois)
    required_new = manifest.get("required_net_new", 0)
    if new_this_round < required_new:
        raise ValueError(f"math modeling net-new additions below target: {new_this_round}/{required_new}")
    if len(records) < manifest.get("target_min", 80):
        raise ValueError(f"math modeling corpus below minimum: {len(records)}")
    groups = {}
    for r in records:
        group = r["problem_domain"]
        groups.setdefault(group, []).append(r["id"])
    out = {
        "schemaVersion": 2,
        "generatedAt": TODAY,
        "status": "verified-partial" if len(records) < manifest.get("target_max", 200) else "verified-target-range",
        "scope": manifest["scope"],
        "meta": {
            "verifiedUniqueCount": len(records),
            "mainLibraryOverlap": overlap,
            "mathOnlyCount": math_only,
            "baselineUniqueCount": manifest.get("baseline_unique_count"),
            "newThisRoundCount": new_this_round,
            "requiredNetNew": required_new,
            "contestShowcaseCount": sum(1 for item in manifest["items"] if item.get("contest_name")),
            "status": "minimum achieved" if len(records) >= manifest.get("target_min", 80) else "below minimum",
        },
        "groups": [{"id": re.sub(r"[^a-z0-9]+", "-", k.lower()).strip("-") or "math-modeling", "title": k, "description": "按模型问题域组织；同一 canonical identity 只计一次。", "paperIds": v} for k, v in groups.items()],
        "papers": records,
        "unverifiedCandidates": manifest.get("unverifiedCandidates", []),
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"records": len(records), "main_overlap": overlap, "math_only": math_only}, ensure_ascii=False))


if __name__ == "__main__":
    main()
