"""Shared checks for the per-paper analysis records.

The validator checks record consistency and quote provenance: a quote must appear
in stored abstract evidence after normalization. This makes an invented quotation
fail validation, but does not establish that every analytical claim follows from
that quotation or that the claim is true beyond the abstract.
"""
import html
import re

TAG_RE = re.compile(r"<[^>]+>")
SPACE_RE = re.compile(r"\s+")

REQUIRED = ("paper_id", "direction", "problem", "features",
            "innovation", "limitations", "evidence_strength", "quote")
STRENGTHS = {"high", "medium", "low"}
TEMPLATE_INNOVATIONS = {
    "摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。",
    "摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。",
}


def is_template_record(record):
    return any(text in TEMPLATE_INNOVATIONS for text in (record.get("innovation") or []))


# Crossref abstracts mix Unicode dashes (U+2010..U+2015) with ASCII hyphens and
# use non-breaking spaces; fold them so a quote copied from rendered text still
# matches the stored source.
FOLD = str.maketrans({c: "-" for c in "‐‑‒–—―"})
FOLD.update({c: " " for c in "   "})


def normalize_abstract(value):
    text = TAG_RE.sub(" ", value or "")
    text = html.unescape(text).translate(FOLD)
    return SPACE_RE.sub(" ", text).strip()


def normalize_quote(value):
    return SPACE_RE.sub(" ", html.unescape(value or "").translate(FOLD)).strip()


def evidence_for(paper, abstract_index):
    """Return abstract evidence keyed by DOI, or paper_id for no-DOI records."""
    doi = (paper.get("doi") or "").lower()
    return abstract_index.get(doi) or abstract_index.get(f"paper_id:{paper['id']}")


def validate(analysis_doc, papers, abstract_index):
    """Return consistency and quote-provenance problems; no semantic review is implied."""
    problems = []
    by_id = {p["id"]: p for p in papers}
    seen = set()
    for record in analysis_doc.get("analyses", []):
        pid = record.get("paper_id")
        missing = [field for field in REQUIRED if record.get(field) in (None, "", [])]
        if missing:
            problems.append(f"{pid}: missing fields {missing}")
            continue
        if pid in seen:
            problems.append(f"{pid}: duplicate analysis record")
        seen.add(pid)
        paper = by_id.get(pid)
        if paper is None:
            problems.append(f"{pid}: not in main corpus")
            continue
        if record["direction"] != paper.get("direction"):
            problems.append(f"{pid}: direction mismatch ({record['direction']} != {paper.get('direction')})")
        if record["evidence_strength"] not in STRENGTHS:
            problems.append(f"{pid}: bad evidence_strength {record['evidence_strength']}")
        if not isinstance(record["features"], list) or not record["features"]:
            problems.append(f"{pid}: features must be a non-empty list")
        if not isinstance(record["innovation"], list) or not record["innovation"]:
            problems.append(f"{pid}: innovation must be a non-empty list")
        abstract = evidence_for(paper, abstract_index)
        if not abstract:
            problems.append(f"{pid}: no stored abstract evidence")
            continue
        needle = normalize_quote(record["quote"])
        if len(needle) < 20:
            problems.append(f"{pid}: evidence quote too short to be meaningful")
        elif needle not in normalize_abstract(abstract["abstract"]):
            problems.append(f"{pid}: evidence quote not found in stored abstract")
    directions = {p["direction"] for p in papers}
    for entry in analysis_doc.get("synthesis", []):
        if entry.get("direction") not in directions:
            problems.append(f"synthesis: unknown direction {entry.get('direction')}")
        if not isinstance(entry.get("findings"), list) or not entry["findings"]:
            problems.append(f"synthesis {entry.get('direction')}: no findings")
    return problems