"""Compatibility entry point for the unified, idempotent state refresher."""
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from update_state_coverage import refresh_state

if __name__ == "__main__":
    print(json.dumps(refresh_state(), ensure_ascii=False, indent=1))
