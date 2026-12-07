#!/usr/bin/env python3
"""OpenAlex discovery/verify driver. Each call: log-sent -> HTTP GET -> save raw -> log-result.
Usage:
  python -I oalex.py discovery '<intent>' '<search terms>' [--page N] [--recent] [--per 50]
  python -I oalex.py doi-batch '<intent>' 'doi1|doi2|...'      (verify budget)
  python -I oalex.py title-batch '<intent>' 'title1|||title2'  (verify budget, title.search per title, max 3)
  python -I oalex.py id '<intent>' 'https://api.openalex.org/works/W...'  (verify budget, direct URL)
"""
import json, sys, hashlib, re, time
import urllib.parse, urllib.request, urllib.error, ssl
from pathlib import Path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from research_runtime import finish_call, reserve_call

ROOT = SCRIPT_DIR.parent
RAW = ROOT / ".research" / "raw"
BASE = "https://api.openalex.org/works"

SELECT = "id,doi,display_name,publication_year,publication_date,type,type_crossref,language,cited_by_count,authorships,primary_location,biblio,ids,open_access"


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
            "User-Agent": "research-library-agent/1.0 (paper library curation)",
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


def oalex_params(extra):
    extra.setdefault("per-page", "50")
    extra.setdefault("select", SELECT)
    return urllib.parse.urlencode(extra)

def cmd_discovery(intent, terms, recent=False, page=1, per=50, direction=None, query_id=None, citesort=False):
    extra = {"search": terms, "page": str(page), "per-page": str(per),
             "sort": "cited_by_count:desc" if citesort else "relevance_score:desc"}
    if recent:
        extra["filter"] = "from_publication_date:2021-01-01"
    url = BASE + "?" + oalex_params(extra)
    slug = re.sub(r"[^a-z0-9]+", "_", intent.lower()).strip("_") or "query"
    digest = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    tag = f"oalex_disc_{slug}_{digest}.json"
    metadata = {"query_id": query_id or intent, "direction": direction, "query": terms,
                "page": page, "per_page": per, "recent": recent,
                "sort": extra["sort"], "raw_file": f".research/raw/{tag}"}
    do_call("discovery", "openalex_search", intent, url, tag, query=terms, metadata=metadata)

def cmd_doi_batch(intent, dois):
    flt = "|".join(d.strip().lower().replace("https://doi.org/", "") for d in dois.split("|") if d.strip())
    extra = {"filter": f"doi:{flt}", "per-page": "100", "select": SELECT}
    url = BASE + "?" + oalex_params(extra)
    tag = f"oalex_doibatch_{hashlib.sha1(flt.encode()).hexdigest()[:10]}.json"
    do_call("verify", "openalex_doi_batch", intent, url, tag, flt)

def cmd_title_batch(intent, titles):
    outs = []
    for i, t in enumerate([x.strip() for x in titles.split("|||") if x.strip()][:3]):
        cmd_title_one(intent, t, i, len(titles))
        time.sleep(0.6)

def cmd_title_one(intent, title, idx, total):
    extra = {"filter": "title.search:" + title, "per-page": "5", "select": SELECT}
    url = BASE + "?" + oalex_params(extra)
    tag = f"oalex_title_{hashlib.sha1(title.encode()).hexdigest()[:10]}.json"
    do_call("verify", "openalex_title_search", intent, url, tag, title)

def cmd_id(intent, url):
    tag = f"oalex_id_{hashlib.sha1(url.encode()).hexdigest()[:10]}.json"
    do_call("verify", "openalex_id", intent, url, tag, url)

def main():
    cmd = sys.argv[1]
    if cmd == "discovery":
        args = sys.argv
        get = lambda flag: args[args.index(flag) + 1] if flag in args else None
        cmd_discovery(args[2], args[3], recent="--recent" in args,
                      page=int(get("--page") or 1), per=int(get("--per") or 50),
                      direction=get("--direction"), query_id=get("--query-id"), citesort="--citesort" in args)
    elif cmd == "doi-batch":
        cmd_doi_batch(sys.argv[2], sys.argv[3])
    elif cmd == "title-batch":
        cmd_title_batch(sys.argv[2], sys.argv[3])
    elif cmd == "id":
        cmd_id(sys.argv[2], sys.argv[3])
    else:
        print(__doc__); sys.exit(1)

if __name__ == "__main__":
    main()
