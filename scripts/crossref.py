#!/usr/bin/env python3
"""Crossref driver. Each call: log-sent -> HTTP GET -> save raw -> log-result.
Discovery is RELEVANCE-ordered by default; pass --citesort for citation ordering.
Usage:
  python -I crossref.py discovery '<intent>' '<query terms>' [--recent] [--rows 40] [--bib] [--container] [--citesort]
  python -I crossref.py doi '<intent>' '<doi>'          (verify budget)
  python -I crossref.py url '<intent>' '<full-url>' [--raw-name NAME]
"""
import json
import sys
import hashlib
import re
import urllib.parse
import urllib.request
import urllib.error
import ssl
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from research_runtime import finish_call, reserve_call, terminal_request

ROOT = SCRIPT_DIR.parent
LOG = ROOT / ".research" / "call_history.json"
RAW = ROOT / ".research" / "raw"

SEL = "DOI,title,author,issued,container-title,type,is-referenced-by-count,URL,publisher"


def do_call(kind, tool, intent, url, outname, query=None, metadata=None):
    RAW.mkdir(parents=True, exist_ok=True)
    decision, cid, counts = reserve_call(kind, tool, intent, url, url=url, query=query, metadata=metadata, root=ROOT)
    if decision == "reused":
        print(f"SKIP_FINAL_EXISTS\t{cid}\tREUSED\t{json.dumps(counts, ensure_ascii=False)}")
        return None
    if decision == "refused_budget":
        print(f"REFUSE_BUDGET {counts}")
        return None
    if decision == "refused_unclosed":
        print(f"REFUSE_UNCLOSED {cid}")
        return None

    status, note, data = "fail", "", None
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "research-library-agent/1.0 (mailto:paper-library-agent@example.org)",
            "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=45, context=ssl.create_default_context()) as r:
            data = r.read()
        status = "ok" if data else "empty"
        note = f"{len(data)}B"
        (RAW / outname).write_bytes(data)
    except urllib.error.HTTPError as e:
        status, note = "fail", f"HTTPError {e.code}"
    except (urllib.error.URLError, TimeoutError, ssl.SSLError, ConnectionError, OSError) as e:
        status = "timeout" if "timed out" in str(e).lower() else "fail"
        note = f"{type(e).__name__}: {str(e)[:120]}"
    counts = finish_call(cid, status, note, root=ROOT)
    print(f"DONE\t{cid}\t{status}\t{note}\t{json.dumps(counts, ensure_ascii=False)}")
    return status


def cmd_discovery(intent, terms, recent=False, rows=40, bib=False, relevance=True, container=False,
                 citesort=False, direction=None, query_id=None):
    key = "query.container-title" if container else ("query.bibliographic" if bib else "query")
    params = {key: terms, "rows": str(rows), "select": SEL}
    # Default to RELEVANCE ordering. Citation-count ordering was the root cause of the
    # direction imbalance: it turned every topical query into a generic most-cited
    # list (biomedical databases, clinical guidelines, general AI), so specific
    # systems papers never surfaced. Citation ordering remains available via --citesort.
    if citesort or not relevance:
        params["sort"] = "is-referenced-by-count"; params["order"] = "desc"
    if recent:
        params["filter"] = "from-pub-date:2021-01-01"
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
    slug = re.sub(r"[^a-z0-9]+", "_", intent.lower()).strip("_") or "query"
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    tag = f"crossref_disc_{slug}_{digest}.json"
    legacy_digest = hashlib.sha1(f"{terms}|{'r' if recent else 'c'}|rows={rows}".encode("utf-8")).hexdigest()[:8]
    legacy_tag = f"crossref_disc_{slug}_{legacy_digest}.json"
    # Reuse the old raw filename only when the call ledger proves this exact URL
    # (including sorting and all request parameters) already produced it. Similar
    # query text with different sort/field parameters must never overwrite evidence.
    prior = terminal_request("discovery", "crossref_search", url, root=ROOT)
    existing_legacy = RAW / legacy_tag
    raw_name = legacy_tag if prior and prior.get("status") == "ok" and existing_legacy.is_file() else tag
    metadata = {"query_id": query_id or intent, "direction": direction, "query": terms,
                "rows": rows, "recent": recent, "field": key,
                "sort": "is-referenced-by-count" if (citesort or not relevance) else "relevance",
                "raw_file": f".research/raw/{raw_name}"}
    do_call("discovery", "crossref_search", intent, url, raw_name, query=terms, metadata=metadata)

def cmd_doi(intent, doi):
    doi = doi.strip().lower().replace("https://doi.org/", "")
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
    tag = f"crossref_doi_{hashlib.sha1(doi.encode()).hexdigest()[:10]}.json"
    do_call("verify", "crossref_doi", intent, url, tag, doi)

def cmd_url(intent, url, raw_name=None):
    tag = raw_name or f"crossref_url_{hashlib.sha1(url.encode()).hexdigest()[:10]}.txt"
    do_call("verify", "crossref_url", intent, url, tag, url)

def main():
    a = sys.argv
    cmd = a[1]
    if cmd == "discovery":
        get = lambda flag: a[a.index(flag) + 1] if flag in a else None
        cmd_discovery(a[2], a[3], recent="--recent" in a, rows=int(get("--rows") or 40),
                      bib="--bib" in a, container="--container" in a, citesort="--citesort" in a,
                      direction=get("--direction"), query_id=get("--query-id"))
    elif cmd == "doi":
        cmd_doi(sys.argv[2], sys.argv[3])
    elif cmd == "url":
        a = sys.argv
        cmd_url(a[2], a[3], a[a.index("--raw-name")+1] if "--raw-name" in a else None)
    else:
        print(__doc__); sys.exit(1)

if __name__ == "__main__":
    main()
