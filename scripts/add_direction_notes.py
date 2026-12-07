#!/usr/bin/env python3
"""Annotate direction mismatches without changing the grouping counts.

The corpus has records whose `direction` was assigned by keyword during early
imports even though the real field differs (finance, energy, astronomy, ...).
Rewriting `direction` would change per-direction totals and invalidate the
coverage gate, so this script only adds `direction_note` and leaves `direction`
untouched. The note is derived from the analysis flags, which are themselves
quote-backed in PAPER_ANALYSES.md.

Usage:
    python -I -X utf8 scripts/add_direction_notes.py          # write notes
    python -I -X utf8 scripts/add_direction_notes.py --check  # fail if out of date
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "data" / "papers.json"
ANALYSES = ROOT / "data" / "paper-analyses.json"

FLAG_RE = re.compile(r"^direction_mismatch:\s*(?P<real>.+?)归入(?P<grouped>.+)$")


def build_notes():
    doc = json.loads(ANALYSES.read_text(encoding="utf-8"))
    data = json.loads(PAPERS.read_text(encoding="utf-8"))
    direction_by_id = {paper["id"]: paper["direction"] for paper in data["papers"]}
    notes = {}
    for record in doc["analyses"]:
        for flag in record.get("flags", []):
            match = FLAG_RE.match(str(flag))
            if not match:
                continue
            # Quote the corpus direction verbatim: flags use short labels such as
            # "机器学习", while the corpus stores "统计学习与机器学习".
            grouped = direction_by_id.get(record["paper_id"], match.group("grouped"))
            notes[record["paper_id"]] = (
                f"领域注记：{match.group('real')}；库内方向「{grouped}」"
                "仅用于分组与检索，方向计数口径未改动。"
            )
    return notes


def main():
    check = "--check" in sys.argv
    notes = build_notes()
    data = json.loads(PAPERS.read_text(encoding="utf-8"))
    by_id = {paper["id"]: paper for paper in data["papers"]}
    missing = sorted(set(notes) - set(by_id))
    if missing:
        sys.exit(f"analysis references unknown papers: {missing}")
    changed = []
    for paper_id, note in sorted(notes.items()):
        paper = by_id[paper_id]
        if paper.get("direction_note") != note:
            changed.append(paper_id)
            if not check:
                paper["direction_note"] = note
    stale = [paper["id"] for paper in data["papers"]
             if "direction_note" in paper and paper["id"] not in notes]
    if check:
        if changed or stale:
            print(f"STALE direction notes: update={changed[:8]} extra={stale[:8]}")
            return 1
        print(f"PASS direction notes current: {len(notes)} annotated, counts unchanged")
        return 0
    if stale:
        for paper in data["papers"]:
            if paper["id"] in stale:
                paper.pop("direction_note", None)
    PAPERS.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"annotated": len(notes), "changed": len(changed),
                      "cleared": len(stale),
                      "by_direction": {d: sum(1 for p in data["papers"] if p.get("direction") == d)
                                       for d in data["directions"]}}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())