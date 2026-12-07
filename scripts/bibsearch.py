#!/usr/bin/env python3
"""Crossref bibliographic title search for nominated works (verify budget).

Logs every call (sent -> result) in .research/call_history.json, saves raw
responses under .research/raw/, and writes ranked match candidates.
Usage: python -I scripts/bibsearch.py .research/bigdata_nominations.json
"""
import json
import re
import sys
import time
import hashlib
import urllib.parse
import urllib.request
import urllib.error
import ssl
import difflib
from pathlib import Path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from research_runtime import finish_call, reserve_call

ROOT = SCRIPT_DIR.parent
RAW = ROOT / ".research" / "raw"
SEL = "DOI,title,author,issued,container-title,type,is-referenced-by-count,URL,volume,issue,page"


def norm_txt(t):
    t = re.sub(r"<[^>]+>", "", t or "")
    t = t.lower()
    t = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()



def search(title, key):
    params = {"query.bibliographic": title, "rows": "6", "select": SEL}
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
    decision, cid, counts = reserve_call("verify", "crossref_bibsearch", f"bigdata-{key}", url,
                                         url=url, query=title,
                                         metadata={"nomination_key": key, "rows": 6, "field": "query.bibliographic"},
                                         root=ROOT)
    if decision == "reused":
        h = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
        cached = RAW / f"crossref_bib_{h}.json"
        if not cached.is_file():
            # Pre-shared-runtime bibsearch cache used the normalized title hash.
            legacy = hashlib.sha1(norm_txt(title).encode("utf-8")).hexdigest()[:12]
            cached = RAW / f"crossref_bib_{legacy}.json"
        print(f"SKIP_FINAL_EXISTS\t{cid}\tREUSED")
        return cached.read_bytes() if cached.is_file() else None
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
        h = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
        (RAW / f"crossref_bib_{h}.json").write_bytes(data)
    except urllib.error.HTTPError as e:
        status, note = "fail", f"HTTPError {e.code}"
    except (urllib.error.URLError, TimeoutError, ssl.SSLError, ConnectionError, OSError) as e:
        status = "timeout" if "timed out" in str(e).lower() else "fail"
        note = f"{type(e).__name__}: {str(e)[:100]}"
    finish_call(cid, status, note, root=ROOT)
    print(f"DONE\t{cid}\t{status}\t{note}")
    return data


def sim(a, b):
    a, b = norm_txt(a), norm_txt(b)
    if not a or not b:
        return 0.0
    if a in b or b in a:
        return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def main():
    nom = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = {}
    for entry in nom["items"]:
        key, title = entry["key"], entry["title"]
        data = search(title, key)
        if data is None:
            continue
        try:
            items = json.loads(data.decode("utf-8", errors="replace"))["message"]["items"]
        except Exception as e:
            out[key] = {"status": "parse_fail", "error": str(e)[:100]}
            continue
        cands = []
        for it in items:
            t = (it.get("title") or [""])[0]
            cands.append({
                "doi": (it.get("DOI") or "").lower(), "title": t, "sim": round(sim(title, t), 3),
                "year": (it.get("issued") or {}).get("date-parts", [[None]])[0][0],
                "venue": (it.get("container-title") or [""])[0], "type": it.get("type"),
                "cites": it.get("is-referenced-by-count"), "url": it.get("URL"),
                "authors": [(a.get("family", "") + ", " + a.get("given", "")).strip(", ") if a.get("family") else a.get("name", "")
                            for a in (it.get("author") or [])],
                "volume": it.get("volume"), "issue": it.get("issue"), "page": it.get("page"),
            })
        cands.sort(key=lambda c: -c["sim"])
        out[key] = {"status": "ok", "direction": entry["direction"], "query": title, "best": cands[:3]}
        print(f"MATCH\t{key}\t{cands[0]['sim'] if cands else 0}\t{(cands[0]['title'][:70] if cands else '')}")
        time.sleep(0.4)
    dst = ROOT / ".research" / "bigdata_bibsearch_results.json"
    dst.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("STATS", Counter(v.get("status") for v in out.values()), "n", len(out))


if __name__ == "__main__":
    main()