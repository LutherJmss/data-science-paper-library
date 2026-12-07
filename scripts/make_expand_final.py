"""Deprecated citation-ranked final selector; use human-reviewed inputs instead.

This legacy script used citation-count floors/sorting and proportional candidate
availability, which are not valid relevance criteria. New runs must use an
explicit reviewed decision file via make_reviewed_batch.py.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 3:
    raise SystemExit("usage: make_expand_final.py reviewed-input.json output-batch.json")
raise SystemExit(subprocess.call([sys.executable, str(ROOT / "scripts/make_reviewed_batch.py"), sys.argv[1], sys.argv[2]]))
