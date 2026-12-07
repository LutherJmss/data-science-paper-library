"""Plan a future discovery budget from projected coverage gaps and observed yield.

This script is planning-only: it makes no network calls. It first computes the
number of *new recent papers* required under the moving-denominator rule, then
allocates a proposed query budget to the weakest directions. Historical
verified-unique yield is used only when query provenance exists; otherwise the
fallback is equal opportunity per required new paper, not citation popularity.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from coverage_metrics import analyze_coverage
from research_runtime import budget_caps, counters

ROOT = SCRIPT_DIR.parent


def allocate(weights, budget):
    keys = [k for k, v in weights.items() if v > 0]
    if budget <= 0 or not keys:
        return {k: 0 for k in weights}
    total = sum(weights[k] for k in keys)
    exact = {k: budget * weights[k] / total for k in keys}
    result = {k: int(exact[k]) for k in keys}
    left = budget - sum(result.values())
    order = sorted(keys, key=lambda k: (exact[k] - result[k], weights[k]), reverse=True)
    for k in order[:left]:
        result[k] += 1
    return {k: result.get(k, 0) for k in weights}


def main():
    target = json.loads((ROOT / ".research/coverage_target.json").read_text(encoding="utf-8"))
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
    metrics = analyze_coverage(papers, target)
    caps, used = budget_caps(ROOT), counters(root=ROOT)
    remaining = max(0, caps["discovery_total"] - used["discovery_total"])
    calls = json.loads((ROOT / ".research/call_history.json").read_text(encoding="utf-8"))["calls"]
    manifest = json.loads((ROOT / ".research/mainplus300_records_manifest.json").read_text(encoding="utf-8"))

    # Use only records whose query-level provenance is present and marked as
    # human-reviewed direct relevance. Old records without provenance are not
    # retroactively attributed to a query.
    accepted_by_query = defaultdict(set)
    direction_by_query = {}
    for batch in manifest.get("batches", []):
        for item in batch.get("items", []):
            if item.get("relevance") != 2 or item.get("decision") != "include":
                continue
            for qid in item.get("source_query_ids", []):
                accepted_by_query[qid].add((item.get("doi") or "").lower())
                direction_by_query[qid] = item.get("direction")
    yield_by_direction = defaultdict(list)
    for call in calls:
        for attr in call.get("attributions", []):
            qid = attr.get("query_id")
            direction = attr.get("direction") or direction_by_query.get(qid)
            if direction and accepted_by_query.get(qid):
                yield_by_direction[direction].append(len(accepted_by_query[qid]))

    gaps = {d: info["recent_additions_needed_if_added_to_this_direction"]
            for d, info in metrics["directions"].items()}
    active = {d: g for d, g in gaps.items() if g > 0}
    main_slots = max(0, int(target.get("target_main_total", 0)) - len(papers))
    if metrics["directions_complete"] == metrics["directions_total"]:
        proposed = {d: 0 for d in gaps}
        action = "coverage_complete"
    elif main_slots == 0:
        # New additions would violate the count target; first review direction
        # assignments or curate replacements rather than silently growing past it.
        proposed = {d: 0 for d in gaps}
        action = "manual_reclassification_or_replacement_needed_at_count_cap"
    elif remaining == 0:
        proposed = {d: 0 for d in gaps}
        action = "authorization_needed"
    else:
        # Weight by projected new recent papers needed, then correct for
        # observed verified-unique yield when that provenance exists.
        weights = {}
        for d, gap in active.items():
            yields = yield_by_direction.get(d, [])
            avg_yield = sum(yields) / len(yields) if yields else 0.0
            weights[d] = gap / avg_yield if avg_yield > 0 else float(gap)
        proposed = allocate(weights, min(remaining, main_slots))
        action = "run_gap_directed_discovery"
    result = {
        "main_total": len(papers),
        "target_main_total": int(target.get("target_main_total", 0)),
        "main_slots_remaining": main_slots,
        "action": action,
        "coverage_complete": metrics["directions_complete"] == metrics["directions_total"],
        "directions_complete": metrics["directions_complete"],
        "directions_total": metrics["directions_total"],
        "projected_recent_additions_needed_by_direction": gaps,
        "verified_unique_yield_samples_by_direction": {d: len(v) for d, v in yield_by_direction.items()},
        "proposed_query_budget_by_direction": proposed,
        "total_proposed_queries": sum(proposed.values()),
        "discovery_remaining": remaining,
        "note": "This is a local plan only. New network discovery requires authorization if the cap is exhausted. No allocation uses existing corpus share or citation counts.",
    }
    print(json.dumps(result, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())