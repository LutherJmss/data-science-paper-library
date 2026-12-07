#!/usr/bin/env python3
"""Turn the verified 2026-11-23 Crossref expansion batch into build inputs.

Reads  .research/expansion_ready_to_add.json      (60 DOI-verified candidates)
       .research/doi_raw_index.json              (DOI -> raw Crossref response file)
Writes .research/expansion_final_records.json    (builder-ready records)
       and merges the Chinese notes into .research/notes_zh.json

Every record keeps doi + https://doi.org/<doi> as its source page, the raw
response file as evidence, and verified_at = 2026-11-23.
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TODAY = "2026-11-23"

# direction / genre assignments (all other records default to ML / 近期研究)
DM_DOIS = {
    "10.1016/j.ins.2022.11.139",      # K-means review
    "10.1145/331499.331504",          # Data clustering
    "10.1145/1541880.1541882",        # Anomaly detection (classic)
    "10.1145/3439950",                # Deep learning for anomaly detection
}
CLASSIC_DOIS = {
    "10.1021/ac60214a047", "10.1109/cvpr.2016.91", "10.1109/iccv.2017.324",
    "10.1109/cvpr.2017.106", "10.1109/cvpr.2014.81", "10.1111/j.2517-6161.1995.tb02031.x",
    "10.1007/s11263-015-0816-y", "10.1561/2200000016", "10.1007/978-3-031-79995-2",
    "10.1109/tit.2006.871582", "10.1109/tac.1974.1100705",
    "10.1111/j.2517-6161.1972.tb00899.x", "10.1214/aos/1013203451",
    "10.1007/bf02551274", "10.1073/pnas.79.8.2554", "10.1109/cvpr.2016.308",
    "10.1038/nature14236", "10.1145/3446776",
}
SURVEY_DOIS = {
    "10.1145/3571730", "10.1109/jproc.2023.3238524", "10.1145/3703155",
    "10.1145/3641289", "10.1109/tpami.2022.3152247", "10.3390/make5040083",
    "10.1016/j.ins.2022.11.139", "10.1109/tnnls.2021.3084827",
    "10.1145/3505244", "10.1109/tpami.2020.3008413",
    "10.1007/s41095-022-0271-y", "10.1186/s40537-021-00444-8",
    "10.1561/2200000083", "10.1007/s42979-021-00592-x", "10.1145/3457607",
    "10.1016/j.neucom.2021.03.091", "10.1023/b:stco.0000035301.49549.88",
    "10.1007/s12525-021-00475-2", "10.1016/j.knosys.2021.106775",
    "10.1016/j.inffus.2021.05.008", "10.1016/j.ymssp.2020.107398",
    "10.1145/1541880.1541882", "10.1145/331499.331504", "10.1145/3439950",
    "10.1007/s42979-021-00815-1",
}

NOTES = {
    "10.1021/ac60214a047": "提出用局部多项式最小二乘拟合对等间距数据做平滑与求导（Savitzky–Golay 滤波），是光谱、信号与传感器数据预处理的基础方法。",
    "10.52202/079017-3429": "YOLOv10 通过一致的双重分配策略去掉非极大值抑制，并做效率—精度联合设计，在 COCO 上给出实时端到端目标检测的新基线。",
    "10.1145/3571730": "系统梳理自然语言生成中的幻觉：给出定义与分类、评测指标与数据集、成因分析及缓解方法。",
    "10.52202/075280-1516": "用 GPT-4 生成的图文指令数据微调视觉编码器与大语言模型的连接结构（LLaVA），是多模态指令跟随的代表性工作。",
    "10.1109/cvpr.2016.91": "把目标检测重构为单次回归问题，用一个卷积网络直接预测边界框与类别，实现实时检测，是单阶段检测路线的奠基工作。",
    "10.1109/iccv.2017.324": "针对单阶段检测中前景—背景极端不平衡提出 Focal Loss，降低易分样本权重，使单阶段检测器精度接近两阶段方法。",
    "10.1109/cvpr.2017.106": "提出特征金字塔网络，用自顶向下路径与横向连接融合多尺度特征，成为检测与分割模型的标准组件。",
    "10.1109/cvpr.2014.81": "用选择性搜索产生候选区域、再用卷积网络提取特征做分类与框回归，首次把深度卷积特征引入目标检测，开启两阶段范式。",
    "10.1109/cvpr52733.2024.01605": "实时 DETR：通过高效混合编码器与不确定性最小化的查询选择，使端到端 Transformer 检测器在速度与精度上同时超过同规模 YOLO。",
    "10.1109/jproc.2023.3238524": "按传统检测、深度学习检测与当代检测器三条脉络回顾目标检测二十年发展，总结里程碑方法、数据集与评测协议。",
    "10.1111/j.2517-6161.1995.tb02031.x": "提出错误发现率（FDR）控制与 Benjamini–Hochberg 程序，为多重假设检验提供比族错误率更宽松且可解释的准则，是统计学习与高维数据分析的基石。",
    "10.1007/s11263-015-0816-y": "系统介绍 ImageNet 大规模视觉识别挑战赛的数据、任务与评测协议，并分析参赛系统的误差类型，是深度学习视觉复兴的重要基准文献。",
    "10.1145/3703155": "面向大语言模型系统梳理幻觉：给出成因分类（数据、训练、推理、评测）、检测与缓解方法及评测基准，并讨论开放问题。",
    "10.1145/3641289": "从知识能力、对齐、安全与鲁棒性等维度综述大语言模型评测方法与基准，讨论评测的有效性与可复现性挑战。",
    "10.1109/tpami.2022.3152247": "系统综述视觉 Transformer 的架构演进、预训练策略与在分类、检测、分割等任务上的应用，并比较其与卷积网络的取舍。",
    "10.1609/aaai.v37i9.26317": "用简单线性基线（DLinear 等）与多种 Transformer 时序模型做对照实验，质疑 Transformer 在长期时序预测中的有效性。",
    "10.3390/make5040083": "从 YOLOv1 到 YOLOv8 梳理 YOLO 系列架构演进、关键改动与性能对比，并讨论边缘部署的实践要点。",
    "10.1016/j.ins.2022.11.139": "系统回顾 K-means 的变体、初始化与加速策略、聚类数选择与评价指标，并讨论其局限与扩展。",
    "10.1145/3600006.3613165": "提出 PagedAttention 以分页方式管理 KV cache，并实现 vLLM 服务系统，显著提升大模型推理的吞吐与内存利用率。",
    "10.1109/cvpr52688.2022.01553": "掩码自编码器：随机遮蔽大部分图像块并在像素空间重建，证明可扩展的自监督预训练在视觉上同样有效。",
    "10.1109/tnnls.2021.3084827": "综述卷积神经网络的基本构件、典型架构、应用领域与未来方向，适合作为 CNN 的系统入门材料。",
    "10.52202/068431-1800": "提出思维链提示：在少样本示例中给出推理步骤，显著提升大语言模型在算术、常识与符号推理任务上的表现。",
    "10.1109/cvpr52688.2022.00564": "面向高分辨率图像复原的高效 Transformer，用通道注意力与多尺度结构在去噪、去雨、去模糊等任务上取得领先效果。",
    "10.1109/cvpr52688.2022.00135": "用掩码注意力 Transformer 统一语义、实例与全景分割，通过 masked attention 把交叉注意力约束到预测掩码区域。",
    "10.1007/s11263-022-01653-1": "提出可学习的提示上下文（prompt learning）适配 CLIP 等视觉—语言模型，用极少参数在少样本图像分类上超过手工提示。",
    "10.1145/3505244": "综述 Transformer 在视觉中的各类应用（分类、检测、分割、生成、多模态），梳理设计取舍与开放问题。",
    "10.1109/tpami.2020.3008413": "综述事件相机的工作原理、事件表示、特征提取与下游任务，说明其高时间分辨率与低延迟特性。",
    "10.1007/s41095-022-0271-y": "按通道、空间、时间与分支注意力等类别梳理计算机视觉中的注意力机制及其代表模块。",
    "10.1016/j.inffus.2021.11.011": "在多个表格数据集上系统比较深度模型与梯度提升树，发现经过调优的树模型仍具竞争力，并分析其原因。",
    "10.1186/s40537-021-00444-8": "综述深度学习的概念、CNN 架构、挑战与应用，并简要介绍 GPU 加速与迁移学习等实践要素。",
    "10.1609/aaai.v35i12.17325": "针对长序列时序预测提出稀疏注意力与生成式解码，降低复杂度并一次输出多步预测。",
    "10.1561/2200000083": "系统总结联邦学习的系统与统计挑战、隐私与安全威胁、公平性与激励机制，并列出开放问题。",
    "10.1007/s42979-021-00592-x": "面向入门读者综述主要机器学习算法、典型应用与研究方向，并给出方法选择的一般建议。",
    "10.1145/3457607": "梳理机器学习中的偏差来源与公平性定义，比较预处理、训练中与后处理三类缓解方法及其评价指标。",
    "10.1038/s42256-021-00302-5": "基于算子万能逼近定理提出 DeepONet，用分支网与主干网学习非线性算子，为科学计算提供数据驱动求解框架。",
    "10.1016/j.neucom.2021.03.091": "综述深度学习中注意力机制的分类、代表结构与在不同任务中的应用，并讨论计算开销。",
    "10.1109/cvpr46437.2021.00681": "把语义分割改写为序列到序列预测，用纯 Transformer 编码器替代逐层卷积解码，验证 Transformer 在密集预测任务上的可行性。",
    "10.1561/2200000016": "系统阐述交替方向乘子法（ADMM）的算法形式、收敛性与在分布式优化和统计学习中的应用，是该方法的权威综述。",
    "10.1007/978-3-031-79995-2": "以 Lyapunov 漂移加惩罚框架统一处理排队网络的随机优化，为在线资源分配与分布式算法提供理论基础。",
    "10.1109/tit.2006.871582": "证明稀疏信号可由远少于奈奎斯特采样数的线性测量高概率精确恢复，奠定压缩感知理论。",
    "10.1023/b:stco.0000035301.49549.88": "系统讲解支持向量回归的损失函数、对偶形式、核方法与参数选择，是 SVR 的经典入门文献。",
    "10.1109/tac.1974.1100705": "提出赤池信息准则（AIC），用对数似然与参数个数惩罚在模型拟合与复杂度之间权衡，成为模型选择的基本工具。",
    "10.1111/j.2517-6161.1972.tb00899.x": "提出比例风险模型（Cox 回归），在半参数假设下估计协变量对生存时间的影响，是生存分析的核心方法。",
    "10.1016/j.ijforecast.2021.03.012": "Temporal Fusion Transformer 结合静态协变量、变量选择与可解释注意力，实现多步时序预测并给出特征重要性。",
    "10.1007/s12525-021-00475-2": "面向商业与经济读者比较机器学习与深度学习的概念、典型算法与应用场景，属教学性综述。",
    "10.1137/19m1274067": "介绍用于求解微分方程的深度学习库 DeepXDE，统一物理信息神经网络与 DeepONet 等方法的接口与训练流程。",
    "10.1145/3446776": "通过随机标签与随机像素实验表明深度网络可以记忆训练数据，指出经典泛化理论难以解释其表现，主张重新审视正则化与容量概念。",
    "10.1016/j.knosys.2021.106775": "综述联邦学习的工作流程、聚合算法、隐私保护技术与应用场景，并讨论通信与异构性挑战。",
    "10.1214/aos/1013203451": "提出梯度提升机：以函数梯度下降视角统一提升方法，给出损失函数、正则化与变量重要性的实用框架。",
    "10.1007/bf02551274": "证明含单隐层与 sigmoid 激活的前馈网络可任意精度逼近连续函数，是神经网络万能逼近定理的代表性结果。",
    "10.1016/j.inffus.2021.05.008": "综述深度学习中的不确定性量化方法（贝叶斯近似、集成、证据学习等）及其在检测、医疗与自动驾驶等领域的应用。",
    "10.1016/j.ymssp.2020.107398": "综述一维卷积网络的结构、变体与在信号、生理序列与故障诊断等领域的应用。",
    "10.1073/pnas.79.8.2554": "提出具有对称连接的能量型神经网络，证明其集体计算能力与联想记忆性质，是连接主义复兴的关键论文。",
    "10.1145/1541880.1541882": "综述异常检测的问题设定、经典方法（统计、分类、聚类、近邻）与评测难点，是数据挖掘中的高被引入门文献。",
    "10.1145/331499.331504": "综述聚类分析的主要算法族与评价标准，梳理划分、层次、密度与基于模型的方法。",
    "10.1145/3439950": "系统综述深度异常检测的方法分类、常用数据集与评测协议，并指出评测偏差与可复现性问题。",
    "10.1109/cvpr.2016.308": "通过分解卷积与正则化改进 Inception 架构，在 ImageNet 上以较低计算量取得当时领先的分类精度。",
    "10.1038/nature14236": "结合深度卷积网络与 Q 学习，并用经验回放与目标网络稳定训练，首次在 Atari 多款游戏上达到人类水平。",
    "10.1109/taslp.2021.3122291": "以离线聚类得到的伪标签做掩码预测，实现自监督语音表示学习，在语音识别等任务上表现优异。",
    "10.1007/s42979-021-00815-1": "综述深度学习的主要网络结构、训练技巧、应用与挑战，适合作为体系化入门材料。",
}

# 12 additional DOI-verified records that the first pass dropped for being
# "domain-adjacent"; they are method papers (not domain case studies) and are
# included here with explicit direction/genre assignments.
EXTRA = {
    "10.52202/068431-2011": ("统计学习与机器学习", "近期研究", "用人类反馈强化学习（RLHF）微调语言模型，使其更遵循指令并减少有害输出，是 ChatGPT 类模型对齐流程的关键论文。"),
    "10.1038/s42254-021-00314-5": ("统计学习与机器学习", "综述", "综述物理信息机器学习：把物理定律与守恒约束嵌入网络结构或损失函数，在少量数据下求解正问题与反问题。"),
    "10.1007/s10915-022-01939-z": ("统计学习与机器学习", "综述", "系统综述物理信息神经网络（PINN）的构造、训练技巧、误差来源与在正问题/反问题中的应用。"),
    "10.1137/20m1318043": ("统计学习与机器学习", "近期研究", "分析 PINN 训练中的梯度流病态（损失项刚度差异导致梯度失衡），提出学习率退火与梯度平衡策略。"),
    "10.1038/s41467-022-29939-5": ("统计学习与机器学习", "近期研究", "构造满足 E(3) 等变性的图神经网络，在分子与材料性质预测上以更少数据达到更高精度。"),
    "10.1109/tpami.2020.2983686": ("统计学习与机器学习", "近期研究", "保持高分辨率表示并在并行多分辨率分支间反复交换信息，提升姿态估计与语义分割的定位精度。"),
    "10.1109/cvpr46437.2021.01549": ("统计学习与机器学习", "近期研究", "探索无需负样本与动量的简单孪生网络自监督学习，指出停止梯度对避免表示坍缩的关键作用。"),
    "10.1109/wacv51458.2022.00181": ("统计学习与机器学习", "近期研究", "以 Transformer 编码器处理 3D 医学体数据并结合 U 形解码器做分割，减少对卷积归纳偏置的依赖。"),
    "10.1109/tits.2021.3054625": ("统计学习与机器学习", "综述", "综述深度强化学习在自动驾驶决策与规划中的应用、仿真环境、安全挑战与评测方法。"),
    "10.1109/21.256541": ("统计学习与机器学习", "经典", "提出自适应神经模糊推理系统，用神经网络学习模糊规则的隶属函数与结论参数，是模糊系统与神经网络融合的经典工作。"),
    "10.1109/tsmc.1973.4309314": ("数据挖掘", "经典", "提出灰度共生矩阵等纹理特征用于图像分类，是图像纹理分析与传统特征工程的奠基论文。"),
    "10.1007/978-0-387-21706-2": ("统计学习与机器学习", "经典", "Venables 与 Ripley 的 S 语言统计建模教材，系统讲解回归、广义线性模型、树模型与数值方法，长期作为统计学习实践参考。"),
}

TYPE_ZH = {"journal-article": "期刊论文", "proceedings-article": "会议论文",
           "book": "书籍", "monograph": "书籍", "book-chapter": "书籍章节",
           "proceedings": "会议论文", "posted-content": "预印本"}


def venue_of(msg, year):
    ct = (msg.get("container-title") or [""])[0].strip()
    if msg.get("type") == "book":
        pub = (msg.get("publisher") or "").strip()
        return f"{ct}（{pub}），{year}" if pub else f"{ct}，{year}"
    vol, iss = msg.get("volume"), msg.get("issue")
    if not ct:
        return f"{year}"
    if vol and iss:
        return f"{ct} {vol}({iss})，{year}"
    if vol:
        return f"{ct} {vol}，{year}"
    return f"{ct}，{year}"


def main():
    items = json.loads((ROOT / ".research" / "expansion_ready_to_add.json").read_text(encoding="utf-8"))["items"]
    verified = json.loads((ROOT / ".research" / "expansion_verified.json").read_text(encoding="utf-8"))
    for _doi, _meta in EXTRA.items():
        _v = verified[_doi]
        items.append({
            "key": "exp-" + _doi,
            "title": _v["actual_title"],
            "authors": _v["authors"],
            "year": _v.get("year"),
            "doi": _doi,
            "type": None,
            "area": "extra-verified",
            "cites": _v.get("cites"),
        })
    idx = json.loads((ROOT / ".research" / "doi_raw_index.json").read_text(encoding="utf-8"))
    notes_path = ROOT / ".research" / "notes_zh.json"
    notes = json.loads(notes_path.read_text(encoding="utf-8"))

    records, missing = [], []
    for it in items:
        doi = it["doi"].lower()
        raw_name = idx.get(doi)
        if not raw_name:
            missing.append(doi)
            continue
        msg = json.loads((ROOT / ".research" / "raw" / raw_name).read_text(encoding="utf-8"))["message"]
        year = it.get("year") or (msg.get("published", {}).get("date-parts") or [[None]])[0][0]
        typ_zh = TYPE_ZH.get(msg.get("type"), "期刊论文")
        genre = "综述" if doi in SURVEY_DOIS else ("经典" if doi in CLASSIC_DOIS else "近期研究")
        direction = "数据挖掘" if doi in DM_DOIS else "统计学习与机器学习"
        note = NOTES.get(doi)
        if doi in EXTRA:
            direction, genre, note = EXTRA[doi]
            notes["notes"]["exp-" + doi] = note
        if not note:
            missing.append(doi + " (no note)")
            continue
        key = it["key"]
        records.append({
            "key": key,
            "title": it["title"].strip(),
            "authors": it["authors"],
            "year": year,
            "venue": venue_of(msg, year),
            "doi": doi,
            "url": f"https://doi.org/{doi}",
            "type": typ_zh,
            "genre": genre,
            "direction": direction,
            "abstract_basis": "摘要" if msg.get("abstract") else "书目",
            "cites": msg.get("is-referenced-by-count", it.get("cites")),
            "verified_at": TODAY,
            "verified_via": "Crossref DOI 逐条核验（2026-11-23 扩容批次）",
            "source_evidence_file": f".research/raw/{raw_name}",
        })
        notes["notes"][key] = note

    out = ROOT / ".research" / "expansion_final_records.json"
    out.write_text(json.dumps({"generated_at": TODAY, "count": len(records),
                               "verified_count": len(items), "missing": missing,
                               "records": records}, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp = notes_path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(notes, ensure_ascii=False, indent=1), encoding="utf-8")
    tmp.replace(notes_path)
    print("records:", len(records), "missing:", missing)
    print("by_direction:", {d: sum(1 for r in records if r["direction"] == d) for d in ("统计学习与机器学习", "数据挖掘")})
    print("counts:", len(records))
    print("by_genre:", {g: sum(1 for r in records if r["genre"] == g) for g in ("经典", "综述", "近期研究")})


if __name__ == "__main__":
    main()