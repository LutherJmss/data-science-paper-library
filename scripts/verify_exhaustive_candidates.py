import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import crossref  # noqa: E402

cand = json.loads((ROOT / ".research" / "mainplus300_exhaustive_candidates.json").read_text(encoding="utf-8"))
out = []
for item in cand["items"]:
    d = item["doi"].lower().strip()
    crossref.cmd_doi("主库+300 本地候选补充核验", d)
    raw = ROOT / ".research" / "raw" / ("crossref_doi_" + __import__("hashlib").sha1(d.encode()).hexdigest()[:10] + ".json")
    if not raw.is_file():
        out.append({"doi": d, "direction": item["direction"], "status": "no-raw"})
        continue
    m = json.loads(raw.read_text(encoding="utf-8"))["message"]
    year = None
    for fld in ("published-print", "published-online", "issued", "created"):
        dp = (m.get(fld) or {}).get("date-parts") or []
        if dp and dp[0] and dp[0][0]:
            year = dp[0][0]
            break
    out.append({"doi": d, "direction": item["direction"],
                "title": (m.get("title") or [""])[0], "year": year,
                "type": m.get("type"), "has_abstract": bool(m.get("abstract"))})
Path(ROOT / ".research" / "mainplus300_exhaustive_resolved.json").write_text(
    json.dumps({"items": out}, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))