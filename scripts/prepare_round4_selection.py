"""Build the round-4 selection file from Crossref raw evidence.

Each DOI below was verified with `python scripts/crossref.py doi ...`, so the
titles/venues come from .research/raw/crossref_doi_<sha1>.json rather than from
the candidate pool. Direction assignment is manual scope review, not the pool
label (pool labels were badly noisy, e.g. NAR biomedical database updates were
tagged as "数据库与湖仓").
"""
import hashlib, html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIRS = {
    "统计学习与机器学习": [
        "10.1007/s11263-021-01453-z",
        "10.1016/j.aiopen.2022.10.001",
        "10.1007/s10994-021-05946-3",
        "10.1007/s12559-023-10179-8",
        "10.1016/j.inffus.2023.101805",
        "10.1007/s11704-024-40231-1",
        "10.1109/tnnls.2022.3207346",
        "10.1109/tnnls.2022.3229161",
        "10.1145/3695988",
        "10.1016/j.hcc.2024.100211",
        "10.1109/cvpr52729.2023.00721",
        "10.1109/cvpr52688.2022.01167",
        "10.1109/cvpr52729.2023.01548",
        "10.1109/cvpr52688.2022.01166",
        "10.1109/cvpr52688.2022.01069",
        "10.1109/cvpr52733.2024.00987",
        "10.1007/s11263-021-01513-4",
        "10.1109/iccv48922.2021.00175",
        "10.1109/cvpr52733.2024.00913",
        "10.1109/cvpr52733.2024.02060",
        "10.1145/3603618",
        "10.1145/3491209",
        "10.1109/tpami.2020.2992393",
        "10.1007/s10462-024-10721-6",
    ],
    "数据挖掘": [
        "10.1002/widm.1424",
        "10.1007/s10618-022-00831-6",
    ],
}

items = []
for direction, dois in DIRS.items():
    for doi in dois:
        raw = ROOT / ".research" / "raw" / ("crossref_doi_" + hashlib.sha1(doi.encode()).hexdigest()[:10] + ".json")
        msg = json.loads(raw.read_text(encoding="utf-8"))["message"]
        title = html.unescape((msg.get("title") or [""])[0])
        year = None
        for fld in ("published-print", "published-online", "issued"):
            dp = (msg.get(fld) or {}).get("date-parts") or []
            if dp and dp[0] and dp[0][0]:
                year = dp[0][0]
                break
        if not year or not (2021 <= year <= 2026):
            raise SystemExit(f"recency window violation: {doi} {year}")
        items.append({"direction": direction, "doi": doi, "title": title, "recent": True, "year": year})

out = ROOT / ".research" / "mainplus300_round4_selection.json"
out.write_text(json.dumps({"note": "Round 4: local-cache candidates only (no new discovery). Every DOI re-verified against Crossref works/{doi}; direction assigned by manual scope review.", "items": items}, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"selection": str(out), "items": len(items), "years": sorted({i["year"] for i in items})}, ensure_ascii=False))