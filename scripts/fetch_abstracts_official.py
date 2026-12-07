#!/usr/bin/env python3
"""Fetch one official/open-page abstract attempt for each remaining title-only paper."""
import hashlib
import html
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from research_runtime import counters, finish_call, reserve_call

ROOT = SCRIPT_DIR.parent
RAW = ROOT / ".research" / "raw"
REPORT = ROOT / ".research" / "official_abstract_fetch_report.json"
UA = "publicwechat-paper-library/1.0 (local research archive)"
META_RE = re.compile(r"<meta\\b([^>]*?)>", re.I | re.S)
ATTR_RE = re.compile(r"([:\w-]+)\\s*=\\s*([\\\"'])(.*?)\\2", re.I | re.S)


def attr_map(raw):
    return {key.lower(): html.unescape(value).strip() for key, _, value in ATTR_RE.findall(raw)}


def extract_abstract(data, content_type):
    """Extract only explicit abstract metadata, not generic page descriptions."""
    text = data.decode("utf-8", errors="replace")
    candidates = []
    for raw in META_RE.findall(text):
        attrs = attr_map(raw)
        key = (attrs.get("name") or attrs.get("property") or "").lower()
        content = attrs.get("content", "").strip()
        if key in {"citation_abstract", "dc.description.abstract", "eprints.abstract",
                   "bepress_citation_abstract", "prism.description"} and content:
            candidates.append(content)
    # JSON-LD description is accepted only when the page labels itself as an
    # article and no explicit abstract meta tag exists; generic descriptions are
    # deliberately ignored.
    if not candidates and "html" in (content_type or "").lower():
        for block in re.findall(r"<script[^>]+type=[\\\"']application/ld\\+json[\\\"'][^>]*>(.*?)</script>", text, re.I | re.S):
            try:
                value = json.loads(html.unescape(block))
            except (TypeError, ValueError):
                continue
            nodes = value if isinstance(value, list) else [value]
            for node in nodes:
                if not isinstance(node, dict) or node.get("@type") not in {"Article", "ScholarlyArticle"}:
                    continue
                description = node.get("abstract")
                if isinstance(description, str) and description.strip():
                    candidates.append(description.strip())
    cleaned = [re.sub(r"\\s+", " ", html.unescape(x)).strip() for x in candidates]
    cleaned = [x for x in cleaned if len(x) >= 80]
    return max(cleaned, key=len) if cleaned else ""


def selection():
    queue = json.loads((ROOT / ".research" / "analysis_queue.json").read_text(encoding="utf-8"))
    papers = {p["id"]: p for p in json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]}
    entries = []
    for item in queue["entries"]:
        if item["tier"] != "title_only":
            continue
        paper = papers[item["paper_id"]]
        doi = (paper.get("doi") or "").strip()
        url = "https://doi.org/" + urllib.parse.quote(doi, safe="/:;()") if doi else (paper.get("url") or "")
        if url:
            entries.append((item, url))
    return entries


def fetch_one(item, url):
    pid = item["paper_id"]
    tag = ".research/raw/official_abstract_" + hashlib.sha1(pid.encode()).hexdigest()[:12] + ".html"
    decision, cid, counts = reserve_call(
        "verify", "official_abstract", "abstract-backfill-official-2026-11-30", url,
        url=url, query=item["title"], metadata={"paper_id": pid, "purpose": "abstract_backfill_official", "raw_file": tag}, root=ROOT)
    if decision != "new":
        return {"paper_id": pid, "decision": decision}
    status, note, abstract = "fail", "", ""
    try:
        request = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,application/json"})
        with urllib.request.urlopen(request, timeout=35, context=ssl.create_default_context()) as response:
            data = response.read()
            content_type = response.headers.get("Content-Type", "")
        target = ROOT / tag
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        abstract = extract_abstract(data, content_type)
        status = "ok" if abstract else "empty"
        note = f"{len(data)} bytes" + (" +abstract" if abstract else " no-explicit-abstract")
    except urllib.error.HTTPError as exc:
        status = "empty" if exc.code in (404, 410) else "fail"
        note = f"HTTP {exc.code}"
    except Exception as exc:
        status = "timeout" if "timed out" in str(exc).lower() else "fail"
        note = f"{type(exc).__name__}: {str(exc)[:120]}"
    finish_call(cid, status, note, root=ROOT)
    return {"paper_id": pid, "url": url, "decision": "new", "status": status,
            "abstract_chars": len(abstract), "raw_file": tag}


def main():
    args = sys.argv[1:]
    limit = int(args[args.index("--limit") + 1]) if "--limit" in args else 191
    items = selection()[:limit]
    results = []
    for index, (item, url) in enumerate(items, 1):
        result = fetch_one(item, url)
        results.append(result)
        if index % 10 == 0 or index == len(items):
            print(f"progress {index}/{len(items)} abstracts={sum(1 for x in results if x.get('abstract_chars', 0) >= 80)}", flush=True)
        time.sleep(0.25)
    report = {"attempted": len(results), "abstracts_found": sum(1 for x in results if x.get("abstract_chars", 0) >= 80),
              "status_counts": {}, "verify_after": counters(root=ROOT)["verify_external"], "results": results}
    for result in results:
        report["status_counts"][result.get("status", result.get("decision"))] = report["status_counts"].get(result.get("status", result.get("decision")), 0) + 1
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("attempted", "abstracts_found", "status_counts", "verify_after")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
