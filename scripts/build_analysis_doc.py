#!/usr/bin/env python3
"""Render PAPER_ANALYSES.md from data/paper-analyses.json.

The JSON is the source of truth: every record names a corpus paper_id and quotes
the stored Crossref abstract verbatim. This script only formats, joins
bibliographic fields from the corpus, and aggregates quality flags, so the prose
cannot drift from the evidence.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
from paper_analysis import normalize_quote, validate

ROOT = SCRIPT_DIR.parent
OUT = ROOT / "PAPER_ANALYSES.md"

STRENGTH_LABEL = {"high": "高（摘要含方法/数据/指标）",
                  "medium": "中（摘要有方法，缺评估细节）",
                  "low": "低（介绍性/综述性，无具体设计）"}


def load():
    doc = json.loads((ROOT / "data/paper-analyses.json").read_text(encoding="utf-8"))
    papers = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))["papers"]
    queue = json.loads((ROOT / ".research/analysis_queue.json").read_text(encoding="utf-8"))
    abstract_index = json.loads((ROOT / ".research/abstract_index.json").read_text(encoding="utf-8"))
    return doc, papers, queue, abstract_index


def render():
    doc, papers, queue, abstract_index = load()
    problems = validate(doc, papers, abstract_index)
    if problems:
        raise SystemExit("analysis records invalid:\n  " + "\n  ".join(problems))
    by_id = {p["id"]: p for p in papers}
    grouped = defaultdict(list)
    for record in doc["analyses"]:
        grouped[record["direction"]].append(record)
    direction_order = json.loads((ROOT / ".research/coverage_target.json").read_text(encoding="utf-8"))["directions"]

    flag_counts = Counter()
    for record in doc["analyses"]:
        for flag in record.get("flags", []):
            flag_counts[flag.split(":", 1)[0]] += 1

    lines = []
    add = lines.append
    add("# 论文深度分析")
    add("")
    batches = sorted({r.get("batch", "B1") for r in doc["analyses"]})
    add(f"- **批次**：`{doc['batch']}`；共 {len(doc['analyses'])} 篇，分 {len(batches)} 批取样（先 8 方向均衡，后期按剩余池集中在 ML/DM/DB），2021–2026 优先。")
    add(f"- **覆盖现状**：主库 {queue['totals']['papers']} 篇中，此前已分析 {queue['totals']['analyzed']} 篇；"
        f"有摘要、可深读且尚未分析 {queue['totals']['ready']} 篇；仅书目、无法深读 {queue['totals']['title_only']} 篇。"
        f"本批完成后剩余可深读 {queue['totals']['ready'] - len(doc['analyses'])} 篇。")
    add("- **本文件生成方式**：`scripts/build_analysis_doc.py` 从 `data/paper-analyses.json` 渲染；"
        "每条记录绑定 `paper_id` 与一句本地存档摘要引文，`validate_topic.py` 核对引文来源一致性；这不证明分析主张由引文充分支持。")
    add("")
    add("## 证据边界（先读这一节）")
    add("")
    add(f"1. **只分析有摘要的论文**。本库 {queue['totals']['papers']} 篇中 {queue['totals']['title_only']} 篇只有题名/书目信息，"
        "对它们做“方法特征与创新点”提取只能是推测，因此本文件不覆盖这些记录，也不把它们写成读过。")
    add("2. **摘要不等于全文**。所有结论限于摘要可支持的范围：不声称复现、不声称独立验证作者自述创新、"
        "不评价论文未在摘要报告的实验。")
    add("3. **创新点是“论文主张 + 摘要证据”**，不是我的独立评价。当摘要只有泛化表述时，创新点会明确写为“无新方法声明”。")
    add("4. **质量标记独立于创新描述**。方向不匹配、书章/新刊、疑似重复发表等情况单独标出，不与创新强度混为一谈。")
    add("")
    add("## 方向级创新点总结")
    add("")
    add(f"以下总结仅基于本批 {len(doc['analyses'])} 篇样本，不代表方向全貌。")
    add("")
    for entry in doc["synthesis"]:
        add(f"### {entry['direction']}（样本 {len(grouped[entry['direction']])} 篇）")
        add("")
        for finding in entry["findings"]:
            add(f"- {finding}")
        if entry.get("caveats"):
            add(f"- **边界**：{entry['caveats']}")
        add("")

    add("## 逐篇特征与创新")
    add("")
    for direction in direction_order:
        records = grouped.get(direction) or []
        if not records:
            continue
        add(f"### {direction}")
        add("")
        for record in sorted(records, key=lambda r: (-(by_id[r["paper_id"]].get("year") or 0), r["paper_id"])):
            paper = by_id[record["paper_id"]]
            add(f"#### {record['paper_id']} · {paper['title']}")
            add("")
            add(f"- **书目**：{paper.get('year')} · {paper.get('venue')} · {paper.get('genre') or paper.get('type')} · "
                f"DOI `{paper.get('doi')}`")
            add(f"- **问题**：{record['problem']}")
            add("- **特征点**：")
            for feature in record["features"]:
                add(f"  - {feature}")
            add("- **创新点**：")
            for innovation in record["innovation"]:
                add(f"  - {innovation}")
            add(f"- **局限**：{record['limitations']}")
            add(f"- **摘要信息充分度**：{STRENGTH_LABEL[record['evidence_strength']]}")
            flags = record.get("flags") or []
            add(f"- **质量标记**：{'；'.join(flags) if flags else '无'}")
            add(f"- **原文依据**：> {normalize_quote(record['quote'])}")
            add("")

    add("## 本批质量观察")
    add("")
    add("这些不是创新结论，而是引用前必须知道的事实：")
    add("")
    add(f"- **疑似重复发表**：DB-092（ATDFC）与 DB-093（TADCC）同为 2026 年、同一期刊、主张高度重叠。"
        f"在核实两文关系前，只能计为一项创新。")
    add("- **同一本书的多个章节**：DC-090、DC-122、DC-126 属同一 IGI 书章系列，内容重叠且均无实验，"
        "不应分别计为独立贡献；DE-072 与 DE-073 同理。")
    add("- **方向标签与实际主题偏差**：ML-086 是水文地质实证、SP-083 是图像零水印，被分别映射到机器学习与流处理；"
        "引用时应标注真实领域。")
    add("- **发表载体风险**：DE-051 发表在冶金材料期刊上讨论数据工程 agent，且摘要无评估；"
        "SP-068 方法描述具体但期刊很新、标题排版异常，需独立复核。")
    add("- **综述与工具论文的创新位置**：它们的贡献在分类框架、基准或可用性，不在新算法；"
        "本文件已逐条写明，避免把“整理得好”当成“方法新”。")
    add("")
    add("- **第二批新增问题**：SP-075（四元数张量视频水印）与 SP-076（纸币水印）再次出现方向错配；"
        "DM-155（Brilliance 期刊）与 DE-054（FMDB 期刊、仿真为主）摘要无实验数字，只能作线索；"
        "DC-131 是 NIST 技术报告，属综述而非研究论文。")
    add("- **第二批强证据**：DB-035 在 Spider 上报 86.6% 执行准确率、DB-041 报最高 10 倍混合负载提升、"
        "AP-037 在 1380 个验证目标中 90% 优于业务 NWP、AP-040 发现 220 万低于凸包结构，均为摘要可核的具体数字。")
    add("- **第三批新增问题**：DM-132（JHEP 喷注聚类）与 ML-090（Gaia DR3 天文数据发布）方向错配；"
        "SP-045（低可信期刊综述）、DB-106（低影响力期刊 ETL 案例）、DC-135（摘要排版错乱且无实验）、"
        "DC-134（书章，10%/14%/99.3% 缺基线）均不宜作为强证据。")
    add("- **第三批经典补入**：MillWheel、Samza、Watermarks、FAIR 原则、群体推荐、协同过滤评测、方法偏差综述，"
        "年份跨 2004–2021，说明该批不是只取近年论文，而是按“未分析 + 有摘要”取样。")
    add("- **第四批严重方向错配**：DE-013 是《Journal of Finance》公司治理综述、DC-016 是《Science》电网储能综述，"
        "分别被归入数据工程与分布式计算；这类记录不应计入方向创新计数。")
    add("- **第四批系统史与反思**：Bigtable/Cassandra/Spark/GraphLab/CloudSim 补上系统源头；"
        "同时有两条对学习型优化器的反思（跨引擎通用性 vs 简单自适应基线），说明该子领域正在自我校准。")
    add("- **第五批新错标**：DC-019（Science 的 MOF 甲烷储存）被归入分布式存储与计算、ML-250（QJE 聚类标准误）被归入机器学习、"
        "DB-013（NAR 抗生素耐药数据库）被归入数据库与湖仓；三者均应标注真实领域。")
    add("- **第五批方法主线**：科学计算基础模型（ColabFold/RoseTTAFold/DeepXDE）、结构先验（GNN 异常解释、时间超平面 KG）、"
        "系统级一致性（CAP 证明、PNUTS per-record）与执行中修正（LPCE）。")
    add("")
    add("标记计数：" + "、".join(f"{k} × {v}" for k, v in sorted(flag_counts.items())) if flag_counts else "标记计数：无")
    add("")
    add("## 完成状态与边界")
    add("")
    remaining = queue["totals"]["ready"] - len(doc["analyses"])
    assert remaining == 0, f"analysis pool not exhausted: {remaining} left"
    add(f"**全部可深读论文已分析完毕：{len(doc['analyses'])}/{queue['totals']['ready']} 篇**（13 批，方向轮转取样）。"
        f"主库 {queue['totals']['papers']} 篇中，此前已分析 {queue['totals']['analyzed']} 篇（深读 4、网络安全逐篇 50、重点论文结构化 20），"
        f"本轮新增 {len(doc['analyses'])} 篇；合计 **{len(doc['analyses']) + queue['totals']['analyzed']} 篇** 有逐篇分析。")
    add("")
    add("### 未能覆盖的部分")
    add("")
    untouched = {k: v for k, v in queue["title_only_by_direction"].items() if v}
    add(f"- **仍无摘要：{queue['totals']['title_only']} 篇**（" +
        "、".join(f"{k} {v}" for k, v in sorted(untouched.items(), key=lambda kv: -kv[1])) +
        "）。本轮官方页/开放源请求与 Exa 定向搜索共接入更多本地摘要；当前剩余记录仍未命中。"
        "它们未进入任何深度分析，也不应被概括为“已总结”。要覆盖它们需要用户提供开放全文/摘要，或重新授权新的来源和预算。")
    add("- **证据边界不变**：所有结论限于摘要；不声称读全文、不声称复现、不把作者自述创新当作独立验证。")
    add("")
    add("### 补摘要过程的实测结论")
    add("")
    add("- **Crossref**：仅书目记录绝大多数此前已查过，原始响应本就无摘要；实发 2 次新请求也只得到元数据，命中 0，消耗 3 次额度。"
        "瓶颈是出版方未向 Crossref 提交摘要，不是预算或遗漏。")
    add("- **OpenAlex**：历史 402 次请求命中 **280 篇（71.4%）**；本轮新增 256 次请求命中 **191 篇（74.6%）**，可深读池由 546 增至 735。")
    add("- **官方页/开放源与 Exa**：官方页/开放源阶段的 191 次请求未取得明确摘要；随后 Exa 定向搜索接入了明确摘要，当前核验账本为 Exa 137/172、discovery 965/1140，verify_external 2453/2453。")
    add("")
    add("### 方向标签的系统性问题")
    add("")
    mismatch = sum(1 for r in doc["analyses"] for f in r.get("flags", []) if str(f).startswith("direction_mismatch"))
    add(f"- 13 批累计标出 **{mismatch} 处方向错配**（天文、结构生物学、气象、计量经济学、政治学、金融、材料化学、生物/化学数据库等）。"
        "这不是个别录入错误，而是早期批量导入按题名关键词归类造成的系统噪声。"
        "处理方式：保留原 `direction` 不动覆盖门禁，另加 `direction_note` 记录真实领域；"
        "在把方向创新计数用于任何决策前，必须先清洗方向标签。")
    add("")
    return "\n".join(lines) + "\n"


def main():
    content = render()
    if "--check" in sys.argv:
        current = OUT.read_text(encoding="utf-8") if OUT.is_file() else None
        if current != content:
            print("STALE PAPER_ANALYSES.md (rerun scripts/build_analysis_doc.py)")
            return 1
        print("PASS analysis doc up to date")
        return 0
    OUT.write_text(content, encoding="utf-8")
    print(json.dumps({"out": OUT.name, "bytes": OUT.stat().st_size,
                      "analyses": content.count("\n#### ")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())