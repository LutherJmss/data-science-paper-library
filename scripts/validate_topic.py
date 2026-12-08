#!/usr/bin/env python3
"""Validate main library, standalone topics, and cross-corpus identities."""
import csv, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
from build_offline_bundle import SOURCES as OFFLINE_SOURCES
from build_pages import PAGES as SITE_PAGES, render_all as render_site
from build_analysis_doc import render as render_analysis
from build_innovation_insights import validate_brief_template_references
from csv_export import CSV_COLUMNS, csv_row, load_direction_corrections
from paper_analysis import is_template_record, validate as validate_analyses

def norm_doi(v): return (v or "").strip().lower().replace("https://doi.org/", "") or None

def title_key(v): return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", (v or "").lower())

def identity(title, authors): return (title_key(title), title_key((authors or [""])[0].split(",")[0]))

def main():
    main_data = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    math = json.loads((ROOT / "data/math-modeling-papers.json").read_text(encoding="utf-8"))
    cyber = json.loads((ROOT / "data/cybersecurity-papers.json").read_text(encoding="utf-8"))
    idx = json.loads((ROOT / ".research/canonical_identity_index.json").read_text(encoding="utf-8"))
    papers = main_data["papers"]; main_ids = {p["id"] for p in papers}
    directions = main_data.get("directions") or []
    assert directions, "main corpus directions missing"
    target = json.loads((ROOT / ".research/coverage_target.json").read_text(encoding="utf-8"))
    assert directions == target["directions"], "main directions differ from coverage target directions"
    allowed_directions = set(directions)
    assert len(allowed_directions) == len(directions), "duplicate direction names"
    assert len(main_ids) == len(papers), "duplicate main IDs"
    from collections import Counter
    actual_by_direction = Counter(p.get("direction") for p in papers)
    unknown = sorted({str(d) for d in actual_by_direction if d not in allowed_directions})
    missing_direction = [p.get("id") for p in papers if p.get("direction") not in allowed_directions]
    assert not missing_direction, f"main records have missing/unknown directions: {missing_direction[:12]}"
    assert main_data.get("meta", {}).get("counts", {}).get("by_direction") == {
        d: actual_by_direction.get(d, 0) for d in directions
    }, "main meta counts.by_direction differs from records"
    assert main_data.get("meta", {}).get("counts", {}).get("total") == len(papers), "main meta total differs from records"
    assert main_data.get("meta", {}).get("counts", {}).get("by_language") == {
        lang: sum(1 for p in papers if p.get("language") == lang) for lang in ("zh", "en")
    }, "main meta counts.by_language differs from records"
    assert main_data.get("meta", {}).get("counts", {}).get("by_type") == {
        paper_type: sum(1 for p in papers if p.get("type") == paper_type)
        for paper_type in sorted({p.get("type") for p in papers})
    }, "main meta counts.by_type differs from records"
    assert not unknown, f"unknown main directions: {unknown}"
    doi_main = {}
    required_main = ("id", "title", "authors", "year", "venue", "direction", "type", "genre", "note_zh", "verified_via")
    year_lo, year_hi = 1900, 2026
    for p in papers:
        missing = [key for key in required_main if key not in p or p[key] is None]
        assert not missing, f"main record {p.get('id')} missing required fields: {missing}"
        assert isinstance(p["authors"], list), f"main record authors must be a list: {p['id']}"
        assert isinstance(p["year"], int) and year_lo <= p["year"] <= year_hi, f"invalid year: {p['id']} {p['year']}"
        d = norm_doi(p.get("doi"))
        if d:
            if d in doi_main and doi_main[d] != p["id"]: raise AssertionError(f"duplicate main DOI: {d}")
            doi_main[d] = p["id"]
    corrections = load_direction_corrections(ROOT)
    csv_path = ROOT / "data" / "papers.csv"
    assert csv_path.is_file(), "missing data/papers.csv"
    with csv_path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        assert reader.fieldnames == list(CSV_COLUMNS), "papers.csv schema differs from shared export schema"
        csv_by_id = {row["id"]: row for row in reader}
    assert len(csv_by_id) == len(papers), "papers.csv contains duplicate paper IDs"
    assert set(csv_by_id) == main_ids, "papers.csv records differ from main corpus"
    for paper in papers:
        expected_row = dict(zip(CSV_COLUMNS, csv_row(paper, corrections)))
        assert csv_by_id[paper["id"]] == expected_row, f"papers.csv export differs for {paper['id']}"
    for topic_name, data, prefix, overlap_key, only_key in [
        ("math", math, "MM-", "mainLibraryOverlap", "mathOnlyCount"),
        ("cybersecurity", cyber, "NS-", "mainLibraryOverlap", "securityOnlyCount"),
    ]:
        records = data["papers"]
        assert len({r["id"] for r in records}) == len(records), f"duplicate {topic_name} IDs"
        keys = set()
        for r in records:
            d = norm_doi(r.get("doi")); ident = ("doi", d) if d else ("title-author",) + identity(r.get("title"), r.get("authors"))
            assert ident not in keys, f"duplicate {topic_name} identity {ident}"
            keys.add(ident)
            assert r.get("evidence_level") in {"L1", "L2", "L3", "L4"}
            evidence = r.get("source_evidence_file")
            assert evidence, f"missing evidence path: {topic_name} {r['id']}"
            if evidence != "main-library verified record":
                assert (ROOT / evidence).is_file(), f"missing evidence file: {topic_name} {r['id']} {evidence}"
            if topic_name == "math" and r.get("contest_name"):
                required_contest = ("contest_year", "contest_problem", "contest_team_code", "contest_selection", "award_status", "cover_evidence_file")
                assert all(r.get(field) for field in required_contest), f"incomplete contest metadata: {r['id']}"
                assert r.get("contest_selection") == "中国大学生在线官方论文展示", f"unrecognized contest source: {r['id']}"
                assert "未据此推定获奖" in r.get("award_status", ""), f"award status must not be inferred: {r['id']}"
                assert (ROOT / r["cover_evidence_file"]).is_file(), f"missing contest scan evidence: {r['id']}"
                assert r.get("url", "").startswith("https://dxs.moe.gov.cn/"), f"contest link must be official: {r['id']}"
            if r.get("paper_id"):
                assert r["paper_id"] in main_ids and r["id"] == r["paper_id"]
            else:
                assert r["id"].startswith(prefix), f"{topic_name} unique record uses wrong namespace: {r['id']}"
        overlap = sum(bool(r.get("paper_id")) for r in records)
        unique = len(records) - overlap
        assert data["meta"][overlap_key] == overlap
        assert data["meta"][only_key] == unique
        assert data["meta"]["newThisRoundCount"] >= data["meta"]["requiredNetNew"] >= 40
        assert len(records) >= data["scope"]["targetMin"]
    canon = idx["records"]
    assert len({r["canonical_key"] for r in canon}) == len(canon), "canonical index duplicate key"
    for r in canon:
        if r.get("main_id"): assert r["main_id"] in main_ids
        if r.get("math_modeling_ids"): assert all(x in {q["id"] for q in math["papers"]} for x in r["math_modeling_ids"])
        if r.get("cybersecurity_ids"): assert all(x in {q["id"] for q in cyber["papers"]} for x in r["cybersecurity_ids"])
    # The offline bundle is what file:// readers actually see; it must match the
    # JSON files exactly, or a double-clicked page shows stale data.
    bundle_path = ROOT / "data/offline-data.js"
    assert bundle_path.is_file(), "missing data/offline-data.js; run scripts/build_offline_bundle.py"
    text = bundle_path.read_text(encoding="utf-8")
    marker = "window.__LIBRARY_DATA__ = "
    assert marker in text, "offline bundle has no window.__LIBRARY_DATA__ assignment"
    body = text.split(marker, 1)[1].rstrip()
    assert body.endswith(";"), "offline bundle assignment must end with ';'"
    bundle = json.loads(body[:-1])
    for key, rel in OFFLINE_SOURCES:
        assert key in bundle, f"offline bundle missing key: {key}"
        assert bundle[key] == json.loads((ROOT / rel).read_text(encoding="utf-8")), (
            f"offline bundle is stale for {rel}; rerun scripts/build_offline_bundle.py")
    assert len(bundle["papers"]["papers"]) == len(papers), "offline bundle paper count differs"
    # Each board is its own page; chrome, nav and counts come from one generator,
    # so a stale or hand-edited page is a build error, not a style question.
    rendered = render_site()
    for name, expected in rendered.items():
        path = ROOT / name
        assert path.is_file(), f"missing page: {name}"
        html = path.read_text(encoding="utf-8")
        assert html == expected, f"stale page: {name}; rerun scripts/build_pages.py"
        assert html.count("<h1") == 1, f"{name} must have exactly one h1"
        assert re.search(r'href="css/style\.css\?v=[a-f0-9]{12}"', html), f"{name} missing stylesheet"
        assert 'src="data/offline-data.js?v=' in html and 'src="js/app.js?v=' in html, f"{name} missing scripts"
        assert html.index('src="data/offline-data.js?v=') < html.index('src="js/app.js?v='), f"{name} script order"
        for href in re.findall(r'<a[^>]*href="([^"]+)"', html):
            if href.startswith(("http", "mailto:", "data:", "#main-content")):
                continue
            assert not href.startswith("#"), f"{name} still uses a same-page anchor: {href}"
            target = href.split("#")[0].split("?")[0]
            if target.endswith(".html"):
                assert (ROOT / target).is_file(), f"{name} links to missing page: {href}"
    for rel in ("data/papers.csv", "data/papers.bib"):
        assert (ROOT / rel).is_file(), f"missing export: {rel}"
    # Per-paper analyses must point at real papers and quote the stored abstract
    # verbatim; otherwise the rendered document could describe something unread.
    analysis_doc = json.loads((ROOT / "data/paper-analyses.json").read_text(encoding="utf-8"))
    brief_issues = validate_brief_template_references(
        (ROOT / "INNOVATION_BRIEF.md").read_text(encoding="utf-8"), analysis_doc["analyses"])
    assert not brief_issues, "innovation brief cites template analysis: " + "; ".join(brief_issues)
    assert len(bundle["paper_analyses"]["analyses"]) == len(analysis_doc["analyses"]), "offline bundle analysis count differs"
    # Direction labels are intentionally not rewritten (that would move per-direction
    # totals and the coverage gate). Instead every flagged mismatch must carry a note
    # that names the grouped direction, and no unflagged paper may carry one.
    mismatch_ids = {r["paper_id"] for r in analysis_doc["analyses"]
                    for flag in r.get("flags", []) if str(flag).startswith("direction_mismatch")}
    noted_ids = {p["id"] for p in papers if p.get("direction_note")}
    assert mismatch_ids <= noted_ids, f"mismatched papers without direction_note: {sorted(mismatch_ids - noted_ids)[:8]}"
    assert noted_ids <= mismatch_ids, f"direction_note on unflagged papers: {sorted(noted_ids - mismatch_ids)[:8]}"
    for paper in papers:
        if paper.get("direction_note"):
            assert paper["direction"] in paper["direction_note"], f"{paper['id']}: note does not name its grouped direction"
    abstract_index = json.loads((ROOT / ".research/abstract_index.json").read_text(encoding="utf-8"))
    analysis_problems = validate_analyses(analysis_doc, papers, abstract_index)
    assert not analysis_problems, "analysis records invalid: " + "; ".join(analysis_problems[:5])
    analysis_doc_path = ROOT / "PAPER_ANALYSES.md"
    assert analysis_doc_path.is_file(), "missing PAPER_ANALYSES.md"
    assert analysis_doc_path.read_text(encoding="utf-8") == render_analysis(), (
        "PAPER_ANALYSES.md is stale; rerun scripts/build_analysis_doc.py")
    print(f"PASS topic validation: main={len(papers)}, math={len(math['papers'])}, cybersecurity={len(cyber['papers'])}, canonical={len(canon)}, offline_bundle=ok, pages={len(rendered)}, analyses={len(analysis_doc['analyses'])}")

if __name__ == "__main__": main()
