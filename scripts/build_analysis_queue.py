#!/usr/bin/env python3
"""Build a per-paper analysis queue with evidence tiers.

Deep feature extraction needs abstract text. Only records whose Crossref raw
response carries an abstract can support it; bibliography-only records are kept
in a separate tier so nobody mistakes title-level inference for reading.

Known analysis coverage is taken from the repository itself:
  - deep reads        data/deep-reads.json (paper_id)
  - featured detail   papers[].featured_detail
  - cybersecurity     data/cybersecurity-papers.json records with paper_id
"""
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / ".research" / "raw"
OUT = ROOT / ".research" / "analysis_queue.json"
IDX = ROOT / ".research" / "abstract_index.json"
ATOM = {"atom": "http://www.w3.org/2005/Atom"}
ARXIV_ID_RE = re.compile(r"arxiv\.org/(?:abs|pdf)/([^/?#]+)", re.I)


def iter_dicts(value):
    stack = [value]
    while stack:
        item = stack.pop()
        if isinstance(item, dict):
            yield item
            stack.extend(item.values())
        elif isinstance(item, list):
            stack.extend(item)


def _base_arxiv_id(value):
    match = ARXIV_ID_RE.search(value or "")
    if not match:
        return None
    return re.sub(r"v\d+$", "", match.group(1)).lower()


def _store(index, key, abstract, source_file, **extra):
    abstract = " ".join((abstract or "").split())
    if len(abstract) < 80:
        return
    candidate = {"abstract": abstract, "source_file": source_file, **extra}
    old = index.get(key)
    if old is None or len(abstract) > len(old.get("abstract", "")):
        index[key] = candidate


def _load_papers():
    return json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]


def _arxiv_paper_map(papers):
    result = {}
    for paper in papers:
        for field in ("url", "preprint_url"):
            arxiv_id = _base_arxiv_id(paper.get(field) or "")
            if arxiv_id:
                result[arxiv_id] = paper["id"]
    return result


def _scan_arxiv(path, index, arxiv_to_paper):
    try:
        root = ET.fromstring(path.read_text(encoding="utf-8"))
    except (OSError, ET.ParseError):
        return
    for entry in root.findall("atom:entry", ATOM):
        link = entry.findtext("atom:id", "", ATOM)
        arxiv_id = _base_arxiv_id(link)
        paper_id = arxiv_to_paper.get(arxiv_id)
        abstract = entry.findtext("atom:summary", "", ATOM)
        if paper_id and abstract:
            _store(index, f"paper_id:{paper_id}", abstract,
                   path.relative_to(ROOT).as_posix(), paper_id=paper_id,
                   source="arxiv", arxiv_id=arxiv_id)


def build_abstract_index():
    """Build DOI and paper_id evidence index from local raw responses."""
    index = {}
    papers = _load_papers()
    arxiv_to_paper = _arxiv_paper_map(papers)
    # Legacy fetches saved Crossref bodies as .txt; both extensions can hold a
    # DOI record, so scan them together instead of re-requesting the same DOIs.
    for path in sorted(list(RAW.glob("*.json")) + list(RAW.glob("*.txt"))):
        if "arxiv" in path.name.lower():
            _scan_arxiv(path, index, arxiv_to_paper)
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for node in iter_dicts(data):
            doi = (node.get("DOI") or "").lower().strip()
            abstract = node.get("abstract")
            if not doi or not isinstance(abstract, str):
                continue
            _store(index, doi, abstract, path.relative_to(ROOT).as_posix(),
                   doi=doi, source="doi")
            paper_id = node.get("paper_id")
            if paper_id:
                _store(index, f"paper_id:{paper_id}", abstract,
                       path.relative_to(ROOT).as_posix(), paper_id=paper_id,
                       source=node.get("source") or "doi")
    IDX.write_text(json.dumps(index, ensure_ascii=False), encoding="utf-8")
    return index


def main():
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
    deep = json.loads((ROOT / "data/deep-reads.json").read_text(encoding="utf-8"))["papers"]
    cyber = json.loads((ROOT / "data/cybersecurity-papers.json").read_text(encoding="utf-8"))["papers"]
    abstract_index = build_abstract_index()

    deep_ids = {d["paper_id"] for d in deep if d.get("paper_id")}
    featured_ids = {p["id"] for p in papers if p.get("featured_detail")}
    cyber_ids = {p["paper_id"] for p in cyber if p.get("paper_id")}

    entries = []
    for paper in papers:
        doi = (paper.get("doi") or "").lower()
        evidence = abstract_index.get(doi) or abstract_index.get(f"paper_id:{paper['id']}")
        analyzed = None
        if paper["id"] in deep_ids:
            analyzed = "deep_read"
        elif paper["id"] in cyber_ids:
            analyzed = "cybersecurity_analysis"
        elif paper["id"] in featured_ids:
            analyzed = "featured_detail"
        if analyzed:
            tier = "analyzed"
        elif evidence:
            tier = "ready"
        else:
            tier = "title_only"
        entries.append({
            "paper_id": paper["id"],
            "doi": paper.get("doi"),
            "title": paper["title"],
            "direction": paper.get("direction"),
            "year": paper.get("year"),
            "venue": paper.get("venue"),
            "genre": paper.get("genre"),
            "abstract_basis": paper.get("abstract_basis"),
            "analyzed_as": analyzed,
            "tier": tier,
            "abstract_chars": len(evidence["abstract"]) if evidence else 0,
            "evidence_file": evidence["source_file"] if evidence else None,
        })

    ready = [e for e in entries if e["tier"] == "ready"]
    # Round-robin across directions, newest first, so one batch covers the corpus
    # shape instead of over-sampling the largest direction.
    by_direction = defaultdict(list)
    for item in ready:
        by_direction[item["direction"]].append(item)
    for items in by_direction.values():
        items.sort(key=lambda x: (-(x["year"] or 0), x["paper_id"]))
    order = [d for d in json.loads((ROOT / ".research/coverage_target.json").read_text(encoding="utf-8"))["directions"]
             if d in by_direction]
    batch = []
    cursor = 0
    while len(batch) < len(ready):
        progressed = False
        for direction in order:
            items = by_direction[direction]
            if cursor < len(items):
                batch.append(items[cursor])
                progressed = True
        if not progressed:
            break
        cursor += 1

    result = {
        "policy": ("Deep analysis only where a locally stored abstract evidence record exists. "
                   "Title-only records stay 'title_only' and are never described as read."),
        "totals": {
            "papers": len(papers),
            "analyzed": sum(1 for e in entries if e["tier"] == "analyzed"),
            "ready": len(ready),
            "title_only": sum(1 for e in entries if e["tier"] == "title_only"),
        },
        "analyzed_by_kind": dict(Counter(e["analyzed_as"] for e in entries if e["analyzed_as"])),
        "ready_by_direction": dict(Counter(e["direction"] for e in ready)),
        "title_only_by_direction": dict(Counter(e["direction"] for e in entries if e["tier"] == "title_only")),
        "batch_order": batch,
        "entries": entries,
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: result[k] for k in ("totals", "analyzed_by_kind", "ready_by_direction",
                                             "title_only_by_direction")}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())