"""Deprecated citation-ranked selector.

Citation count is retained as bibliographic metadata only. New candidate batches
must be created from explicit human relevance judgments with
scripts/make_reviewed_batch.py; use scripts/verify_expand_batch.py and
scripts/append_expand_batch.py for hard eligibility gates.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if len(sys.argv) != 3:
    raise SystemExit("usage: make_expand_batch3.py reviewed-input.json output-batch.json")
raise SystemExit(subprocess.call([sys.executable, str(ROOT / "scripts/make_reviewed_batch.py"), sys.argv[1], sys.argv[2]]))
