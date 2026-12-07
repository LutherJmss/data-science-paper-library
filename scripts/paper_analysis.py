"""Shared checks for the per-paper analysis records.

A deep-analysis claim is only as good as its evidence. Every record must point at
a real corpus paper, and its `quote` must appear verbatim in that paper's stored
abstract evidence after tag stripping and whitespace folding. That makes an
invented summary fail the build instead of shipping as prose.
"""
import html
import re

TAG_RE = re.compile(r"<[^>]+>")
SPACE_RE = re.compile(r"\s+")

REQUIRED = ("paper_id", "direction", "problem", "features",
            "innovation", "limitations", "evidence_strength", "quote")
STRENGTHS = {"high", "medium", "low"}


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
    """Return a list of problems; empty means the analysis set is consistent."""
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