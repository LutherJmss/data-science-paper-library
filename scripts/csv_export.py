import json


CSV_COLUMNS = (
    "id", "title", "authors", "year", "venue", "language", "direction",
    "direction_note", "effective_domain", "type", "genre", "doi", "url",
    "preprint_url", "pdf", "abstract_basis", "note_zh", "featured", "cites",
    "verified_via",
)


def load_direction_corrections(root):
    path = root / "data" / "direction-corrections.json"
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8")).get("records", {})


def effective_domain(paper, corrections):
    correction = corrections.get(paper.get("id"), {})
    return correction.get("effective_domain") or paper.get("direction", "")


def csv_row(paper, corrections):
    values = (
        paper.get("id", ""),
        paper.get("title", ""),
        "; ".join(paper.get("authors") or []),
        paper.get("year", ""),
        paper.get("venue", ""),
        paper.get("language", ""),
        paper.get("direction", ""),
        paper.get("direction_note", ""),
        effective_domain(paper, corrections),
        paper.get("type", ""),
        paper.get("genre", ""),
        paper.get("doi") or "",
        paper.get("url") or "",
        paper.get("preprint_url") or "",
        paper.get("pdf") or "",
        paper.get("abstract_basis", ""),
        paper.get("note_zh", ""),
        "1" if paper.get("featured") else "0",
        paper.get("cites") if paper.get("cites") is not None else "",
        paper.get("verified_via", ""),
    )
    return tuple("" if value is None else str(value) for value in values)
