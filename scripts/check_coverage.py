"""Measure direction-level recent coverage and prospective additions.

A direction counts as covered when BOTH the configured recent-share threshold
and absolute recent-paper floor are met. The snapshot gap is not the number of
new papers needed if the denominator grows; both are printed separately.
"""
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from coverage_metrics import analyze_coverage, release_gates

ROOT = SCRIPT_DIR.parent


def main():
    target = json.loads((ROOT / ".research/coverage_target.json").read_text(encoding="utf-8"))
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
    try:
        result = analyze_coverage(papers, target)
    except ValueError as exc:
        print(f"FAIL coverage input: {exc}")
        return 2

    print(f"{'direction':<16}{'total':>7}{'recent':>8}{'need':>7}{'snapGap':>9}{'addRecent':>11}  status")
    for direction in target["directions"]:
        d = result["directions"][direction]
        print(f"{direction:<16}{d['total']:>7}{d['recent']:>8}{d['threshold']:>7}"
              f"{d['snapshot_gap']:>9}{d['recent_additions_needed_if_added_to_this_direction']:>11}  "
              f"{'OK' if d['complete'] else 'INCOMPLETE'}")
    print(f"total papers={result['total_records']} recent={result['total_recent']} "
          f"weighted_recent={result['weighted_recent_rate']:.1%} "
          f"macro_recent={result['macro_recent_rate']:.1%} "
          f"minimum_direction_recent={result['minimum_direction_recent_rate']:.1%} "
          f"directions_complete={result['directions_complete']}/{result['directions_total']} "
          f"snapshot_gap={result['snapshot_gap_total']} "
          f"recent_additions_needed_if_each_direction_filled_independently="
          f"{result['minimum_recent_additions_to_complete_each_direction']}")
    gates = release_gates(len(papers), target, result)
    print(f"count_target={gates['count_target']} count_met={gates['count_met']} "
          f"coverage_met={gates['coverage_met']} release_complete={gates['complete']}")
    if not gates["coverage_met"]:
        incomplete = [f"{d}(-{v['snapshot_gap']})" for d, v in result["directions"].items() if not v["complete"]]
        print("INCOMPLETE directions:", ", ".join(incomplete))
    if not gates["count_met"]:
        print(f"COUNT INCOMPLETE: have {len(papers)}, need {gates['count_target']}")
    if not gates["complete"]:
        return 1
    print("PASS release gates: target count and all directions meet coverage")
    return 0


if __name__ == "__main__":
    sys.exit(main())
