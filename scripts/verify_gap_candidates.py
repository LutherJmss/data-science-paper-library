"""Verify each curated gap candidate via Crossref works/{doi}, then report metadata.

Uses the existing crossref.py driver so every call is logged against the verify
budget. No discovery or Exa calls are made here.
"""
import hashlib
import html
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEL = ROOT / ".research" / "gap_selection.json"
DRIVER = ROOT / "scripts" / "crossref.py"

sel = json.loads(SEL.read_text(encoding="utf-8"))["items"]
ok = fail = 0
for it in sel:
    res = subprocess.run([sys.executable, "-X", "utf8", str(DRIVER), "doi",
                           "gap verify", it["doi"]], capture_output=True, text=True, encoding="utf-8")
    line = (res.stdout or res.stderr).strip().splitlines()[-1] if (res.stdout or res.stderr).strip() else ""
    if line.startswith("DONE") or line.startswith("SKIP_FINAL_EXISTS"):
        ok += 1
    else:
        fail += 1
    print(f"{it['doi']}\t{line[:110]}")
print(f"SUMMARY ok={ok} fail={fail} total={len(sel)}")