"""Shared exact coverage metrics and forward planning calculations."""


def ceil_div(numerator, denominator):
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    return -(-numerator // denominator)


def analyze_coverage(papers, target):
    directions = target["directions"]
    if len(directions) != len(set(directions)):
        raise ValueError("coverage_target directions contains duplicates")
    lo, hi = map(int, target["recent_years"])
    ratio = target.get("min_recent_ratio")
    if ratio:
        p, q = int(ratio["numerator"]), int(ratio["denominator"])
    else:
        from fractions import Fraction
        f = Fraction(str(target["min_recent_fraction"]))
        p, q = f.numerator, f.denominator
    floor = int(target["min_recent_absolute"])
    if not (0 < p < q):
        raise ValueError("min_recent_ratio must satisfy 0 < numerator < denominator")

    counts = {d: {"total": 0, "recent": 0} for d in directions}
    unknown = []
    for paper in papers:
        direction = paper.get("direction")
        if direction not in counts:
            unknown.append((paper.get("id"), direction))
            continue
        counts[direction]["total"] += 1
        year = paper.get("year")
        if year is None:
            continue
        try:
            year = int(year)
        except (TypeError, ValueError):
            raise ValueError(f"invalid publication year for {paper.get('id')}: {year!r}")
        if lo <= year <= hi:
            counts[direction]["recent"] += 1
    if unknown:
        raise ValueError(f"records have unknown/missing directions: {unknown[:12]} (total {len(unknown)})")

    per_direction = {}
    for direction in directions:
        total = counts[direction]["total"]
        recent = counts[direction]["recent"]
        threshold = max(floor, ceil_div(p * total, q))
        snapshot_gap = max(0, threshold - recent)
        # If x new records are recent and added to the same direction:
        # q(R+x) >= p(N+x), hence (q-p)x >= pN-qR.
        ratio_additions = ceil_div(p * total - q * recent, q - p)
        projected_additions = max(0, floor - recent, ratio_additions)
        per_direction[direction] = {
            "total": total,
            "recent": recent,
            "older_or_undated": total - recent,
            "recent_rate": recent / total if total else 0.0,
            "threshold": threshold,
            "snapshot_gap": snapshot_gap,
            "recent_additions_needed_if_added_to_this_direction": projected_additions,
            "complete": snapshot_gap == 0,
        }

    total_records = sum(x["total"] for x in per_direction.values())
    total_recent = sum(x["recent"] for x in per_direction.values())
    rates = [x["recent_rate"] for x in per_direction.values() if x["total"]]
    complete = sum(1 for x in per_direction.values() if x["complete"])
    gaps = [x["snapshot_gap"] for x in per_direction.values()]
    return {
        "directions": per_direction,
        "total_records": total_records,
        "total_recent": total_recent,
        "weighted_recent_rate": total_recent / total_records if total_records else 0.0,
        "macro_recent_rate": sum(rates) / len(rates) if rates else 0.0,
        "minimum_direction_recent_rate": min(rates) if rates else 0.0,
        "directions_complete": complete,
        "directions_total": len(directions),
        "snapshot_gap_total": sum(gaps),
        "minimum_recent_additions_to_complete_each_direction": sum(
            x["recent_additions_needed_if_added_to_this_direction"] for x in per_direction.values()),
    }


def release_gates(main_total, target, analysis):
    """Return count and direction-coverage gates separately and together."""
    target_total = int(target.get("target_main_total", 0))
    count_met = main_total >= target_total
    coverage_met = analysis["directions_complete"] == analysis["directions_total"]
    return {"count_target": target_total, "count_met": count_met,
            "coverage_met": coverage_met, "complete": count_met and coverage_met}
