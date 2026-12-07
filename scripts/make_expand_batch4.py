"""Deprecated citation-ranked selector; use human-reviewed inputs instead.

Citation counts are not a relevance or quality gate. Prepare an explicit review
file and pass it through make_reviewed_batch.py.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 3:
    raise SystemExit("usage: make_expand_batch4.py reviewed-input.json output-batch.json")
raise SystemExit(subprocess.call([sys.executable, str(ROOT / "scripts/make_reviewed_batch.py"), sys.argv[1], sys.argv[2]]))
