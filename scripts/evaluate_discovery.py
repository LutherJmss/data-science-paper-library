"""Evaluate Crossref discovery quality from local raw responses and judgments.

Computes judged Precision@K, strict Precision@K and nDCG@K for a small manual
relevance set, then reports query-level result counts and first-attributed,
DOI-verified acceptances from the expansion manifest. This is a diagnostic, not
an exhaustive recall estimate: judgments are a small sample and unjudged results
are not assumed irrelevant.
"""
import hashlib
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / ".research" / "expand1000_queries.json"
JUDGMENTS = ROOT / ".research" / "discovery_eval_judgments.json"
MANIFEST = ROOT / ".research" / "mainplus300_records_manifest.json"
BASELINE_MAIN = ROOT / ".research" / "backup_gap" / "papers.json"
CALLS = ROOT / ".research" / "call_history.json"
MAIN = ROOT / "data" / "papers.json"
OUT = ROOT / ".research" / "discovery_eval_latest.json"


def doi_norm(value):
    return (value or "").lower().strip().replace("https://doi.org/", "").replace("http://doi.org/", "")


def dcg(grades):
    return sum((2 ** grade - 1) / __import__("math").log2(i + 2) for i, grade in enumerate(grades))


def ranking_metrics(grades, k):
    top = list(grades[:k])
    if len(top) < k:
        top.extend([None] * (k - len(top)))
    judged = [g for g in top if g is not None]
    if not judged:
        return {"judged_at_k": 0, "precision_at_k": None, "strict_precision_at_k": None, "ndcg_at_k": None}
    binary_rel = sum(1 for g in judged if g > 0)
    strict_rel = sum(1 for g in judged if g == 2)
    # Unjudged results are excluded from the precision denominator and explicitly
    # report judged coverage to avoid treating unknown items as non-relevant.
    precision = binary_rel / len(judged)
    strict_precision = strict_rel / len(judged)
    ideal = sorted(judged, reverse=True)
    ideal_dcg = dcg(ideal)
    ndcg = dcg([g if g is not None else 0 for g in top]) / ideal_dcg if ideal_dcg else 0.0
    return {"judged_at_k": len(judged), "judged_coverage": len(judged) / k,
            "precision_at_k": round(precision, 4), "strict_precision_at_k": round(strict_precision, 4),
            "ndcg_at_k": round(ndcg, 4)}


def query_raw(intent, calls):
    # Resolve exact raw provenance from new ledger attributes first, then derive
    # the new URL-hash or legacy query/rows-hash filename for historical calls.
    for call in reversed(calls):
        if call.get("kind") != "discovery" or call.get("tool") != "crossref_search":
            continue
        attrs = call.get("attributions", [])
        if not any(attr.get("query_id") == intent for attr in attrs) and call.get("intent") != intent:
            continue
        for attr in attrs:
            if attr.get("query_id") == intent and attr.get("raw_file"):
                path = ROOT / attr["raw_file"]
                if path.is_file():
                    return path
        slug = re.sub(r"[^a-z0-9]+", "_", (call.get("intent") or intent).lower()).strip("_")
        url = call.get("url", "")
        if url:
            path = ROOT / ".research/raw" / f"crossref_disc_{slug}_{hashlib.sha1(url.encode('utf-8')).hexdigest()[:12]}.json"
            if path.is_file():
                return path
            params = parse_qs(urlsplit(url).query)
            terms = (params.get("query") or params.get("query.bibliographic") or [None])[0]
            rows = (params.get("rows") or ["40"])[0]
            filters = (params.get("filter") or [""])[0]
            if terms:
                legacy_hash = hashlib.sha1(f"{terms}|{'r' if 'from-pub-date:' in filters else 'c'}|rows={rows}".encode("utf-8")).hexdigest()[:8]
                path = ROOT / ".research/raw" / f"crossref_disc_{slug}_{legacy_hash}.json"
                if path.is_file():
                    return path
    slug = re.sub(r"[^a-z0-9]+", "_", intent.lower()).strip("_")
    files = sorted((ROOT / ".research/raw").glob(f"crossref_disc_{slug}_*.json"))
    if len(files) == 1:
        return files[0]
    if len(files) > 1:
        raise RuntimeError(f"ambiguous raw files for {intent}: {[x.name for x in files]}")
    return None


def main():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))["queries"]
    judgments = json.loads(JUDGMENTS.read_text(encoding="utf-8"))["queries"]
    judgment_by_id = {q["query_id"]: q for q in judgments}
    calls = json.loads(CALLS.read_text(encoding="utf-8"))["calls"]
    baseline_path = BASELINE_MAIN
    if not baseline_path.is_file():
        raise RuntimeError(f"baseline snapshot is required to evaluate historical yield: {baseline_path}")
    baseline_papers = json.loads(baseline_path.read_text(encoding="utf-8"))["papers"]
    baseline_dois = {doi_norm(p.get("doi")) for p in baseline_papers if p.get("doi")}

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    accepted_after_baseline = set()
    accepted_by_query = {}
    for batch in manifest.get("batches", []):
        if not batch.get("batch", "").startswith("expand1000-"):
            continue
        for item in batch.get("items", []):
            d = doi_norm(item.get("doi"))
            if d and d not in baseline_dois:
                accepted_after_baseline.add(d)
                if item.get("decision") == "include" and item.get("relevance") == 2:
                    for query_id in item.get("source_query_ids", []):
                        accepted_by_query.setdefault(query_id, set()).add(d)


    verified = set()
    for call in calls:
        if call.get("kind") != "verify" or call.get("tool") != "crossref_doi" or call.get("status") != "ok":
            continue
        url = call.get("url", "")
        if "/works/" in url:
            verified.add(doi_norm(unquote(url.rsplit("/works/", 1)[1])))

    verified_accepted = accepted_after_baseline & verified
    provenanced_accepted = set().union(*accepted_by_query.values()) if accepted_by_query else set()
    output_queries = []
    pooled_metrics = []
    direction_metrics = {}
    total_query_verified_acceptance_hits = 0
    query_verified_new_dois = set()
    for q in plan:
        intent = q["intent"]
        raw_path = query_raw(intent, calls)
        if raw_path is None:
            output_queries.append({"query_id": intent, "direction": q["direction"], "query": q["query"],
                                   "status": "raw_response_missing"})
            continue
        response = json.loads(raw_path.read_text(encoding="utf-8"))["message"]
        items = response.get("items", [])
        raw_dois = [doi_norm(x.get("DOI")) for x in items if x.get("DOI")]
        unique_order = list(dict.fromkeys(raw_dois))
        query_verified_hits = [d for d in unique_order[:100] if d in verified_accepted]
        reviewed_query_hits = [d for d in accepted_by_query.get(intent, set()) if d in verified]
        total_query_verified_acceptance_hits += len(query_verified_hits)
        novel = [d for d in unique_order[:100] if d not in baseline_dois]
        verified_new_hits = [d for d in unique_order[:100] if d not in baseline_dois and d in verified]
        query_verified_new_dois.update(verified_new_hits)
        entry = {
            "query_id": intent,
            "direction": q["direction"],
            "query": q["query"],
            "raw_file": str(raw_path.relative_to(ROOT)),
            "rows": len(items),
            "unique_dois_top100": len(set(raw_dois[:100])),
            "new_to_baseline_dois_top100": len(novel),
            "doi_verified_new_to_baseline_top100": len(verified_new_hits),
            "accepted_verified_new_to_baseline_top100": len(query_verified_hits),
            "human_provenance_verified_acceptances": len(reviewed_query_hits),
        }
        if intent in judgment_by_id:
            jq = judgment_by_id[intent]
            expected = [doi_norm(x["doi"]) for x in jq["judged_top_k"]]
            actual = raw_dois[:len(expected)]
            if expected != actual:
                raise RuntimeError(f"judgments no longer match ranked raw response for {intent}")
            grades = [int(x["relevance"]) for x in jq["judged_top_k"]]
            metrics = ranking_metrics(grades, len(grades))
            entry["judged_metrics"] = metrics
            pooled_metrics.append(metrics)
            direction_metrics.setdefault(q["direction"], []).append(metrics)
        output_queries.append(entry)

    aggregate = {}
    for key in ("precision_at_k", "strict_precision_at_k", "ndcg_at_k"):
        vals = [m[key] for m in pooled_metrics if m.get(key) is not None]
        aggregate[f"macro_{key}"] = round(sum(vals) / len(vals), 4) if vals else None
    aggregate["judged_queries"] = len(pooled_metrics)
    aggregate["planned_queries"] = len(plan)
    aggregate["raw_queries_found"] = sum(1 for q in output_queries if q.get("raw_file"))
    aggregate["raw_queries_missing"] = sum(1 for q in output_queries if q.get("status") == "raw_response_missing")
    per_direction_metrics = {}
    for direction, values in direction_metrics.items():
        per_direction_metrics[direction] = {
            f"macro_{key}": round(sum(v[key] for v in values if v.get(key) is not None) /
                                   max(1, sum(1 for v in values if v.get(key) is not None)), 4)
            for key in ("precision_at_k", "strict_precision_at_k", "ndcg_at_k")
        }
        per_direction_metrics[direction]["judged_queries"] = len(values)
    aggregate["relevance_scale"] = "0=not relevant, 1=partial/adjacent, 2=directly in-scope; title/metadata-level judgments"
    aggregate["baseline_snapshot_main_total"] = len(baseline_papers)
    aggregate["manifest_new_acceptances"] = len(accepted_after_baseline)
    aggregate["doi_verified_manifest_new_acceptances"] = len(verified_accepted)
    aggregate["accepted_with_human_query_provenance"] = len(provenanced_accepted)
    aggregate["accepted_without_human_query_provenance"] = max(0, len(verified_accepted - provenanced_accepted))
    aggregate["verified_new_candidates_in_query_top100_unique"] = len(query_verified_new_dois)
    aggregate["verified_new_acceptance_query_hits_top100"] = total_query_verified_acceptance_hits
    aggregate["note"] = ("Precision/nDCG use a small judged top-k sample, macro-averaged by query; they do not estimate "
                         "exhaustive recall or scientific quality. Citation count is not used as relevance. "
                         "Legacy 1000-expansion records lack query provenance; result-set matches are retrospective, not causal attribution.")
    output = {"generated_at": __import__("datetime").datetime.now().astimezone().isoformat(timespec="seconds"),
              "aggregate": aggregate, "per_direction_metrics": per_direction_metrics, "queries": output_queries}
    OUT.write_text(json.dumps(output, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"output": str(OUT.relative_to(ROOT)), "aggregate": aggregate,
                      "query_count": len(output_queries)}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
