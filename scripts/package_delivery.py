import hashlib, json, zipfile, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ZIP = ROOT / "dist" / "data-science-paper-library.zip"
FILES = [
    "index.html",
    "featured.html",
    "analyses.html",
    "library.html",
    "deep-reads.html",
    "career-topic.html",
    "ai-supplement.html",
    "math-supplement.html",
    "math-modeling.html",
    "cybersecurity.html",
    "about.html",
    "css/style.css",
    "js/app.js",
    "data/papers.json",
    "data/offline-data.js",
    "data/papers.csv",
    "data/papers.bib",
    "data/deep-reads.json",
    "data/career-topic.json",
    "data/ai-supplement.json",
    "data/math-supplement.json",
    "data/math-modeling-papers.json",
    "data/cybersecurity-papers.json",
    "pdfs/seaborn_joss.pdf",
    "README.md",
    "SEARCH_REPORT.md",
    "REVIEW.md",
    "TOPIC_COMPARISON.md",
    "AI_SEARCH_SUPPLEMENT.md",
    "CYBERSECURITY_ANALYSIS.md",
    "PAPER_ANALYSES.md",
]

ZIP.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for rel in FILES:
        p = ROOT / rel
        if not p.is_file():
            sys.exit(f"missing input: {rel}")
        z.write(p, rel)

with zipfile.ZipFile(ZIP) as z:
    bad = z.testzip()
    if bad:
        sys.exit(f"corrupt entry: {bad}")
    names = z.namelist()

sha = hashlib.sha256(ZIP.read_bytes()).hexdigest()
size = ZIP.stat().st_size
SUMS = ZIP.parent / "SHA256SUMS"
SUMS.write_bytes(f"{sha}  {ZIP.name}\n".encode("utf-8"))
print(json.dumps({"entries": len(names), "size_bytes": size, "sha256": sha, "checksums": str(SUMS.relative_to(ROOT)), "names": names}, ensure_ascii=False, indent=1))