"""Idempotently refresh live state from corpus, coverage target and call ledger.

Historical blockers stay in dated target/budget history; this updater never
copies them into the current coverage status.
"""
import json
import sys
from datetime import date
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from coverage_metrics import analyze_coverage, release_gates
from research_runtime import budget_caps, counters

ROOT = SCRIPT_DIR.parent
STATE = ROOT / ".research" / "state.json"


def refresh_state():
    state = json.loads(STATE.read_text(encoding="utf-8"))
    target = json.loads((ROOT / ".research/coverage_target.json").read_text(encoding="utf-8"))
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
    math = json.loads((ROOT / "data/math-modeling-papers.json").read_text(encoding="utf-8"))["papers"]
    cyber = json.loads((ROOT / "data/cybersecurity-papers.json").read_text(encoding="utf-8"))["papers"]
    canon = json.loads((ROOT / ".research/canonical_identity_index.json").read_text(encoding="utf-8"))["records"]
    metrics = analyze_coverage(papers, target)
    gates = release_gates(len(papers), target, metrics)
    caps, used = budget_caps(ROOT), counters(root=ROOT)
    count_target = gates["count_target"]
    count_met = gates["count_met"]
    coverage_met = gates["coverage_met"]
    complete = gates["complete"]
    stamp = date.today().isoformat()

    state["date"] = stamp
    # Keep dated history for audit, but ensure none of it is presented as a live
    # blocker/status. The single CURRENT_COVERAGE record is replaced below.
    historical = []
    for note in state.get("notes", []):
        if note.startswith("CURRENT_COVERAGE:"):
            continue
        if note.startswith("HISTORICAL:"):
            historical.append(note)
        else:
            historical.append("HISTORICAL: " + note)
    state["notes"] = historical
    state["coverage"] = {
        "target_file": ".research/coverage_target.json",
        "target_main_total": count_target,
        "rule": target["rule"],
        "recent_years": target["recent_years"],
        "min_recent_fraction": target.get("min_recent_fraction"),
        "min_recent_ratio": target.get("min_recent_ratio"),
        "min_recent_absolute": target["min_recent_absolute"],
        "main_total": len(papers),
        "count_target_met": count_met,
        "directions_complete": metrics["directions_complete"],
        "directions_total": metrics["directions_total"],
        "recent_snapshot_gap_total": metrics["snapshot_gap_total"],
        "recent_additions_needed_if_each_direction_filled_independently": metrics["minimum_recent_additions_to_complete_each_direction"],
        "weighted_recent_rate": round(metrics["weighted_recent_rate"], 4),
        "macro_recent_rate": round(metrics["macro_recent_rate"], 4),
        "minimum_direction_recent_rate": round(metrics["minimum_direction_recent_rate"], 4),
        "per_direction": metrics["directions"],
        "status": "complete" if complete else "incomplete",
        "checker": "python -X utf8 scripts/check_coverage.py",
        "updated_at": stamp,
    }
    state["budget_final"].update({
        "discovery_used": used["discovery_total"], "discovery_cap": caps["discovery_total"],
        "verify_used": used["verify_external"], "verify_cap": caps["verify_external"],
        "exa_used": used["exa_search"], "exa_cap": caps["exa_search"],
        "notes": (f"Current corpus {len(papers)} papers; coverage {metrics['directions_complete']}/"
                  f"{metrics['directions_total']}; discovery {used['discovery_total']}/{caps['discovery_total']}; "
                  f"verification {used['verify_external']}/{caps['verify_external']}; no new Exa."),
    })
    state["budget_remaining"] = {key: max(0, caps[key] - used[key]) for key in caps}
    state["stage"] = (f"expanded-{len(papers)}-coverage-{metrics['directions_complete']}-of-"
                       f"{metrics['directions_total']}-directions-complete" if complete else
                       f"coverage-incomplete-{metrics['directions_complete']}-of-{metrics['directions_total']}")
    state["stages"]["direction_coverage"] = (
        f"{metrics['directions_complete']}_of_{metrics['directions_total']}_directions_complete_"
        f"snapshot_gap_{metrics['snapshot_gap_total']}"
    )
    state["stages"]["expand_1000"] = "completed_1000_papers_all_directions_covered" if complete else "in_progress"
    state["stages"]["main_plus300"] = "superseded_by_direction_coverage"
    if "main_expansion_300" in state:
        state["main_expansion_300"]["status"] = "superseded_by_direction_coverage"
        state["main_expansion_300"]["superseded_by"] = ".research/coverage_target.json"
    state["delivery"]["counts"] = {"main": len(papers), "math_modeling": len(math),
                                    "cybersecurity": len(cyber), "canonical": len(canon)}
    state["delivery"]["canonical_identities"] = len(canon)
    state["delivery"]["main_plus300"] = (
        f"superseded: current main={len(papers)}, coverage={metrics['directions_complete']}/"
        f"{metrics['directions_total']}, recent snapshot gap={metrics['snapshot_gap_total']}"
    )
    state["notes"] = [n for n in state.get("notes", []) if not n.startswith("CURRENT_COVERAGE:")]
    state["notes"].append(
        f"CURRENT_COVERAGE: {len(papers)} papers, {metrics['directions_complete']}/"
        f"{metrics['directions_total']} directions complete, recent snapshot gap {metrics['snapshot_gap_total']}; "
        f"discovery {used['discovery_total']}/{caps['discovery_total']}, verify {used['verify_external']}/{caps['verify_external']}."
    )
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"main": len(papers), "directions_complete": metrics["directions_complete"],
            "directions_total": metrics["directions_total"], "snapshot_gap": metrics["snapshot_gap_total"],
            "count_target_met": count_met, "complete": complete, "used": used, "caps": caps,
            "weighted_recent_rate": metrics["weighted_recent_rate"],
            "macro_recent_rate": metrics["macro_recent_rate"],
            "minimum_direction_recent_rate": metrics["minimum_direction_recent_rate"]}


if __name__ == "__main__":
    print(json.dumps(refresh_state(), ensure_ascii=False, indent=1))
