"""Export CSV and BibTeX from authoritative data/papers.json."""
import csv, json, re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
data = json.loads((root / "data" / "papers.json").read_text(encoding="utf-8"))
papers = data["papers"]

cols = ["id", "title", "authors", "year", "venue", "language", "direction", "type", "genre", "doi", "url", "preprint_url", "pdf", "abstract_basis", "note_zh", "featured", "cites", "verified_via"]
with (root / "data" / "papers.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for p in papers:
        w.writerow([p["id"], p["title"], "; ".join(p["authors"]), p["year"], p["venue"], p["language"], p["direction"], p["type"], p["genre"], p.get("doi") or "", p.get("url") or "", p.get("preprint_url") or "", p.get("pdf") or "", p["abstract_basis"], p["note_zh"], "1" if p["featured"] else "0", p.get("cites") or "", p["verified_via"]])

def esc(s):
    return str(s).replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_")
def bibtype(p):
    if p["type"] == "会议论文": return "inproceedings"
    if p["type"] == "书籍": return "book"
    if p["type"] == "书籍章节": return "incollection"
    return "article"
lines = ["% Generated from data/papers.json; the JSON is the authoritative source.", ""]
for p in papers:
    fields = [f"  title = {{{esc(p['title'])}}}"]
    if p["authors"]: fields.append("  author = {" + " and ".join(esc(x) for x in p["authors"]) + "}")
    fields.append(f"  year = {{{p['year']}}}")
    if p["type"] == "会议论文": fields.append(f"  booktitle = {{{esc(p['venue'])}}}")
    elif p["type"] == "书籍": fields.append(f"  publisher = {{{esc(p['venue'])}}}")
    else: fields.append(f"  journal = {{{esc(p['venue'])}}}")
    if p.get("doi"): fields.append(f"  doi = {{{p['doi']}}}")
    if p.get("url"): fields.append(f"  url = {{{p['url']}}}")
    lines.append(f"@{bibtype(p)}{{{p['id']},\n" + ",\n".join(fields) + "\n}\n")
(root / "data" / "papers.bib").write_text("\n".join(lines), encoding="utf-8")
print(f"exported {len(papers)} records")
