#!/usr/bin/env python3
"""Build the isolated innovation site data from existing repository research."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "innovation"
OUTPUT_JSON = SITE / "data" / "innovation-data.json"
OUTPUT_JS = SITE / "data" / "innovation-data.js"

SCRIPT_DIR = ROOT / "scripts"
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
from paper_analysis import is_template_record

PAPER_ID_RE = re.compile(r"\b(?:ML|DM|DE|DC|SP|DB|VA|AP|MM|NS)-\d{3}\b")
OPPORTUNITY_RE = re.compile(r"^## 机会 (\d+)｜(.+)$")
OPPORTUNITY_FIELDS = ("命题", "证据与缺口", "最小实验", "证伪条件", "判定边界", "投入前提", "当前摘要依据")
FIELD_RE = re.compile(r"^- \*\*(" + "|".join(OPPORTUNITY_FIELDS) + r")\*\*：(.*)$")
PRIORITY_RE = re.compile(r"^\|\s*(\d+)\s*\|\s*机会\s*(\d+)\s")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def split_section(text, heading):
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if line.startswith(heading)), None)
    if start is None:
        raise ValueError(f"missing source section: {heading}")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return lines[start + 1:end]


def clean_markdown_line(line):
    value = line.strip()
    value = re.sub(r"^[-*]\s+", "", value)
    value = value.replace("**", "").replace("`", "")
    return value.strip()


def without_fenced_blocks(lines):
    inside = False
    result = []
    for line in lines:
        if line.strip().startswith("```"):
            inside = not inside
            continue
        if not inside:
            result.append(line)
    return result


def build_opportunities(brief_text, papers_by_id):
    lines = brief_text.splitlines()
    candidates = []
    current = None
    for line in lines:
        match = OPPORTUNITY_RE.match(line)
        if match:
            if current:
                candidates.append(current)
            current = {
                "number": int(match.group(1)),
                "title": match.group(2).strip(),
                "status": "摘要级候选 · 待全文及库外相关工作核查",
                "fields": {},
            }
            continue
        if current is not None:
            if line.startswith("## "):
                candidates.append(current)
                current = None
                continue
            field_match = FIELD_RE.match(line.strip())
            if field_match:
                field, value = field_match.groups()
                if field in current["fields"]:
                    raise ValueError(f"opportunity {current['number']} has duplicate field: {field}")
                if not value.strip():
                    raise ValueError(f"opportunity {current['number']} has empty field: {field}")
                current["fields"][field] = value.strip()
    if current:
        candidates.append(current)

    numbers = [candidate["number"] for candidate in candidates]
    if len(set(numbers)) != len(numbers):
        raise ValueError("duplicate opportunity number")
    if sorted(numbers) != list(range(1, len(candidates) + 1)):
        raise ValueError("opportunity numbers must be consecutive from 1")
    priorities = {}
    ranks = set()
    for line in split_section(brief_text, "## 优先级排序"):
        match = PRIORITY_RE.match(line)
        if match:
            rank, number = map(int, match.groups())
            if number not in numbers:
                raise ValueError(f"review order references unknown opportunity {number}")
            if number in priorities:
                raise ValueError(f"duplicate review order for opportunity {number}")
            if rank in ranks:
                raise ValueError(f"duplicate review rank {rank}")
            priorities[number] = rank
            ranks.add(rank)
    missing_priorities = set(numbers) - set(priorities)
    if missing_priorities:
        raise ValueError(f"missing review order for opportunities: {sorted(missing_priorities)}")
    if ranks != set(range(1, len(candidates) + 1)):
        raise ValueError("review ranks must be consecutive from 1 to the candidate count")

    for candidate in candidates:
        missing = set(OPPORTUNITY_FIELDS) - set(candidate["fields"])
        if missing:
            raise ValueError(f"opportunity {candidate['number']} is missing fields: {sorted(missing)}")
        candidate["review_priority"] = priorities[candidate["number"]]
        references = []
        for paper_id in sorted(set(PAPER_ID_RE.findall(" ".join(candidate["fields"].values())))):
            paper = papers_by_id.get(paper_id)
            if paper is None:
                raise ValueError(f"opportunity {candidate['number']} references unknown paper {paper_id}")
            references.append({
                "paper_id": paper_id,
                "title": paper.get("title", ""),
                "year": paper.get("year"),
                "doi": paper.get("doi") or "",
                "url": paper.get("url") or ("https://doi.org/" + paper["doi"] if paper.get("doi") else ""),
            })
        candidate["references"] = references
    return candidates


def build_pilot():
    source_rel = "research/lqo-gate/README.md"
    text = (ROOT / source_rel).read_text(encoding="utf-8")
    results = [clean_markdown_line(line) for line in without_fenced_blocks(split_section(text, "## 第六轮：逐查询决策价值诊断（2026-12-06）"))]
    validity = [clean_markdown_line(line) for line in without_fenced_blocks(split_section(text, "## 效度威胁"))]
    return {
        "title": "SQL-only 回退门控：逐查询决策价值诊断",
        "status": "已完成小规模试点 · 不代表跨引擎或真实生产负载验证",
        "source": source_rel,
        "evidence_level": "本地实验记录（22 条测试查询、SF0.02 训练 / SF0.05 测试）",
        "results": [line for line in results if line],
        "limitations": [line for line in validity if line],
    }


def build(check=False):
    analyses_doc = read_json(ROOT / "data" / "paper-analyses.json")
    papers_doc = read_json(ROOT / "data" / "papers.json")
    corrections = read_json(ROOT / "data" / "direction-corrections.json").get("records", {})
    papers_by_id = {paper["id"]: paper for paper in papers_doc["papers"]}
    analyses = analyses_doc["analyses"]
    records = []
    for analysis in analyses:
        if is_template_record(analysis):
            continue
        paper = papers_by_id.get(analysis["paper_id"])
        if paper is None:
            raise ValueError(f"analysis points to unknown paper {analysis['paper_id']}")
        correction = corrections.get(analysis["paper_id"], {})
        records.append({
            "paper_id": analysis["paper_id"],
            "title": paper["title"],
            "authors": paper.get("authors") or [],
            "year": paper.get("year"),
            "venue": paper.get("venue", ""),
            "direction": paper.get("direction", analysis.get("direction", "")),
            "effective_domain": correction.get("effective_domain") or paper.get("direction", ""),
            "direction_note": paper.get("direction_note", ""),
            "genre": paper.get("genre", ""),
            "doi": paper.get("doi") or "",
            "url": paper.get("url") or ("https://doi.org/" + paper["doi"] if paper.get("doi") else ""),
            "problem": analysis.get("problem", ""),
            "features": analysis.get("features") or [],
            "innovation": analysis.get("innovation") or [],
            "limitations": analysis.get("limitations", ""),
            "evidence_strength": analysis.get("evidence_strength", ""),
            "flags": analysis.get("flags") or [],
            "quote": analysis.get("quote", ""),
            "evidence_status": "摘要级分析 · 引文可追溯；论点仍需全文核查",
        })

    brief = (ROOT / "INNOVATION_BRIEF.md").read_text(encoding="utf-8")
    data = {
        "meta": {
            "title": "创新点研究站",
            "source": "data/paper-analyses.json",
            "analyses_total": len(analyses),
            "template_excluded": len(analyses) - len(records),
            "records_count": len(records),
            "direction_corrections": len(corrections),
            "evidence_boundary": "仅展示本仓库已分析的摘要级记录。摘要引文可追溯不等于分析推论充分、全文核验、独立复现或新颖性成立。",
        },
        "records": records,
        "opportunities": build_opportunities(brief, papers_by_id),
        "pilot": build_pilot(),
        "directions": sorted({record["effective_domain"] for record in records}),
        "years": sorted({record["year"] for record in records if record["year"] is not None}, reverse=True),
    }
    if len(records) != 735:
        raise ValueError(f"expected 735 non-template innovation analyses, found {len(records)}")
    if len(data["opportunities"]) != 12:
        raise ValueError(f"expected 12 already documented candidate questions, found {len(data['opportunities'])}")
    json_text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    payload = payload.replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    header = "/* Generated by innovation/build_data.py from existing researched records. */\n"
    js_text = header + "window.__INNOVATION_DATA__ = " + payload + ";\n"
    if check:
        stale = [path for path, expected in ((OUTPUT_JSON, json_text), (OUTPUT_JS, js_text))
                 if not path.is_file() or path.read_text(encoding="utf-8") != expected]
        if stale:
            print("STALE innovation data: " + ", ".join(path.relative_to(ROOT).as_posix() for path in stale))
            return 1
    else:
        SITE.joinpath("data").mkdir(parents=True, exist_ok=True)
        OUTPUT_JSON.write_text(json_text, encoding="utf-8")
        OUTPUT_JS.write_text(js_text, encoding="utf-8")
    print(json.dumps({"out": str(OUTPUT_JSON.relative_to(ROOT)), "records": len(records),
                      "opportunities": len(data["opportunities"]), "templates_excluded": data["meta"]["template_excluded"],
                      "directions": len(data["directions"]), "pilot_result_lines": len(data["pilot"]["results"])}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(build(check="--check" in sys.argv))
