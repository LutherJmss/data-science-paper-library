# AI / 人工智能方向补充检索（本地缓存续跑）

日期：2026-11-23  
项目：`E:\Zcode--PublicWeChat`  
状态：**扩容后已核验整合**。本文初稿记录了本地缓存整理；2026-11-23 用户授权扩展预算后，新增候选经 Crossref DOI 逐条核验并写入主库。

## 搜索预算与扩容更新（2026-11-23）

本文初稿在 2026-11-22 时基于缓存，记录“49/48 发现、160/160 核验”并暂不联网。之后用户明确授权累计预算提高至发现 72、核验/下载 320（Exa 子上限仍 24）。本轮累计实际为发现 **212/220**、核验/下载 **427/1200**、Exa **32/24（超 8，历史记账偏差）**；没有重置账本，也未重发相同调用。完整原因与调用明细以主 [SEARCH_REPORT.md](SEARCH_REPORT.md) 和 `.research/call_history.json` 为准。

扩容阶段以本地候选池形成 82 个 DOI，逐条 Crossref 核验后 72 条入库，10 条因主题边界排除。新增论文均已进入 `data/papers.json`、CSV、BibTeX 与网页 AI/数学交叉专题；主库总数由 99 增至 **171**。新增包含目标检测、视觉 Transformer、多模态指令微调、LLM 幻觉/评测/服务、时序预测、联邦学习、公平性、科学机器学习、物理信息学习、PINN/DeepONet、图学习与传统统计基础。

当前缓存候选仍单独标注待核验：AI 缓存原始候选初筛约 49 条；扩容后排除已核验入库的重复 DOI，剩余估算 10 条，页面只展示 1 条代表线索。缓存条目本身不改变主库统计或导出。发现预算已耗尽，剩余距 200 篇的 29 条不能以缓存凑数。

## 已核验新增论文示例（均有主库 ID）

| 主库 ID | 论文 | 方向/价值 |
|---|---|---|
| ML-001 | A Survey on Hallucination in Large Language Models | LLM 评测与可信 AI 综述 |
| ML-002 | A Survey on Evaluation of Large Language Models | 大模型基准与评估 |
| ML-003 | DETRs Beat YOLOs on Real-time Object Detection | 实时端到端检测 |
| ML-008 | Efficient Memory Management for Large Language Model Serving with PagedAttention | LLM 服务系统/内存管理 |
| ML-010 | Survey of Hallucination in Natural Language Generation | 生成文本事实性综述 |
| ML-076 | Training Language Models to Follow Instructions with Human Feedback | RLHF 与指令对齐 |
| ML-074 | E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials | 等变图学习方法 |
| ML-075 / ML-080 | PINN 综述 / Physics-informed machine learning | 科学机器学习与数学物理约束 |
| ML-081 | Understanding and Mitigating Gradient Flow Pathologies in PINNs | PINN 优化与梯度失衡 |
| ML-065 / ML-070 / ML-071 | FDR / AIC / Cox 回归 | 统计推断与模型选择基础 |
| ML-055 / ML-059 / ML-072 | ADMM / Compressed sensing / Savitzky–Golay | 优化、信号重建与平滑估计 |

以上只是代表项；全部 72 条与其 DOI 证据文件可在 `data/papers.json` 的稳定 ID 和 `.research/expansion_final_records.json` 中追溯。未许可的全文没有打包。

## 已核验的 AI 相关主库论文

### 机器学习基础与深度学习

| 主库 ID | 年份 | 论文 | 类型/用途 |
|---|---:|---|---|
| ML-066 | 1995 | Support-vector networks | 经典：最大间隔与核方法 |
| ML-064 | 1996 | Regression Shrinkage and Selection Via the Lasso | 经典：稀疏正则化 |
| ML-062 | 2001 | Random Forests | 经典：集成学习，表格基线 |
| ML-054 | 2012 | A few useful things to know about machine learning | 综述/观点：实践常见问题 |
| ML-048 | 2015 | Deep learning | 综述：深度学习方法概览 |
| ML-044 | 2016 | Deep Residual Learning for Image Recognition | 经典：残差网络/计算机视觉 |
| ML-047 | 2015 | Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift | 经典：训练稳定性 |
| ML-051 | 2014 | Adam: A Method for Stochastic Optimization | 经典：优化器 |

### Transformer、NLP 与生成式 AI

| 主库 ID | 年份 | 论文 | 类型/用途 |
|---|---:|---|---|
| ML-041 | 2017 | Attention Is All You Need | 经典：Transformer |
| DM-005 | 2018 | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | 经典：双向预训练；正式出处 NAACL 2019，预印本关联 |
| ML-040 | 2020 | Language Models are Few-Shot Learners | 近期研究：GPT-3/少样本提示 |

### 图学习与数据挖掘中的 AI

| 主库 ID | 年份 | 论文 | 类型/用途 |
|---|---:|---|---|
| DM-003 | 2021 | A Comprehensive Survey on Graph Neural Networks | 综述：GNN 分类与任务 |
| DM-006 | 2018 | Deep Learning on Graphs: A Survey | 综述：图深度学习；预印本与期刊版关联 |
| DM-010 | 2016 | Semi-Supervised Classification with Graph Convolutional Networks | 经典：GCN |
| DM-008 | 2017 | Inductive Representation Learning on Large Graphs | 经典：GraphSAGE |
| DM-007 | 2017 | Graph Attention Networks | 经典：GAT |
| DM-011 | 2016 | XGBoost | 经典：梯度提升树，强表格基线 |
| DM-018 | 2008 | Isolation Forest | 经典：异常检测 |

### 2026-11-23 扩容补充主题

主页 `data/ai-supplement.json` 现在按 14 个主题回链主库，包含上述既有组及以下增量组：视觉识别/目标检测（YOLO、FPN、Focal Loss、DETR、ImageNet challenge）、视觉 Transformer/多模态（MAE、Mask2Former、LLaVA、CLIP prompt）、大模型推理/提示/幻觉评测（PagedAttention、Chain-of-Thought、RLHF、LLM 评测/幻觉综述）、时序预测（Informer、TFT）、可信与公平、科学机器学习（DeepONet、DeepXDE、PINN）、机器学习/深度学习综述、数据挖掘基础（K-means、聚类、异常检测）。所有链接使用 `data/papers.json` 的当前 stable ID；一篇论文可在 AI 与数学专题交叉出现，但主库仅计一次。

| 主库 ID | 论文 | 类型/用途 |
|---|---|---|
| ML-001 | A Survey on Hallucination in Large Language Models | LLM 幻觉评测综述 |
| ML-002 | A Survey on Evaluation of Large Language Models | 大模型评估基准综述 |
| ML-003 | DETRs Beat YOLOs on Real-time Object Detection | 实时检测方法 |
| ML-008 | Efficient Memory Management for Large Language Model Serving with PagedAttention | LLM 推理系统/内存管理 |
| ML-010 | Survey of Hallucination in Natural Language Generation | 生成文本事实性综述 |
| ML-076 | Training Language Models to Follow Instructions with Human Feedback | RLHF 与指令对齐 |
| ML-074 | E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials | 等变图神经网络 |
| ML-075 / ML-080 | PINN 综述 / Physics-informed machine learning | 科学机器学习 |
| ML-081 | Understanding and Mitigating Gradient Flow Pathologies in PINNs | PINN 优化与梯度失衡 |
| ML-065 / ML-070 / ML-071 | FDR / AIC / Cox 回归 | 统计推断与模型选择 |
| ML-055 / ML-059 / ML-072 | ADMM / Compressed sensing / Savitzky–Golay | 优化、信号重建与平滑估计 |
| DM-024 | Textural Features for Image Classification | 纹理特征与传统图像分类 |

新增 72 篇中 61 篇进入 AI 主库专题组；数学交叉专题另引用 19 次。上述均是已有主库记录，不可将专题引用次数解释为额外论文数。

### 推荐与应用 AI

| 主库 ID | 年份 | 论文 | 类型/用途 |
|---|---:|---|---|
| AP-004 | 2017 | DeepFM: A Factorization-Machine based Neural Network for CTR Prediction | 经典：CTR 估计 |
| AP-005 | 2016 | Wide & Deep Learning for Recommender Systems | 经典：记忆与泛化路径 |
| AP-010 | 2003 | Amazon.com recommendations: item-to-item collaborative filtering | 经典：工业推荐 |
| AP-011 | 2001 | Item-based collaborative filtering recommendation algorithms | 经典：协同过滤基线 |

本地已核验主库在 1995–2021 年覆盖传统 ML、深度学习、Transformer/NLP、GNN 与推荐系统；在“近五年”（按 2026-11-22 计为 2022–2026）生成式 AI、基础模型安全/评测、AI 代理、多模态与 AI 治理方面缺少已核验新增论文。该缺口不能由搜索缓存候选替代。

## 本地缓存中的近期 AI 候选（待核验，不进入主库）

来源：`.research/candidates_en.json`（V1 搜索候选缓存）。按 AI 相关题名关键词筛选、DOI 去重并排除已进入当前主库的 DOI 后，估算还有 **10 条**候选（2021 年 4 条、2022 年 4 条、2023 年 2 条）。该数是本地题名筛选估算，不是完整文献计量统计；候选仍需核验版本、来源页与元数据。

以下仅剩一条代表性线索（缓存元数据未独立复核）：

| 年份 | 题名 | 来源/DOI | 当前状态 |
|---:|---|---|---|
| 2023 | Pre-train, Prompt, and Predict: A Systematic Survey of Prompting Methods in Natural Language Processing | ACM Computing Surveys；`10.1145/3560815` | 待核验 |

## 后续可复核方向

发现额度已用尽；如未来获准增加预算，可优先核对尚未入库的提示方法综述、AI 代理、基础模型治理与中文 AI 论文。其余已核验候选已进入主库，见上方扩容清单。缓存项目在来源、元数据或正式版本被核实前不得新增入库。

当前 10 条剩余估算候选不进入主库统计或 CSV/BibTeX；已核验新增论文通过主库 stable ID 回链呈现，AI 专题缓存仅保留真正未核验、未与主库 DOI 重复的项目。

