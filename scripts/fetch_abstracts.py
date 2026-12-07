#!/usr/bin/env python3
"""Fetch missing Crossref abstracts for bibliography-only papers.

One `works/{doi}` request per paper, charged to the shared verify budget through
research_runtime.reserve_call. Responses land in .research/raw/*.json using the
legacy DOI naming so build_analysis_queue.py picks them up.

Selection: papers in the analysis queue's `title_only` tier that have a DOI,
round-robin across directions, newest first. Requests already terminal in the
ledger are reused and cost nothing.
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
REPORT = ROOT / ".research" / "abstract_fetch_report.json"
API = "https://api.crossref.org/works/"
UA = "publicwechat-paper-library/1.0 (local research archive; contact: local user)"


def selection(limit):
    queue = json.loads((ROOT / ".research" / "analysis_queue.json").read_text(encoding="utf-8"))
    target = json.loads((ROOT / ".research" / "coverage_target.json").read_text(encoding="utf-8"))
    order = target["directions"]
    # Skip DOIs whose Crossref URL is already terminal in the ledger: the stored
    # response is the answer (usually "no abstract"), so re-asking wastes budget.
    calls = json.loads((ROOT / ".research/call_history.json").read_text(encoding="utf-8"))["calls"]
    done = {c["request_canonical"] for c in calls
            if c.get("tool") == "crossref_doi" and c.get("request_canonical")}
    candidates = []
    for entry in queue["entries"]:
        if entry["tier"] != "title_only" or not entry.get("doi"):
            continue
        url = API + urllib.request.quote(entry["doi"].strip(), safe="/:;()")
        if canonical_request(url) not in done:
            candidates.append(entry)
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
    decision, cid, counts = reserve_call("verify", "crossref_doi", "abstract-backfill-2026-11-29",
                                        url, url=url, query=doi,
                                        metadata={"paper_id": item["paper_id"], "purpose": "abstract_backfill"},
                                        root=ROOT)
    if decision == "reused":
        return {"paper_id": item["paper_id"], "decision": "reused", "status": "skipped"}
    if decision == "refused_budget":
        return {"paper_id": item["paper_id"], "decision": "refused_budget", "counts": counts}
    if decision == "refused_unclosed":
        return {"paper_id": item["paper_id"], "decision": "refused_unclosed"}

    status, note, nbytes, has_abstract = "fail", "", 0, False
    target = RAW / ("crossref_doi_" + hashlib.sha1(doi.lower().encode()).hexdigest()[:10] + ".json")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=40, context=ssl.create_default_context()) as resp:
            data = resp.read()
        nbytes = len(data)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        status = "ok" if nbytes else "empty"
        try:
            payload = json.loads(data.decode("utf-8"))
            abstract = payload.get("message", {}).get("abstract") or ""
            has_abstract = len(" ".join(abstract.split())) >= 80
        except ValueError:
            note = "non-JSON body"
        note = f"{nbytes} bytes" + (" +abstract" if has_abstract else " no-abstract")
    except urllib.error.HTTPError as exc:
        status = "empty" if exc.code == 404 else "fail"
        note = f"HTTP {exc.code}"
    except Exception as exc:  # noqa: BLE001 - ledger needs a terminal status
        status = "timeout" if "timed out" in str(exc).lower() else "fail"
        note = f"{type(exc).__name__}: {str(exc)[:120]}"
    finish_call(cid, status, note, root=ROOT)
    return {"paper_id": item["paper_id"], "doi": doi, "decision": "new", "status": status,
            "has_abstract": has_abstract, "raw_file": str(target.relative_to(ROOT))}


def main():
    args = sys.argv[1:]
    get = lambda f, d=None: (args[args.index(f) + 1] if f in args else d)
    limit = int(get("--limit", "200"))
    sleep_s = float(get("--sleep", "0.4"))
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
    report = {
        "attempted": len(results),
        "new_requests": sum(1 for r in results if r["decision"] == "new"),
        "reused": sum(1 for r in results if r["decision"] == "reused"),
        "failed": sum(1 for r in results if r.get("status") in ("fail", "timeout")),
        "empty": sum(1 for r in results if r.get("status") == "empty"),
        "abstracts_found": got,
        "hit_rate": round(got / max(1, sum(1 for r in results if r["decision"] == "new")), 3),
        "verify_after": counters(root=ROOT)["verify_external"],
        "results": results,
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("attempted", "new_requests", "reused", "failed",
                                             "empty", "abstracts_found", "hit_rate", "verify_after")},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())