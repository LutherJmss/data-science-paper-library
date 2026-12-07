"""Shared eligibility checks for DOI-verified paper candidates.

This validates bibliographic integrity and cross-corpus identity. It deliberately
does not infer topical relevance from citation counts; direction assignment is a
separate human-reviewed field in the selection item.
"""
import html
import re

TYPE_LABELS = {
    "journal-article": "期刊论文",
    "proceedings-article": "会议论文",
    "book": "书籍",
    "monograph": "书籍",
    "book-chapter": "书籍章节",
    "proceedings": "会议论文",
    "posted-content": "预印本",
    "report": "技术报告",
}


def norm_doi(value):
    value = (value or "").strip().lower()
    return value.removeprefix("https://doi.org/").removeprefix("http://doi.org/").strip()


def norm_title(value):
    value = html.unescape(re.sub(r"<[^>]+>", " ", value or ""))
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", value.lower())


def author_name(author):
    if author.get("family"):
        return (author.get("family", "") + ", " + author.get("given", "")).strip(", ")
    return (author.get("name") or "").strip()


def crossref_year(message):
    for field in ("published-print", "published-online", "issued", "created"):
        date_parts = (message.get(field) or {}).get("date-parts") or []
        if date_parts and date_parts[0] and date_parts[0][0]:
            try:
                return int(date_parts[0][0])
            except (TypeError, ValueError):
                continue
    return None


def validate_candidate(doi, selection, message, existing_records, allowed_directions=None,
                       year_range=None, require_expected_title=False):
    """Return normalized metadata and a list of hard-gate issues."""
    expected_doi = norm_doi(doi)
    actual_doi = norm_doi(message.get("DOI"))
    title = html.unescape((message.get("title") or [""])[0]).strip()
    authors = [author_name(a) for a in (message.get("author") or [])]
    authors = [a for a in authors if a]
    first_author = authors[0].split(",")[0].strip() if authors else ""
    year = crossref_year(message)
    raw_type = (message.get("type") or "").strip().lower()
    issues = []

    if not expected_doi:
        issues.append("missing selected DOI")
    if not actual_doi:
        issues.append("Crossref DOI missing")
    elif actual_doi != expected_doi:
        issues.append(f"DOI mismatch: expected={expected_doi} got={actual_doi}")
    if not title:
        issues.append("Crossref title missing")
    expected_title = selection.get("title")
    if expected_title and norm_title(expected_title) != norm_title(title):
        issues.append("title mismatch with selection")
    elif require_expected_title and not expected_title:
        issues.append("selection title missing")
    expected_year = selection.get("year")
    if year is None:
        issues.append("Crossref publication year missing")
    elif expected_year is not None and int(expected_year) != year:
        issues.append(f"year mismatch: expected={expected_year} got={year}")
    if year is not None and year_range is not None and not (year_range[0] <= year <= year_range[1]):
        issues.append(f"year outside window: {year}")
    if not authors:
        issues.append("Crossref authors missing")
    if raw_type == "dataset":
        issues.append("Crossref type is dataset, not a paper")
    elif raw_type not in TYPE_LABELS:
        issues.append(f"unrecognized Crossref type: {raw_type or '<missing>'}")
    direction = selection.get("direction")
    if not direction:
        issues.append("direction missing from reviewed selection")
    elif allowed_directions is not None and direction not in allowed_directions:
        issues.append(f"unknown direction: {direction}")

    doi_keys = set()
    title_author_keys = set()
    for record in existing_records:
        old_doi = norm_doi(record.get("doi"))
        if old_doi:
            doi_keys.add(old_doi)
        old_title = norm_title(record.get("title"))
        old_authors = record.get("authors") or []
        old_first = old_authors[0].split(",")[0].strip() if old_authors else ""
        if old_title and old_first:
            title_author_keys.add((old_title, norm_title(old_first)))
    if expected_doi in doi_keys:
        issues.append("DOI already exists in corpus")
    current_title = norm_title(title)
    if current_title and first_author and (current_title, norm_title(first_author)) in title_author_keys:
        issues.append("title/first-author identity already exists in corpus")

    container = (message.get("container-title") or [""])[0]
    venue = container or message.get("publisher", "")
    venue += (f" {message.get('volume')}" if message.get("volume") else "")
    venue += (f"({message.get('issue')})" if message.get("issue") else "")
    venue += (f", {message.get('page')}" if message.get("page") else "")
    return {
        "doi": expected_doi,
        "title": title,
        "authors": authors,
        "first_author": first_author,
        "year": year,
        "venue": html.unescape(venue),
        "type_raw": raw_type,
        "type_label": TYPE_LABELS.get(raw_type),
        "abstract": message.get("abstract"),
        "cites": message.get("is-referenced-by-count"),
        "url": message.get("URL") or (f"https://doi.org/{expected_doi}" if expected_doi else None),
        "issues": issues,
    }
