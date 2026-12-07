#!/usr/bin/env python3
"""Build a cross-corpus canonical identity index for main and topic records."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def doi_norm(v):
    return (v or "").strip().lower().replace("https://doi.org/", "") or None

def title_norm(v):
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", (v or "").lower())

def first_norm(a):
    return title_norm((a or [""])[0].split(",")[0])

def main():
    corpora = [
        ("main", ROOT / "data/papers.json", "papers", "main_id"),
        ("math-modeling", ROOT / "data/math-modeling-papers.json", "papers", "math_modeling_ids"),
        ("cybersecurity", ROOT / "data/cybersecurity-papers.json", "papers", "cybersecurity_ids"),
    ]
    index = {}
    by_title_author = {}
    for topic, path, list_key, id_field in corpora:
        data = json.loads(path.read_text(encoding="utf-8"))
        for item in data[list_key]:
            d = doi_norm(item.get("doi"))
            tk = title_norm(item.get("title"))
            ak = first_norm(item.get("authors"))
            doi_key = "doi:" + d if d else None
            title_author_key = "title:" + tk + "|author:" + ak
            key = doi_key if doi_key in index else by_title_author.get(title_author_key, doi_key or title_author_key)
            rec = index.setdefault(key, {
                "canonical_key": key, "doi": d, "doi_aliases": ([d] if d else []), "title_key": tk,
                "main_id": None, "math_modeling_ids": [], "cybersecurity_ids": [],
                "topics": [], "verification_sources": [],
            })
            if rec["title_key"] and tk and rec["title_key"] != tk:
                raise ValueError(f"DOI maps to conflicting titles: {key}")
            if d and d not in rec.setdefault("doi_aliases", []): rec["doi_aliases"].append(d)
            if not rec["title_key"]: rec["title_key"] = tk
            by_title_author.setdefault(title_author_key, key)
            if topic == "main":
                if rec["main_id"] and rec["main_id"] != item["id"]:
                    raise ValueError(f"canonical DOI maps to multiple main IDs: {key}")
                rec["main_id"] = item["id"]
            else:
                rec[id_field].append(item["id"])
            if topic not in rec["topics"]: rec["topics"].append(topic)
            source = item.get("verified_via")
            if source and source not in rec["verification_sources"]: rec["verification_sources"].append(source)
    out = {"schemaVersion": 1, "generatedAt": "2026-11-25", "recordCount": len(index), "records": list(index.values())}
    target = ROOT / ".research/canonical_identity_index.json"
    target.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("canonical identities:", len(index))

if __name__ == "__main__": main()
