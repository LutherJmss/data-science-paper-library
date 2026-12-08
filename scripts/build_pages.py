#!/usr/bin/env python3
"""Generate the site's HTML pages from shared chrome and per-section fragments.

Every board is its own page. Header, footer, nav and script order live in
site/base.html, so they cannot drift between pages. Counts quoted in page prose
are tokens filled from data/*.json and the coverage target, so they cannot go
stale either.

Usage:
    python -I -X utf8 scripts/build_pages.py          # write pages
    python -I -X utf8 scripts/build_pages.py --check  # fail if any page is stale
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
from coverage_metrics import analyze_coverage
from paper_analysis import is_template_record

ROOT = SCRIPT_DIR.parent
SITE = ROOT / "site"
BASE = SITE / "base.html"

# Page bodies, in nav order. index.html is the landing page and is reached via
# the brand; it is intentionally not a nav item.
PAGES = [
    {"file": "index.html", "body": "index.html", "nav": None,
     "title": "数据科学与大数据技术论文库",
     "description": "1000 篇经来源核验的中英文数据科学与大数据论文，覆盖 8 个方向；另含数学建模与网络安全独立专题。"},
    {"file": "featured.html", "body": "featured.html", "nav": "重点论文",
     "title": "重点论文 · 数据科学与大数据技术论文库",
     "description": "按方向与主题相关性精选的重点论文，含研究问题、主要贡献与适合谁读。"},
    {"file": "analyses.html", "body": "analyses.html", "nav": "深度分析",
     "title": "论文深度分析 · 数据科学与大数据技术论文库",
     "description": "897 篇可获取摘要论文的逐篇特征与创新点，附可在原始摘要中核对的引文。"},
    {"file": "library.html", "body": "library.html", "nav": "论文库",
     "title": "论文库 · 数据科学与大数据技术论文库",
     "description": "按题名、作者、DOI 搜索，可按方向、年份、语言与文献类型筛选。"},
    {"file": "deep-reads.html", "body": "deep-reads.html", "nav": "重点论文深读",
     "title": "重点论文深读 · 数据科学与大数据技术论文库",
     "description": "全文级深读卡：研究问题、方法、数据、基线、指标、局限与最小复现任务。"},
    {"file": "career-topic.html", "body": "career-topic.html", "nav": "职业推荐专题",
     "title": "岗位技能画像与职业推荐 · 数据科学与大数据技术论文库",
     "description": "技能抽取、岗位匹配与推荐排序的本科选题候选；仅比较已核验主库论文。"},
    {"file": "ai-supplement.html", "body": "ai-supplement.html", "nav": "AI 方向补充",
     "title": "AI 方向补充 · 数据科学与大数据技术论文库",
     "description": "按 14 个主题分组的已核验主库论文交叉视图，另列待核验缓存线索。"},
    {"file": "math-supplement.html", "body": "math-supplement.html", "nav": "数学方向补充",
     "title": "数学方向补充 · 数据科学与大数据技术论文库",
     "description": "统计、优化、数值计算、图论与信息论工具论文的交叉视图，不增加主库收录数。"},
    {"file": "math-modeling.html", "body": "math-modeling.html", "nav": "数学建模重点",
     "title": "数学建模重点专题 · 数据科学与大数据技术论文库",
     "description": "数学建模独立专题：模型方法论文与国赛官方展示案例，含方法与证据说明。"},
    {"file": "cybersecurity.html", "body": "cybersecurity.html", "nav": "网络安全重点",
     "title": "网络安全重点专题 · 数据科学与大数据技术论文库",
     "description": "防御性安全研究独立专题：密码学、入侵检测、隐私保护、区块链与安全机器学习。"},
    {"file": "about.html", "body": "about.html", "nav": "数据与说明",
     "title": "数据与说明 · 数据科学与大数据技术论文库",
     "description": "数据源、核验方式、开放全文许可与当前方向覆盖状态。"},
]

# Bump when page content changes; kept constant so rebuilds are deterministic.
SITE_UPDATED = "2026-12-08"

NAV_CLASSES = {"math-modeling.html": "nav-math-modeling", "cybersecurity.html": "nav-cybersecurity"}


def load_tokens():
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
    math = json.loads((ROOT / "data/math-modeling-papers.json").read_text(encoding="utf-8"))["papers"]
    cyber = json.loads((ROOT / "data/cybersecurity-papers.json").read_text(encoding="utf-8"))["papers"]
    target = json.loads((ROOT / ".research/coverage_target.json").read_text(encoding="utf-8"))
    metrics = analyze_coverage(papers, target)
    math_overlap = sum(1 for p in math if p.get("paper_id"))
    cyber_overlap = sum(1 for p in cyber if p.get("paper_id"))
    rows = []
    for direction in target["directions"]:
        d = metrics["directions"][direction]
        status = "达标" if d["complete"] else "未达标"
        rows.append(
            f"          <tr><td>{direction}</td><td>{d['total']}</td><td>{d['recent']}</td>"
            f"<td>≥ {d['threshold']}</td><td>{status}</td></tr>"
        )
    analysis_records = json.loads((ROOT / "data/paper-analyses.json").read_text(encoding="utf-8"))["analyses"]
    usable_analyses = [record for record in analysis_records if not is_template_record(record)]
    all_strength = Counter(record["evidence_strength"] for record in analysis_records)
    usable_strength = Counter(record["evidence_strength"] for record in usable_analyses)
    strength_labels = (("high", "高"), ("medium", "中"), ("low", "低"))
    format_strength = lambda counts: " / ".join(f"{label} {counts.get(key, 0)}" for key, label in strength_labels)
    return {
        "MAIN_COUNT": len(papers),
        "MATH_COUNT": len(math),
        "CYBER_COUNT": len(cyber),
        "MATH_OVERLAP": math_overlap,
        "CYBER_OVERLAP": cyber_overlap,
        "MATH_ONLY": len(math) - math_overlap,
        "CYBER_ONLY": len(cyber) - cyber_overlap,
        "OVERLAP": math_overlap + cyber_overlap,
        "FEATURED_COUNT": sum(1 for p in papers if p.get("featured")),
        "RECENT_COUNT": metrics["total_recent"],
        "DIRECTIONS_COMPLETE": metrics["directions_complete"],
        "DIRECTIONS_TOTAL": metrics["directions_total"],
        "WEIGHTED_RECENT": f"{metrics['weighted_recent_rate']:.1%}",
        "MACRO_RECENT": f"{metrics['macro_recent_rate']:.1%}",
        "MIN_RECENT": f"{metrics['minimum_direction_recent_rate']:.1%}",
        "DIRECTION_ROWS": "\n".join(rows),
        "ANALYSIS_COUNT": len(analysis_records),
        "ANALYSIS_USABLE_COUNT": len(usable_analyses),
        "ANALYSIS_TEMPLATE_COUNT": len(analysis_records) - len(usable_analyses),
        "ANALYSIS_ALL_STRENGTH_COUNTS": format_strength(all_strength),
        "ANALYSIS_USABLE_STRENGTH_COUNTS": format_strength(usable_strength),
    }


def render_nav(current_file):
    out = []
    for page in PAGES:
        if page["nav"] is None:
            continue
        cls = NAV_CLASSES.get(page["file"])
        attrs = f' class="{cls}"' if cls else ""
        if page["file"] == current_file:
            attrs += ' aria-current="page"'
        out.append(f'      <a href="{page["file"]}"{attrs}>{page["nav"]}</a>')
    return "\n".join(out)


def render_all():
    base = BASE.read_text(encoding="utf-8")
    tokens = load_tokens()
    tokens["APP_VERSION"] = hashlib.sha256((ROOT / "js/app.js").read_bytes()).hexdigest()[:12]
    tokens["DATA_VERSION"] = hashlib.sha256((ROOT / "data/offline-data.js").read_bytes()).hexdigest()[:12]
    tokens["CSS_VERSION"] = hashlib.sha256((ROOT / "css/style.css").read_bytes()).hexdigest()[:12]
    rendered = {}
    for page in PAGES:
        body = (SITE / "pages" / page["body"]).read_text(encoding="utf-8")
        doc = base
        doc = doc.replace("{{TITLE}}", page["title"])
        doc = doc.replace("{{DESCRIPTION}}", page["description"])
        doc = doc.replace("{{NAV}}", render_nav(page["file"]))
        doc = doc.replace("{{BODY}}", body.rstrip())
        doc = doc.replace("{{UPDATED}}", SITE_UPDATED)
        for key, value in tokens.items():
            doc = doc.replace("{{" + key + "}}", str(value))
        leftovers = [t for t in ("{{", "}}") if t in doc]
        if leftovers:
            raise SystemExit(f"unfilled token in {page['file']}: {doc[doc.index('{{'):doc.index('{{') + 40]}")
        rendered[page["file"]] = doc
    return rendered


def main():
    check = "--check" in sys.argv
    rendered = render_all()
    stale = []
    for name, content in rendered.items():
        path = ROOT / name
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
        else:
            path.write_text(content, encoding="utf-8")
    if check:
        if stale:
            print("STALE pages (rerun scripts/build_pages.py): " + ", ".join(stale))
            return 1
        print(f"PASS pages up to date: {len(rendered)} pages")
        return 0
    print(json.dumps({"pages": len(rendered), "files": list(rendered)}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())