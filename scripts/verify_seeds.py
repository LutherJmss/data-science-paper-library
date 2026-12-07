#!/usr/bin/env python3
"""Verify seed candidates: arXiv batch + Crossref per-DOI, title-match, write verified_raw.json.
Each network call logged (sent->result) in call_history.json. Uses verify budget.
"""
import json, sys, re, hashlib, time, difflib
import urllib.parse, urllib.request, urllib.error, ssl
from pathlib import Path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from research_runtime import finish_call, reserve_call

ROOT = SCRIPT_DIR.parent
RAW = ROOT / ".research" / "raw"


def norm_txt(t):
    t = re.sub(r"<[^>]+>", "", t or "")
    t = t.lower()
    t = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def log_call(legacy_cid, kind, tool, intent, url, query_for_id):
    RAW.mkdir(parents=True, exist_ok=True)
    decision, cid, counts = reserve_call(kind, tool, intent, url, url=url, query=query_for_id,
                                        metadata={"legacy_call_id": legacy_cid}, root=ROOT)
    if decision == "reused":
        legacy_path = RAW / (legacy_cid.replace(":", "_").replace("|", "_") + ".txt")
        current_path = RAW / (cid.replace(":", "_").replace("|", "_").replace("/", "_") + ".txt")
        print(f"SKIP_FINAL_EXISTS\t{cid}\tREUSED")
        path = current_path if current_path.is_file() else legacy_path
        return path.read_bytes() if path.is_file() else None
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
            "Accept": "*/*"})
        with urllib.request.urlopen(req, timeout=50, context=ssl.create_default_context()) as r:
            data = r.read()
        status = "ok" if data else "empty"
        note = f"{len(data)}B"
        (RAW / (cid.replace(":", "_").replace("|", "_").replace("/", "_") + ".txt")).write_bytes(data)
    except urllib.error.HTTPError as e:
        status, note = "fail", f"HTTPError {e.code}"
    except (urllib.error.URLError, TimeoutError, ssl.SSLError, ConnectionError, OSError) as e:
        status = "timeout" if "timed out" in str(e).lower() else "fail"
        note = f"{type(e).__name__}: {str(e)[:120]}"
    counts = finish_call(cid, status, note, root=ROOT)
    print(f"DONE\t{cid}\t{status}\t{note}\t{json.dumps(counts)}")
    return data


def h12(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:12]

def match(expect, actual):
    e, a = norm_txt(expect), norm_txt(actual)
    if not e or not a:
        return 0.0
    if e in a or a in e:
        return 1.0
    return difflib.SequenceMatcher(None, e, a).ratio()

def main():
    seeds = json.loads((ROOT / ".research" / "seeds.json").read_text(encoding="utf-8"))["seeds"]
    results = {}

    # --- 1. arXiv batch ---
    arx_seeds = [s for s in seeds if s.get("arxiv")]
    if arx_seeds:
        ids = ",".join(s["arxiv"] for s in arx_seeds)
        url = "https://export.arxiv.org/api/query?id_list=" + ids + "&max_results=60"
        data = log_call(f"verify:arxiv_batch|{h12(ids)}", "verify", "arxiv_id_list", "arxiv-batch-seeds", url, ids)
        if data:
            txt = data.decode("utf-8", errors="replace")
            entries = re.findall(r"<entry>(.*?)</entry>", txt, re.S)
            emap = {}
            for e in entries:
                aid = re.search(r"<id>https?://arxiv\.org/abs/([^<v]+?)</id>", e)
                tit = re.search(r"<title>(.*?)</title>", e, re.S)
                pub = re.search(r"<published>(\d{4})", e)
                jref = re.search(r"<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>", e, re.S)
                adoi = re.search(r"<arxiv:doi[^>]*>(.*?)</arxiv:doi>", e, re.S)
                auth = re.findall(r"<name>(.*?)</name>", e)
                if aid and tit:
                    emap[aid.group(1).strip()] = {
                        "title": re.sub(r"\s+", " ", tit.group(1)).strip(),
                        "year": int(pub.group(1)) if pub else None,
                        "journal_ref": re.sub(r"\s+", " ", jref.group(1)).strip() if jref else None,
                        "doi": adoi.group(1).strip() if adoi else None,
                        "authors": auth}
            print(f"arXiv entries parsed: {len(emap)}")
            for s in arx_seeds:
                meta = emap.get(s["arxiv"])
                if not meta:
                    results[s["key"]] = {"status": "not_found", "channel": "arxiv"}
                    continue
                sim = match(s["expect"], meta["title"])
                results[s["key"]] = {"status": "ok" if sim >= 0.72 else "title_mismatch",
                                     "channel": "arxiv", "sim": round(sim, 3),
                                     "title": meta["title"], "year": meta["year"],
                                     "journal_ref": meta["journal_ref"], "doi": meta["doi"],
                                     "authors": meta["authors"]}
            time.sleep(1)

    # --- 2. Crossref per-DOI ---
    doi_seeds = [s for s in seeds if s.get("doi") and s["key"] not in results]
    for s in doi_seeds:
        doi = s["doi"].strip().lower().replace("https://doi.org/", "")
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi)
        data = log_call(f"verify:crossref_doi|{h12(doi)}", "verify", "crossref_doi",
                        f"seed-{s['key']}", url, doi)
        if data is None:
            continue
        try:
            d = json.loads(data.decode("utf-8", errors="replace"))
            msg = d["message"]
            title = (msg.get("title") or [""])[0]
            year = None
            dp = (msg.get("issued") or {}).get("date-parts", [[None]])
            if dp and dp[0] and dp[0][0]:
                year = dp[0][0]
            venue = (msg.get("container-title") or [""])[0] or msg.get("publisher", "")
            typ = msg.get("type", "")
            cites = msg.get("is-referenced-by-count", 0)
            authors = []
            for a in (msg.get("author") or [])[:10]:
                nm = (a.get("family", "") + ", " + a.get("given", "")).strip(", ")
                if nm:
                    authors.append(nm)
            sim = match(s["expect"], title)
            results[s["key"]] = {"status": "ok" if sim >= 0.72 else "title_mismatch",
                                 "channel": "crossref", "sim": round(sim, 3),
                                 "doi": doi, "title": title, "year": year,
                                 "venue": venue, "type": typ, "cites": cites,
                                 "authors": authors}
        except Exception as e:
            results[s["key"]] = {"status": "parse_fail", "channel": "crossref", "error": str(e)[:120]}
        time.sleep(0.7)

    out = ROOT / ".research" / "verified_raw.json"
    tmp = out.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, out)
    from collections import Counter
    print("STATS:", Counter(v["status"] for v in results.values()))

if __name__ == "__main__":
    main()
