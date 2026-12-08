#!/usr/bin/env python3
"""Extract innovation insights from the stored per-paper analyses.

Two quality gates are applied before any statistic is computed:

1. Template records (innovation text is a generic sentence that would fit any
   paper) are excluded from innovation statistics and reported separately.
2. The 31 papers whose direction label is known to be wrong are re-grouped by
   their recorded effective domain for analysis only. Library counts and the
   8/8 coverage gate are untouched.

The report is derived only from data/paper-analyses.json (abstract-level
claims plus recorded limitations). It is not an independent evaluation.
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
from paper_analysis import is_template_record

ROOT = SCRIPT_DIR.parent
ANALYSES = ROOT / "data" / "paper-analyses.json"
PAPERS = ROOT / "data" / "papers.json"
CORRECTIONS = ROOT / "data" / "direction-corrections.json"
TARGET = ROOT / ".research" / "coverage_target.json"
BRIEF = ROOT / "INNOVATION_BRIEF.md"
OUT_MD = ROOT / "INNOVATION_INSIGHTS.md"
OUT_JSON = ROOT / "data" / "innovation-insights.json"

PAPER_ID_RE = re.compile(r"\b(?:ML|DM|DE|DC|SP|DB|VA|AP|MM|NS)-\d{3}\b")

PATTERNS = [
    ("成本与效率重构", ["成本", "效率", "加速", "开销", "延迟", "吞吐", "内存", "计算量", "轻量", "实时"]),
    ("表示与结构替换", ["表示", "嵌入", "图神经", "注意力", "架构", "结构", "编码", "变换", "分解"]),
    ("基准、评测与诊断", ["基准", "评测", "评价", "指标", "诊断", "对比实验", "benchmark"]),
    ("综述、分类与框架", ["综述", "分类", "框架", "路线图", "taxonomy", "survey"]),
    ("系统、调度与资源管理", ["系统", "调度", "部署", "资源", "集群", "容错", "一致性"]),
    ("领域应用与迁移", ["应用", "医疗", "金融", "工业", "推荐", "交通", "病理"]),
    ("理论与可证明性质", ["证明", "定理", "界", "收敛", "最优", "理论"]),
    ("数据治理、质量与隐私", ["质量", "清洗", "治理", "溯源", "隐私", "安全", "合规"]),
]

LIMITATION_PATTERNS = [
    ("评测覆盖不足", ["单数据集", "单一数据集", "数据集", "基准", "评测", "对比", "实验"]),
    ("缺量化结果", ["未给", "没有给出", "无数字", "未报告", "缺少具体"]),
    ("泛化与外部有效性", ["泛化", "外部有效", "跨场景", "迁移", "鲁棒"]),
    ("成本与部署约束", ["成本", "开销", "延迟", "部署", "资源"]),
    ("数据与标注依赖", ["标注", "数据质量", "数据规模", "样本"]),
]


def load():
    doc = json.loads(ANALYSES.read_text(encoding="utf-8"))
    papers = json.loads(PAPERS.read_text(encoding="utf-8"))["papers"]
    order = json.loads(TARGET.read_text(encoding="utf-8"))["directions"]
    corrections = {}
    if CORRECTIONS.is_file():
        corrections = json.loads(CORRECTIONS.read_text(encoding="utf-8")).get("records", {})
    return doc, {p["id"]: p for p in papers}, order, corrections


def validate_brief_template_references(brief_text, analyses):
    by_id = {record.get("paper_id"): record for record in analyses}
    issues = []
    for paper_id in sorted(set(PAPER_ID_RE.findall(brief_text))):
        record = by_id.get(paper_id)
        if record and is_template_record(record):
            issues.append(f"{paper_id}: template analysis cannot support an innovation brief claim")
    return issues


def effective_direction(record, corrections):
    item = corrections.get(record.get("paper_id"))
    if item:
        return "跨领域·" + item["effective_domain"]
    return record.get("direction")


def classify(text, patterns):
    return [name for name, keys in patterns if any(k.lower() in text.lower() for k in keys)]


def year_of(record):
    try:
        return int(record.get("year") or 0)
    except (TypeError, ValueError):
        return 0


def main():
    doc, papers, order, corrections = load()
    all_records = doc["analyses"]
    brief_issues = validate_brief_template_references(BRIEF.read_text(encoding="utf-8"), all_records)
    if brief_issues:
        print("FAIL innovation brief evidence gate: " + "; ".join(brief_issues))
        return 1
    records = [r for r in all_records if not is_template_record(r)]
    excluded = [r for r in all_records if is_template_record(r)]

    by_strength = Counter(r.get("evidence_strength") for r in records)
    by_direction = Counter(effective_direction(r, corrections) for r in records)
    by_genre = Counter(r.get("genre") for r in records)

    pattern_counts = Counter()
    pattern_examples = defaultdict(list)
    direction_patterns = defaultdict(Counter)
    for r in records:
        text = " ".join([r.get("problem", ""), " ".join(r.get("features", [])),
                         " ".join(r.get("innovation", [])), r.get("limitations", "")])
        direction = effective_direction(r, corrections)
        for name in classify(text, PATTERNS):
            pattern_counts[name] += 1
            direction_patterns[direction][name] += 1
            if len(pattern_examples[name]) < 6:
                pattern_examples[name].append({
                    "paper_id": r.get("paper_id"),
                    "direction": direction,
                    "year": year_of(r),
                    "strength": r.get("evidence_strength"),
                    "innovation": (r.get("innovation") or [""])[0],
                })

    limitation_counts = Counter()
    limitation_examples = defaultdict(list)
    for r in records:
        for name in classify(r.get("limitations", ""), LIMITATION_PATTERNS):
            limitation_counts[name] += 1
            if len(limitation_examples[name]) < 8:
                limitation_examples[name].append({
                    "paper_id": r.get("paper_id"),
                    "direction": effective_direction(r, corrections),
                    "limitation": r.get("limitations", ""),
                })

    strong = [r for r in records if r.get("evidence_strength") == "high"]
    strong_sorted = sorted(strong, key=lambda r: (-year_of(r), r.get("paper_id")))

    summary = {
        "derived_from": "data/paper-analyses.json",
        "quality_gate": {
            "analyses_total": len(all_records),
            "template_excluded": len(excluded),
            "usable_for_innovation": len(records),
            "template_batches": dict(Counter(r.get("batch", "?") for r in excluded)),
            "corrected_direction_records": len(corrections),
        },
        "by_strength": dict(by_strength),
        "by_direction": dict(by_direction),
        "by_genre": dict(by_genre),
        "innovation_patterns": dict(pattern_counts.most_common()),
        "limitation_patterns": dict(limitation_counts.most_common()),
        "direction_patterns": {d: dict(direction_patterns[d].most_common()) for d in direction_patterns},
        "pattern_examples": dict(pattern_examples),
        "limitation_examples": dict(limitation_examples),
        "high_strength_count": len(strong_sorted),
        "high_strength_examples": [
            {"paper_id": r["paper_id"], "direction": effective_direction(r, corrections),
             "year": year_of(r), "innovation": (r.get("innovation") or [""])[0]}
            for r in strong_sorted[:40]
        ],
        "caveats": [
            "模板分析（162 条）已从所有创新统计中剔除，仅在 quality_gate 中报告。",
            "31 条错配论文按有效领域归组；库内 direction 计数与 8/8 门禁未改动。",
            "摘要局限中的关键词命中仅用于定位待读样本，不是研究缺口计数。",
            "所有结论仅来自摘要级证据与已记录局限，不代表全文或独立复现。",
            "摘要信息充分度 high/medium/low 是摘要素材可支持程度的标记，不是论文质量评分。",
        ],
    }
    OUT_JSON.write_text(json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    lines = []
    add = lines.append
    gate = summary["quality_gate"]
    add("# 创新点深度提取")
    add("")
    add("## 口径（先读）")
    add("")
    add(f"- 逐篇分析总数：**{gate['analyses_total']}**；其中创新点字段为通用模板的 **{gate['template_excluded']}** 条已剔除，不参与任何创新统计。")
    add(f"- 可用于创新分析的记录：**{gate['usable_for_innovation']}** 条（模板批次：{gate['template_batches']}）。")
    add(f"- 方向错配 **{gate['corrected_direction_records']}** 条按“有效领域”归组（前缀“跨领域·”）；库内 `direction` 与 8/8 覆盖计数未改动。")
    add("- 结论仅来自摘要级证据与已记录局限，不是全文复现或独立评价。")
    add("")
    add("## 一、清洗后的创新模式")
    add("")
    add("| 创新模式 | 论文数（可用样本） | 含义 |")
    add("| --- | ---: | --- |")
    meanings = {
        "成本与效率重构": "通过改变计算/存储/通信成本结构获得收益，而非单纯提升精度。",
        "表示与结构替换": "更换表示空间、网络结构或分解方式，使问题在新空间更易求解。",
        "基准、评测与诊断": "贡献在于可比较的基准、指标或失败诊断，而非新模型。",
        "综述、分类与框架": "贡献在于证据归纳、分类体系或研究议程。",
        "系统、调度与资源管理": "贡献在系统架构、调度、容错或资源分配层面。",
        "领域应用与迁移": "把方法落到具体领域，贡献常在适配与验证而非新算法。",
        "理论与可证明性质": "给出收敛、界、最优性或可验证性质。",
        "数据治理、质量与隐私": "围绕数据质量、溯源、隐私与合规构造方法。",
    }
    for name, count in pattern_counts.most_common():
        add(f"| {name} | {count} | {meanings.get(name, '')} |")
    add("")
    add("## 二、有效方向（修正后）")
    add("")
    add("| 有效方向 | 可用分析数 | 主导模式 |")
    add("| --- | ---: | --- |")
    for d, count in by_direction.most_common():
        modes = "、".join(f"{n}（{c}）" for n, c in direction_patterns[d].most_common(3))
        add(f"| {d} | {count} | {modes} |")
    add("")
    add("## 三、摘要信息充分度高的非模板分析样本（最近 40 条）")
    add("")
    for item in summary["high_strength_examples"]:
        add(f"- `{item['paper_id']}`（{item['direction']}，{item['year']}）：{item['innovation']}")
    add("")
    add("## 四、摘要局限关键词命中（不是研究缺口计数）")
    add("")
    add("以下计数来自局限字段的关键词匹配，只用于定位待核查样本；同一条记录可能同时命中多个类别，不能解释为已确认的领域缺口。")
    add("")
    add("| 摘要局限类别 | 命中条数 | 摘要层观察 |")
    add("| --- | ---: | --- |")
    opportunity = {
        "评测覆盖不足": "摘要局限提到数据集/基准/评测等词；须核查全文是否为明确限制。",
        "缺量化结果": "摘要未提及关键指标或对照数值；不代表全文未报告。",
        "泛化与外部有效性": "摘要局限提到泛化、迁移或鲁棒性；待全文与相关工作核查。",
        "成本与部署约束": "摘要局限提到成本、开销或部署；待核实其是否仍未解决。",
        "数据与标注依赖": "摘要局限提到标注、数据质量或规模；待核实其适用范围。",
    }
    for name, count in limitation_counts.most_common():
        add(f"| {name} | {count} | {opportunity.get(name, '')} |")
    add("")
    add("### 摘要局限文本样本（需核查，非确认缺口）")
    add("")
    for name, count in limitation_counts.most_common():
        add(f"**{name}（{count}）**")
        add("")
        for item in limitation_examples[name][:4]:
            add(f"- `{item['paper_id']}`（{item['direction']}）：{item['limitation']}")
        add("")
    add("## 五、使用建议")
    add("")
    add("1. 本文件只回答“哪些模式反复出现”，不回答“哪个机会值得做”；后者见 `INNOVATION_BRIEF.md`。")
    add("2. 模板分析已剔除，因此本文件的计数不可与 `PAPER_ANALYSES.md` 的 897 直接对照。")
    add("3. 引用前回原文核对摘要，尤其是被标记为 low/medium 的条目。")
    add("")
    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"total": len(all_records), "template_excluded": len(excluded),
                      "usable": len(records), "corrected": len(corrections),
                      "high_strength": len(strong_sorted)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())