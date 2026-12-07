#!/usr/bin/env python3
"""Backfill abstracts from OpenAlex for bibliography-only papers.

OpenAlex returns abstracts as an inverted index; this script reconstructs the
text and stores a small wrapper JSON under .research/raw so the existing
abstract index can use it as evidence. Every request goes through the shared
ledger (kind=verify, tool=openalex_doi) and therefore counts against the
verification budget.

Usage:
    python -I -X utf8 scripts/fetch_abstracts_openalex.py --limit 10
    python -I -X utf8 scripts/fetch_abstracts_openalex.py --limit 402
"""
import hashlib
import json
import ssl
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from research_runtime import budget_caps, canonical_request, counters, finish_call, reserve_call

ROOT = SCRIPT_DIR.parent
RAW = ROOT / ".research" / "raw"
REPORT = ROOT / ".research" / "openalex_backfill_report.json"
API = "https://api.openalex.org/works/https://doi.org/"
UA = "publicwechat-paper-library/1.0 (local research archive)"


def reconstruct(inverted):
    if not isinstance(inverted, dict):
        return ""
    positions = []
    for word, places in inverted.items():
        if not isinstance(places, list):
            continue
        for index in places:
            positions.append((index, word))
    positions.sort()
    return " ".join(word for _, word in positions)


def selection(limit):
    queue = json.loads((ROOT / ".research" / "analysis_queue.json").read_text(encoding="utf-8"))
    target = json.loads((ROOT / ".research" / "coverage_target.json").read_text(encoding="utf-8"))
    calls = json.loads((ROOT / ".research" / "call_history.json").read_text(encoding="utf-8"))["calls"]
    done = {c["request_canonical"] for c in calls
            if c.get("tool") == "openalex_doi" and c.get("request_canonical")}
    candidates = []
    for entry in queue["entries"]:
        if entry["tier"] != "title_only" or not entry.get("doi"):
            continue
        url = API + urllib.request.quote(entry["doi"].strip(), safe="/:;()")
        if canonical_request(url) not in done:
            candidates.append(entry)
    order = target["directions"]
    by_direction = {d: [] for d in order}
    for item in candidates:
        by_direction.setdefault(item["direction"], []).append(item)
    for items in by_direction.values():
        items.sort(key=lambda x: (-(x["year"] or 0), x["paper_id"]))
    picked, cursor = [], 0
    while len(picked) < min(limit, len(candidates)):
        progressed = False
        for direction in order:
            items = by_direction.get(direction) or []
            if cursor < len(items):
                picked.append(items[cursor])
                progressed = True
                if len(picked) >= limit:
                    break
        if not progressed:
            break
        cursor += 1
    return picked


def fetch_one(item):
    doi = item["doi"].strip()
    url = API + urllib.request.quote(doi, safe="/:;()")
    decision, cid, counts = reserve_call("verify", "openalex_doi", "abstract-backfill-openalex-2026-11-29",
                                        url, url=url, query=doi,
                                        metadata={"paper_id": item["paper_id"], "purpose": "abstract_backfill"},
                                        root=ROOT)
    if decision == "reused":
        return {"paper_id": item["paper_id"], "decision": "reused", "status": "skipped"}
    if decision == "refused_budget":
        return {"paper_id": item["paper_id"], "decision": "refused_budget", "counts": counts}
    if decision == "refused_unclosed":
        return {"paper_id": item["paper_id"], "decision": "refused_unclosed"}

    status, note, has_abstract = "fail", "", False
    target = RAW / ("openalex_doi_" + hashlib.sha1(doi.lower().encode()).hexdigest()[:10] + ".json")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=40, context=ssl.create_default_context()) as resp:
            data = resp.read()
        payload = json.loads(data.decode("utf-8"))
        abstract = reconstruct(payload.get("abstract_inverted_index"))
        has_abstract = len(abstract) >= 80
        wrapper = {"source": "openalex", "DOI": (payload.get("doi") or "").replace("https://doi.org/", ""),
                   "title": payload.get("title"), "abstract": abstract, "openalex_id": payload.get("id")}
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(wrapper, ensure_ascii=False), encoding="utf-8")
        status = "ok" if has_abstract else "empty"
        note = f"{len(abstract)} chars" + (" +abstract" if has_abstract else " no-abstract")
    except urllib.error.HTTPError as exc:
        status = "empty" if exc.code == 404 else "fail"
        note = f"HTTP {exc.code}"
    except Exception as exc:  # noqa: BLE001 - ledger needs a terminal status
        status = "timeout" if "timed out" in str(exc).lower() else "fail"
        note = f"{type(exc).__name__}: {str(exc)[:120]}"
    finish_call(cid, status, note, root=ROOT)
    return {"paper_id": item["paper_id"], "doi": doi, "decision": "new", "status": status,
            "has_abstract": has_abstract, "raw_file": target.relative_to(ROOT).as_posix()}


def main():
    args = sys.argv[1:]
    get = lambda f, d=None: (args[args.index(f) + 1] if f in args else d)
    limit = int(get("--limit", "10"))
    sleep_s = float(get("--sleep", "0.2"))
    caps, used = budget_caps(ROOT), counters(root=ROOT)
    remaining = caps["verify_external"] - used["verify_external"]
    limit = min(limit, remaining)
    picked = selection(limit)
    print(json.dumps({"selected": len(picked), "verify_remaining_before": remaining,
                      "limit": limit}, ensure_ascii=False), flush=True)
    results = []
    for index, item in enumerate(picked, 1):
        outcome = fetch_one(item)
        results.append(outcome)
        if outcome["decision"] in ("refused_budget", "refused_unclosed"):
            print(f"STOP {outcome['decision']} at {index}", flush=True)
            break
        if index % 10 == 0 or index == len(picked):
            got = sum(1 for r in results if r.get("has_abstract"))
            print(f"progress {index}/{len(picked)} abstracts={got}", flush=True)
        time.sleep(sleep_s)
    got = sum(1 for r in results if r.get("has_abstract"))
    new = sum(1 for r in results if r["decision"] == "new")
    report = {
        "attempted": len(results), "new_requests": new,
        "reused": sum(1 for r in results if r["decision"] == "reused"),
        "abstracts_found": got,
        "hit_rate": round(got / max(1, new), 3),
        "verify_after": counters(root=ROOT)["verify_external"],
        "results": results,
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("attempted", "new_requests", "reused",
                                             "abstracts_found", "hit_rate", "verify_after")},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())