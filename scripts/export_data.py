"""Export CSV and BibTeX from authoritative data/papers.json."""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
from csv_export import CSV_COLUMNS, csv_row, load_direction_corrections

root = ROOT
data = json.loads((root / "data" / "papers.json").read_text(encoding="utf-8"))
papers = data["papers"]
corrections = load_direction_corrections(root)

with (root / "data" / "papers.csv").open("w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(CSV_COLUMNS)
    for p in papers:
        w.writerow(csv_row(p, corrections))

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
