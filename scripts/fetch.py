#!/usr/bin/env python3
"""One external verify/download request with log-sent -> fetch -> log-result.
Usage:
  python -I fetch.py --tool NAME --intent LABEL --url URL [--out rawname] [--bin] [--dest pdfs] [--maxsec 45] [--variant S]
Raw bodies saved under .research/raw/ (or project pdfs/ with --dest pdfs --bin).
Counts against verify_external budget (cap 1600).
"""
import json, sys, os, hashlib, urllib.request, urllib.error, ssl
from pathlib import Path
SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from research_runtime import finish_call, reserve_call

ROOT = SCRIPT_DIR.parent
LOG = ROOT / ".research" / "call_history.json"

def main():
    args = sys.argv[1:]
    get = lambda f, d=None: (args[args.index(f) + 1] if f in args else d)
    tool = get("--tool", "http")
    intent = get("--intent", "unspecified")
    url = get("--url")
    out = get("--out")
    variant = get("--variant")
    maxsec = int(get("--maxsec", "45"))
    binary = "--bin" in args
    dest = get("--dest", "raw")
    if not url:
        print("need --url")
        sys.exit(1)
    h = hashlib.sha1(url.encode("utf-8")).hexdigest()[:12]
    kind = "download" if binary else "verify"
    decision, cid, counts = reserve_call(kind, tool, intent, url, url=url, query=url,
                                         metadata={"variant": variant, "binary": binary}, root=ROOT)
    if decision == "reused":
        print(f"REFUSE_RESEND {cid} (identical request already has a terminal result)")
        sys.exit(2)
    if decision == "refused_unclosed":
        print(f"REFUSE_UNCLOSED {cid}")
        sys.exit(3)
    if decision == "refused_budget":
        print(f"REFUSE_BUDGET {counts}")
        sys.exit(4)

    status, http_code, note, nbytes = "fail", None, "", 0
    target = None
    try:
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-library-agent/1.0",
            "Accept": "*/*",
        })
        ctx = ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=maxsec, context=ctx) as r:
            http_code = r.status
            data = r.read()
        nbytes = len(data)
        if binary:
            target = ROOT / "pdfs" / (out or (h + ".bin"))
        else:
            target = ROOT / ".research" / "raw" / (out or (cid.replace(":", "_").replace("|", "_").replace("/", "_") + ".txt"))
        target.parent.mkdir(parents=True, exist_ok=True)
        if binary:
            target.write_bytes(data)
        else:
            target.write_bytes(data)
        status = "ok" if nbytes > 0 else "empty"
        note = f"HTTP {http_code}, {nbytes} bytes -> {target.name}"
    except urllib.error.HTTPError as e:
        status, note = "fail", f"HTTPError {e.code}"
    except (urllib.error.URLError, TimeoutError, ssl.SSLError, ConnectionError, OSError) as e:
        status = "timeout" if "timed out" in str(e).lower() else "fail"
        note = f"{type(e).__name__}: {str(e)[:160]}"
    except Exception as e:
        status, note = "fail", f"{type(e).__name__}: {str(e)[:160]}"

    counts = finish_call(cid, status, note, root=ROOT)
    print(f"DONE\t{cid}\t{status}\t{note}\t{json.dumps(counts, ensure_ascii=False)}")

if __name__ == "__main__":
    main()
