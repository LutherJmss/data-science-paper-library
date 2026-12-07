"""Resolve Crossref query provenance and ranked result membership locally."""
import hashlib
import json
from pathlib import Path
from urllib.parse import parse_qs, urlsplit


def norm_doi(value):
    value = (value or "").strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/"):
        if value.startswith(prefix):
            value = value[len(prefix):]
    return value


def _legacy_raw_path(root, call):
    attrs = call.get("attributions", [])
    for attr in attrs:
        raw_file = attr.get("raw_file")
        if raw_file:
            path = Path(root) / raw_file
            if path.is_file():
                return path
    url = call.get("url") or ""
    intent = call.get("intent") or "query"
    slug = "_".join("".join(ch.lower() if ch.isalnum() else "_" for ch in intent).split("_"))
    if url:
        digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
        path = Path(root) / ".research" / "raw" / f"crossref_disc_{slug}_{digest}.json"
        if path.is_file():
            return path
        # Legacy Crossref raw names used query text + recent flag + rows.
        query = (parse_qs(urlsplit(url).query).get("query") or
                 parse_qs(urlsplit(url).query).get("query.bibliographic") or [None])[0]
        params = parse_qs(urlsplit(url).query)
        rows = (params.get("rows") or ["40"])[0]
        recent = "from-pub-date:" in (params.get("filter") or [""])[0]
        if query:
            legacy_hash = hashlib.sha1(f"{query}|{'r' if recent else 'c'}|rows={rows}".encode("utf-8")).hexdigest()[:8]
            path = Path(root) / ".research" / "raw" / f"crossref_disc_{slug}_{legacy_hash}.json"
            if path.is_file():
                return path
    return None


def load_query_results(query_id, root):
    """Return (ranked DOI->rank map, source metadata) for a query id or None."""
    calls = json.loads((Path(root) / ".research" / "call_history.json").read_text(encoding="utf-8"))["calls"]
    for call in reversed(calls):
        if call.get("kind") != "discovery" or call.get("tool") != "crossref_search" or call.get("status") != "ok":
            continue
        attrs = call.get("attributions", [])
        matching = [a for a in attrs if a.get("query_id") == query_id]
        if not matching and call.get("intent") != query_id:
            continue
        raw = _legacy_raw_path(root, call)
        if raw is None:
            continue
        message = json.loads(raw.read_text(encoding="utf-8"))["message"]
        ranked = {}
        for rank, item in enumerate(message.get("items", []), start=1):
            doi = norm_doi(item.get("DOI"))
            if doi and doi not in ranked:
                ranked[doi] = rank
        meta = matching[0] if matching else {"query_id": query_id, "direction": None, "query": call.get("query_norm")}
        return ranked, meta, str(raw.relative_to(root))
    return None


def validate_provenance(item, root):
    source_ids = item.get("source_query_ids") or []
    doi = norm_doi(item.get("doi"))
    if not source_ids:
        return ["missing source_query_ids"]
    checks = []
    for query_id in source_ids:
        result = load_query_results(query_id, root)
        if result is None:
            checks.append((query_id, False, None, None))
            continue
        ranked, meta, raw_file = result
        rank = ranked.get(doi)
        expected_rank = item.get("discovery_rank")
        match_rank = rank is not None and (expected_rank is None or int(expected_rank) == rank)
        checks.append((query_id, match_rank, rank, raw_file))
    if not any(ok for _, ok, _, _ in checks):
        details = ", ".join(f"{qid}:rank={rank},raw={raw}" for qid, _, rank, raw in checks)
        return [f"DOI not found at declared rank in any source query ({details})"]
    return []
