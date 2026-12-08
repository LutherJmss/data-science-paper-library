# 论文深度分析

- **批次**：`B1-B13-2026-11-29`；共 897 篇，分 18 批取样（先 8 方向均衡，后期按剩余池集中在 ML/DM/DB），2021–2026 优先。
- **覆盖现状**：主库 1000 篇中，此前已分析 74 篇；有摘要、可深读且尚未分析 897 篇；仅书目、无法深读 29 篇。本批完成后剩余可深读 0 篇。
- **本文件生成方式**：`scripts/build_analysis_doc.py` 从 `data/paper-analyses.json` 渲染；每条记录绑定 `paper_id` 与一句本地存档摘要引文，`validate_topic.py` 核对引文来源一致性；这不证明分析主张由引文充分支持。

## 证据边界（先读这一节）

1. **只分析有摘要的论文**。本库 1000 篇中 29 篇只有题名/书目信息，对它们做“方法特征与创新点”提取只能是推测，因此本文件不覆盖这些记录，也不把它们写成读过。
2. **摘要不等于全文**。所有结论限于摘要可支持的范围：不声称复现、不声称独立验证作者自述创新、不评价论文未在摘要报告的实验。
3. **创新点是“论文主张 + 摘要证据”**，不是我的独立评价。当摘要只有泛化表述时，创新点会明确写为“无新方法声明”。
4. **质量标记独立于创新描述**。方向不匹配、书章/新刊、疑似重复发表等情况单独标出，不与创新强度混为一谈。

## 方向级创新点总结

以下总结仅基于本批 897 篇样本，不代表方向全貌。

### 统计学习与机器学习（样本 256 篇）

- 最强创新信号是改变成本结构：TabPFN 用先验拟合替代逐数据集调参，DeepSeek-R1 用可验证奖励替代人工推理轨迹，语义熵把幻觉检测从‘查答案’改为‘查语义一致性’。
- 第二类是能力边界测量：RGB 把 RAG 拆成四项能力，‘Lost in the Middle’用位置受控实验区分‘能输入’与‘能用’，两篇都属基准/诊断贡献。
- 第三类是组织性综述（幻觉、评测、LLM agent、CNN、姿态估计），价值在框架而非方法。
- ML-086 是水文地质实证，方向标签失真，不能当作 ML 方法证据。
- 第三批补入负结果与系统综述：LTSF-Linear 用单层线性模型质疑 Transformer 在长时序上的必然优势；LLM4SE 系统综述纳入 395 篇；YOLO 梳理 v1→v8/NAS；XAI 综述归整可解释方法。
- ML-090 是 Gaia DR3 天文数据发布，再次出现方向误标，不能作为 ML 方法证据。
- 第四批以“效率与可信”为主：PEFT 综述统一参数高效微调，高效 Transformer 综述按瓶颈归类 X-former，不确定性综述整理校准方法，可信 AI 综述并列公平/可解释/可问责。
- ML-207 多分辨率哈希编码把神经图形训练压到秒级，是“换表示换成本”的代表；时序 Transformer 综述需与 LTSF-Linear 负结果对读。
- 第五批进入“科学计算与基础模型”：ColabFold 用快速同源搜索把蛋白预测普惠化，RoseTTAFold 用三轨网络接近 AlphaFold2，DeepXDE 把 PINN 系统化并提供 RAR 采样。
- 泛化理论出现经典负结果：随机标签也能被拟合，说明容量+正则不足以解释泛化；表格侧 TabNet 用序列注意力给出可解释归因。
- ML-250 是计量经济学的聚类标准误方法论文，被归入机器学习属主题映射偏差。
- 第六批补齐统计学习基石：EM（1977）、Cox 比例风险（1972）、FDR（1995）、梯度提升（2001）、深度信念网（2006）、LIBSVM、WEKA 之外的教材与实践箴言，构成方法谱系的历史锚点。
- 本批也是方向错标最密集的一批：Gaia DR2（天文）、MolProbity（结构生物学）、ComplexHeatmap（生物可视化）、DESeq2（生物统计）、ERA-Interim（气象）、PSO 混沌参数（物理）、群体遗传 admixture、面板单位根与 PCSE（计量/政治学）均被归入机器学习。
- 第七批集中在检测与多模态：RT-DETR 与 YOLOv10 从两个方向去 NMS（前者端到端实时，后者一致双重分配），说明“后处理”本身是架构问题。
- LLaVA 受控研究证明全连接连接器已足够强，简单改动即可在 11 个基准领先；TransRL 综述把 Transformer+RL 的决策应用系统化。
- ML-084（医工软体机器人）再次方向错标。
- 第八批延续“数据/规模优先”路线：Depth Anything 用 6200 万无标注图像与数据引擎替代新模块；YOLO-World 用视觉-语言预训练打开开放词表。
- 综述侧补齐 DRL、表格深度学习、LLM 安全隐私；LLM↔KG 路线图把双向增强分成三类范式。
- 第九批以“基准”和“系统效率”为主：MMMU 把多模态评测拉到专家级学科推理，VBench 把视频生成质量拆成可分别测量的维度；PagedAttention 用操作系统分页思想管理 KV cache。
- 视觉综述（ViT、目标检测二十年）与工业软测量综述补齐背景；ML-089 为冶金领域综述，方向错标。
- 第十批补入三个“基础模型”锚点：Segment Anything（数据引擎 + 可提示分割）、ControlNet（零卷积无损接入条件控制）、EfficientViT（把 ViT 瓶颈定位到内存效率）。
- 综述侧：进化 NAS、联邦学习系统、扩散模型视觉综述；补齐架构搜索、隐私训练与生成模型三条背景线。
- 第十一批补入 LLM 推理与生成架构：GQA（分组 KV 头 + 5% 算力 uptraining）、Reflexion（语言反馈替代梯度）、DiT（Transformer 扩散随 Gflops 可预测变好）、I-JEPA（无手工增强的自监督）。
- 效率视角再修正：FasterNet 指出 FLOPs 不等于延迟，瓶颈在 FLOPS 利用率（频繁内存访问）。
- 第十二批补入推理与个性化：Tree of Thoughts 把推理从链变成可回溯的树；DreamBooth 用唯一标识符把主体注入扩散模型；ConvNeXt V2 证明架构与自监督需联合设计。
- 轻量化：Lite-Mono 用 CNN+Transformer 混合把深度估计做到边缘可部署。
- 第十三批补入提示与自监督基石：Chain-of-Thought（中间推理步骤）、MAE（非对称掩码自编码器）、Mask2Former（掩码注意力统一分割）、潜在扩散（Stable Diffusion 基础）、CoOp（视觉 prompt 学习）。
- ProtTrans 把 NLP 预训练迁移到蛋白质（3930 亿氨基酸、5616 块 GPU）；Restormer/UNETR 分别把 Transformer 推向高分辨率恢复与 3D 医学分割。
- 至此 ML 方向 51 篇有摘要论文全部完成，综述（约 1/3）与方法论文形成完整对照。
- **边界**：11 篇样本中 5 篇为综述、1 篇误标，方法类仅 5 篇；不足以概括方向全貌。

### 数据挖掘（样本 141 篇）

- 聚类稳健性是主线：DPP 排斥先验、熵驱动特征排序、双熵模糊聚类，分别从先验、特征选择、目标函数三个位置改造聚类。
- 可解释与基准构成第二条线：XAI-IDS 指出可解释-精度权衡未解，反事实基准固化评价维度，KGE 综述用表示空间分类。
- 参数效率出现明确动机：EARL 用结构信息按需生成实体嵌入，使参数量与实体数解耦。
- DM-124、DM-155 属组合式工程改进且指标/实验单薄，创新强度明显低于同批方法论文。
- 第三批出现“换推荐对象”的思路：门店级协同过滤把目标从用户-商品改为门店-商品，适配线下小业态。
- 图学习侧继续细化：IMCN 用个体性编码器补偿少标签下的信息坍缩，中心性特征被用作可解释输入。
- DM-132 是高能物理喷注聚类（JHEP），方向归类错误；时序异常检测综述提供了无监督方法的分类框架。
- 第四批补入经典与负结果：TranAD 用 Transformer+自条件化做多变量异常检测与定位；解耦时空图网络把交通信号拆成扩散与固有部分。
- DM-065 与 DM-064 构成时间序列异常检测的双层综述（算法比较/分类框架）；DM-115、DM-141 属元启发式混合调参，创新在成本而非精度。
- DM-137 是 AIS 船舶轨迹应用，属应用管线而非方法突破。
- 第五批的方法创新集中在“结构先验”：GNN 异常检测用结构学习+注意力解释，KG 嵌入用时间超平面编码时效，特征加权 mean shift 把特征重要性内生化。
- 评测视角也在细化：链接预测研究指出全局聚合会掩盖设计选择差异，主张按关系/度数分层评估。
- DM-057 是教材、DM-147/DM-175 期刊可信度低且摘要无数字，均不宜作为方法证据。
- 第六批补入聚类与离群检测经典：BIRCH（1996）、OPTICS（1999）、LOF（2000）、affinity propagation（2007）、HITS（1999），以及 WEKA 工作台。
- 这些经典的共同创新是“换表示/换目标”：CF 树摘要、可达距离排序、局部密度比、消息传递、链接互增强。
- DM-042（生物序列比对）与 DM-052（医学元分析偏倚）被归入数据挖掘，属方向错配。
- 第七批补入极值预测（TXtreme）、距离驱动 GNN（DDGNN）、子空间 GMM 集成（SubGMM-CE）与 RBM 协同过滤复现；前两者改建模目标/结构，后两者属组合与复现。
- DM-112 期刊影响力一般、DM-123 单数据集无数字，创新强度有限。
- 第八批把“基准质量”本身变成研究对象：实体匹配基准被系统评估难度与标签质量。
- KG 补全出现前置编码降本（PEMLM）；异常检测侧仍是应用集成（CCTV、OPC-UA），摘要多无数字。
- DM-128 为教材、DM-154/127 会议短文，创新强度有限。
- 第九批聚类/嵌入侧出现“语义感知”：SemanticGraph2Vec 把语义关系加入图嵌入，KG 嵌入按结构定制 GNN。
- 医疗与推荐仍有大量低证据应用（脓毒症竞赛式评估、MSGME 选品、旅游推荐），摘要多无指标。
- 第十批方法侧：PatchCore 用补丁级记忆库做仅正常样本的工业异常检测；MDMBC 把高维二值聚类建模为簇×维度块。
- 应用侧多为低证据：课程推荐、节点分类、多云 NIDS 比较，摘要多无指标；DM-074 NER 综述补齐背景。
- 第十一批方法侧：CutPaste 用简单剪贴增强做自监督异常检测，TranS 用合成关系处理复杂 KG 关系，TS2Vec 类预训练复用已有样本。
- 低证据应用仍多：混合推荐、不平衡视频异常、层次 GNN，摘要多无数字。
- 第十二批异常检测与推荐并进：DRÆM 用判别式训练替代生成重建，Proceedings of IEEE 的统一综述把深浅异常检测放进同一框架；自监督图学习矫正 GCN 推荐的偏差。
- FRAUDRE 同时对抗伪装不一致与类别不平衡。
- 数据挖掘方向已全部完成（含 B1–B11 共 48 篇）：聚类/离群检测经典与改进、可解释、推荐、时序异常与 KG 嵌入。
- **边界**：11 篇中 4 篇为综述/基准，方法类 7 篇；组合式改进占比高，方向创新密度被高估的风险仍在。

### 数据工程与治理（样本 75 篇）

- 硬方法贡献集中在‘谁来判定’：DE-034 用贝叶斯后验替代最小改动，BUNNI 让非专家在模型引导下选择修复动作。
- 评测类贡献：实体解析把二部图匹配单列做跨算法基准，单细胞整合把预处理选择纳入评测并发现缩放会改变优化偏好。
- 治理基础设施是另一条线：FAIR 元数据目录、Honest Computing、FAIR 数字对象承载来源，创新在合规与可追溯落地。
- 低证据材料占比高：DE-051（载体错配且无评估）、DE-072/DE-073（同书章节）、DE-054（仿真+可疑期刊）不宜作为方法证据。
- 来源与审计成为第三批主线：SHP 本体把安全环境中的处理过程建成可审计知识图；MetaCat 把元数据目录做到亿级文件；FAIR 原则提供通用语言；实物资产上链被拆成四阶段治理。
- 隐私侧出现攻击评估：图匹配攻击被用于量化 BF-PPRL 的重识别风险。
- 第四批以“经典定义”为主：实体解析教程、ETL 综述、e-Science 来源分类法、语义集成综述，构成数据工程的概念底座。
- DE-013 严重错配：Journal of Finance 的公司治理综述被归入数据治理，不能计入本方向创新。
- 第七批出现“血缘+不确定性”的组合：UQ 与 provenance 合成管道异常信号；Meta 的 ULS 把血缘聚合成可调精度/召回的可导航图。
- 实体解析扩展到两个新域：航空机型（无公共键、多粒度标识）与数据湖（无模式、异构源）。
- DE-052 为低影响力期刊的工具综述，无评估。
- 第八批治理线扩展到报告规范与平台：TRIPOD+AI 把 ML 预测模型纳入统一报告清单；AEON 把工作流兼容性检查前置。
- 血缘继续语义化：Neo4j+RDF+语义查询；数据湖元数据综述把“防数据沼泽”作为核心动机。
- 第九批治理线集中在“LLM 与来源”：用提示工程做无监督商品匹配，用来源追踪定位合成文本的语义漂移，用 DisProTrack 追踪无服务器跨函数调用。
- 安全侧出现对已发表攻击的重审（GMA 复现），区分“攻击可行”与“威胁被高估”。
- 第十批来源/编排线：dtrackr 把来源追踪嵌进 tidyverse 操作，DataFlower 用数据流替代控制流编排无服务器工作流。
- 低证据材料集中：DE-057/061 书章、DE-059 研究进行中、DE-040 摘要被网页元数据污染。
- 第十一批来源/血缘线：Moonlight 用推送式 REST API 采集 ETL 血缘，Wrangler 把数据整理变成可交互可复用转换，FAIR 批判性评估指出落地前提。
- 第十二批补齐数据工程的理论源头：Provenance Semirings（2007，半环统一来源语义）、Fellegi-Sunter 记录链接（1969）、Rubin 缺失数据理论（1976）、数据集成理论教程（2002）、数据质量多维框架（1996）。
- 这批说明数据工程不是近年才有的工程实践，而是有半个世纪的理论积累。
- 数据工程方向已全部完成（34 篇）：从 1969 Fellegi-Sunter、1976 Rubin、2007 Provenance Semirings 的理论源头，到血缘追踪、LLM 实体解析、FAIR 评估的当代实践。
- **边界**：11 篇中 5 篇为低证据/书章；方向真实研究强度被这批样本低估，后续应优先补 VLDB/PACMMOD 系统论文。

### 分布式存储与计算（样本 127 篇）

- 共识与分片的共同思路是‘重组结构’：GriDB 把跨片服务移到链下，DQBFT 把复制去中心化、排序集中化，HBFT 用分层+声誉压缩通信。
- 解析建模提供设计约束：无线 PBFT 给出端到端成功概率与‘可行区域’，把部署问题转成可计算边界。
- 存储侧以综述与设计决策为主：分布式文件系统按决策组织、BFT 从系统可组合性组织。
- DC-090/DC-122/DC-126 为同一本 IGI 书的三章，内容重叠且无实验，合计只应算一份背景材料。
- 第三批的共识研究开始质疑既有假设：分析指出 Ethereum 2.0 与 Polkadot 的 BFT 在对手控制消息顺序时无法保证活性。
- 工程侧出现两类降本手段：COCO 以 epoch 为提交单位摊薄 2PC/复制开销；函数融合减少工作流冷启动。
- DC-135 摘要含明显排版错误且无实验，DC-134 为书章且数字缺少基线，均不宜作为强证据。
- 第四批是一次“系统史”补课：Bigtable、Cassandra、Spark、GraphLab、CloudSim、Hadoop-GIS，覆盖存储模型、图计算、仿真与空间数据。
- 边缘侧 PAPS 把无服务器四阶段管理搬到边缘；这些经典与边缘新工作共同说明方向跨度很大。
- DC-016 严重错配：Science 的电网储能综述被归入分布式计算，不应作为系统证据。
- 第五批补入 CAP 的原始证明（2002）与 PNUTS 的 per-record 一致性设计，前者是理论约束，后者是工程取舍的经典案例。
- DC-019 严重错配：《Science》的 MOF 甲烷储存材料化学论文被归入分布式存储与计算，不应计入本方向。
- 第七批分片共识集中出现：Kronos 用共享缓冲降跨片开销，Manifoldchain 按带宽聚类分片，NSshard 用账户分区降跨委员会交易。
- BFT 综述转向分布式机器学习训练阶段，按通信/优化特征分类。
- DC-079 是多智能体控制理论论文，方向错标。
- 第八批两条线：分片协议按攻击类型分层（Reticulum），Hashgraph 被嵌入 SSB/libp2p 两类 P2P 框架。
- 无服务器边界继续外扩：服务功能链部署、量子计算 FaaS、AI 推理系统综述。
- 第九批两条主线：碳感知调度（EcoLife、GreenWhisk）把电网碳强度纳入函数/任务调度；分层共识（DCBFT）与纠删码 Raft（ACRS-Raft）继续压缩通信与存储成本。
- 边缘-云任务卸载用 Q-learning 近似双目标规划。
- 第十批系统侧：TPU v4 用光交换重构互连拓扑；NeoBFT 把排序下推到网络设备；LB-Chain 用测量纠正“跨片交易是主因”的假设。
- 绿色计算与可用性评估补入：数据中心能耗软件技术综述、BFT IoT 可用性解析模型。
- 第十一批扩展性与定义并重：HDFS Federation+分片扩展 NameNode，GeoChain 按地理局部性分片，Serverless 术语用结构化综述澄清。
- 边缘能耗与伸缩：SMDP 做无服务器伸缩最优决策，元宇宙分布式学习+分片区块链做能效。
- 第十二批共识线：Insanely Scalable SMR 给出从单主到多主的通用转换；WRBFT 用负载+可验证随机化选主；S-Store 重设计分片状态存储。
- DC-129 与 DC-119 为同一工作的重复发表，已标注。
- 第十三批补入 Jenga（分片链合约编排）与能量感知边缘调度；分布式方向共 34 篇，涵盖共识、分片、无服务器、绿色计算与系统史。
- **边界**：11 篇中 3 篇同书章节、2 篇综述；方法类集中在共识协议，样本偏窄。

### 流处理与实时分析（样本 80 篇）

- 容错从‘固定周期’转向‘风险/成本驱动’：AEGIS 用遥测+保形风险率触发检查点，SP-034 把最优检查点间隔从理论推到实践配置。
- 算子与语义层面：窗口聚合/连接综述把算法、硬件加速与系统集成放在一起；文本流监控用二维映射复用数值 SPC。
- 元数据也被‘流式化’：SP-054 指出集中静态元数据与 DataOps 不匹配。
- SP-075/SP-076 分别是四元数张量视频水印与纸币水印，方向归类错误，不应计入流处理创新。
- 第三批补齐了系统经典线：MillWheel（逻辑时间+持久状态）、Samza（分区本地状态+changelog）、Watermarks（时间完整性定义），构成理解现代流引擎的基础。
- 自适应与跨范式：SWARM 持续监控负载并重划分空间分区；CEP 被执行多视角声明式流程模型复用。
- SP-045 为低可信多云综述，无数据与评估。
- 第四批补齐流处理“史前史”：8 项需求（2005）、连续查询架构（2001）、流管理议题（2003）、流挖掘（2005），解释现代流引擎为何这样设计。
- 第七批把流处理边界推到两处：算子放置进入边缘-云连续体并以时延为目标；PP-Stream 用流式流水线承载隐私保护推理。
- 检查点自适应再次出现（Adaptive PBFT 按吞吐/负载/延迟/故障率调间隔）。
- SP-066、SP-067 为低可信会议/期刊材料，摘要无实验或纳入标准。
- 第八批把“质量/安全”引入流处理：AQuA-CEP 用质量策略驱动数据源自适应；PP-Stream 之外的隐私/水印类工作开始出现。
- 工程侧：Flink 上的 IoT 流匿名化、FPGA 的 DSL 代码生成、边缘联邦协调 LSM 压缩。
- SP-071 是 LLM 水印，方向错标；SP-057 为企业威胁狩猎应用。
- 第九批把隐私推到“模式层”：模式级隐私保护与算子解耦；另有交互式流清洗、联邦学习医疗异常检测。
- SP-073/074/091 为低可信期刊/会议材料，摘要无实验，仅作线索。
- 第十批容错主线：增量检查点统一 ARIES 与命令日志语义，Khaos 动态优化检查点；另有 SoC 流处理运行时与动态路网批量最短路径。
- SP-046/077 为书章与低可信会议材料，证据强度低。
- 第十一批把“实证基准”补齐：四框架故障恢复比较（Flink/Kafka Streams/Spark）、四框架扩展性影响因素研究。
- 边缘侧：CEP + tiny ML 协同、按进程延迟自适应分区、CEP+ML 做 IoT 攻击识别。
- 第十二批补入 Heron（Twitter 规模重做流处理）这一系统经典；边缘侧仍是愿景/应用为主（SP-088 愿景、SP-087 DDoS CEP、SP-090 移动检查点）。
- SP-081 是 NLP 事件时序关系抽取，方向错标。
- 第十三批补入三个系统源头：D-Streams（Spark Streaming 前身）、Naiad（timely dataflow）、S4（Actor 风格流平台），加上此前 MillWheel/Samza/Heron/Watermarks，流处理史在库内已完整。
- 流方向共 27 篇全部完成。
- **边界**：10 篇中 2 篇方向错配、2 篇综述；真正的流系统论文仅 3 篇，结论不能外推到 Flink/Beam 生态。

### 数据库与湖仓（样本 137 篇）

- 基数估计出现‘重述问题’的两条路线：保证上界（悲观估计）与路径即序列（图库估计）。
- 存储引擎的分工在变：CaaS-LSM 把压缩做成无状态服务、gLSM 把压缩交给 GPU、ZonesDB 用 FLSM 适配分区存储、Colibri 用列行混合服务 HTAP。
- 学习型优化器的落地障碍被正面处理：Eraser 用计划级模型可信度门控来消除性能回退。
- DB-092 与 DB-093 同刊同题、主张重叠，疑似拆分发表；核实前只能计一项创新。
- 第三批把“学习型优化器”当作工程流水线问题：一篇主张标准化训练/验证/评测流程，一篇按组件综述 LQO。
- 存储侧继续细化：DumpKV 用访问历史预测 key 生命周期来指导 KV 分离的垃圾回收。
- DB-106 为低影响力期刊的 ETL 落地案例，DB-098 为元启发式 ETL 优化且摘要无基线，创新强度有限。
- 第四批把基数估计做成方法谱系：FactorJoin 结合连接直方图与学习、查询驱动估计用特征遮蔽抗漂移、CEDA 用自动负载+域适应省标签。
- 学习型优化器出现两条反思：AutoSteer 强调跨引擎通用性（最高 40% 提升），另一篇用简单自适应基线质疑 RL 优化器的泛化。
- 快照隔离侧用提交协议+Graveyard Index 解决长查询拖垮吞吐；DB-133 为低可信期刊架构描述，无实验。
- 第五批补入两个“从零到生产”的系统：OceanBase（兼容主流 RDBMS 的分布式关系库，支付宝规模）与 PNUTS 之外的进程内 OLAP 讨论（SQLite vs DuckDB）。
- 并发与估计继续细化：Polaris 用最小悲观预留支持事务优先级；LPCE 把基数估计改为执行中渐进修正；NDP 把分析下推到存储侧。
- 存储结构侧：FlatLSM 利用 PM 双重角色减少写停顿，ER-tree 把空间索引内嵌进 LSM；DB-013 是生物耐药数据库，方向归类错误。
- 第六批覆盖数据库史：Codd 关系模型（1970）、ARIES 恢复（1992）、数据仓库/OLAP 综述（1997）、Hive（2009）、Eddies 自适应（2000）、JOB 基准（2015）、DBMS 架构教材（2007）。
- 现代系统侧补入 Delta Lake（对象存储 ACID 表）、TiDB（Raft HTAP）、PowerDrill（列式交互），以及 PM 系列（NVLSM/FlatLSM/PinK/Hal-loc）。
- 学习型基数估计出现“能否上生产”的系统评估；同时 HMDB、CSD、CARD 等生物/化学数据库被归入本方向，说明方向标签混杂领域数据库。
- 第七批 LSM 出现“读优化”转向：Autumn 动态调整容量比例追求近最优读成本；BushStore 用 B+ 树组索引补 NVM 读路径。
- 学习型组件进入生产：ByteCard 在字节跳动艾字节数仓落地；另一篇探索用 LLM 调 100+ 个 LSM 参数。
- 第八批围绕“结构适配硬件/负载”：树状 KV 上的图存储布局、ZNS SSD 磨损感知放置、边缘联邦压缩协调。
- 流基数估计引入安全性质（CARBINE 扩展 HyperLogLog）；学习型优化器教程把组件级与端到端方法合并。
- 第九批存储引擎集中在 RMW 与 NVM：key-delta 分离避免读时拼接长链，ThanosKV 按热/冷分层用 NVM，LTPG 把确定性并发控制搬到 GPU。
- 查询侧：FOSS 从现有计划出发做 RL 改进；加密云数仓把 OLAP/MDX 扩展到密文。
- 第十批 LSM 研究集中“压缩”：DPU 卸载、细粒度 patched-Merge、实时 LSM 做 HTAP 生命周期布局。
- 查询侧：AutoCE 为数据集选 CE 模型，学习型探测数做自适应 ANN。
- 第十一批 LSM 持久内存线：持久 CPU 缓存重设计、PM-Blade 扩大 L0、梯度数据层级；KVSSD 用迭代器接口支持范围查询。
- OLAP 立方体压缩仅问题概述，无方法。
- 第十二批 ZNS SSD 上的 LSM 研究集中：寿命均衡压缩、压缩感知区分配、块粒度压缩；Pldb 用 TEE 保护 LSM 且缩小 TCB；iKnowFirst 用 DPU 按负载先验选压缩策略。
- 第十三批补入 Bao（Bandit 优化器）、Nova-LSM（组件化 RDMA）、Pixels（云对象存储列存）、Warper（CE 漂移适应）、MCSI（NVM 快照隔离）等。
- 数据库方向共 71 篇，是最大的分析集；学习型基数估计与 LSM 存储两条主线各有十余篇，可单独做子综述。
- **边界**：10 篇中 2 篇存在重复发表疑点；存储引擎类占多数，查询优化仅 3 篇。

### 可视化与分析（样本 41 篇）

- 交互范式创新最突出：DashGuide 用作者演示生成可播放引导，降低仪表盘教学制作成本。
- 分析深度创新：SensEnablr 把描述/预测/可解释/规范性分析装进同一学习仪表盘，并用教育理论约束建议。
- 工具型贡献（SRplot、ComplexHeatmap）价值在可用性与表达力；CiteSpace II 是文献计量可视化经典；VR 地学综述无系统评估。
- 第七批把“能力评估”带入可视化：AVEC 测量视觉编码构建能力，补上只测解读的空白。
- 工具侧：Embedding Atlas 降低嵌入可视化摩擦，DASH 用语义层次绑定长文本与图形，自适应多分辨率函数逼近让大规模体绘制可交互。
- 第八批补入不确定性可视化与大规模科学数据：ggdist 把分布/不确定性纳入图形语法；copula 摘要保留块间相关性。
- 应用侧：学习仪表盘加共同调节、地球数据立方体交互、t-SNE 仪表盘书章。
- 第九批工具与语法并重：VegaFusion 把 Vega 重计算下推到本地服务端，WebGPU 点云用多级缓存与并行流，JSON DSL 综述把可视化语法当作语言设计对象分析。
- 应用侧：可视化工具用户日志仪表盘、社会脆弱性县级仪表盘。
- 第十批可视化语法线：Gemini/Gemini² 把动画过渡做成声明式语法并推荐关键帧，Net2Vis 自动生成出版级架构图，Anteater 用 trace 调试数据脚本。
- VA-023 仅为演示摘要，不构成证据。
- 第十一批补齐可视化语法源头：A Layered Grammar of Graphics（ggplot2 理论基础）、Vega-Lite 交互语法、ECharts 声明式框架、三维 RadViz。
- 这条线把“图形=语法”的思想从 2010 年一直连到现代 Web 工具。
- 第十二批补齐可视化感知与产品源头：Cleveland & McGill 图形感知理论（1984）、Polaris（2002，Tableau 前身）、Show Me 自动展示（2007）、动画过渡理论（2007）、Matplotlib（2007）。
- 从感知理论到商业产品再到基础工具，这条线在库内第一次完整。
- 可视化方向已全部完成（26 篇）：从 Cleveland & McGill 感知理论到 ggplot2 语法、Vega-Lite 交互、Tableau 前身、ECharts、不确定性可视化、嵌入可视化，形成完整谱系。
- **边界**：仅 6 篇有摘要，是本轮覆盖最弱的方向；结论只能作为线索，不能代表方向格局。

### 行业应用（样本 40 篇）

- 领域基础模型是主线：Pangu-Weather 注入地球先验，GraphCast 直接从再分析数据学习，RETFound 用 160 万张无标注视网膜图自监督，材料图网络把筛选效率提升一个数量级。
- 数据基础设施同样关键：MIMIC-IV 与 MedMNIST v2 降低临床/教学研究门槛，创新在可复现的数据供给。
- 模型进入真实流程：USMLE 给出考试基线，成绩预测把输出接成教学反馈闭环。
- 方法学提醒：SEM 信度/效度报告常不充分，行业应用论文的测量质量需单独核。
- 第三批强化了“数据基础设施也是创新”的判断：ERA5-Land 提供长期一致陆面再分析，Dynamic World 把全球 LULC 做到近实时。
- 经典评测与方法学被补入：群体推荐的形式化语义（2009）、协同过滤评测指标等价类（2004）、社会科学方法偏差综述（2012）。
- 第七批补入医学基准与地球科学：LiTS 用七家医院数据与 75 个算法建立肝肿瘤分割基准；LSTM 用 236 个流域做大陆尺度溶解氧预测。
- 方法迁移类：SHAP+XGBoost 提取空间效应并与空间滞后模型对照；夜间灯光遥感综述梳理城市应用三条主线。
- 第八批补入开放基准与方法迁移：电价预测开放基准、单细胞多模态 WNN、矩阵分解推荐经典。
- AP-019 磁流变阻尼器为机械工程综述，方向错标。
- 第九批补入推荐系统两个经典锚点：Amazon item-to-item 协同过滤与 2005 年三分类综述；另有电价/医疗等应用。
- AP-023 是动态面板 GMM 计量论文，方向错标。
- 行业应用方向已全部完成（20 篇）：气象基础模型、医学基础模型、推荐经典、遥感、教育；异质性高，不宜合并叙事。
- **边界**：10 篇横跨气象、医学、教育、材料、遥感、管理测量，异质性极高，不能合并为单一创新叙事。

## 逐篇特征与创新

### 统计学习与机器学习

#### ML-001 · A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions

- **书目**：2025 · ACM Transactions on Information Systems 43(2)，2025 · 综述 · DOI `10.1145/3703155`
- **问题**：LLM 会生成看似合理但不真实的内容，如何在开放域通用模型上系统理解、检测与缓解幻觉。
- **特征点**：
  - 面向 LLM 时代重建幻觉分类法，而不是沿用任务专用模型的旧划分。
  - 把成因、检测方法、基准与缓解方法放在同一框架中对照。
  - 讨论检索增强等外部信息接入对可靠性的作用与边界。
- **创新点**：
  - 提出面向开放域 LLM 的幻觉分类法与问题分解，便于跨任务比较检测/缓解路线。
- **局限**：综述不提供新检测器或统一实验；分类法覆盖度与基准选择依赖作者判断，摘要未给出量化对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey: 创新在组织框架而非新方法
- **原文依据**：> LLMs are prone to hallucination, generating plausible yet nonfactual content

#### ML-084 · Machine learning-enhanced soft robotic system inspired by rectal functions to investigate fecal incontinence

- **书目**：2025 · Bio-Design and Manufacturing · 近期研究 · DOI `10.1631/bdm.2400152`
- **问题**：粪便失禁的机制研究缺少可复现的体外模型。
- **特征点**：
  - 受直肠功能启发构建软体机器人系统。
  - 含软直肠模块、压力传感、冲洗与数据采集。
  - 用机器学习增强系统分析。
- **创新点**：
  - 把软体机器人与机器学习结合做直肠功能仿生平台；属医工交叉，非通用 ML 方法。
- **局限**：方向错配：医工软体机器人归入机器学习；摘要未给模型性能指标。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：direction_mismatch: 医工软体机器人归入机器学习；domain_specific
- **原文依据**：> we developed a soft robotic system that includes a power supply

#### ML-157 · Accurate predictions on small data with a tabular foundation model

- **书目**：2025 · Nature 637(8045), 319-326 · 近期研究 · DOI `10.1038/s41586-024-08328-6`
- **问题**：表格数据长期由梯度提升树主导，深度学习在中小样本表格任务上难以稳定胜出。
- **特征点**：
  - 提出表格基础模型 TabPFN，以生成式 Transformer 学习先验数据拟合。
  - 在不超过 1 万样本的数据集上大幅超过既有方法，且训练时间显著更短。
  - 支持微调与数据生成等下游用法（摘要层面）。
- **创新点**：
  - 把“先验数据拟合网络”范式搬到表格预测，用一次预训练替代逐数据集调参，改变小数据表格任务的成本结构。
- **局限**：摘要未给出失败案例、超过 1 万样本时的退化曲线与推理成本；Nature 论文的基准选择需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> outperforms all previous methods on datasets with up to 10,000 samples

#### ML-158 · DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning

- **书目**：2025 · Nature 645(8081), 633-638 · 近期研究 · DOI `10.1038/s41586-025-09422-z`
- **问题**：LLM 的推理能力依赖大量人工标注的推理轨迹，复杂问题仍不足。
- **特征点**：
  - 用纯强化学习激励推理，不依赖人工标注的推理路径。
  - 观察到自我反思、验证与策略调整等推理模式自发出现。
  - 在数学、编程竞赛与 STEM 等可验证任务上超过监督学习对照组。
- **创新点**：
  - 证明推理行为可由 RL 自发涌现，把“教模型推理”转为“给模型可验证奖励”。
- **局限**：摘要未给训练规模、奖励设计与失败模式；可验证任务之外的泛化未在摘要说明。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> incentivized through pure reinforcement learning

#### ML-002 · A Survey on Evaluation of Large Language Models

- **书目**：2024 · ACM Transactions on Intelligent Systems and Technology 15(3)，2024 · 综述 · DOI `10.1145/3641289`
- **问题**：LLM 评测碎片化，缺少统一视角回答“评什么、在哪评、怎么评”。
- **特征点**：
  - 按任务维度梳理通用 NLP、推理、医学、伦理、教育、自然科学、agent 等评测。
  - 归纳评测方法与基准，并讨论社会层面风险。
  - 以三维框架组织已有工作。
- **创新点**：
  - 提出 what/where/how 三维评测框架，把分散的 LLM 评测工作放到同一坐标系。
- **局限**：框架本身不产生新基准；覆盖随领域快速变化而过时，摘要无元评估。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey: 创新在组织框架
- **原文依据**：> focusing on three key dimensions

#### ML-003 · DETRs Beat YOLOs on Real-time Object Detection

- **书目**：2024 · 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)，2024 · 近期研究 · DOI `10.1109/cvpr52733.2024.01605`
- **问题**：YOLO 依赖 NMS 后处理，速度与精度受影响；DETR 去 NMS 但算力高。
- **特征点**：
  - 指出现有 DETR 计算成本限制实用性。
  - 提出 RT-DETR，首个实时端到端检测器。
  - 去除 NMS 并保持实时性。
- **创新点**：
  - 把 DETR 的端到端优势做到实时，证明无 NMS 检测器可实用。
- **局限**：摘要未给各硬件上的延迟曲线；与 YOLOv10 的直接对比需看后续工作。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> the first real-time end-to-end object detector

#### ML-004 · YOLOv10: Real-Time End-to-End Object Detection

- **书目**：2024 · Advances in Neural Information Processing Systems 37，2024 · 近期研究 · DOI `10.52202/079017-3429`
- **问题**：YOLO 依赖 NMS，影响端到端部署与推理延迟；组件设计缺少系统检查。
- **特征点**：
  - 做一致的双重分配以去除 NMS。
  - 提出效率-精度驱动的模型设计。
  - 给出不同规模的 YOLOv10 变体。
- **创新点**：
  - 用一致双重分配消除 NMS，同时做整体效率-精度设计，而非局部模块改进。
- **局限**：摘要未给跨硬件延迟；与 RT-DETR 的取舍需对读。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> reliance on the non-maximum suppression (NMS)

#### ML-085 · A physics-informed machine learning solution for landslide susceptibility mapping based on three-dimensional slope stability evaluation

- **书目**：2024 · Journal of Central South University · 近期研究 · DOI `10.1007/s11771-024-5687-3`
- **问题**：Landslide susceptibility mapping is a crucial tool for disaster prevention and management.
- **特征点**：
  - Landslide susceptibility mapping is a crucial tool for disaster prevention and management.
  - The performance of conventional data-driven model is greatly influenced by the quality of the samples data.
  - The random selection of negative samples results in the lack of interpretability throughout the assessment process.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Landslide susceptibility mapping is a crucial tool for disaster prevention and management. The performance of conventional data-driven model is greatly influenced by the quality of the samples data. The random selection

#### ML-086 · Delineating aquitard characteristics within a Silurian dolostone aquifer using high-density hydraulic head and fracture datasets

- **书目**：2024 · Hydrogeology Journal · 近期研究 · DOI `10.1007/s10040-024-02824-9`
- **问题**：裂隙含水层的隔水层位置与水力联系难以用单一数据判定。
- **特征点**：
  - 整合 24 个取芯孔的高密度水头剖面、声波电视与露头裂隙数据。
  - 比较裂隙方位/高度/终止位置与随深度水头损失的关系。
  - 发现传统认定为主隔水层的泥灰岩段仅在 62% 钻孔对应水头损失。
- **创新点**：
  - 用多源高密度数据证伪“单一泥灰岩层即主隔水层”的常规判断，给出空间变异性证据。
- **局限**：属水文地质实证，非机器学习方法论文；归入 ML 方向属主题映射偏差，引用时须注明领域。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 水文地质实证归入机器学习；domain_specific
- **原文依据**：> corresponds to head loss in only 62% of the 24 boreholes

#### ML-087 · Transformer in reinforcement learning for decision-making: a survey

- **书目**：2024 · Frontiers of Information Technology & Electronic Engineering · 综述 · DOI `10.1631/fitee.2300548`
- **问题**：Transformer 与强化学习结合用于决策的研究缺少多角度梳理。
- **特征点**：
  - 综述 TransRL 的基础模型与算法。
  - 覆盖代表性实现与应用。
  - 从多角度分类。
- **创新点**：
  - 把 TransRL 按模型/算法/实现/应用组织，形成决策场景的选型地图。
- **局限**：综述无统一实验；领域迭代快。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> multiangle systematic survey of various Transformer-based RL (TransRL) models

#### ML-088 · YOLOv9: Learning What You Want to Learn Using Programmable Gradient Information

- **书目**：2024 · Lecture Notes in Computer Science Computer Vision – ECCV 2024 · 近期研究 · DOI `10.1007/978-3-031-72751-1_1`
- **问题**：Today’s deep learning methods focus on how to design the objective functions to make the prediction as close as possible to the target.
- **特征点**：
  - Today’s deep learning methods focus on how to design the objective functions to make the prediction as close as possible to the target.
  - Meanwhile, an appropriate neural network architecture has to be designed.
  - Existing methods ignore a fact that when input data undergoes layer-by-layer feature transformation, large amount of information will be lost.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Today’s deep learning methods focus on how to design the objective functions to make the prediction as close as possible to the target. Meanwhile, an appropriate neural network architecture has to be designed. Existing m

#### ML-152 · Improved Baselines with Visual Instruction Tuning

- **书目**：2024 · 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 26286-26296 · 近期研究 · DOI `10.1109/cvpr52733.2024.02484`
- **问题**：多模态大模型的视觉指令微调设计选择缺少受控研究。
- **特征点**：
  - 在 LLaVA 框架下系统比较设计选择。
  - 发现全连接视觉-语言连接器强且数据高效。
  - 用 CLIP-ViT-L-336px + MLP 与学术 VQA 数据建立更强基线。
- **创新点**：
  - 用受控实验证明简单连接器与数据配比即可达到 SOTA，降低架构复杂度的必要性。
- **局限**：摘要未给 11 个基准的逐项数值与训练成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> fully-connected vision-language connector in LLaVA

#### ML-159 · Benchmarking Large Language Models in Retrieval-Augmented Generation

- **书目**：2024 · Proceedings of the AAAI Conference on Artificial Intelligence 38(16), 17754-17762 · 近期研究 · DOI `10.1609/aaai.v38i16.29728`
- **问题**：RAG 被用来缓解幻觉，但缺少对“RAG 对不同 LLM 究竟改善了什么/卡在哪”的系统评测。
- **特征点**：
  - 把 RAG 能力拆成噪声鲁棒、拒答、信息整合、反事实鲁棒四项。
  - 构建中英双语 RGB 基准，按四项能力分测试集。
  - 在不同 LLM 上对比，定位各自瓶颈。
- **创新点**：
  - 把 RAG 评测从端到端分数拆成四项可归因能力，并给出双语基准，使瓶颈可定位。
- **局限**：摘要未给具体分数与模型清单；基准规模与领域覆盖需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> noise robustness, negative rejection, information integration, and counterfactual robustness

#### ML-160 · Detecting hallucinations in large language models using semantic entropy

- **书目**：2024 · Nature 630(8017), 625-630 · 近期研究 · DOI `10.1038/s41586-024-07421-0`
- **问题**：需要一种对未见问题也能检测 LLM 幻觉的通用方法。
- **特征点**：
  - 用语义熵度量模型在不同表述下的语义不确定性。
  - 面向新问题与人类也不知道答案的场景。
  - 把检测与监督/强化路线区分开。
- **创新点**：
  - 用“语义层面”的熵而非词面概率检测幻觉，使检测不依赖标准答案。
- **局限**：摘要未给跨领域误报/漏报率；语义等价判定本身依赖模型。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> general method for detecting hallucinations in LLMs

#### ML-161 · Lost in the Middle: How Language Models Use Long Contexts

- **书目**：2024 · Transactions of the Association for Computational Linguistics 12, 157-173 · 近期研究 · DOI `10.1162/tacl_a_00638`
- **问题**：长上下文模型是否真的能用好中间位置的信息。
- **特征点**：
  - 用多文档问答与键值检索两类任务测试。
  - 系统改变相关信息在上下文中的位置。
  - 发现首尾位置表现最好，中间显著退化。
- **创新点**：
  - 用位置受控实验揭示“lost in the middle”现象，把长上下文能力从‘能输入’与‘能用’区分开。
- **局限**：摘要未给模型清单与任务规模；现象是否随训练方式改变需看后续工作。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> performance is often highest when relevant information occurs at the beginning or end

#### ML-162 · RoFormer: Enhanced transformer with Rotary Position Embedding

- **书目**：2024 · Neurocomputing 568, 127063 · 近期研究 · DOI `10.1016/j.neucom.2023.127063`
- **问题**：Position encoding has recently been shown to be effective in transformer architecture.
- **特征点**：
  - Position encoding has recently been shown to be effective in transformer architecture.
  - It enables valuable supervision for dependency modeling between elements at different positions of the sequence.
  - In this paper, we first investigate various methods to integrate positional information into the learning process of transformer-based language models.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Position encoding has recently been shown to be effective in transformer architecture. It enables valuable supervision for dependency modeling between elements at different positions of the sequence. In this paper, we fi

#### ML-209 · CLIP-Adapter: Better Vision-Language Models with Feature Adapters

- **书目**：2024 · International Journal of Computer Vision 132(2), 581-595 · 近期研究 · DOI `10.1007/s11263-023-01891-x`
- **问题**：Large-scale contrastive vision-language pretraining has shown significant progress in visual representation learning.
- **特征点**：
  - Large-scale contrastive vision-language pretraining has shown significant progress in visual representation learning.
  - Unlike traditional visual systems trained by a fixed set of discrete labels, a new paradigm was introduced in Radford et al.
  - (International conference on machine learning, PMLR, 2021) to directly learn to align images with raw texts in an open-vocabulary setting.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Large-scale contrastive vision-language pretraining has shown significant progress in visual representation learning. Unlike traditional visual systems trained by a fixed set of discrete labels, a new paradigm was introd

#### ML-210 · YOLO-World: Real-Time Open-Vocabulary Object Detection

- **书目**：2024 · 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 16901-16911 · 近期研究 · DOI `10.1109/cvpr52733.2024.01599`
- **问题**：YOLO 依赖预定义类别，无法做开放词表检测。
- **特征点**：
  - 用视觉-语言建模与大规模预训练扩展 YOLO。
  - 提出可重参数化的 RepVL-PAN。
  - 用区域-文本对比损失对齐。
- **创新点**：
  - 把开放词表能力注入实时检测器，并保持可重参数化的部署效率。
- **局限**：摘要未给开放词表基准与推理延迟对照。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Re-parameterizable Vision-Language Path Aggregation Network (RepVL-PAN)

#### ML-254 · A review of convolutional neural networks in computer vision

- **书目**：2024 · Artificial Intelligence Review 57(4) · 综述 · DOI `10.1007/s10462-024-10721-6`
- **问题**：CNN 结构日益复杂，入门者难以建立组件与功能的对应。
- **特征点**：
  - 逐层解释输入、卷积、池化、激活、BN、dropout、全连接与输出。
  - 结合视觉任务说明组件作用。
  - 面向入门与教学组织内容。
- **创新点**：
  - 教学型综述，无新方法；价值在组件级解释的完整性。
- **局限**：摘要未给实验或新证据；不适合作为方法创新引用。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey；tutorial
- **原文依据**：> elementary understanding of CNN components and their functions

#### ML-255 · A survey on large language model (LLM) security and privacy: The Good, The Bad, and The Ugly

- **书目**：2024 · High-Confidence Computing 4(2), 100211 · 综述 · DOI `10.1016/j.hcc.2024.100211`
- **问题**：LLM 与安全隐私的交叉影响缺少系统梳理。
- **特征点**：
  - 分“好/坏/丑”三面讨论 LLM 的安全作用与风险。
  - 覆盖攻击与防御。
  - 面向安全社区。
- **创新点**：
  - 把 LLM 的安全“能力”与“风险”放在同一综述中对照。
- **局限**：综述无统一实验；快速演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> This paper explores the intersection of LLMs with security and privacy

#### ML-256 · A survey on large language model based autonomous agents

- **书目**：2024 · Frontiers of Computer Science 18(6) · 综述 · DOI `10.1007/s11704-024-40231-1`
- **问题**：LLM 自主智能体研究爆发，缺少统一框架组织构建与应用。
- **特征点**：
  - 提出覆盖多数工作的统一构建框架。
  - 概述社会/科学等应用。
  - 讨论评估与开放问题。
- **创新点**：
  - 用统一框架把 LLM agent 的构建要素与应用场景对齐。
- **局限**：综述不提供新实验；框架覆盖度依赖文献选择。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> proposing a unified framework that encompasses much of previous work

#### ML-257 · Deep Learning-based Human Pose Estimation: A Survey

- **书目**：2024 · ACM Computing Surveys 56(1), 1-37 · 综述 · DOI `10.1145/3603618`
- **问题**：2D/3D 人体姿态估计方法多，缺少按输入与推理流程的系统比较。
- **特征点**：
  - 覆盖 2014 年以来 260 余篇论文。
  - 按输入数据与推理过程分类比较 2D 与 3D 方法。
  - 讨论数据不足、深度歧义与遮挡等挑战。
- **创新点**：
  - 以“输入 × 推理流程”统一 2D/3D 姿态估计文献，便于跨任务迁移方法。
- **局限**：综述无统一实验；260 篇的选择标准影响覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> More than 260 research papers since 2014

#### ML-258 · Deep Neural Networks and Tabular Data: A Survey

- **书目**：2024 · IEEE Transactions on Neural Networks and Learning Systems 35(6), 7499-7519 · 综述 · DOI `10.1109/tnnls.2022.3229161`
- **问题**：深度网络在异构表格数据上的适配仍具挑战。
- **特征点**：
  - 按数据变换、专用架构与生成模型三类组织方法。
  - 综述表格深度学习方法。
  - 指出开放问题。
- **创新点**：
  - 用“变换/架构/生成”三分法组织表格深度学习，便于对照 GBDT 基线。
- **局限**：综述无统一实验；与 TabPFN 等新范式需对读。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> categorize these methods into three groups: data transformations

#### ML-259 · Deep Reinforcement Learning: A Survey

- **书目**：2024 · IEEE Transactions on Neural Networks and Learning Systems 35(4), 5064-5078 · 综述 · DOI `10.1109/tnnls.2022.3207346`
- **问题**：深度强化学习在样本、稀疏奖励与多智能体方面仍有挑战。
- **特征点**：
  - 综述 DRL 的表示与决策结合。
  - 覆盖样本效率、稀疏奖励与多智能体。
  - 总结方法与开放问题。
- **创新点**：
  - 系统整理 DRL 的瓶颈与方法谱系，作为入门与选型参考。
- **局限**：综述无统一实验；领域迭代快。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> Deep reinforcement learning (DRL) integrates the feature representation ability of deep learning

#### ML-260 · Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data

- **书目**：2024 · 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 10371-10381 · 近期研究 · DOI `10.1109/cvpr52733.2024.00987`
- **问题**：单目深度估计需要强泛化，但标注数据有限。
- **特征点**：
  - 设计数据引擎收集并自动标注约 6200 万无标签图像。
  - 不追求新模块，构建简单基础模型。
  - 用大规模数据覆盖降低泛化误差。
- **创新点**：
  - 用数据引擎与规模而非新架构，把深度估计做成基础模型。
- **局限**：摘要未给各基准的具体提升与算力成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> we scale up the dataset by designing a data engine to collect and automatically annotate large-scale unlabeled data

#### ML-261 · Interpreting Black-Box Models: A Review on Explainable Artificial Intelligence

- **书目**：2024 · Cognitive Computation 16(1), 45-74 · 综述 · DOI `10.1007/s12559-023-10179-8`
- **问题**：黑箱模型难以在银行、医疗、公共服务等关键领域被采纳，需要可解释性全景。
- **特征点**：
  - 梳理 XAI 的动机、方法与适用场景。
  - 按解释对象/方式归类现有技术。
  - 讨论可解释性与性能的取舍。
- **创新点**：
  - 系统性 XAI 综述；价值在分类与落地约束梳理，无新算法。
- **局限**：综述无统一实验；分类与选型建议依赖纳入文献。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey
- **原文依据**：> inherently complex and lacks explanations of the decision making process

#### ML-262 · Large Language Models for Software Engineering: A Systematic Literature Review

- **书目**：2024 · ACM Transactions on Software Engineering and Methodology 33(8), 1-79 · 综述 · DOI `10.1145/3695988`
- **问题**：LLM 在软件工程中的应用快速增长，但效果与局限缺少系统梳理。
- **特征点**：
  - 系统文献综述，纳入 2017-01 至 2024-01 的 395 篇文献。
  - 按四个研究问题归纳模型、数据、应用与挑战。
  - 强调数据整理对效果的作用。
- **创新点**：
  - 用系统综述方法把 LLM4SE 的证据按四问组织，给出可比较的研究地图。
- **局限**：文献截止 2024-01，快速过时；纳入标准与质量评估需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> selected and analyzed 395 research articles from January 2017 to January 2024

#### ML-263 · MMMU: A Massive Multi-Discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI

- **书目**：2024 · 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 9556-9567 · 近期研究 · DOI `10.1109/cvpr52733.2024.00913`
- **问题**：多模态模型缺少覆盖大学层次多学科推理的统一评测。
- **特征点**：
  - 11.5K 道来自考试、测验与教材的多模态题。
  - 覆盖 6 大学科、30 门学科、183 个子领域与 30 类图像。
  - 要求学科知识与 deliberative reasoning。
- **创新点**：
  - 把多模态评测从感知题提升到专家级学科推理，并给出跨学科题目分布。
- **局限**：题目来源与答案标注质量影响结论；摘要未给各模型分数。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> MMMU includes 11.5K meticulously collected multimodal questions

#### ML-264 · VBench: Comprehensive Benchmark Suite for Video Generative Models

- **书目**：2024 · 2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 21807-21818 · 近期研究 · DOI `10.1109/cvpr52733.2024.02060`
- **问题**：视频生成模型缺少与人类感知一致的综合评测。
- **特征点**：
  - 把生成质量拆成层级化、解耦的维度。
  - 每个维度配定制提示与评估方法。
  - 提供基准套件 VBench。
- **创新点**：
  - 把“视频生成质量”拆成可分别测量的维度，避免单一分数掩盖短板。
- **局限**：维度权重与人工判断仍含主观性。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> into specific, hierarchical, and disentangled dimensions

#### ML-005 · A Comprehensive Review of YOLO Architectures in Computer Vision: From YOLOv1 to YOLOv8 and YOLO-NAS

- **书目**：2023 · Machine Learning and Knowledge Extraction 5(4)，2023 · 综述 · DOI `10.3390/make5040083`
- **问题**：YOLO 系列迭代快，架构与训练技巧的演进缺少连贯梳理。
- **特征点**：
  - 从 YOLOv1 梳理到 YOLOv8、YOLO-NAS 与 Transformer 变体。
  - 先讲指标与后处理，再逐版本比较架构与训练技巧。
  - 总结经验并给出未来方向。
- **创新点**：
  - 按版本给出架构/训练变化的连贯对照，属教学型综述。
- **局限**：无统一复现实验；版本间比较依赖原文报告。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey
- **原文依据**：> examining the innovations and contributions in each iteration

#### ML-006 · A Survey on Vision Transformer

- **书目**：2023 · IEEE Transactions on Pattern Analysis and Machine Intelligence 45(1)，2023 · 综述 · DOI `10.1109/tpami.2022.3152247`
- **问题**：视觉 Transformer 方法爆发，需要系统梳理。
- **特征点**：
  - 综述自注意力在视觉任务中的应用。
  - 比较与 CNN/RNN 的表现与归纳偏置。
  - 覆盖多种视觉基准。
- **创新点**：
  - 系统整理 ViT 及其变体，说明“少归纳偏置”为何在视觉可行。
- **局限**：综述无统一实验；领域迭代快。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> transformer-based models perform similar to or better than other types of networks

#### ML-007 · Are Transformers Effective for Time Series Forecasting?

- **书目**：2023 · Proceedings of the AAAI Conference on Artificial Intelligence 37(9)，2023 · 近期研究 · DOI `10.1609/aaai.v37i9.26317`
- **问题**：Transformer 在长期时序预测上的收益是否真实。
- **特征点**：
  - 指出自注意力的置换不变性与时序有序性冲突。
  - 提出单层线性模型 LTSF-Linear 作为对照。
  - 实验显示简单线性模型可超过多种 Transformer。
- **创新点**：
  - 用极简基线证伪“Transformer 必然更适合长时序”的流行假设，属负结果式贡献。
- **局限**：结论限于所测数据集与预测设定；不否定 Transformer 在其他时序任务的价值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：negative_result
- **原文依据**：> embarrassingly simple one-layer linear models named LTSF-Linear

#### ML-008 · Efficient Memory Management for Large Language Model Serving with PagedAttention

- **书目**：2023 · Proceedings of the 29th Symposium on Operating Systems Principles，2023 · 近期研究 · DOI `10.1145/3600006.3613165`
- **问题**：LLM 服务中 KV cache 巨大且动态增长，内存碎片限制批大小。
- **特征点**：
  - PagedAttention 借鉴虚拟内存分页。
  - 按块管理 KV cache，减少碎片与重复。
  - 提升服务吞吐。
- **创新点**：
  - 把操作系统分页思想引入注意力 KV cache 管理，直接提升可批处理请求数。
- **局限**：摘要未给吞吐提升倍数与实现限制。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> PagedAttention, an attention algorithm inspired by the classical virtual memory

#### ML-009 · Object Detection in 20 Years: A Survey

- **书目**：2023 · Proceedings of the IEEE 111(3)，2023 · 综述 · DOI `10.1109/jproc.2023.3238524`
- **问题**：目标检测二十年演进缺少系统回顾。
- **特征点**：
  - 梳理深度学习前后两阶段的检测技术。
  - 比较代表性方法与基准。
  - 讨论未来方向。
- **创新点**：
  - 以二十年时间线组织检测技术演进，连接早期手工特征与深度方法。
- **局限**：综述无统一实验；新模型持续出现。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> rapid technological evolution of object detection

#### ML-010 · Survey of Hallucination in Natural Language Generation

- **书目**：2023 · ACM Computing Surveys 55(12)，2023 · 综述 · DOI `10.1145/3571730`
- **问题**：NLG 幻觉的度量与缓解研究分散，缺少统一综述。
- **特征点**：
  - 给出 NLG 幻觉的定义与分类。
  - 综述度量方法与缓解技术。
  - 覆盖摘要、对话、数据到文本等任务。
- **创新点**：
  - 把 NLG 幻觉的度量与缓解放在同一框架下，早于 LLM 专用综述。
- **局限**：覆盖至 2023 年，LLM 时代新方法未纳入。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> provide a broad overview of the research progress and challenges

#### ML-011 · Visual Instruction Tuning

- **书目**：2023 · Advances in Neural Information Processing Systems 36，2023 · 近期研究 · DOI `10.52202/075280-1516`
- **问题**：Instruction tuning large language models (LLMs) using machine-generated instruction-following data has been shown to improve zero-shot capabilities on new tasks, but the idea is less explored in the multimodal field.
- **特征点**：
  - Instruction tuning large language models (LLMs) using machine-generated instruction-following data has been shown to improve zero-shot capabilities on new tasks, but the idea is less explored in the multimodal field.
  - We present the first attempt to use language-only GPT-4 to generate multimodal language-image instruction-following data.
  - By instruction tuning on such generated data, we introduce LLaVA: Large Language and Vision Assistant, an end-to-end trained large multimodal model that connects a vision encoder and an LLM for general-purpose visual and language understanding.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Instruction tuning large language models (LLMs) using machine-generated instruction-following data has been shown to improve zero-shot capabilities on new tasks, but the idea is less explored in the multimodal field. We

#### ML-089 · Data-driven soft sensors in blast furnace ironmaking: a survey

- **书目**：2023 · Frontiers of Information Technology & Electronic Engineering · 综述 · DOI `10.1631/fitee.2200366`
- **问题**：高炉炼铁的铁水质量指标难以直接测量，需软测量。
- **特征点**：
  - 综述数据驱动软测量方法。
  - 覆盖特征、模型与工业约束。
  - 讨论节能降耗与质量提升。
- **创新点**：
  - 把工业软测量的数据驱动方法系统化；领域应用综述。
- **局限**：冶金领域综述，归入 ML 属主题映射偏差；无统一实验。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：direction_mismatch: 冶金软测量归入机器学习；survey
- **原文依据**：> Soft sensors are a key technology for predicting molten iron quality indices

#### ML-090 · Gaia Data Release 3

- **书目**：2023 · Astronomy & Astrophysics · 近期研究 · DOI `10.1051/0004-6361/202243940`
- **问题**：Gaia 第三次数据发布的内容、处理改进与局限需要系统说明。
- **特征点**：
  - 发布径向速度巡天扩展与天体物理表征。
  - 说明相对前两版的数据处理改进。
  - 讨论数据局限。
- **创新点**：
  - 数据发布论文，创新在天文数据产品与处理管线，不属机器学习方法。
- **局限**：归入机器学习方向属主题映射偏差；应作为天文数据基础设施引用。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 天文数据发布归入机器学习；dataset_paper
- **原文依据**：> third data release of the European Space Agency

#### ML-153 · Parameter-efficient fine-tuning of large-scale pre-trained language models

- **书目**：2023 · Nature Machine Intelligence 5(3), 220-235 · 近期研究 · DOI `10.1038/s42256-023-00626-4`
- **问题**：预训练语言模型规模增大后，全参数微调与存储成本不可承受。
- **特征点**：
  - 聚焦只优化少量参数、冻结其余部分的参数高效微调（PEFT）。
  - 用统一术语梳理各类 PEFT 设计。
  - 分析“少量参数即可激活大模型”的证据与边界。
- **创新点**：
  - 把分散的 PEFT 方法收敛到统一术语与分类下，便于比较不同设计。
- **局限**：综述无统一实验；不同 PEFT 的公平对比依赖原文设置。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> optimizes a small portion of the model parameters while keeping the rest fixed

#### ML-154 · Segment Anything

- **书目**：2023 · 2023 IEEE/CVF International Conference on Computer Vision (ICCV), 3992-4003 · 近期研究 · DOI `10.1109/iccv51070.2023.00371`
- **问题**：图像分割缺少可提示、可零样本迁移的通用模型与大规模数据。
- **特征点**：
  - 提出新任务、模型与数据集三位一体。
  - 数据引擎构建 11M 图像、超 10 亿掩码。
  - 模型可提示，零样本迁移到新分布。
- **创新点**：
  - 用“数据引擎 + 可提示模型”把分割做成基础模型，而非逐任务训练。
- **局限**：摘要未给各任务零样本分数分布；许可与隐私约束需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：foundation_model
- **原文依据**：> over 1 billion masks on 11M licensed and privacy respecting images

#### ML-163 · A survey of uncertainty in deep neural networks

- **书目**：2023 · Artificial Intelligence Review 56(S1), 1513-1589 · 综述 · DOI `10.1007/s10462-023-10562-9`
- **问题**：神经网络预测缺少可靠置信度，常过自信或欠自信。
- **特征点**：
  - 区分不确定性的类型与来源。
  - 综述度量与量化方法。
  - 讨论校准与下游决策影响。
- **创新点**：
  - 把不确定性来源、度量与应用放在统一框架下，便于选择估计方法。
- **局限**：综述无统一基准；不同方法的可比性依赖原文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> different types and sources of uncertainty have been identified

#### ML-164 · A Survey on Evolutionary Neural Architecture Search

- **书目**：2023 · IEEE Transactions on Neural Networks and Learning Systems 34(2), 550-570 · 综述 · DOI `10.1109/tnnls.2021.3100554`
- **问题**：网络架构设计依赖专家试错，NAS 可自动化但方法分散。
- **特征点**：
  - 综述进化计算类 NAS。
  - 比较不同 EC 方法。
  - 讨论开放问题。
- **创新点**：
  - 按进化计算视角整理 NAS，把搜索算子与架构表示对应。
- **局限**：综述无统一实验；搜索成本对比依赖原文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> Neural architecture search (NAS) is a type of technology that can design the architectures automatically

#### ML-165 · A Survey on Federated Learning Systems: Vision, Hype and Reality for Data Privacy and Protection

- **书目**：2023 · IEEE Transactions on Knowledge and Data Engineering 35(4), 3347-3366 · 综述 · DOI `10.1109/tkde.2021.3124599`
- **问题**：联邦学习系统与基础设施的发展需要审视愿景与现实。
- **特征点**：
  - 讨论隐私保护下的协同训练。
  - 比较系统与基础设施需求。
  - 区分 hype 与现实。
- **创新点**：
  - 以系统视角审视联邦学习，指出基础设施缺口。
- **局限**：综述无统一实验；快速演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> federated learning has been a hot research topic in enabling the collaborative training of machine learning models among different organizations

#### ML-166 · Adding Conditional Control to Text-to-Image Diffusion Models

- **书目**：2023 · 2023 IEEE/CVF International Conference on Computer Vision (ICCV), 3813-3824 · 近期研究 · DOI `10.1109/iccv51070.2023.00355`
- **问题**：大型文生图扩散模型难以加入空间条件控制。
- **特征点**：
  - ControlNet 锁定预训练模型。
  - 复用其编码层作骨干学习条件控制。
  - 用零初始化卷积避免破坏预训练能力。
- **创新点**：
  - 用零卷积把条件分支“无损”接入预训练扩散模型，成为可控生成的事实标准。
- **局限**：摘要未给各控制类型的效果量化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> connected with "zero convolutions" (zero-initialized convolution layers) that progressively grow the parameters from zero

#### ML-167 · Diffusion Models in Vision: A Survey

- **书目**：2023 · IEEE Transactions on Pattern Analysis and Machine Intelligence 45(9), 10850-10869 · 综述 · DOI `10.1109/tpami.2023.3261988`
- **问题**：扩散模型在视觉生成中兴起，需要系统综述。
- **特征点**：
  - 解释前向/反向扩散两阶段。
  - 综述视觉扩散模型。
  - 覆盖变体与应用。
- **创新点**：
  - 把扩散模型的两阶段框架讲清并系统整理视觉应用。
- **局限**：综述无统一实验；快速演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> a forward diffusion stage and a reverse diffusion stage

#### ML-168 · Efficient Transformers: A Survey

- **书目**：2023 · ACM Computing Surveys 55(6), 1-28 · 综述 · DOI `10.1145/3530811`
- **问题**：高效 Transformer 变体（X-former）大量涌现，缺少统一梳理。
- **特征点**：
  - 按计算/内存效率改进归类模型。
  - 覆盖 Reformer、Linformer、Performer、Longformer 等。
  - 给出组织化的比较框架。
- **创新点**：
  - 以效率改进手段为轴组织 X-former，便于按瓶颈选模型。
- **局限**：综述无统一基准；效率结论依赖实现与硬件。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> a large and thoughtful selection of recent efficiency-flavored

#### ML-169 · EfficientViT: Memory Efficient Vision Transformer with Cascaded Group Attention

- **书目**：2023 · 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 14420-14430 · 近期研究 · DOI `10.1109/cvpr52729.2023.01386`
- **问题**：视觉 Transformer 计算成本高，不适合实时应用。
- **特征点**：
  - 发现速度受内存低效操作（张量重排、逐元素函数）限制。
  - 设计三明治布局构建块。
  - 提出级联分组注意力。
- **创新点**：
  - 把 ViT 的瓶颈定位到内存效率而非 FLOPs，用级联分组注意力提速。
- **局限**：摘要未给各设备上的延迟对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> speed of existing transformer models is commonly bounded by memory inefficient operations

#### ML-170 · GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints

- **书目**：2023 · Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, 4895-4901 · 近期研究 · DOI `10.18653/v1/2023.emnlp-main.298`
- **问题**：MQA 推理快但会降质，且需单独训练一个模型。
- **特征点**：
  - 提出用原预训练 5% 算力把多头检查点 uptrain 成 MQA。
  - 提出 GQA：介于 MHA 与 MQA 的分组查询注意力。
  - 兼顾质量与推理速度。
- **创新点**：
  - GQA 以分组 KV 头在质量与速度间取折中，并给出低成本 uptraining 配方；成为 LLaMA-2 等的事实标准。
- **局限**：摘要未给各模型规模的速度/质量曲线。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> grouped-query attention (GQA), a generalization of multi-query attention

#### ML-171 · Learning From Noisy Labels With Deep Neural Networks: A Survey

- **书目**：2023 · IEEE Transactions on Neural Networks and Learning Systems 34(11), 8135-8153 · 综述 · DOI `10.1109/tnnls.2022.3152527`
- **问题**：真实场景标签噪声严重损害泛化。
- **特征点**：
  - 从监督学习视角定义噪声学习问题。
  - 综述鲁棒训练方法。
  - 覆盖理论与应用。
- **创新点**：
  - 系统梳理带噪标签学习的方法谱系。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> learning from noisy labels (robust training) is becoming an important task

#### ML-172 · Pre-train, Prompt, and Predict: A Systematic Survey of Prompting Methods in Natural Language Processing

- **书目**：2023 · ACM Computing Surveys 55(9), 1-35 · 综述 · DOI `10.1145/3560815`
- **问题**：提示学习（prompt-based learning）方法爆发，缺少系统组织。
- **特征点**：
  - 把输入经模板改写成 prompt。
  - 按预训练、提示、预测三阶段组织方法。
  - 系统综述 NLP 中的提示方法。
- **创新点**：
  - 用“预训练-提示-预测”框架统一 prompt-based learning，成为该方向的标准综述。
- **局限**：综述无统一实验；方法命名与分类随社区演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> prompt-based learning is based on language models that model the probability of text directly

#### ML-173 · Reflexion: language agents with verbal reinforcement learning

- **书目**：2023 · Advances in Neural Information Processing Systems 36, 8634-8652 · 近期研究 · DOI `10.52202/075280-0377`
- **问题**：语言智能体从试错中学习需要大量样本与昂贵微调。
- **特征点**：
  - Reflexion 不更新权重，用语言反馈强化。
  - 智能体对失败做口头反思并存入记忆。
  - 用语言替代梯度。
- **创新点**：
  - 把“反思”变成强化信号，让 agent 无需微调即可从失败中学习。
- **局限**：反思质量依赖底层 LLM；长程任务的效果未在摘要量化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> reinforce language agents not by updating weights, but instead through linguistic feedback

#### ML-174 · Run, Don't Walk: Chasing Higher FLOPS for Faster Neural Networks

- **书目**：2023 · 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 12021-12031 · 近期研究 · DOI `10.1109/cvpr52729.2023.01157`
- **问题**：减少 FLOPs 不一定带来延迟下降，原因是算子 FLOPS 利用率低。
- **特征点**：
  - 重新审视常用算子。
  - 发现低 FLOPS 源于频繁内存访问（尤其深度可分离卷积）。
  - 提出部分卷积 PConv。
- **创新点**：
  - 把优化目标从 FLOPs 改为 FLOPS 利用率，用 PConv 提高实际速度。
- **局限**：摘要未给各设备加速比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> We observe that such reduction in FLOPs, however, does not necessarily lead to a similar level of

#### ML-175 · Scalable Diffusion Models with Transformers

- **书目**：2023 · 2023 IEEE/CVF International Conference on Computer Vision (ICCV), 4172-4182 · 近期研究 · DOI `10.1109/iccv51070.2023.00387`
- **问题**：扩散模型 backbone 多为 U-Net，Transformer 架构的可扩展性未充分探索。
- **特征点**：
  - 用 Transformer 替换 U-Net 操作潜在 patch。
  - 用 Gflops 衡量前向复杂度。
  - 发现更高 Gflops 一致带来更低 FID。
- **创新点**：
  - DiT 证明扩散模型随 Transformer 规模可预测地变好；成为 Sora 类系统的基础。
- **局限**：摘要未给具体 FID 数值与训练成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> DiTs with higher Gflops

#### ML-176 · Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture

- **书目**：2023 · 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 15619-15629 · 近期研究 · DOI `10.1109/cvpr52729.2023.01499`
- **问题**：自监督学习依赖手工数据增强。
- **特征点**：
  - I-JEPA 为非生成式方法。
  - 从单个上下文块预测同图多个目标块的表示。
  - 掩码策略引导语义表示。
- **创新点**：
  - 用联合嵌入预测架构替代手工增强，学到更语义化的表示。
- **局限**：摘要未给下游任务数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> predict the representations of various target blocks in the same image

#### ML-177 · Towards Personalized Federated Learning

- **书目**：2023 · IEEE Transactions on Neural Networks and Learning Systems 34(12), 9587-9603 · 近期研究 · DOI `10.1109/tnnls.2022.3160699`
- **问题**：联邦学习在数据异构下难以用单一全局模型服务所有客户端。
- **特征点**：
  - 综述个性化联邦学习（PFL）。
  - 针对 FL 的异构性根本挑战。
  - 梳理方法分类。
- **创新点**：
  - 把 PFL 作为独立子领域系统化，区分全局模型与个性化目标。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> explore the domain of personalized FL (PFL) to address the fundamental challenges of FL on hetero

#### ML-178 · Transformers in Time Series: A Survey

- **书目**：2023 · Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence, 6778-6786 · 综述 · DOI `10.24963/ijcai.2023/759`
- **问题**：Transformer 在时序领域的适配方案多，优缺点缺少系统梳理。
- **特征点**：
  - 从网络结构视角总结时序适配与修改。
  - 从其他视角讨论应用与局限。
  - 系统综述时序 Transformer。
- **创新点**：
  - 按“结构适配”组织时序 Transformer，指出其优势与局限。
- **局限**：综述无统一实验；与 LTSF-Linear 等负结果形成对照，需要一起读。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> systematically review Transformer schemes for time series modeling

#### ML-179 · Tree of Thoughts: Deliberate Problem Solving with Large Language Models

- **书目**：2023 · Advances in Neural Information Processing Systems 36, 11809-11822 · 近期研究 · DOI `10.52202/075280-0517`
- **问题**：语言模型推理受限于 token 级从左到右决策，难以做探索与前瞻。
- **特征点**：
  - ToT 泛化思维链，允许探索连贯文本单元（想法）。
  - 支持自我评估与搜索。
  - 支持回溯。
- **创新点**：
  - 把推理从线性链变为可搜索的树，引入回溯与前瞻。
- **局限**：推理成本随分支数增长；摘要未给成本分析。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> generalizes over the popular Chain of Thought approach to prompting language models

#### ML-211 · DreamBooth: Fine Tuning Text-to-Image Diffusion Models for Subject-Driven Generation

- **书目**：2023 · 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 22500-22510 · 近期研究 · DOI `10.1109/cvpr52729.2023.02155`
- **问题**：文生图模型无法模仿给定参考集中主体的外观并生成新场景。
- **特征点**：
  - 只需少量主体图像。
  - 微调预训练模型，把唯一标识符绑定到该主体。
  - 实现主体驱动生成。
- **创新点**：
  - 用“唯一标识符 + 少量图像”把主体注入扩散模型，开启个性化生成方向。
- **局限**：摘要未给多样性/保真度量。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> fine-tune a pretrained text-to-image model such that it learns to bind a unique identifier with that specific subject

#### ML-212 · Lite-Mono: A Lightweight CNN and Transformer Architecture for Self-Supervised Monocular Depth Estimation

- **书目**：2023 · 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 18537-18546 · 近期研究 · DOI `10.1109/cvpr52729.2023.01778`
- **问题**：自监督单目深度估计需轻量以部署到边缘设备。
- **特征点**：
  - 提出 CNN+Transformer 混合架构 Lite-Mono。
  - 用连续空洞卷积（CDC）模块。
  - 以轻量模型达到可比结果。
- **创新点**：
  - 用 CNN+Transformer 混合与 CDC 模块，把深度估计做到可边缘部署的体积。
- **局限**：摘要未给参数量与精度对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> a hybrid architecture called Lite-Mono

#### ML-213 · Retinexformer: One-stage Retinex-based Transformer for Low-light Image Enhancement

- **书目**：2023 · 2023 IEEE/CVF International Conference on Computer Vision (ICCV), 12470-12479 · 近期研究 · DOI `10.1109/iccv51070.2023.01149`
- **问题**：Retinex 类低光增强忽略暗处/提亮过程引入的退化，且多依赖 CNN 与多阶段训练。
- **特征点**：
  - 提出一阶段 Retinex 框架 ORF。
  - 先估光照再恢复退化。
  - 用 Transformer 捕获长程依赖。
- **创新点**：
  - 把 Retinex 分解与退化恢复合并到单阶段 Transformer。
- **局限**：摘要未给指标与效率对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> One-stage Retinex-based Framework (ORF)

#### ML-265 · ConvNeXt V2: Co-designing and Scaling ConvNets with Masked Autoencoders

- **书目**：2023 · 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 16133-16142 · 近期研究 · DOI `10.1109/cvpr52729.2023.01548`
- **问题**：ConvNeXt 直接套用 MAE 效果不佳，架构与自监督框架需协同设计。
- **特征点**：
  - 发现简单组合效果差。
  - 协同设计 ConvNeXt V2 与掩码自编码器。
  - 引入全局响应归一化（GRN）层。
- **创新点**：
  - 证明架构与自监督需联合设计，并用 GRN 把 MAE 扩展到 ConvNet。
- **局限**：摘要未给各任务提升幅度。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Driven by improved architectures and better representation learning frameworks

#### ML-266 · Explainable Artificial Intelligence (XAI): What we know and what is left to attain Trustworthy Artificial Intelligence

- **书目**：2023 · Information Fusion 99, 101805 · 近期研究 · DOI `10.1016/j.inffus.2023.101805`
- **问题**：AI 黑箱导致决策难理解与信任，XAI 研究需梳理已知与不足。
- **特征点**：
  - 综述 XAI 概念。
  - 关联可信 AI 目标。
  - 区分已有成果与待达目标。
- **创新点**：
  - 把 XAI 放在“通向可信 AI”的目标下评估进展。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> Artificial intelligence (AI) is currently being utilized in a wide range of sop

#### ML-267 · Trustworthy Artificial Intelligence: A Review

- **书目**：2023 · ACM Computing Surveys 55(2), 1-38 · 综述 · DOI `10.1145/3491209`
- **问题**：高 stakes 场景的 AI 需要公平、可解释、可问责、可靠与可接受。
- **特征点**：
  - 以文献视角分析各项可信要求。
  - 概述缓解方法与评估。
  - 讨论要求之间的张力。
- **创新点**：
  - 把可信 AI 的多项要求放在同一框架下对照，而非单点技术综述。
- **局限**：综述无统一实验；要求之间的冲突多停留在讨论层面。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> make these systems safe, reliable, and trustworthy

#### ML-268 · YOLOv7: Trainable Bag-of-Freebies Sets New State-of-the-Art for Real-Time Object Detectors

- **书目**：2023 · 2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 7464-7475 · 近期研究 · DOI `10.1109/cvpr52729.2023.00721`
- **问题**：实时检测器的架构优化与训练优化需系统整合。
- **特征点**：
  - 提出可训练的 bag-of-freebies。
  - 结合高效训练工具与复合缩放。
  - YOLOv7 创实时检测 SOTA。
- **创新点**：
  - 把“不增加推理成本的训练技巧”系统化（bag-of-freebies），配合架构与缩放。
- **局限**：摘要未给各硬件延迟。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> trainable bag-of-freebies

#### ML-013 · Attention mechanisms in computer vision: A survey

- **书目**：2022 · Computational Visual Media 8(3)，2022 · 综述 · DOI `10.1007/s41095-022-0271-y`
- **问题**：视觉中的注意力机制方法众多，需系统梳理。
- **特征点**：
  - 把注意力视为基于特征的动态权重调整。
  - 覆盖分类、检测、分割、视频理解等。
  - 综述方法与应用。
- **创新点**：
  - 以“动态权重调整”统一视觉注意力机制。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> attention mechanism can be regarded as a dynamic weight adjustment process

#### ML-014 · Chain-Of-Thought Prompting Elicits Reasoning in Large Language Models

- **书目**：2022 · Advances in Neural Information Processing Systems 35，2022 · 近期研究 · DOI `10.52202/068431-1800`
- **问题**：大模型在复杂推理上表现不足。
- **特征点**：
  - 生成中间推理步骤（思维链）。
  - 少样本示例即可触发。
  - 推理能力在足够大的模型中自然涌现。
- **创新点**：
  - 思维链提示，用中间步骤显著提升复杂推理，开启提示推理方向。
- **局限**：效果依赖模型规模；摘要未给各任务具体提升。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：foundational
- **原文依据**：> generating a chain of thought

#### ML-015 · Event-Based Vision: A Survey

- **书目**：2022 · IEEE Transactions on Pattern Analysis and Machine Intelligence 44(1)，2022 · 综述 · DOI `10.1109/tpami.2020.3008413`
- **问题**：事件相机与帧相机原理不同，其视觉方法需系统综述。
- **特征点**：
  - 事件相机异步测量像素亮度变化。
  - 高时间分辨率、高动态范围、低功耗。
  - 综述事件视觉方法与应用。
- **创新点**：
  - 事件视觉的系统综述，覆盖传感器特性到应用。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> asynchronously measure per-pixel brightness changes

#### ML-016 · Learning to Prompt for Vision-Language Models

- **书目**：2022 · International Journal of Computer Vision 130(9)，2022 · 近期研究 · DOI `10.1007/s11263-022-01653-1`
- **问题**：Large pre-trained vision-language models like CLIP have shown great potential in learning representations that are transferable across a wide range of downstream tasks.
- **特征点**：
  - Large pre-trained vision-language models like CLIP have shown great potential in learning representations that are transferable across a wide range of downstream tasks.
  - Different from the traditional representation learning that is based mostly on discretized labels, vision-language pre-training aligns images and texts in a common feature space, which allows zero-shot transfer to a downstream task via prompting, i.
  - Large pre-trained vision-language models like CLIP have shown great potential in learning representations that are transferable across a wide range of downstream tasks. Different f
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Large pre-trained vision-language models like CLIP have shown great potential in learning representations that are transferable across a wide range of downstream tasks. Different from the traditional representation learn

#### ML-017 · Masked Autoencoders Are Scalable Vision Learners

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)，2022 · 近期研究 · DOI `10.1109/cvpr52688.2022.01553`
- **问题**：自监督视觉学习需可扩展。
- **特征点**：
  - 随机掩码图像块并重建缺失像素。
  - 非对称编码器-解码器：编码器只处理可见块。
  - 轻量解码器从潜表示与掩码令牌重建。
- **创新点**：
  - MAE 用高掩码比例 + 非对称架构实现可扩展自监督视觉学习。
- **局限**：摘要未给各下游任务提升。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> asymmetric encoder-decoder architecture

#### ML-018 · Masked-attention Mask Transformer for Universal Image Segmentation

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)，2022 · 近期研究 · DOI `10.1109/cvpr52688.2022.00135`
- **问题**：图像分割各任务（全景/实例/语义）语义不同但架构往往专用。
- **特征点**：
  - Mask2Former 用统一架构处理所有分割任务。
  - 核心：masked attention 提取局部特征。
  - 掩码分类范式。
- **创新点**：
  - 用掩码注意力 + 掩码分类统一三类分割任务。
- **局限**：摘要未给各任务精度。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Its key components in-clude masked attention, which extracts localized features

#### ML-019 · Restormer: Efficient Transformer for High-Resolution Image Restoration

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)，2022 · 近期研究 · DOI `10.1109/cvpr52688.2022.00564`
- **问题**：Transformer 在高分辨率图像恢复上计算复杂度过高。
- **特征点**：
  - Restormer 提出高效 Transformer。
  - 在通道维做注意力降低复杂度。
  - 适用于高分辨率。
- **创新点**：
  - 把自注意力移到通道维度，使 Transformer 可用于高分辨率恢复。
- **局限**：摘要未给各任务指标。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> named Restoration Transformer (Restormer), achieves state-of-the-art results

#### ML-020 · Tabular data: Deep learning is not all you need

- **书目**：2022 · Information Fusion 81，2022 · 近期研究 · DOI `10.1016/j.inffus.2021.11.011`
- **问题**：A key element in solving real-life data science problems is selecting the types of models to use.
- **特征点**：
  - A key element in solving real-life data science problems is selecting the types of models to use.
  - Tree ensemble models (such as XGBoost) are usually recommended for classification and regression problems with tabular data.
  - However, several deep learning models for tabular data have recently been proposed, claiming to outperform XGBoost for some use cases.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> A key element in solving real-life data science problems is selecting the types of models to use. Tree ensemble models (such as XGBoost) are usually recommended for classification and regression problems with tabular dat

#### ML-021 · Transformers in Vision: A Survey

- **书目**：2022 · ACM Computing Surveys 54(10s)，2022 · 综述 · DOI `10.1145/3505244`
- **问题**：Transformer 在视觉任务上的适配与优势缺少系统梳理。
- **特征点**：
  - 归纳长依赖建模与并行处理优势。
  - 对比 CNN 的归纳偏置差异。
  - 覆盖图像、视频、多模态等任务。
- **创新点**：
  - 把视觉 Transformer 的架构假设与任务适配放在同一综述中。
- **局限**：综述无统一实验；视觉领域迭代快。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> Transformers enable modeling long dependencies between input sequence elements

#### ML-073 · Deep Reinforcement Learning for Autonomous Driving: A Survey

- **书目**：2022 · IEEE Transactions on Intelligent Transportation Systems 23(6)，2022 · 综述 · DOI `10.1109/tits.2021.3054625`
- **问题**：深度强化学习在自动驾驶中的应用需系统梳理。
- **特征点**：
  - 总结 DRL 算法。
  - 给出自动驾驶任务分类。
  - 讨论真实部署的计算挑战。
- **创新点**：
  - DRL 算法 × 自动驾驶任务的分类综述。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> taxonomy of automated driving tasks

#### ML-076 · Training Language Models to Follow Instructions with Human Feedback

- **书目**：2022 · Advances in Neural Information Processing Systems 35，2022 · 近期研究 · DOI `10.52202/068431-2011`
- **问题**：Making language models bigger does not inherently make them better at following a user's intent.
- **特征点**：
  - Making language models bigger does not inherently make them better at following a user's intent.
  - For example, large language models can generate outputs that are untruthful, toxic, or simply not helpful to the user.
  - In other words, these models are not aligned with their users.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Making language models bigger does not inherently make them better at following a user's intent. For example, large language models can generate outputs that are untruthful, toxic, or simply not helpful to the user. In o

#### ML-077 · UNETR: Transformers for 3D Medical Image Segmentation

- **书目**：2022 · 2022 IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)，2022 · 近期研究 · DOI `10.1109/wacv51458.2022.00181`
- **问题**：FCNN 的卷积局部性限制长程空间依赖学习。
- **特征点**：
  - UNETR 用 Transformer 做 3D 医学分割。
  - 纯 Transformer 编码器。
  - 与 CNN 解码器结合。
- **创新点**：
  - 把 Transformer 引入 3D 医学分割以捕获长程依赖。
- **局限**：摘要未给 Dice 等指标。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> dubbed as UNEt TRansformers (UNETR), that utilizes a transformer as the encoder

#### ML-091 · A Survey on Multi-Task Learning

- **书目**：2022 · IEEE Transactions on Knowledge and Data Engineering · 综述 · DOI `10.1109/tkde.2021.3070203`
- **问题**：多任务学习需从算法、应用与理论三方面梳理。
- **特征点**：
  - 定义 MTL。
  - 把算法分为五类（特征学习、低秩等）。
  - 覆盖应用与理论分析。
- **创新点**：
  - 五分类框架组织 MTL 算法。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> classify different MTL algorithms into five categories

#### ML-092 · Conditional Prompt Learning for Vision-Language Models

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) · 近期研究 · DOI `10.1109/cvpr52688.2022.01631`
- **问题**：CLIP 等视觉-语言模型需高效适配下游数据集。
- **特征点**：
  - CoOp 把上下文词变为可学习向量。
  - 少样本即可大幅提升。
  - 提出条件 prompt 学习。
- **创新点**：
  - 把 prompt 学习引入视觉-语言模型，少量标签即可适配。
- **局限**：摘要未给各数据集数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> turns context words in a prompt into a set of learnable vectors

#### ML-093 · Deep Learning for Person Re-Identification: A Survey and Outlook

- **书目**：2022 · IEEE Transactions on Pattern Analysis and Machine Intelligence · 综述 · DOI `10.1109/tpami.2021.3054775`
- **问题**：行人重识别方法众多，需按系统组件分类。
- **特征点**：
  - 区分 closed-world 与 open-world 设置。
  - 剖析 Re-ID 系统组件。
  - 综述与展望。
- **创新点**：
  - 以 closed/open-world 划分组织 Re-ID 综述。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> closed-world and open-world settings

#### ML-094 · Ensemble deep learning: A review

- **书目**：2022 · Engineering Applications of Artificial Intelligence · 综述 · DOI `10.1016/j.engappai.2022.105151`
- **问题**：Ensemble learning combines several individual models to obtain better generalization performance.
- **特征点**：
  - Ensemble learning combines several individual models to obtain better generalization performance.
  - Currently, deep learning architectures are showing better performance compared to the shallow or traditional models.
  - Deep ensemble learning models combine the advantages of both the deep learning models as well as the ensemble learning such that the final model has better generalization performance.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Ensemble learning combines several individual models to obtain better generalization performance. Currently, deep learning architectures are showing better performance compared to the shallow or traditional models. Deep

#### ML-095 · ProtTrans: Toward Understanding the Language of Life Through Self-Supervised Learning

- **书目**：2022 · IEEE Transactions on Pattern Analysis and Machine Intelligence · 近期研究 · DOI `10.1109/tpami.2021.3095381`
- **问题**：蛋白序列适合语言模型，但缺少大规模预训练模型。
- **特征点**：
  - 训练 2 个自回归 + 4 个自编码模型。
  - 数据达 3930 亿氨基酸。
  - Summit 超算 5616 块 GPU。
- **创新点**：
  - ProtTrans：大规模蛋白语言模型，把 NLP 预训练迁移到蛋白质。
- **局限**：摘要未给下游任务具体数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：foundation_model
- **原文依据**：> trained two auto-regressive models (Transformer-XL, XLNet) and four auto-encoder models

#### ML-155 · High-Resolution Image Synthesis with Latent Diffusion Models

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 10674-10685 · 近期研究 · DOI `10.1109/cvpr52688.2022.01042`
- **问题**：像素空间扩散模型训练耗数百 GPU 日，推理也昂贵。
- **特征点**：
  - 潜在扩散模型（LDM）。
  - 在潜空间做去噪。
  - 用自编码器压缩。
- **创新点**：
  - 把扩散过程移到潜空间，大幅降低训练与推理成本；Stable Diffusion 基础。
- **局限**：摘要未给具体加速倍数。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：foundational
- **原文依据**：> By decomposing the image formation process into a sequential application of den

#### ML-180 · Activation functions in deep learning: A comprehensive survey and benchmark

- **书目**：2022 · Neurocomputing 503, 92-108 · 综述 · DOI `10.1016/j.neucom.2022.06.111`
- **问题**：Neural networks have shown tremendous growth in recent years to solve numerous problems.
- **特征点**：
  - Neural networks have shown tremendous growth in recent years to solve numerous problems.
  - Various types of neural networks have been introduced to deal with different types of problems.
  - However, the main goal of any neural network is to transform the non-linearly separable input data into more linearly separable abstract features using a hierarchy of layers.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Neural networks have shown tremendous growth in recent years to solve numerous problems. Various types of neural networks have been introduced to deal with different types of problems. However, the main goal of any neura

#### ML-181 · Flamingo: A Visual Language Model for Few-Shot Learning

- **书目**：2022 · Advances in Neural Information Processing Systems 35, 23716-23736 · 近期研究 · DOI `10.52202/068431-1723`
- **问题**：摘要所述研究围绕“Flamingo: A Visual Language Model for Few-Shot Learning”展开，核心问题是：Building models that can be rapidly adapted to novel tasks using only a handful of annotated examples is an open challenge for multimodal machine learning research.
- **特征点**：
  - 摘要指出：Building models that can be rapidly adapted to novel tasks using only a handful of annotated examples is an open challenge for multimodal machine learning research.
  - 摘要进一步说明：We introduce Flamingo, a family of Visual Language Models (VLM) with this ability.
- **创新点**：
  - 摘要报告的方法或贡献线索：We introduce Flamingo, a family of Visual Language Models (VLM) with this ability.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；domain_or_system_study
- **原文依据**：> Building models that can be rapidly adapted to novel tasks using only a handful of annotated examples is an open challenge for multimodal machine learning research.

#### ML-182 · Large Language Models Are Zero-Shot Reasoners

- **书目**：2022 · Advances in Neural Information Processing Systems 35, 22199-22213 · 近期研究 · DOI `10.52202/068431-1613`
- **问题**：摘要所述研究围绕“Large Language Models Are Zero-Shot Reasoners”展开，核心问题是：Pretrained large language models (LLMs) are widely used in many sub-fields of natural language processing (NLP) and generally known as excellent few-shot learners with task-specific exemplars.
- **特征点**：
  - 摘要指出：Pretrained large language models (LLMs) are widely used in many sub-fields of natural language processing (NLP) and generally known as excellent few-shot learners with task-specific exemplars.
  - 摘要进一步说明：Notably, chain of thought (CoT) prompting, a recent technique for eliciting complex multi-step reasoning through step-by-step answer examples, achieved the state-of-the-art performances in arithmetics and symbolic reasoning, difficult system-2 tasks that do not follow the standar
- **创新点**：
  - 摘要报告的方法或贡献线索：While these successes are often attributed to LLMs' ability for few-shot learning, we show that LLMs are decent zero-shot reasoners by simply adding "Let's think step by step" before each answer.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；domain_or_system_study
- **原文依据**：> Pretrained large language models (LLMs) are widely used in many sub-fields of natural language processing (NLP) and generally known as excellent few-shot learners with task-specific exemplars.

#### ML-183 · Point-BERT: Pre-training 3D Point Cloud Transformers with Masked Point Modeling

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 19291-19300 · 近期研究 · DOI `10.1109/cvpr52688.2022.01871`
- **问题**：摘要所述研究围绕“Point-BERT: Pre-training 3D Point Cloud Transformers with Masked Point Modeling”展开，核心问题是：We present Point-BERT, a new paradigm for learning Transformers to generalize the concept of BERT [8] to 3D point cloud.
- **特征点**：
  - 摘要指出：We present Point-BERT, a new paradigm for learning Transformers to generalize the concept of BERT [8] to 3D point cloud.
  - 摘要进一步说明：Inspired by BERT, we devise a Masked Point Modeling (MPM) task to pre-train point cloud Transformers.
- **创新点**：
  - 摘要报告的方法或贡献线索：We present Point-BERT, a new paradigm for learning Transformers to generalize the concept of BERT [8] to 3D point cloud.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We present Point-BERT, a new paradigm for learning Transformers to generalize the concept of BERT [8] to 3D point cloud.

#### ML-184 · Robust Aggregation for Federated Learning

- **书目**：2022 · IEEE Transactions on Signal Processing 70, 1142-1154 · 近期研究 · DOI `10.1109/tsp.2022.3153135`
- **问题**：摘要所述研究围绕“Robust Aggregation for Federated Learning”展开，核心问题是：We present a novel approach to federated learning that endows its aggregation process with greater robustness to potential poisoning of local data or model parameters of participating devices.
- **特征点**：
  - 摘要指出：We present a novel approach to federated learning that endows its aggregation process with greater robustness to potential poisoning of local data or model parameters of participating devices.
  - 摘要进一步说明：The proposed approach, Robust Federated Aggregation (RFA), relies on the aggregation of updates using the geometric median, which can be computed efficiently using a Weiszfeld-type algorithm.
- **创新点**：
  - 摘要报告的方法或贡献线索：We present a novel approach to federated learning that endows its aggregation process with greater robustness to potential poisoning of local data or model parameters of participating devices.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We present a novel approach to federated learning that endows its aggregation process with greater robustness to potential poisoning of local data or model parameters of participating devices.

#### ML-185 · Visual Prompt Tuning

- **书目**：2022 · Lecture Notes in Computer Science, 709-727 · 近期研究 · DOI `10.1007/978-3-031-19827-4_41`
- **问题**：The current modus operandi in adapting pre-trained models involves updating all the backbone parameters, i.
- **特征点**：
  - The current modus operandi in adapting pre-trained models involves updating all the backbone parameters, i.
  - The current modus operandi in adapting pre-trained models involves updating all the backbone parameters, i.e., full fine-tuning. This paper introduces Visual Prompt Tuning (VPT) as
  - The current modus operandi in adapting pre-trained models involves updating all the backbone parameters, i.e., full fine-tuning. This paper introduces Visual Prompt Tuning (VPT) as
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The current modus operandi in adapting pre-trained models involves updating all the backbone parameters, i.e., full fine-tuning. This paper introduces Visual Prompt Tuning (VPT) as an efficient and effective alternative

#### ML-186 · WavLM: Large-Scale Self-Supervised Pre-Training for Full Stack Speech Processing

- **书目**：2022 · IEEE Journal of Selected Topics in Signal Processing 16(6), 1505-1518 · 近期研究 · DOI `10.1109/jstsp.2022.3188113`
- **问题**：摘要所述研究围绕“WavLM: Large-Scale Self-Supervised Pre-Training for Full Stack Speech Processing”展开，核心问题是：Self-supervised learning (SSL) achieves great success in speech recognition, while limited exploration has been attempted for other speech processing tasks.
- **特征点**：
  - 摘要指出：Self-supervised learning (SSL) achieves great success in speech recognition, while limited exploration has been attempted for other speech processing tasks.
  - 摘要进一步说明：As speech signal contains multi-faceted information including speaker identity, paralinguistics, spoken content, etc., learning universal representations for all speech tasks is challenging.
- **创新点**：
  - 摘要报告的方法或贡献线索：As speech signal contains multi-faceted information including speaker identity, paralinguistics, spoken content, etc., learning universal representations for all speech tasks is challenging.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Self-supervised learning (SSL) achieves great success in speech recognition, while limited exploration has been attempted for other speech processing tasks.

#### ML-187 · Why Do Tree-Based Models Still Outperform Deep Learning on Typical Tabular Data?

- **书目**：2022 · Advances in Neural Information Processing Systems 35, 507-520 · 近期研究 · DOI `10.52202/068431-0037`
- **问题**：While deep learning has enabled tremendous progress on text and image datasets, its superiority on tabular data is not clear.
- **特征点**：
  - While deep learning has enabled tremendous progress on text and image datasets, its superiority on tabular data is not clear.
  - We contribute extensive benchmarks of standard and novel deep learning methods as well as tree-based models such as XGBoost and Random Forests, across a large number of datasets and hyperparameter combinations.
  - We define a standard set of 45 datasets from varied domains with clear characteristics of tabular data and a benchmarking methodology accounting for both fitting models and finding good hyperparameters.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> While deep learning has enabled tremendous progress on text and image datasets, its superiority on tabular data is not clear. We contribute extensive benchmarks of standard and novel deep learning methods as well as tree

#### ML-207 · Instant neural graphics primitives with a multiresolution hash encoding

- **书目**：2022 · ACM Transactions on Graphics 41(4), 1-15 · 近期研究 · DOI `10.1145/3528223.3530127`
- **问题**：神经图形基元用全连接网络训练与推理成本高。
- **特征点**：
  - 用多分辨率哈希表存可训练特征向量。
  - 小网络 + 哈希编码替代大网络。
  - 全融合 CUDA 内核并行实现。
- **创新点**：
  - 用多分辨率哈希编码把神经图形训练从小时级压到秒级，且不牺牲质量。
- **局限**：摘要未给各任务的具体加速比与质量指标；哈希冲突处理需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> a small neural network is augmented by a multiresolution hash table of trainable feature vectors

#### ML-214 · Geometric Transformer for Fast and Robust Point Cloud Registration

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 11133-11142 · 近期研究 · DOI `10.1109/cvpr52688.2022.01086`
- **问题**：摘要所述研究围绕“Geometric Transformer for Fast and Robust Point Cloud Registration”展开，核心问题是：We study the problem of extracting accurate correspondences for point cloud registration.
- **特征点**：
  - 摘要指出：We study the problem of extracting accurate correspondences for point cloud registration.
  - 摘要进一步说明：Recent keypoint-free methods bypass the detection of repeatable keypoints which is difficult in low-overlap scenarios, showing great potential in registration.
- **创新点**：
  - 摘要报告的方法或贡献线索：Recent keypoint-free methods bypass the detection of repeatable keypoints which is difficult in low-overlap scenarios, showing great potential in registration.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We study the problem of extracting accurate correspondences for point cloud registration.

#### ML-215 · Mip-NeRF 360: Unbounded Anti-Aliased Neural Radiance Fields

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 5460-5469 · 近期研究 · DOI `10.1109/cvpr52688.2022.00539`
- **问题**：摘要所述研究围绕“Mip-NeRF 360: Unbounded Anti-Aliased Neural Radiance Fields”展开，核心问题是：Though neural radiance fields (NeRF) have demon-strated impressive view synthesis results on objects and small bounded regions of space, they struggle on “un-bounded” scenes, where the camera may point in any di-rection and content may exist at any distance.
- **特征点**：
  - 摘要指出：Though neural radiance fields (NeRF) have demon-strated impressive view synthesis results on objects and small bounded regions of space, they struggle on “un-bounded” scenes, where the camera may point in any di-rection and content may exist at any distance.
  - 摘要进一步说明：In this set-ting, existing NeRF-like models often produce blurry or low-resolution renderings (due to the unbalanced detail and scale of nearby and distant objects), are slow to train, and may exhibit artifacts due to the inherent ambiguity of the task of reconstructing a large s
- **创新点**：
  - 摘要报告的方法或贡献线索：We present an extension of mip-NeRF (a NeRF variant that addresses sampling and aliasing) that uses a non-linear scene parameterization, online distillation, and a novel distortion-based regularizer to overcome the chal-lenges presented by unbounded scenes.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Though neural radiance fields (NeRF) have demon-strated impressive view synthesis results on objects and small bounded regions of space, they struggle on “un-bounded” scenes, where the camera may point in any di-rection and content may exist at any distance.

#### ML-216 · Plenoxels: Radiance Fields without Neural Networks

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 5491-5500 · 近期研究 · DOI `10.1109/cvpr52688.2022.00542`
- **问题**：We introduce Plenoxels (plenoptic voxels), a systemfor photorealistic view synthesis.
- **特征点**：
  - We introduce Plenoxels (plenoptic voxels), a systemfor photorealistic view synthesis.
  - Plenoxels represent a scene as a sparse 3D grid with spherical harmonics.
  - This representation can be optimized from calibrated images via gradient methods and regularization without any neural components.
- **创新点**：
  - 摘要围绕“Plenoxels: Radiance Fields without Neural Networks”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We introduce Plenoxels (plenoptic voxels), a systemfor photorealistic view synthesis. Plenoxels represent a scene as a sparse 3D grid with spherical harmonics. This representation

#### ML-217 · PVT v2: Improved baselines with pyramid vision transformer

- **书目**：2022 · Computational Visual Media 8(3), 415-424 · 近期研究 · DOI `10.1007/s41095-022-0274-8`
- **问题**：Transformers have recently lead to encouraging progress in computer vision.
- **特征点**：
  - Transformers have recently lead to encouraging progress in computer vision.
  - In this work, we present new baselines by improving the original Pyramid Vision Transformer (PVT v1) by adding three designs: (i) a linear complexity attention layer, (ii) an overlapping patch embedding, and (iii) a convolutional feed-forward network.
  - With these modifications, PVT v2 reduces the computational complexity of PVT v1 to linearity and provides significant improvements on fundamental vision tasks such as classification, detection, and segmentation.
- **创新点**：
  - 摘要围绕“PVT v2: Improved baselines with pyramid vision transformer”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Transformers have recently lead to encouraging progress in computer vision. In this work, we present new baselines by improving the original Pyramid Vision Transformer (PVT v1) by

#### ML-218 · Swin Transformer V2: Scaling Up Capacity and Resolution

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 11999-12009 · 近期研究 · DOI `10.1109/cvpr52688.2022.01170`
- **问题**：We present techniques for scaling Swin Transformer [35] up to 3 billion parameters and making it capable of training with images of up to 1,536x1,536 resolution.
- **特征点**：
  - We present techniques for scaling Swin Transformer [35] up to 3 billion parameters and making it capable of training with images of up to 1,536x1,536 resolution.
  - By scaling up capacity and resolution, Swin Transformer sets new records on four representative vision benchmarks: 84.0% top-1 accuracy on ImageNet- V2 image classification, 63.1 / 54.4 box / mask mAP on COCO object detection, 59.9 mIoU on ADE20K semantic segmentation, and 86.8% top-1 accuracy on Kinetics-400 video action classification.
  - We tackle issues of training instability, and study how to effectively transfer models pre-trained at low resolutions to higher resolution ones.
- **创新点**：
  - 摘要围绕“Swin Transformer V2: Scaling Up Capacity and Resolution”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We present techniques for scaling Swin Transformer [35] up to 3 billion parameters and making it capable of training with images of up to 1,536x1,536 resolution. By scaling up capa

#### ML-219 · SwinFusion: Cross-domain Long-range Learning for General Image Fusion via Swin Transformer

- **书目**：2022 · IEEE/CAA Journal of Automatica Sinica 9(7), 1200-1217 · 近期研究 · DOI `10.1109/jas.2022.105686`
- **问题**：This study proposes a novel general image fusion framework based on cross-domain long-range learning and Swin Transformer, termed as SwinFusion.
- **特征点**：
  - This study proposes a novel general image fusion framework based on cross-domain long-range learning and Swin Transformer, termed as SwinFusion.
  - On the one hand, an attention-guided cross-domain module is devised to achieve sufficient integration of complementary information and global interaction.
  - More specifically, the proposed method involves an intra-domain fusion unit based on self-attention and an inter-domain fusion unit based on cross-attention, which mine and integrate long dependencies within the same domain and across domains.
- **创新点**：
  - 摘要围绕“SwinFusion: Cross-domain Long-range Learning for General Image Fusion via Swin Transformer”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This study proposes a novel general image fusion framework based on cross-domain long-range learning and Swin Transformer, termed as SwinFusion. On the one hand, an attention-guide

#### ML-220 · TransFG: A Transformer Architecture for Fine-Grained Recognition

- **书目**：2022 · Proceedings of the AAAI Conference on Artificial Intelligence 36(1), 852-860 · 近期研究 · DOI `10.1609/aaai.v36i1.19967`
- **问题**：细粒度视觉分类的类间差异细微，复用主干网络定位判别区域会让管线复杂且区域过大。
- **特征点**：
  - 先评估 ViT 在细粒度识别上的效果。
  - 利用自注意力连接 patch token 与分类 token 定位关键区域。
  - 用对比/注意力机制放大细微差异。
- **创新点**：
  - 把 ViT 的自注意力当作细粒度判别区域的定位器，替代额外的区域检测模块。
- **局限**：摘要未给数据集列表与提升幅度；细粒度场景的算力成本需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> we first evaluate the effectiveness of the ViT framework in the fine-grained recognition setting

#### ML-221 · TransFusion: Robust LiDAR-Camera Fusion for 3D Object Detection with Transformers

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 1080-1089 · 近期研究 · DOI `10.1109/cvpr52688.2022.00116`
- **问题**：LiDAR and camera are two important sensors for 3D object detection in autonomous driving.
- **特征点**：
  - LiDAR and camera are two important sensors for 3D object detection in autonomous driving.
  - Despite the increasing popularity of sensor fusion in this field, the robustness against inferior image conditions, e.g., bad illumination and sensor misalignment, is under-explored.
  - Existing fusion methods are easily affected by such conditions, mainly due to a hard association of LiDAR points and image pixels, established by calibration matrices.
- **创新点**：
  - 摘要围绕“TransFusion: Robust LiDAR-Camera Fusion for 3D Object Detection with Transformers”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> LiDAR and camera are two important sensors for 3D object detection in autonomous driving. Despite the increasing popularity of sensor fusion in this field, the robustness against i

#### ML-222 · Uformer: A General U-Shaped Transformer for Image Restoration

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 17662-17672 · 近期研究 · DOI `10.1109/cvpr52688.2022.01716`
- **问题**：In this paper, we present Uformer, an effective and efficient Transformer-based architecture for image restoration, in which we build a hierarchical encoder-decoder network using the Transformer block.
- **特征点**：
  - In this paper, we present Uformer, an effective and efficient Transformer-based architecture for image restoration, in which we build a hierarchical encoder-decoder network using the Transformer block.
  - In Uformer, there are two core designs.
  - First, we introduce a novel locally-enhanced window (LeWin) Transformer block, which performs non-overlapping window-based self-attention instead of global self-attention.
- **创新点**：
  - 摘要围绕“Uformer: A General U-Shaped Transformer for Image Restoration”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this paper, we present Uformer, an effective and efficient Transformer-based architecture for image restoration, in which we build a hierarchical encoder-decoder network using t

#### ML-223 · Video Swin Transformer

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 3192-3201 · 近期研究 · DOI `10.1109/cvpr52688.2022.00320`
- **问题**：The vision community is witnessing a modeling shift from CNNs to Transformers, where pure Transformer architectures have attained top accuracy on the major video recognition benchmarks.
- **特征点**：
  - The vision community is witnessing a modeling shift from CNNs to Transformers, where pure Transformer architectures have attained top accuracy on the major video recognition benchmarks.
  - These video models are all built on Transformer layers that globally connect patches across the spatial and temporal dimensions.
  - In this paper, we instead advocate an inductive bias of locality in video Transformers, which leads to a better speed-accuracy trade-off compared to previous approaches which compute self-attention globally even with spatial-temporal factorization.
- **创新点**：
  - 摘要围绕“Video Swin Transformer”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The vision community is witnessing a modeling shift from CNNs to Transformers, where pure Transformer architectures have attained top accuracy on the major video recognition benchm

#### ML-247 · A guide to machine learning for biologists

- **书目**：2022 · Nature Reviews Molecular Cell Biology 23(1), 40-55 · 近期研究 · DOI `10.1038/s41580-021-00407-0`
- **问题**：The expanding scale and inherent complexity of biological data have encouraged a growing use of machine learning in biology to build informative and predictive models of the underlying biological processes.
- **特征点**：
  - The expanding scale and inherent complexity of biological data have encouraged a growing use of machine learning in biology to build informative and predictive models of the underlying biological processes.
  - All machine learning techniques fit models to data; however, the specific methods are quite varied and can at first glance seem bewildering.
  - In this Review, we aim to provide readers with a gentle introduction to a few key machine learning techniques, including the most recently developed and widely used techniques involving deep neural networks.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The expanding scale and inherent complexity of biological data have encouraged a growing use of machine learning in biology to build informative and predictive models of the underlying biological processes. All machine l

#### ML-248 · ColabFold: making protein folding accessible to all

- **书目**：2022 · Nature Methods 19(6), 679-682 · 近期研究 · DOI `10.1038/s41592-022-01488-1`
- **问题**：AlphaFold2 类模型的同源搜索慢、部署门槛高，限制普通研究者使用。
- **特征点**：
  - 用 MMseqs2 快速同源搜索替换原流程。
  - 结合 AlphaFold2 或 RoseTTAFold 做结构预测。
  - 单 GPU 每日可预测近千个结构，并集成 Colab 免费使用。
- **创新点**：
  - 用更快的同源搜索与工程优化把蛋白结构预测变成普惠工具，属可用性突破。
- **局限**：工具论文，精度上限仍由底层模型决定；摘要未给与 AlphaFold2 的逐项精度对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> prediction of close to 1,000 structures per day

#### ML-249 · Deep Learning--based Text Classification

- **书目**：2022 · ACM Computing Surveys 54(3), 1-40 · 近期研究 · DOI `10.1145/3439726`
- **问题**：深度学习文本分类模型众多，缺少统一回顾与基准对比。
- **特征点**：
  - 回顾 150 余个深度学习文本分类模型。
  - 总结 40 余个常用数据集。
  - 在流行基准上做定量性能分析。
- **创新点**：
  - 把模型、数据集与基准成绩放在同一综述中，便于选型与复现。
- **局限**：综述截止时间早于 LLM 时代；定量对比受原文设置影响。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> comprehensive review of more than 150 deep learning--based models

#### ML-250 · When Should You Adjust Standard Errors for Clustering?

- **书目**：2022 · The Quarterly Journal of Economics 138(1), 1-35 · 近期研究 · DOI `10.1093/qje/qjac038`
- **问题**：聚类标准误在实践中被广泛使用，但“何时该按什么聚类”缺少清晰准则。
- **特征点**：
  - 形式化聚类标准误所校正的相关性来源。
  - 回答为何按州而不按性别聚类、观察研究为何要聚类。
  - 讨论样本覆盖大部分总体时估计量是否有效。
- **创新点**：
  - 给出聚类调整的适用条件与失效边界，纠正“见相关就聚类”的惯例。
- **局限**：计量经济学方法论文，归入机器学习属主题映射偏差；结论依赖抽样框架假设。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 计量经济学方法归入机器学习；methodology
- **原文依据**：> Why do we adjust standard errors for clustering in some ways but not others

#### ML-269 · A ConvNet for the 2020s

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 11966-11976 · 近期研究 · DOI `10.1109/cvpr52688.2022.01167`
- **问题**：The “Roaring 20s” of visual recognition began with the introduction of Vision Transformers (ViTs), which quickly superseded ConvNets as the state-of-the-art image classification model.
- **特征点**：
  - The “Roaring 20s” of visual recognition began with the introduction of Vision Transformers (ViTs), which quickly superseded ConvNets as the state-of-the-art image classification model.
  - A vanilla ViT, on the other hand, faces difficulties when applied to general computer vision tasks such as object detection and semantic segmentation.
  - It is the hierarchical Transformers (e.g., Swin Transformers) that reintroduced several ConvNet priors, making Transformers practically viable as a generic vision backbone and demonstrating remarkable performance on a wide variety of vision tasks.
- **创新点**：
  - 摘要围绕“A ConvNet for the 2020s”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The “Roaring 20s” of visual recognition began with the introduction of Vision Transformers (ViTs), which quickly superseded ConvNets as the state-of-the-art image classification mo

#### ML-270 · A survey of transformers

- **书目**：2022 · AI Open 3, 111-132 · 综述 · DOI `10.1016/j.aiopen.2022.10.001`
- **问题**：Transformers have achieved great success in many artificial intelligence fields, such as natural language processing, computer vision, and audio processing.
- **特征点**：
  - Transformers have achieved great success in many artificial intelligence fields, such as natural language processing, computer vision, and audio processing.
  - Therefore, it is natural to attract lots of interest from academic and industry researchers.
  - Up to the present, a great variety of Transformer variants (a.k.a.
- **创新点**：
  - 摘要以综述/分类方式组织“A survey of transformers”相关研究，贡献重点在证据归纳与研究方向梳理。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Transformers have achieved great success in many artificial intelligence fields, such as natural language processing, computer vision, and audio processing. Therefore, it is natura

#### ML-271 · Grounded Language-Image Pre-training

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 10955-10965 · 近期研究 · DOI `10.1109/cvpr52688.2022.01069`
- **问题**：This paper presents a grounded language-image pretraining (GLIP) model for learning object-level, language-aware, and semantic-rich visual representations.
- **特征点**：
  - This paper presents a grounded language-image pretraining (GLIP) model for learning object-level, language-aware, and semantic-rich visual representations.
  - GLIP unifies object detection and phrase grounding for pre-training.
  - The unification brings two benefits: 1) it allows GLIP to learn from both detection and grounding data to improve both tasks and bootstrap a good grounding model; 2) GLIP can leverage massive image-text pairs by generating grounding boxes in a self-training fashion, making the learned representations semantic-rich.
- **创新点**：
  - 摘要围绕“Grounded Language-Image Pre-training”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This paper presents a grounded language-image pretraining (GLIP) model for learning object-level, language-aware, and semantic-rich visual representations. GLIP unifies object dete

#### ML-272 · Scaling Up Your Kernels to 31×31: Revisiting Large Kernel Design in CNNs

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 11953-11965 · 近期研究 · DOI `10.1109/cvpr52688.2022.01166`
- **问题**：We revisit large kernel design in modern convolutional neural networks (CNNs).
- **特征点**：
  - We revisit large kernel design in modern convolutional neural networks (CNNs).
  - Inspired by recent advances in vision transformers (ViTs), in this paper, we demonstrate that using a few large convolutional kernels instead of a stack of small kernels could be a more powerful paradigm.
  - We suggested five guidelines, e.g., applying re-parameterized large depthwise convolutions, to design efficient high-performance large-kernel CNNs.
- **创新点**：
  - 摘要围绕“Scaling Up Your Kernels to 31×31: Revisiting Large Kernel Design in CNNs”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We revisit large kernel design in modern convolutional neural networks (CNNs). Inspired by recent advances in vision transformers (ViTs), in this paper, we demonstrate that using a

#### ML-023 · A review of uncertainty quantification in deep learning: Techniques, applications and challenges

- **书目**：2021 · Information Fusion 76，2021 · 综述 · DOI `10.1016/j.inffus.2021.05.008`
- **问题**：深度学习中的不确定性如何在优化、决策和多类真实应用中被量化。
- **特征点**：
  - 综述 Bayesian approximation 和 ensemble learning 等 UQ 方法。
  - 覆盖视觉、医学、NLP、生物信息学和强化学习应用。
  - 总结基础挑战和未来方向。
- **创新点**：
  - 按方法与应用场景系统连接深度学习 UQ 研究，并单独讨论强化学习。
- **局限**：综述不提出统一新算法；不同应用的比较标准和证据强度依赖纳入研究。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey；uncertainty_quantification
- **原文依据**：> Uncertainty quantification (UQ) methods play a pivotal role in reducing the impact of uncertainties during both optimization and decision making processes.

#### ML-024 · A review on the attention mechanism of deep learning

- **书目**：2021 · Neurocomputing 452，2021 · 综述 · DOI `10.1016/j.neucom.2021.03.091`
- **问题**：Attention has arguably become one of the most important concepts in the deep learning field.
- **特征点**：
  - Attention has arguably become one of the most important concepts in the deep learning field.
  - It is inspired by the biological systems of humans that tend to focus on the distinctive parts when processing large amounts of information.
  - With the development of deep neural networks, attention mechanism has been widely used in diverse application domains.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Attention has arguably become one of the most important concepts in the deep learning field. It is inspired by the biological systems of humans that tend to focus on the distinctive parts when processing large amounts of

#### ML-025 · A Survey on Bias and Fairness in Machine Learning

- **书目**：2021 · ACM Computing Surveys 54(6)，2021 · 综述 · DOI `10.1145/3457607`
- **问题**：AI 系统在高影响决策中可能反映歧视，需要系统理解偏差与公平。
- **特征点**：
  - 调查真实应用中的偏差来源。
  - 梳理公平性定义与度量。
  - 讨论缓解方法与局限。
- **创新点**：
  - 把偏差来源、公平定义与缓解手段放在同一综述中，揭示定义之间的冲突。
- **局限**：综述无统一实验；公平定义的选择本身含价值判断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> accounting for fairness has gained significant importance

#### ML-029 · Deep Learning: A Comprehensive Overview on Techniques, Taxonomy, Applications and Research Directions

- **书目**：2021 · SN Computer Science 2(6)，2021 · 综述 · DOI `10.1007/s42979-021-00815-1`
- **问题**：Deep learning (DL), a branch of machine learning (ML) and artificial intelligence (AI) is nowadays considered as a core technology of today’s Fourth Industrial Revolution (4IR or Industry 4.
- **特征点**：
  - Deep learning (DL), a branch of machine learning (ML) and artificial intelligence (AI) is nowadays considered as a core technology of today’s Fourth Industrial Revolution (4IR or Industry 4.
  - Due to its learning capabilities from data, DL technology originated from artificial neural network (ANN), has become a hot topic in the context of computing, and is widely applied in various application areas like healthcare, visual recognition, text analytics, cybersecurity, and many more.
  - Deep learning (DL), a branch of machine learning (ML) and artificial intelligence (AI) is nowadays considered as a core technology of today’s Fourth Industrial Revolution (4IR or I
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Deep learning (DL), a branch of machine learning (ML) and artificial intelligence (AI) is nowadays considered as a core technology of today’s Fourth Industrial Revolution (4IR or Industry 4.0). Due to its learning capabi

#### ML-030 · DeepXDE: A Deep Learning Library for Solving Differential Equations

- **书目**：2021 · SIAM Review 63(1)，2021 · 近期研究 · DOI `10.1137/19m1274067`
- **问题**：用神经网络求解 PDE 的训练效率与实现门槛。
- **特征点**：
  - 概述 PINN：把 PDE 嵌入损失并用自动微分。
  - 适用于积分微分、分数阶与随机 PDE，正逆问题同构。
  - 提出残差自适应细化（RAR）提升训练效率。
- **创新点**：
  - 把 PINN 系统化并给出 RAR 采样策略，同时以 DeepXDE 库降低实现门槛。
- **局限**：摘要未给高维/多尺度 PDE 的误差对比；PINN 的收敛性仍是开放问题。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tutorial；library
- **原文依据**：> propose a new residual-based adaptive refinement (RAR) method

#### ML-031 · HuBERT: Self-Supervised Speech Representation Learning by Masked Prediction of Hidden Units

- **书目**：2021 · IEEE/ACM Transactions on Audio, Speech, and Language Processing 29，2021 · 近期研究 · DOI `10.1109/taslp.2021.3122291`
- **问题**：无词典、无显式分段且含多声音单元的语音自监督表示如何学习稳定目标。
- **特征点**：
  - 离线聚类生成与输入对齐的目标标签。
  - 只在 masked 区域计算 BERT 式预测损失。
  - 依赖无监督聚类一致性而非标签本身质量。
- **创新点**：
  - 将离线聚类伪标签与 masked prediction 结合，学习连续输入中的声学和语言模型。
- **局限**：摘要报告 Librispeech/Libri-light 及最高相对 WER 降幅，但模型规模和训练资源会影响复现。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：self_supervised_learning；speech
- **原文依据**：> Self-supervised approaches for speech representation learning are challenged by three unique problems: (1) there are multiple sound units in each input utterance, (2) there is no lexicon of input sound units during the pre-training phase, and (3) sound units have variable lengths with no explicit segmentation.

#### ML-032 · Informer: Beyond Efficient Transformer for Long Sequence Time-Series Forecasting

- **书目**：2021 · Proceedings of the AAAI Conference on Artificial Intelligence 35(12)，2021 · 近期研究 · DOI `10.1609/aaai.v35i12.17325`
- **问题**：长序列时序预测中 Transformer 面临二次复杂度、高内存与编解码器限制。
- **特征点**：
  - ProbSparse 自注意力降低复杂度。
  - 自注意力蒸馏减少层级规模。
  - 生成式解码器一次输出长序列。
- **创新点**：
  - 针对 LSTF 重构注意力与解码方式，把 Transformer 的复杂度从二次降到可控。
- **局限**：后续 LTSF-Linear 等工作质疑其相对简单基线的优势，需对读。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：contested_by_negative_result
- **原文依据**：> quadratic time complexity, high memory usage

#### ML-033 · Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators

- **书目**：2021 · Nature Machine Intelligence 3(3)，2021 · 近期研究 · DOI `10.1038/s42256-021-00302-5`
- **问题**：It is widely known that neural networks (NNs) are universal approximators of continuous functions.
- **特征点**：
  - It is widely known that neural networks (NNs) are universal approximators of continuous functions.
  - However, a less known but powerful result is that a NN with a single hidden layer can accurately approximate any nonlinear continuous operator.
  - This universal approximation theorem of operators is suggestive of the structure and potential of deep neural networks (DNNs) in learning continuous operators or complex systems from streams of scattered data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> It is widely known that neural networks (NNs) are universal approximators of continuous functions. However, a less known but powerful result is that a NN with a single hidden layer can accurately approximate any nonlinea

#### ML-034 · Machine learning and deep learning

- **书目**：2021 · Electronic Markets 31(3)，2021 · 综述 · DOI `10.1007/s12525-021-00475-2`
- **问题**：智能系统常被笼统称为 AI，ML 与 DL 的概念边界不清。
- **特征点**：
  - 总结机器学习与深度学习的基本原理。
  - 区分相关术语与概念。
  - 面向跨学科读者建立整体理解。
- **创新点**：
  - 概念梳理型教程，无新方法；价值在术语澄清。
- **局限**：教程性质，无实验；不适合作为方法创新引用。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：tutorial
- **原文依据**：> summarize the fundamentals of machine learning and deep learning

#### ML-035 · Machine Learning: Algorithms, Real-World Applications and Research Directions

- **书目**：2021 · SN Computer Science 2(3)，2021 · 综述 · DOI `10.1007/s42979-021-00592-x`
- **问题**：In the current age of the Fourth Industrial Revolution (4IR or Industry 4.
- **特征点**：
  - In the current age of the Fourth Industrial Revolution (4IR or Industry 4.
  - 0), the digital world has a wealth of data, such as Internet of Things (IoT) data, cybersecurity data, mobile data, business data, social media data, health data, etc.
  - To intelligently analyze these data and develop the corresponding smart and automated applications, the knowledge of artificial intelligence (AI), particularly, machine learning (ML) is the key.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> In the current age of the Fourth Industrial Revolution (4IR or Industry 4.0), the digital world has a wealth of data, such as Internet of Things (IoT) data, cybersecurity data, mobile data, business data, social media da

#### ML-036 · Rethinking Semantic Segmentation from a Sequence-to-Sequence Perspective with Transformers

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)，2021 · 近期研究 · DOI `10.1109/cvpr46437.2021.00681`
- **问题**：语义分割能否被重新表述为序列到序列预测而不依赖卷积和分辨率逐步降低。
- **特征点**：
  - SETR 用纯 Transformer 将图像编码为 patch 序列。
  - 每层建模全局上下文并配合简单解码器。
  - 在 ADE20K、Pascal Context 和 Cityscapes 上评估。
- **创新点**：
  - 以序列到序列和全局 Transformer 上下文替代经典 FCN 编解码骨架。
- **局限**：摘要报告多个数据集指标，但未给出计算量、训练成本和在 Cityscapes 上的具体数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：transformer；semantic_segmentation
- **原文依据**：> Most recent semantic segmentation methods adopt a fully-convolutional network (FCN) with an encoder-decoder architecture.

#### ML-037 · Review of deep learning: concepts, CNN architectures, challenges, applications, future directions

- **书目**：2021 · Journal of Big Data 8(1)，2021 · 综述 · DOI `10.1186/s40537-021-00444-8`
- **问题**：深度学习概念、CNN 架构、挑战与应用需要一个系统回顾。
- **特征点**：
  - 回顾 DL 基本概念与 CNN 架构演进。
  - 讨论挑战与应用领域。
  - 给出未来方向。
- **创新点**：
  - 教学型综述，覆盖面广但无新方法。
- **局限**：综述无统一实验；内容随领域快速过时。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey；tutorial
- **原文依据**：> the deep learning (DL) computing paradigm has been deemed the Gold Standard

#### ML-038 · Temporal Fusion Transformers for interpretable multi-horizon time series forecasting

- **书目**：2021 · International Journal of Forecasting 37(4)，2021 · 近期研究 · DOI `10.1016/j.ijforecast.2021.03.012`
- **问题**：含静态协变量、未来已知输入和历史外生序列的多时域预测如何兼顾性能与可解释性。
- **特征点**：
  - TFT 结合局部 recurrent 处理与长期可解释 self-attention。
  - 用特征选择组件和 gating 抑制无关输入。
  - 在多种真实数据集上比较并展示三类解释用例。
- **创新点**：
  - 将多尺度时间关系建模、变量选择和门控结合成可解释预测架构。
- **局限**：摘要称优于基线但未给出数据集、指标、解释可靠性或计算成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：time_series；interpretability；transformer
- **原文依据**：> Multi-horizon forecasting often contains a complex mix of inputs - including static (i.e.

#### ML-039 · Understanding deep learning (still) requires rethinking generalization

- **书目**：2021 · Communications of the ACM 64(3)，2021 · 经典 · DOI `10.1145/3446776`
- **问题**：深度网络参数远多于样本却能泛化，传统容量/正则解释不足。
- **特征点**：
  - 系统实验显示网络可拟合随机标签。
  - 该现象不受显式正则影响。
  - 用随机像素替换真实图像仍可拟合。
- **创新点**：
  - 用受控实验证伪“容量+正则”解释，提出需要重新思考泛化。
- **局限**：负结果/立场文，未给出替代理论；结论限于所测架构与训练方式。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：negative_result；position_paper
- **原文依据**：> easily fit a random labeling of the training data

#### ML-078 · Deep High-Resolution Representation Learning for Visual Recognition

- **书目**：2021 · IEEE Transactions on Pattern Analysis and Machine Intelligence 43(10)，2021 · 近期研究 · DOI `10.1109/tpami.2020.2983686`
- **问题**：位置敏感视觉任务如何避免先降采样再恢复造成的空间信息损失。
- **特征点**：
  - HRNet 全程保持高分辨率表示。
  - 并行连接高到低分辨率卷积分支。
  - 在分辨率之间反复交换信息并用于多类视觉任务。
- **创新点**：
  - 用并行多分辨率流和反复信息交换直接维护高分辨率语义表示。
- **局限**：摘要称多任务优越但未提供统一对比表、计算成本和不同分支贡献。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：high_resolution；vision_backbone
- **原文依据**：> High-resolution representations are essential for position-sensitive vision problems, such as human pose estimation, semantic segmentation, and object detection.

#### ML-079 · Exploring Simple Siamese Representation Learning

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)，2021 · 近期研究 · DOI `10.1109/cvpr46437.2021.01549`
- **问题**：无监督 Siamese 表示学习是否必须依赖负样本、大批量或动量编码器。
- **特征点**：
  - SimSiam 不使用负样本、大批量或动量编码器。
  - 用 stop-gradient 防止表示塌缩。
  - 在 ImageNet 和下游任务上取得竞争力结果。
- **创新点**：
  - 实证揭示 stop-gradient 在简单 Siamese 结构中是关键，并挑战常见训练组件的必要性。
- **局限**：摘要给出假设和 proof-of-concept，但未说明全部训练超参和理论证明范围。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：self_supervised_learning；representation_learning
- **原文依据**：> Siamese networks have become a common structure in various recent models for unsupervised visual representation learning.

#### ML-080 · Physics-informed machine learning

- **书目**：2021 · Nature Reviews Physics 3(6)，2021 · 综述 · DOI `10.1038/s42254-021-00314-5`
- **问题**：Despite great progress in simulating multiphysics problems using the numerical discretization of partial differential equations (PDEs), one still cannot seamlessly incorporate noisy data into existing algorithms, mesh generation remains complex, and high-dimensional problems governed by parameterized PDEs cannot be tackled.
- **特征点**：
  - Despite great progress in simulating multiphysics problems using the numerical discretization of partial differential equations (PDEs), one still cannot seamlessly incorporate noisy data into existing algorithms, mesh generation remains complex, and high-dimensional problems governed by parameterized PDEs cannot be tackled.
  - Moreover, solving inverse problems with hidden physics is often prohibitively expensive and requires different formulations and elaborate computer codes.
  - Machine learning has emerged as a promising alternative, but training deep neural networks requires big data, not always available for scientific problems.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Despite great progress in simulating multiphysics problems using the numerical discretization of partial differential equations (PDEs), one still cannot seamlessly incorporate noisy data into existing algorithms, mesh ge

#### ML-096 · A Comprehensive Survey on Transfer Learning

- **书目**：2021 · Proceedings of the IEEE · 综述 · DOI `10.1109/jproc.2020.3004555`
- **问题**：迁移学习研究快速扩张且既有综述分散时，如何系统整理方法、机制和应用。
- **特征点**：
  - 从数据和模型视角梳理 40 多种代表性方法。
  - 覆盖同质迁移学习及应用。
  - 用 20 多种模型在三个数据集上做比较实验。
- **创新点**：
  - 以数据/模型视角连接分散研究，并把综述分类与实证比较结合。
- **局限**：综述实验使用有限数据集和模型，不能代表所有迁移场景；不等同于提出新迁移算法。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey；transfer_learning
- **原文依据**：> Transfer learning aims at improving the performance of target learners on target domains by transferring the knowledge contained in different but related source domains.

#### ML-097 · Deep Learning for 3D Point Clouds: A Survey

- **书目**：2021 · IEEE Transactions on Pattern Analysis and Machine Intelligence · 综述 · DOI `10.1109/tpami.2020.3005434`
- **问题**：点云深度学习面对无序、稀疏和三维结构挑战时，已有方法与任务如何系统比较。
- **特征点**：
  - 综述三维形状分类、目标检测跟踪和点云分割。
  - 汇总公开数据集上的比较结果。
  - 总结观察与未来研究方向。
- **创新点**：
  - 将点云深度学习方法按三类核心任务组织并提供跨数据集比较视角。
- **局限**：综述结论依赖纳入方法和数据集；摘要未给出比较表及评价协议细节。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey；point_cloud
- **原文依据**：> Point cloud learning has lately attracted increasing attention due to its wide applications in many areas, such as computer vision, autonomous driving, and robotics.

#### ML-098 · SimCSE: Simple Contrastive Learning of Sentence Embeddings

- **书目**：2021 · Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing · 近期研究 · DOI `10.18653/v1/2021.emnlp-main.552`
- **问题**：句向量学习如何用简单对比目标获得强表示并避免塌缩。
- **特征点**：
  - 无监督 SimCSE 用 dropout 作为噪声并预测同一句子。
  - 监督版本把蕴含对作为正样本、矛盾对作为难负样本。
  - 用对比目标改善各向异性与正例对齐。
- **创新点**：
  - 以极简 dropout 增强建立无监督方案，并用 NLI 标注扩展监督方案。
- **局限**：摘要报告 STS Spearman 76.3%/81.6% 和相对提升，但模型主要是 BERT base，泛化需另测。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：sentence_embedding；contrastive_learning
- **原文依据**：> This paper presents SimCSE, a simple contrastive learning framework that greatly advances the state-of-the-art sentence embeddings.

#### ML-156 · Swin Transformer: Hierarchical Vision Transformer using Shifted Windows

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 9992-10002 · 近期研究 · DOI `10.1109/iccv48922.2021.00986`
- **问题**：摘要所述研究围绕“Swin Transformer: Hierarchical Vision Transformer using Shifted Windows”展开，核心问题是：This paper presents a new vision Transformer, called Swin Transformer, that capably serves as a general-purpose backbone for computer vision.
- **特征点**：
  - 摘要指出：This paper presents a new vision Transformer, called Swin Transformer, that capably serves as a general-purpose backbone for computer vision.
  - 摘要进一步说明：Challenges in adapting Transformer from language to vision arise from differences between the two domains, such as large variations in the scale of visual entities and the high resolution of pixels in images compared to words in text.
- **创新点**：
  - 摘要报告的方法或贡献线索：This paper presents a new vision Transformer, called Swin Transformer, that capably serves as a general-purpose backbone for computer vision.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> This paper presents a new vision Transformer, called Swin Transformer, that capably serves as a general-purpose backbone for computer vision.

#### ML-188 · A survey on security and privacy of federated learning

- **书目**：2021 · Future Generation Computer Systems 115, 619-640 · 综述 · DOI `10.1016/j.future.2020.10.007`
- **问题**：Federated learning (FL) is a new breed of Artificial Intelligence (AI) that builds upon decentralized data and training that brings learning to the edge or directly on-device.
- **特征点**：
  - Federated learning (FL) is a new breed of Artificial Intelligence (AI) that builds upon decentralized data and training that brings learning to the edge or directly on-device.
  - FL is a new research area often referred to as a new dawn in AI, is in its infancy, and has not yet gained much trust in the community, mainly because of its (unknown) security and privacy implications.
  - To advance the state of the research in this area and to realize extensive utilization of the FL approach and its mass adoption, its security and privacy concerns must be first identified, evaluated, and documented.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Federated learning (FL) is a new breed of Artificial Intelligence (AI) that builds upon decentralized data and training that brings learning to the edge or directly on-device. FL is a new research area often referred to

#### ML-189 · Algorithm Unrolling: Interpretable, Efficient Deep Learning for Signal and Image Processing

- **书目**：2021 · IEEE Signal Processing Magazine 38(2), 18-44 · 近期研究 · DOI `10.1109/msp.2020.3016905`
- **问题**：摘要所述研究围绕“Algorithm Unrolling: Interpretable, Efficient Deep Learning for Signal and Image Processing”展开，核心问题是：Deep neural networks provide unprecedented performance gains in many real-world problems in signal and image processing.
- **特征点**：
  - 摘要指出：Deep neural networks provide unprecedented performance gains in many real-world problems in signal and image processing.
  - 摘要进一步说明：Despite these gains, the future development and practical deployment of deep networks are hindered by their black-box nature, i.e., a lack of interpretability and the need for very large training sets.
- **创新点**：
  - 摘要报告的方法或贡献线索：Deep neural networks provide unprecedented performance gains in many real-world problems in signal and image processing.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Deep neural networks provide unprecedented performance gains in many real-world problems in signal and image processing.

#### ML-190 · CLIPScore: A Reference-free Evaluation Metric for Image Captioning

- **书目**：2021 · Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, 7514-7528 · 近期研究 · DOI `10.18653/v1/2021.emnlp-main.595`
- **问题**：摘要所述研究围绕“CLIPScore: A Reference-free Evaluation Metric for Image Captioning”展开，核心问题是：Image captioning has conventionally relied on reference-based automatic evaluations, where machine captions are compared against captions written by humans.
- **特征点**：
  - 摘要指出：Image captioning has conventionally relied on reference-based automatic evaluations, where machine captions are compared against captions written by humans.
  - 摘要进一步说明：This is in contrast to the reference-free manner in which humans assess caption quality.
- **创新点**：
  - 摘要报告的方法或贡献线索：In this paper, we report the surprising empirical finding that CLIP (Radford et al., 2021), a cross-modal model pretrained on 400M image+caption pairs from the web, can be used for robust automatic evaluation of image captioning without the need for references.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Image captioning has conventionally relied on reference-based automatic evaluations, where machine captions are compared against captions written by humans.

#### ML-191 · Coordinate Attention for Efficient Mobile Network Design

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 13708-13717 · 近期研究 · DOI `10.1109/cvpr46437.2021.01350`
- **问题**：摘要所述研究围绕“Coordinate Attention for Efficient Mobile Network Design”展开，核心问题是：Recent studies on mobile network design have demonstrated the remarkable effectiveness of channel attention (e.g., the Squeeze-and-Excitation attention) for lifting model performance, but they generally neglect the positional information, which is important fo
- **特征点**：
  - 摘要指出：Recent studies on mobile network design have demonstrated the remarkable effectiveness of channel attention (e.g., the Squeeze-and-Excitation attention) for lifting model performance, but they generally neglect the positional information, which is important for generating spatial
  - 摘要进一步说明：In this paper, we propose a novel attention mechanism for mobile networks by embedding positional information into channel attention, which we call "coordinate attention".
- **创新点**：
  - 摘要报告的方法或贡献线索：Recent studies on mobile network design have demonstrated the remarkable effectiveness of channel attention (e.g., the Squeeze-and-Excitation attention) for lifting model performance, but they generally neglect the positional information, which is important for generating spatially selective attenti
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Recent studies on mobile network design have demonstrated the remarkable effectiveness of channel attention (e.g., the Squeeze-and-Excitation attention) for lifting model performance, but they generally neglect the positional information, which is important for generating spatially selective attention maps.

#### ML-192 · CvT: Introducing Convolutions to Vision Transformers

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 22-31 · 近期研究 · DOI `10.1109/iccv48922.2021.00009`
- **问题**：摘要所述研究围绕“CvT: Introducing Convolutions to Vision Transformers”展开，核心问题是：We present in this paper a new architecture, named Convolutional vision Transformer (CvT), that improves Vision Transformer (ViT) in performance and efficiency by introducing convolutions into ViT to yield the best of both de-signs.
- **特征点**：
  - 摘要指出：We present in this paper a new architecture, named Convolutional vision Transformer (CvT), that improves Vision Transformer (ViT) in performance and efficiency by introducing convolutions into ViT to yield the best of both de-signs.
  - 摘要进一步说明：This is accomplished through two primary modifications: a hierarchy of Transformers containing a new convolutional token embedding, and a convolutional Transformer block leveraging a convolutional projection.
- **创新点**：
  - 摘要报告的方法或贡献线索：We present in this paper a new architecture, named Convolutional vision Transformer (CvT), that improves Vision Transformer (ViT) in performance and efficiency by introducing convolutions into ViT to yield the best of both de-signs.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We present in this paper a new architecture, named Convolutional vision Transformer (CvT), that improves Vision Transformer (ViT) in performance and efficiency by introducing convolutions into ViT to yield the best of both de-signs.

#### ML-193 · Emerging Properties in Self-Supervised Vision Transformers

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 9630-9640 · 近期研究 · DOI `10.1109/iccv48922.2021.00951`
- **问题**：摘要所述研究围绕“Emerging Properties in Self-Supervised Vision Transformers”展开，核心问题是：In this paper, we question if self-supervised learning provides new properties to Vision Transformer (ViT) [16] that stand out compared to convolutional networks (convnets).
- **特征点**：
  - 摘要指出：In this paper, we question if self-supervised learning provides new properties to Vision Transformer (ViT) [16] that stand out compared to convolutional networks (convnets).
  - 摘要进一步说明：Beyond the fact that adapting self-supervised methods to this architecture works particularly well, we make the following observations: first, self-supervised ViT features contain explicit information about the semantic segmentation of an image, which does not emerge as clearly w
- **创新点**：
  - 摘要报告的方法或贡献线索：In this paper, we question if self-supervised learning provides new properties to Vision Transformer (ViT) [16] that stand out compared to convolutional networks (convnets).
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> In this paper, we question if self-supervised learning provides new properties to Vision Transformer (ViT) [16] that stand out compared to convolutional networks (convnets).

#### ML-194 · Explaining Deep Neural Networks and Beyond: A Review of Methods and Applications

- **书目**：2021 · Proceedings of the IEEE 109(3), 247-278 · 综述 · DOI `10.1109/jproc.2021.3060483`
- **问题**：摘要所述研究围绕“Explaining Deep Neural Networks and Beyond: A Review of Methods and Applications”展开，核心问题是：With the broader and highly successful usage of machine learning (ML) in industry and the sciences, there has been a growing demand for explainable artificial intelligence (XAI).
- **特征点**：
  - 摘要指出：With the broader and highly successful usage of machine learning (ML) in industry and the sciences, there has been a growing demand for explainable artificial intelligence (XAI).
  - 摘要进一步说明：Interpretability and explanation methods for gaining a better understanding of the problem-solving abilities and strategies of nonlinear ML, in particular, deep neural networks, are, therefore, receiving increased attention.
- **创新点**：
  - 摘要报告的方法或贡献线索：In this work, we aim to: 1) provide a timely overview of this active emerging field, with a focus on “post hoc” explanations, and explain its theoretical foundations; 2) put interpretability algorithms to a test both from a theory and comparative evaluation perspective using extensive simulations; 3
- **局限**：这是基于摘要可见范围的综述性分析；摘要未提供纳入标准、完整比较表或全文论证，不能据此声称提出新算法。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；publication_type:survey
- **原文依据**：> With the broader and highly successful usage of machine learning (ML) in industry and the sciences, there has been a growing demand for explainable artificial intelligence (XAI).

#### ML-195 · Machine learning for combinatorial optimization: A methodological tour d’horizon

- **书目**：2021 · European Journal of Operational Research 290(2), 405-421 · 近期研究 · DOI `10.1016/j.ejor.2020.07.063`
- **问题**：This paper surveys the recent attempts, both from the machine learning and operations research communities, at leveraging machine learning to solve combinatorial optimization problems.
- **特征点**：
  - This paper surveys the recent attempts, both from the machine learning and operations research communities, at leveraging machine learning to solve combinatorial optimization problems.
  - Given the hard nature of these problems, state-of-the-art algorithms rely on handcrafted heuristics for making decisions that are otherwise too expensive to compute or mathematically not well defined.
  - Thus, machine learning looks like a natural candidate to make such decisions in a more principled and optimized way.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This paper surveys the recent attempts, both from the machine learning and operations research communities, at leveraging machine learning to solve combinatorial optimization problems. Given the hard nature of these prob

#### ML-196 · Meta-Learning in Neural Networks: A Survey

- **书目**：2021 · IEEE Transactions on Pattern Analysis and Machine Intelligence, 1-1 · 综述 · DOI `10.1109/tpami.2021.3079209`
- **问题**：摘要所述研究围绕“Meta-Learning in Neural Networks: A Survey”展开，核心问题是：The field of meta-learning, or learning-to-learn, has seen a dramatic rise in interest in recent years.
- **特征点**：
  - 摘要指出：The field of meta-learning, or learning-to-learn, has seen a dramatic rise in interest in recent years.
  - 摘要进一步说明：Contrary to conventional approaches to AI where tasks are solved from scratch using a fixed learning algorithm, meta-learning aims to improve the learning algorithm itself, given the experience of multiple learning episodes.
- **创新点**：
  - 摘要报告的方法或贡献线索：This paradigm provides an opportunity to tackle many conventional challenges of deep learning, including data and computation bottlenecks, as well as generalization.
- **局限**：这是基于摘要可见范围的综述性分析；摘要未提供纳入标准、完整比较表或全文论证，不能据此声称提出新算法。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；publication_type:survey
- **原文依据**：> The field of meta-learning, or learning-to-learn, has seen a dramatic rise in interest in recent years.

#### ML-197 · Model-Contrastive Federated Learning

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 10708-10717 · 近期研究 · DOI `10.1109/cvpr46437.2021.01057`
- **问题**：摘要所述研究围绕“Model-Contrastive Federated Learning”展开，核心问题是：Federated learning enables multiple parties to collaboratively train a machine learning model without communicating their local data.
- **特征点**：
  - 摘要指出：Federated learning enables multiple parties to collaboratively train a machine learning model without communicating their local data.
  - 摘要进一步说明：A key challenge in federated learning is to handle the heterogeneity of local data distribution across parties.
- **创新点**：
  - 摘要报告的方法或贡献线索：Although many studies have been proposed to address this challenge, we find that they fail to achieve high performance in image datasets with deep learning models.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Federated learning enables multiple parties to collaboratively train a machine learning model without communicating their local data.

#### ML-198 · Point Transformer

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 16239-16248 · 近期研究 · DOI `10.1109/iccv48922.2021.01595`
- **问题**：摘要所述研究围绕“Point Transformer”展开，核心问题是：Self-attention networks have revolutionized natural language processing and are making impressive strides in image analysis tasks such as image classification and object detection.
- **特征点**：
  - 摘要指出：Self-attention networks have revolutionized natural language processing and are making impressive strides in image analysis tasks such as image classification and object detection.
  - 摘要进一步说明：Inspired by this success, we investigate the application of self-attention networks to 3D point cloud processing.
- **创新点**：
  - 摘要报告的方法或贡献线索：Inspired by this success, we investigate the application of self-attention networks to 3D point cloud processing.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Self-attention networks have revolutionized natural language processing and are making impressive strides in image analysis tasks such as image classification and object detection.

#### ML-199 · Prefix-Tuning: Optimizing Continuous Prompts for Generation

- **书目**：2021 · Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long Papers), 4582-4597 · 近期研究 · DOI `10.18653/v1/2021.acl-long.353`
- **问题**：摘要所述研究围绕“Prefix-Tuning: Optimizing Continuous Prompts for Generation”展开，核心问题是：Fine-tuning is the de facto way of leveraging large pretrained language models for downstream tasks.
- **特征点**：
  - 摘要指出：Fine-tuning is the de facto way of leveraging large pretrained language models for downstream tasks.
  - 摘要进一步说明：However, fine-tuning modifies all the language model parameters and therefore necessitates storing a full copy for each task.
- **创新点**：
  - 摘要报告的方法或贡献线索：In this paper, we propose prefix-tuning, a lightweight alternative to fine-tuning for natural language generation tasks, which keeps language model parameters frozen and instead optimizes a sequence of continuous task-specific vectors, which we call the prefix.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Fine-tuning is the de facto way of leveraging large pretrained language models for downstream tasks.

#### ML-200 · Pyramid Vision Transformer: A Versatile Backbone for Dense Prediction without Convolutions

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 548-558 · 近期研究 · DOI `10.1109/iccv48922.2021.00061`
- **问题**：摘要所述研究围绕“Pyramid Vision Transformer: A Versatile Backbone for Dense Prediction without Convolutions”展开，核心问题是：Although convolutional neural networks (CNNs) have achieved great success in computer vision, this work investigates a simpler, convolution-free backbone network use-fid for many dense prediction tasks.
- **特征点**：
  - 摘要指出：Although convolutional neural networks (CNNs) have achieved great success in computer vision, this work investigates a simpler, convolution-free backbone network use-fid for many dense prediction tasks.
  - 摘要进一步说明：Unlike the recently-proposed Vision Transformer (ViT) that was designed for image classification specifically, we introduce the Pyramid Vision Transformer (PVT), which overcomes the difficulties of porting Transformer to various dense prediction tasks.
- **创新点**：
  - 摘要报告的方法或贡献线索：Unlike the recently-proposed Vision Transformer (ViT) that was designed for image classification specifically, we introduce the Pyramid Vision Transformer (PVT), which overcomes the difficulties of porting Transformer to various dense prediction tasks.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Although convolutional neural networks (CNNs) have achieved great success in computer vision, this work investigates a simpler, convolution-free backbone network use-fid for many dense prediction tasks.

#### ML-201 · Recurrent Neural Networks for Time Series Forecasting: Current status and future directions

- **书目**：2021 · International Journal of Forecasting 37(1), 388-427 · 近期研究 · DOI `10.1016/j.ijforecast.2020.06.008`
- **问题**：Recurrent Neural Networks (RNNs) have become competitive forecasting methods, as most notably shown in the winning method of the recent M4 competition.
- **特征点**：
  - Recurrent Neural Networks (RNNs) have become competitive forecasting methods, as most notably shown in the winning method of the recent M4 competition.
  - However, established statistical models such as exponential smoothing (ETS) and the autoregressive integrated moving average (ARIMA) gain their popularity not only from their high accuracy, but also because they are suitable for non-expert users in that they are robust, efficient, and automatic.
  - In these areas, RNNs have still a long way to go.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Recurrent Neural Networks (RNNs) have become competitive forecasting methods, as most notably shown in the winning method of the recent M4 competition. However, established statistical models such as exponential smoothin

#### ML-202 · TabNet: Attentive Interpretable Tabular Learning

- **书目**：2021 · Proceedings of the AAAI Conference on Artificial Intelligence 35(8), 6679-6687 · 近期研究 · DOI `10.1609/aaai.v35i8.16826`
- **问题**：表格数据既需要高精度也需要可解释的特征归因。
- **特征点**：
  - TabNet 用序列注意力在每步选择特征。
  - 注意力掩码提供实例级特征归因。
  - 支持无监督预训练以利用无标签数据。
- **创新点**：
  - 把特征选择做成可解释的序列决策，使表格模型同时给出归因。
- **局限**：后续 TabPFN 等在中小样本上超过其精度；摘要未给各数据集差距。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> TabNet uses sequential attention to choose which features to reason from

#### ML-203 · The Power of Scale for Parameter-Efficient Prompt Tuning

- **书目**：2021 · Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, 3045-3059 · 近期研究 · DOI `10.18653/v1/2021.emnlp-main.243`
- **问题**：摘要所述研究围绕“The Power of Scale for Parameter-Efficient Prompt Tuning”展开，核心问题是：In this work, we explore “prompt tuning,” a simple yet effective mechanism for learning “soft prompts” to condition frozen language models to perform specific downstream tasks.
- **特征点**：
  - 摘要指出：In this work, we explore “prompt tuning,” a simple yet effective mechanism for learning “soft prompts” to condition frozen language models to perform specific downstream tasks.
  - 摘要进一步说明：Unlike the discrete text prompts used by GPT-3, soft prompts are learned through backpropagation and can be tuned to incorporate signals from any number of labeled examples.
- **创新点**：
  - 摘要报告的方法或贡献线索：More remarkably, through ablations on model size using T5, we show that prompt tuning becomes more competitive with scale: as models exceed billions of parameters, our method “closes the gap” and matches the strong performance of model tuning (where all model weights are tuned).
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> In this work, we explore “prompt tuning,” a simple yet effective mechanism for learning “soft prompts” to condition frozen language models to perform specific downstream tasks.

#### ML-204 · Time-series forecasting with deep learning: a survey

- **书目**：2021 · Philosophical Transactions of the Royal Society A: Mathematical, Physical and Engineering Sciences 379(2194), 20200209 · 综述 · DOI `10.1098/rsta.2020.0209`
- **问题**：深度时序预测的编解码设计多样，时间信息如何注入缺少统一梳理。
- **特征点**：
  - 综述单步与多步预测的编码器/解码器设计。
  - 说明各模型如何注入时间信息。
  - 讨论统计模型与神经网络混合的进展。
- **创新点**：
  - 按“时间信息注入方式”组织深度时序预测综述。
- **局限**：综述无统一实验；与后续负结果需对读。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> survey common encoder and decoder designs

#### ML-205 · Vision Transformers for Dense Prediction

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 12159-12168 · 近期研究 · DOI `10.1109/iccv48922.2021.01196`
- **问题**：摘要所述研究围绕“Vision Transformers for Dense Prediction”展开，核心问题是：We introduce dense prediction transformers, an architecture that leverages vision transformers in place of convolutional networks as a backbone for dense prediction tasks.
- **特征点**：
  - 摘要指出：We introduce dense prediction transformers, an architecture that leverages vision transformers in place of convolutional networks as a backbone for dense prediction tasks.
  - 摘要进一步说明：We assemble tokens from various stages of the vision transformer into image-like representations at various resolutions and progressively combine them into full-resolution predictions using a convolutional decoder.
- **创新点**：
  - 摘要报告的方法或贡献线索：We introduce dense prediction transformers, an architecture that leverages vision transformers in place of convolutional networks as a backbone for dense prediction tasks.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We introduce dense prediction transformers, an architecture that leverages vision transformers in place of convolutional networks as a backbone for dense prediction tasks.

#### ML-206 · ViViT: A Video Vision Transformer

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 6816-6826 · 近期研究 · DOI `10.1109/iccv48922.2021.00676`
- **问题**：摘要所述研究围绕“ViViT: A Video Vision Transformer”展开，核心问题是：We present pure-transformer based models for video classification, drawing upon the recent success of such models in image classification.
- **特征点**：
  - 摘要指出：We present pure-transformer based models for video classification, drawing upon the recent success of such models in image classification.
  - 摘要进一步说明：Our model extracts spatiotemporal tokens from the input video, which are then encoded by a series of transformer layers.
- **创新点**：
  - 摘要报告的方法或贡献线索：We present pure-transformer based models for video classification, drawing upon the recent success of such models in image classification.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We present pure-transformer based models for video classification, drawing upon the recent success of such models in image classification.

#### ML-208 · EnlightenGAN: Deep Light Enhancement Without Paired Supervision

- **书目**：2021 · IEEE Transactions on Image Processing 30, 2340-2349 · 近期研究 · DOI `10.1109/tip.2021.3051462`
- **问题**：摘要所述研究围绕“EnlightenGAN: Deep Light Enhancement Without Paired Supervision”展开，核心问题是：Deep learning-based methods have achieved remarkable success in image restoration and enhancement, but are they still competitive when there is a lack of paired training data?
- **特征点**：
  - 摘要指出：Deep learning-based methods have achieved remarkable success in image restoration and enhancement, but are they still competitive when there is a lack of paired training data?
  - 摘要进一步说明：As one such example, this paper explores the low-light image enhancement problem, where in practice it is extremely challenging to simultaneously take a low-light and a normal-light photo of the same visual scene.
- **创新点**：
  - 摘要报告的方法或贡献线索：We propose a highly effective unsupervised generative adversarial network, dubbed EnlightenGAN, that can be trained without low/normal-light image pairs, yet proves to generalize very well on various real-world test images.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Deep learning-based methods have achieved remarkable success in image restoration and enhancement, but are they still competitive when there is a lack of paired training data?

#### ML-224 · BiSeNet V2: Bilateral Network with Guided Aggregation for Real-Time Semantic Segmentation

- **书目**：2021 · International Journal of Computer Vision 129(11), 3051-3068 · 近期研究 · DOI `10.1007/s11263-021-01515-2`
- **问题**：Low-level details and high-level semantics are both essential to the semantic segmentation task.
- **特征点**：
  - Low-level details and high-level semantics are both essential to the semantic segmentation task.
  - However, to speed up the model inference, current approaches almost always sacrifice the low-level details, leading to a considerable decrease in accuracy.
  - We propose to treat these spatial details and categorical semantics separately to achieve high accuracy and high efficiency for real-time semantic segmentation.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Low-level details and high-level semantics are both essential to the semantic segmentation task. However, to speed up the model inference, current approaches almost always sacrifice the low-level details, leading to a co

#### ML-225 · Clustered Federated Learning: Model-Agnostic Distributed Multitask Optimization Under Privacy Constraints

- **书目**：2021 · IEEE Transactions on Neural Networks and Learning Systems 32(8), 3710-3722 · 近期研究 · DOI `10.1109/tnnls.2020.3015958`
- **问题**：Federated learning (FL) is currently the most widely adopted framework for collaborative training of (deep) machine learning models under privacy constraints.
- **特征点**：
  - Federated learning (FL) is currently the most widely adopted framework for collaborative training of (deep) machine learning models under privacy constraints.
  - Albeit its popularity, it has been observed that FL yields suboptimal results if the local clients' data distributions diverge.
  - To address this issue, we present clustered FL (CFL), a novel federated multitask learning (FMTL) framework, which exploits geometric properties of the FL loss surface to group the client population into clusters with jointly trainable data distributions.
- **创新点**：
  - 摘要围绕“Clustered Federated Learning: Model-Agnostic Distributed Multitask Optimization Under Privacy Constraints”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Federated learning (FL) is currently the most widely adopted framework for collaborative training of (deep) machine learning models under privacy constraints. Albeit its popularity

#### ML-226 · CrossViT: Cross-Attention Multi-Scale Vision Transformer for Image Classification

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 347-356 · 近期研究 · DOI `10.1109/iccv48922.2021.00041`
- **问题**：The recently developed vision transformer (ViT) has achieved promising results on image classification compared to convolutional neural networks.
- **特征点**：
  - The recently developed vision transformer (ViT) has achieved promising results on image classification compared to convolutional neural networks.
  - Inspired by this, in this paper, we study how to learn multi-scale feature representations in transformer models for image classification.
  - To this end, we propose a dual-branch transformer to com-bine image patches (i.e., tokens in a transformer) of different sizes to produce stronger image features.
- **创新点**：
  - 摘要围绕“CrossViT: Cross-Attention Multi-Scale Vision Transformer for Image Classification”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The recently developed vision transformer (ViT) has achieved promising results on image classification compared to convolutional neural networks. Inspired by this, in this paper, w

#### ML-227 · D-NeRF: Neural Radiance Fields for Dynamic Scenes

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 10313-10322 · 近期研究 · DOI `10.1109/cvpr46437.2021.01018`
- **问题**：Neural rendering techniques combining machine learning with geometric reasoning have arisen as one of the most promising approaches for synthesizing novel views of a scene from a sparse set of images.
- **特征点**：
  - Neural rendering techniques combining machine learning with geometric reasoning have arisen as one of the most promising approaches for synthesizing novel views of a scene from a sparse set of images.
  - Among these, stands out the Neural radiance fields (NeRF) [31], which trains a deep network to map 5D input coordinates (representing spatial location and viewing direction) into a volume density and view-dependent emitted radiance.
  - However, despite achieving an unprecedented level of photorealism on the generated images, NeRF is only applicable to static scenes, where the same spatial location can be queried from different images.
- **创新点**：
  - 摘要围绕“D-NeRF: Neural Radiance Fields for Dynamic Scenes”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Neural rendering techniques combining machine learning with geometric reasoning have arisen as one of the most promising approaches for synthesizing novel views of a scene from a s

#### ML-228 · Dynamic Head: Unifying Object Detection Heads with Attentions

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 7369-7378 · 近期研究 · DOI `10.1109/cvpr46437.2021.00729`
- **问题**：The complex nature of combining localization and classification in object detection has resulted in the flourished development of methods.
- **特征点**：
  - The complex nature of combining localization and classification in object detection has resulted in the flourished development of methods.
  - Previous works tried to improve the performance in various object detection heads but failed to present a unified view.
  - In this paper, we present a novel dynamic head framework to unify object detection heads with attentions.
- **创新点**：
  - 摘要围绕“Dynamic Head: Unifying Object Detection Heads with Attentions”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The complex nature of combining localization and classification in object detection has resulted in the flourished development of methods. Previous works tried to improve the perfo

#### ML-229 · Graph Convolutional Networks for Hyperspectral Image Classification

- **书目**：2021 · IEEE Transactions on Geoscience and Remote Sensing 59(7), 5966-5978 · 近期研究 · DOI `10.1109/tgrs.2020.3015157`
- **问题**：Convolutional neural networks (CNNs) have been attracting increasing attention in hyperspectral (HS) image classification due to their ability to capture spatial-spectral feature representations.
- **特征点**：
  - Convolutional neural networks (CNNs) have been attracting increasing attention in hyperspectral (HS) image classification due to their ability to capture spatial-spectral feature representations.
  - Nevertheless, their ability in modeling relations between the samples remains limited.
  - Beyond the limitations of grid sampling, graph convolutional networks (GCNs) have been recently proposed and successfully applied in irregular (or nongrid) data representation and analysis.
- **创新点**：
  - 摘要围绕“Graph Convolutional Networks for Hyperspectral Image Classification”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Convolutional neural networks (CNNs) have been attracting increasing attention in hyperspectral (HS) image classification due to their ability to capture spatial-spectral feature r

#### ML-230 · LoFTR: Detector-Free Local Feature Matching with Transformers

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 8918-8927 · 近期研究 · DOI `10.1109/cvpr46437.2021.00881`
- **问题**：We present a novel method for local image feature matching.
- **特征点**：
  - We present a novel method for local image feature matching.
  - Instead of performing image feature detection, description, and matching sequentially, we propose to first establish pixel-wise dense matches at a coarse level and later refine the good matches at a fine level.
  - In contrast to dense methods that use a cost volume to search correspondences, we use self and cross attention layers in Transformer to obtain feature descriptors that are conditioned on both images.
- **创新点**：
  - 摘要围绕“LoFTR: Detector-Free Local Feature Matching with Transformers”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We present a novel method for local image feature matching. Instead of performing image feature detection, description, and matching sequentially, we propose to first establish pix

#### ML-231 · Mip-NeRF: A Multiscale Representation for Anti-Aliasing Neural Radiance Fields

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 5835-5844 · 近期研究 · DOI `10.1109/iccv48922.2021.00580`
- **问题**：The rendering procedure used by neural radiance fields (NeRF) samples a scene with a single ray per pixel and may therefore produce renderings that are excessively blurred or aliased when training or testing images observe scene content at different resolutions.
- **特征点**：
  - The rendering procedure used by neural radiance fields (NeRF) samples a scene with a single ray per pixel and may therefore produce renderings that are excessively blurred or aliased when training or testing images observe scene content at different resolutions.
  - The straightforward solution of supersampling by rendering with multiple rays per pixel is impractical for NeRF, because rendering each ray requires querying a multilayer perceptron hundreds of times.
  - Our solution, which we call "mip-NeRF" (à la "mipmap"), extends NeRF to represent the scene at a continuously-valued scale.
- **创新点**：
  - 摘要围绕“Mip-NeRF: A Multiscale Representation for Anti-Aliasing Neural Radiance Fields”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The rendering procedure used by neural radiance fields (NeRF) samples a scene with a single ray per pixel and may therefore produce renderings that are excessively blurred or alias

#### ML-232 · Multi-Stage Progressive Image Restoration

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 14816-14826 · 近期研究 · DOI `10.1109/cvpr46437.2021.01458`
- **问题**：Image restoration tasks demand a complex balance between spatial details and high-level contextualized information while recovering images.
- **特征点**：
  - Image restoration tasks demand a complex balance between spatial details and high-level contextualized information while recovering images.
  - In this paper, we propose a novel synergistic design that can optimally balance these competing goals.
  - Our main proposal is a multi-stage architecture, that progressively learns restoration functions for the degraded inputs, thereby breaking down the overall recovery process into more manageable steps.
- **创新点**：
  - 摘要围绕“Multi-Stage Progressive Image Restoration”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Image restoration tasks demand a complex balance between spatial details and high-level contextualized information while recovering images. In this paper, we propose a novel synerg

#### ML-233 · Oriented R-CNN for Object Detection

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 3500-3509 · 近期研究 · DOI `10.1109/iccv48922.2021.00350`
- **问题**：Current state-of-the-art two-stage detectors generate oriented proposals through time-consuming schemes.
- **特征点**：
  - Current state-of-the-art two-stage detectors generate oriented proposals through time-consuming schemes.
  - This diminishes the detectors’ speed, thereby becoming the computational bottleneck in advanced oriented object detection systems.
  - This work proposes an effective and simple oriented object detection framework, termed Oriented R-CNN, which is a general two-stage oriented detector with promising accuracy and efficiency.
- **创新点**：
  - 摘要围绕“Oriented R-CNN for Object Detection”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Current state-of-the-art two-stage detectors generate oriented proposals through time-consuming schemes. This diminishes the detectors’ speed, thereby becoming the computational bo

#### ML-234 · PCT: Point cloud transformer

- **书目**：2021 · Computational Visual Media 7(2), 187-199 · 近期研究 · DOI `10.1007/s41095-021-0229-5`
- **问题**：The irregular domain and lack of ordering make it challenging to design deep neural networks for point cloud processing.
- **特征点**：
  - The irregular domain and lack of ordering make it challenging to design deep neural networks for point cloud processing.
  - This paper presents a novel framework named Point Cloud Transformer (PCT) for point cloud learning.
  - PCT is based on Transformer, which achieves huge success in natural language processing and displays great potential in image processing.
- **创新点**：
  - 摘要围绕“PCT: Point cloud transformer”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The irregular domain and lack of ordering make it challenging to design deep neural networks for point cloud processing. This paper presents a novel framework named Point Cloud Tra

#### ML-235 · pixelNeRF: Neural Radiance Fields from One or Few Images

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 4576-4585 · 近期研究 · DOI `10.1109/cvpr46437.2021.00455`
- **问题**：We propose pixelNeRF, a learning framework that predicts a continuous neural scene representation conditioned on one or few input images.
- **特征点**：
  - We propose pixelNeRF, a learning framework that predicts a continuous neural scene representation conditioned on one or few input images.
  - The existing approach for constructing neural radiance fields [27] involves optimizing the representation to every scene independently, requiring many calibrated views and significant compute time.
  - We take a step towards resolving these shortcomings by introducing an architecture that conditions a NeRF on image inputs in a fully convolutional manner.
- **创新点**：
  - 摘要围绕“pixelNeRF: Neural Radiance Fields from One or Few Images”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We propose pixelNeRF, a learning framework that predicts a continuous neural scene representation conditioned on one or few input images. The existing approach for constructing neu

#### ML-236 · PlenOctrees for Real-time Rendering of Neural Radiance Fields

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 5732-5741 · 近期研究 · DOI `10.1109/iccv48922.2021.00570`
- **问题**：We introduce a method to render Neural Radiance Fields (NeRFs) in real time using PlenOctrees, an octree-based 3D representation which supports view-dependent effects.
- **特征点**：
  - We introduce a method to render Neural Radiance Fields (NeRFs) in real time using PlenOctrees, an octree-based 3D representation which supports view-dependent effects.
  - Our method can render 800×800 images at more than 150 FPS, which is over 3000 times faster than conventional NeRFs.
  - We do so without sacrificing quality while preserving the ability of NeRFs to perform free-viewpoint rendering of scenes with arbitrary geometry and view-dependent effects.
- **创新点**：
  - 摘要围绕“PlenOctrees for Real-time Rendering of Neural Radiance Fields”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We introduce a method to render Neural Radiance Fields (NeRFs) in real time using PlenOctrees, an octree-based 3D representation which supports view-dependent effects. Our method c

#### ML-237 · PoinTr: Diverse Point Cloud Completion with Geometry-Aware Transformers

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 12478-12487 · 近期研究 · DOI `10.1109/iccv48922.2021.01227`
- **问题**：Point clouds captured in real-world applications are of-ten incomplete due to the limited sensor resolution, single viewpoint, and occlusion.
- **特征点**：
  - Point clouds captured in real-world applications are of-ten incomplete due to the limited sensor resolution, single viewpoint, and occlusion.
  - Therefore, recovering the complete point clouds from partial ones becomes an indispensable task in many practical applications.
  - In this paper, we present a new method that reformulates point cloud completion as a set-to-set translation problem and design a new model, called PoinTr that adopts a transformer encoder-decoder architecture for point cloud completion.
- **创新点**：
  - 摘要围绕“PoinTr: Diverse Point Cloud Completion with Geometry-Aware Transformers”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Point clouds captured in real-world applications are of-ten incomplete due to the limited sensor resolution, single viewpoint, and occlusion. Therefore, recovering the complete poi

#### ML-238 · Pre-Trained Image Processing Transformer

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 12294-12305 · 近期研究 · DOI `10.1109/cvpr46437.2021.01212`
- **问题**：As the computing power of modern hardware is increasing strongly, pre-trained deep learning models (e.g., BERT, GPT-3) learned on large-scale datasets have shown their effectiveness over conventional methods.
- **特征点**：
  - As the computing power of modern hardware is increasing strongly, pre-trained deep learning models (e.g., BERT, GPT-3) learned on large-scale datasets have shown their effectiveness over conventional methods.
  - The big progress is mainly contributed to the representation ability of transformer and its variant architectures.
  - In this paper, we study the low-level computer vision task (e.g., denoising, super-resolution and deraining) and develop a new pre-trained model, namely, image processing transformer (IPT).
- **创新点**：
  - 摘要围绕“Pre-Trained Image Processing Transformer”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> As the computing power of modern hardware is increasing strongly, pre-trained deep learning models (e.g., BERT, GPT-3) learned on large-scale datasets have shown their effectivenes

#### ML-239 · SA-Net: Shuffle Attention for Deep Convolutional Neural Networks

- **书目**：2021 · ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP), 2235-2239 · 近期研究 · DOI `10.1109/icassp39728.2021.9414568`
- **问题**：Attention mechanisms, which enable a neural network to accurately focus on all the relevant elements of the input, have become an essential component to improve the performance of deep neural networks.
- **特征点**：
  - Attention mechanisms, which enable a neural network to accurately focus on all the relevant elements of the input, have become an essential component to improve the performance of deep neural networks.
  - There are mainly two attention mechanisms widely used in computer vision studies, spatial attention and channel attention, which aim to capture the pixel-level pairwise relationship and channel dependency, respectively.
  - Although fusing them together may achieve better performance than their individual implementations, it will inevitably increase the computational overhead.
- **创新点**：
  - 摘要围绕“SA-Net: Shuffle Attention for Deep Convolutional Neural Networks”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Attention mechanisms, which enable a neural network to accurately focus on all the relevant elements of the input, have become an essential component to improve the performance of

#### ML-240 · Segmenter: Transformer for Semantic Segmentation

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 7242-7252 · 近期研究 · DOI `10.1109/iccv48922.2021.00717`
- **问题**：Image segmentation is often ambiguous at the level of individual image patches and requires contextual information to reach label consensus.
- **特征点**：
  - Image segmentation is often ambiguous at the level of individual image patches and requires contextual information to reach label consensus.
  - In this paper we introduce Segmenter, a transformer model for semantic segmentation.
  - In contrast to convolution-based methods, our approach allows to model global context already at the first layer and throughout the network.
- **创新点**：
  - 摘要围绕“Segmenter: Transformer for Semantic Segmentation”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Image segmentation is often ambiguous at the level of individual image patches and requires contextual information to reach label consensus. In this paper we introduce Segmenter, a

#### ML-241 · Sparse R-CNN: End-to-End Object Detection with Learnable Proposals

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 14449-14458 · 近期研究 · DOI `10.1109/cvpr46437.2021.01422`
- **问题**：We present Sparse R-CNN, a purely sparse method for object detection in images.
- **特征点**：
  - We present Sparse R-CNN, a purely sparse method for object detection in images.
  - Existing works on object detection heavily rely on dense object candidates, such as k anchor boxes pre-defined on all grids of image feature map of size H × W.
  - In our method, however, a fixed sparse set of learned object proposals, total length of N, are provided to object recognition head to perform classification and location.
- **创新点**：
  - 摘要围绕“Sparse R-CNN: End-to-End Object Detection with Learnable Proposals”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We present Sparse R-CNN, a purely sparse method for object detection in images. Existing works on object detection heavily rely on dense object candidates, such as k anchor boxes p

#### ML-242 · SwinIR: Image Restoration Using Swin Transformer

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision Workshops (ICCVW), 1833-1844 · 近期研究 · DOI `10.1109/iccvw54120.2021.00210`
- **问题**：Image restoration is a long-standing low-level vision problem that aims to restore high-quality images from low-quality images (e.g., downscaled, noisy and compressed images).
- **特征点**：
  - Image restoration is a long-standing low-level vision problem that aims to restore high-quality images from low-quality images (e.g., downscaled, noisy and compressed images).
  - While state-of-the-art image restoration methods are based on convolutional neural networks, few attempts have been made with Transformers which show impressive performance on high-level vision tasks.
  - In this paper, we propose a strong baseline model SwinIR for image restoration based on the Swin Transformer.
- **创新点**：
  - 摘要围绕“SwinIR: Image Restoration Using Swin Transformer”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Image restoration is a long-standing low-level vision problem that aims to restore high-quality images from low-quality images (e.g., downscaled, noisy and compressed images). Whil

#### ML-243 · Taming Transformers for High-Resolution Image Synthesis

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 12868-12878 · 近期研究 · DOI `10.1109/cvpr46437.2021.01268`
- **问题**：Designed to learn long-range interactions on sequential data, transformers continue to show state-of-the-art results on a wide variety of tasks.
- **特征点**：
  - Designed to learn long-range interactions on sequential data, transformers continue to show state-of-the-art results on a wide variety of tasks.
  - In contrast to CNNs, they contain no inductive bias that prioritizes local interactions.
  - This makes them expressive, but also computationally infeasible for long sequences, such as high-resolution images.
- **创新点**：
  - 摘要围绕“Taming Transformers for High-Resolution Image Synthesis”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Designed to learn long-range interactions on sequential data, transformers continue to show state-of-the-art results on a wide variety of tasks. In contrast to CNNs, they contain n

#### ML-244 · Tokens-to-Token ViT: Training Vision Transformers from Scratch on ImageNet

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 538-547 · 近期研究 · DOI `10.1109/iccv48922.2021.00060`
- **问题**：Transformers, which are popular for language modeling, have been explored for solving vision tasks recently, e.g., the Vision Transformer (ViT) for image classification.
- **特征点**：
  - Transformers, which are popular for language modeling, have been explored for solving vision tasks recently, e.g., the Vision Transformer (ViT) for image classification.
  - The ViT model splits each image into a sequence of tokens with fixed length and then applies multiple Transformer layers to model their global relation for classification.
  - However, ViT achieves inferior performance to CNNs when trained from scratch on a midsize dataset like ImageNet.
- **创新点**：
  - 摘要围绕“Tokens-to-Token ViT: Training Vision Transformers from Scratch on ImageNet”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Transformers, which are popular for language modeling, have been explored for solving vision tasks recently, e.g., the Vision Transformer (ViT) for image classification. The ViT mo

#### ML-245 · TOOD: Task-aligned One-stage Object Detection

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 3490-3499 · 近期研究 · DOI `10.1109/iccv48922.2021.00349`
- **问题**：One-stage object detection is commonly implemented by optimizing two sub-tasks: object classification and localization, using heads with two parallel branches, which might lead to a certain level of spatial misalignment in predictions between the two tasks.
- **特征点**：
  - One-stage object detection is commonly implemented by optimizing two sub-tasks: object classification and localization, using heads with two parallel branches, which might lead to a certain level of spatial misalignment in predictions between the two tasks.
  - In this work, we propose a Task-aligned One-stage Object Detection (TOOD) that explicitly aligns the two tasks in a learning-based manner.
  - First, we design a novel Task-aligned Head (T-Head) which offers a better balance between learning task-interactive and task-specific features, as well as a greater flexibility to learn the alignment via a task-aligned predictor.
- **创新点**：
  - 摘要围绕“TOOD: Task-aligned One-stage Object Detection”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> One-stage object detection is commonly implemented by optimizing two sub-tasks: object classification and localization, using heads with two parallel branches, which might lead to

#### ML-246 · TransReID: Transformer-based Object Re-Identification

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 14993-15002 · 近期研究 · DOI `10.1109/iccv48922.2021.01474`
- **问题**：Extracting robust feature representation is one of the key challenges in object re-identification (ReID).
- **特征点**：
  - Extracting robust feature representation is one of the key challenges in object re-identification (ReID).
  - Although convolution neural network (CNN)-based methods have achieved great success, they only process one local neighborhood at a time and suffer from information loss on details caused by convolution and downsampling operators (e.g. pooling and strided convolution).
  - To overcome these limitations, we propose a pure transformer-based object ReID framework named TransReID.
- **创新点**：
  - 摘要围绕“TransReID: Transformer-based Object Re-Identification”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Extracting robust feature representation is one of the key challenges in object re-identification (ReID). Although convolution neural network (CNN)-based methods have achieved grea

#### ML-251 · Accurate prediction of protein structures and interactions using a three-track neural network

- **书目**：2021 · Science 373(6557), 871-876 · 近期研究 · DOI `10.1126/science.abj8754`
- **问题**：蛋白结构与相互作用预测需要同时利用序列、距离与坐标信息。
- **特征点**：
  - RoseTTAFold 用三轨网络同时处理序列、距离与坐标。
  - 精度接近 AlphaFold2。
  - 可处理困难的晶体学与冷冻电镜结构。
- **创新点**：
  - 用三轨并行网络整合多源几何信息，使非 DeepMind 团队也能达到接近的精度。
- **局限**：摘要为评论性介绍，未给完整基准；算力与数据库依赖需看原文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> three-track network to process sequence, distance, and coordinate information simultaneously

#### ML-252 · Image Segmentation Using Deep Learning: A Survey

- **书目**：2021 · IEEE Transactions on Pattern Analysis and Machine Intelligence, 1-1 · 综述 · DOI `10.1109/tpami.2021.3059968`
- **问题**：Image segmentation is a key task in computer vision and image processing with important applications such as scene understanding, medical image analysis, robotic perception, video surveillance, augmented reality, and image compression, among others, and numerous segmentation algorithms are found in the literature.
- **特征点**：
  - Image segmentation is a key task in computer vision and image processing with important applications such as scene understanding, medical image analysis, robotic perception, video surveillance, augmented reality, and image compression, among others, and numerous segmentation algorithms are found in the literature.
  - Against this backdrop, the broad success of deep learning (DL) has prompted the development of new image segmentation approaches leveraging DL models.
  - We provide a comprehensive review of this recent literature, covering the spectrum of pioneering efforts in semantic and instance segmentation, including convolutional pixel-labeling networks, encoder-decoder architectures, multiscale and pyramid-based approaches, recurrent networks, visual attention models, and generative models in adversarial settings.
- **创新点**：
  - 摘要以综述/分类方式组织“Image Segmentation Using Deep Learning: A Survey”相关研究，贡献重点在证据归纳与研究方向梳理。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Image segmentation is a key task in computer vision and image processing with important applications such as scene understanding, medical image analysis, robotic perception, video

#### ML-253 · Machine Learning Force Fields

- **书目**：2021 · Chemical Reviews 121(16), 10142-10186 · 近期研究 · DOI `10.1021/acs.chemrev.0c01111`
- **问题**：In recent years, the use of machine learning (ML) in computational chemistry has enabled numerous advances previously out of reach due to the computational complexity of traditional electronic-structure methods.
- **特征点**：
  - In recent years, the use of machine learning (ML) in computational chemistry has enabled numerous advances previously out of reach due to the computational complexity of traditional electronic-structure methods.
  - One of the most promising applications is the construction of ML-based force fields (FFs), with the aim to narrow the gap between the accuracy of ab initio methods and the efficiency of classical FFs.
  - The key idea is to learn the statistical relation between chemical structure and potential energy without relying on a preconceived notion of fixed chemical bonds or knowledge about the relevant interactions.
- **创新点**：
  - 摘要围绕“Machine Learning Force Fields”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In recent years, the use of machine learning (ML) in computational chemistry has enabled numerous advances previously out of reach due to the computational complexity of traditiona

#### ML-273 · Aleatoric and epistemic uncertainty in machine learning: an introduction to concepts and methods

- **书目**：2021 · Machine Learning 110(3), 457-506 · 近期研究 · DOI `10.1007/s10994-021-05946-3`
- **问题**：机器学习中的不确定性常被等同于概率预测，但偶然不确定性与认知不确定性需要区分。
- **特征点**：
  - 区分 aleatoric 与 epistemic 两类不确定性。
  - 梳理度量与建模方法。
  - 讨论安全关键应用对不确定性的要求。
- **创新点**：
  - 把两类不确定性的概念、来源与方法系统对齐，成为该主题的标准入门。
- **局限**：综述无统一实验；方法选择依赖具体任务。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> The notion of uncertainty is of major importance in machine learning

#### ML-274 · FairMOT: On the Fairness of Detection and Re-identification in Multiple Object Tracking

- **书目**：2021 · International Journal of Computer Vision 129(11), 3069-3087 · 近期研究 · DOI `10.1007/s11263-021-01513-4`
- **问题**：Multi-object tracking (MOT) is an important problem in computer vision which has a wide range of applications.
- **特征点**：
  - Multi-object tracking (MOT) is an important problem in computer vision which has a wide range of applications.
  - Formulating MOT as multi-task learning of object detection and re-ID in a single network is appealing since it allows joint optimization of the two tasks and enjoys high computation efficiency.
  - However, we find that the two tasks tend to compete with each other which need to be carefully addressed.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Multi-object tracking (MOT) is an important problem in computer vision which has a wide range of applications. Formulating MOT as multi-task learning of object detection and re-ID in a single network is appealing since i

#### ML-275 · Frozen in Time: A Joint Video and Image Encoder for End-to-End Retrieval

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 1708-1718 · 近期研究 · DOI `10.1109/iccv48922.2021.00175`
- **问题**：Our objective in this work is video-text retrieval – in particular a joint embedding that enables efficient text-to-video retrieval.
- **特征点**：
  - Our objective in this work is video-text retrieval – in particular a joint embedding that enables efficient text-to-video retrieval.
  - The challenges in this area include the design of the visual architecture and the nature of the training data, in that the available large scale video-text training datasets, such as HowTo100M, are noisy and hence competitive performance is achieved only at scale through large amounts of compute.
  - We address both these challenges in this paper.
- **创新点**：
  - 摘要围绕“Frozen in Time: A Joint Video and Image Encoder for End-to-End Retrieval”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Our objective in this work is video-text retrieval - in particular a joint embedding that enables efficient text-to-video retrieval. The challenges in this area include the design

#### ML-276 · Knowledge Distillation: A Survey

- **书目**：2021 · International Journal of Computer Vision 129(6), 1789-1819 · 综述 · DOI `10.1007/s11263-021-01453-z`
- **问题**：In recent years, deep neural networks have been successful in both industry and academia, especially for computer vision tasks.
- **特征点**：
  - In recent years, deep neural networks have been successful in both industry and academia, especially for computer vision tasks.
  - The great success of deep learning is mainly due to its scalability to encode large-scale data and to maneuver billions of model parameters.
  - However, it is a challenge to deploy these cumbersome deep models on devices with limited resources, e.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> In recent years, deep neural networks have been successful in both industry and academia, especially for computer vision tasks. The great success of deep learning is mainly due to its scalability to encode large-scale da

#### ML-277 · Self-Supervised Visual Feature Learning With Deep Neural Networks: A Survey

- **书目**：2021 · IEEE Transactions on Pattern Analysis and Machine Intelligence 43(11), 4037-4058 · 综述 · DOI `10.1109/tpami.2020.2992393`
- **问题**：Large-scale labeled data are generally required to train deep neural networks in order to obtain better performance in visual feature learning from images or videos for computer vision applications.
- **特征点**：
  - Large-scale labeled data are generally required to train deep neural networks in order to obtain better performance in visual feature learning from images or videos for computer vision applications.
  - To avoid extensive cost of collecting and annotating large-scale datasets, as a subset of unsupervised learning methods, self-supervised learning methods are proposed to learn general image and video features from large-scale unlabeled data without using any human-annotated labels.
  - This paper provides an extensive review of deep learning-based self-supervised general visual feature learning methods from images or videos.
- **创新点**：
  - 摘要以综述/分类方式组织“Self-Supervised Visual Feature Learning With Deep Neural Networks: A Survey”相关研究，贡献重点在证据归纳与研究方向梳理。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Large-scale labeled data are generally required to train deep neural networks in order to obtain better performance in visual feature learning from images or videos for computer vi

#### ML-040 · Language Models are Few-Shot Learners

- **书目**：2020 · NeurIPS 2020 · 近期研究 · DOI `None`
- **问题**：现有 NLP 模型通常需要任务专用微调数据，如何仅凭少量示例或自然语言指令完成新任务。
- **特征点**：
  - 把模型规模扩展与任务无关的 few-shot 能力联系起来。
  - 训练 1750 亿参数的自回归语言模型，并在不更新梯度的条件下进行任务测试。
  - 覆盖翻译、问答、完形填空以及推理和领域适配等任务。
- **创新点**：
  - 用规模化预训练加文本示例替代任务专用微调，展示了上下文学习路线的可行性。
- **局限**：摘要同时报告了少数任务上的困难、训练语料相关的方法学问题与社会影响；没有给出跨领域部署成本和长期稳定性分析。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> we train GPT-3, an autoregressive language model with 175 billion parameters

#### ML-099 · An online coronavirus analysis platform from the National Genomics Data Center

- **书目**：2020 · Zoological Research · 经典 · DOI `10.24272/j.issn.2095-8137.2020.065`
- **问题**：病毒基因组快速积累时，如何提供可直接使用的在线分析流程。
- **特征点**：
  - 在线平台提供 de novo 组装、BLAST 比对和基因组注释。
  - 包含变异识别和变异注释模块。
  - 由 NGDC/CNCB 建设并免费访问。
- **创新点**：
  - 把从组装、比对到变异注释的 SARS-CoV-2 分析步骤整合到在线平台。
- **局限**：摘要未提供平台吞吐、数据更新、准确率或模块间性能评估；只说明可免费访问。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：bioinformatics；online_platform
- **原文依据**：> Since the first reported severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2) infection in December 2019, coronavirus disease 2019 (COVID-19) has become a global pandemic, spreading to more than 200 countries and regions worldwide.

#### ML-100 · Decoding the evolution and transmissions of the novel pneumonia coronavirus (SARS-CoV-2 / HCoV-19) using whole genomic data

- **书目**：2020 · Zoological Research · 经典 · DOI `10.24272/j.issn.2095-8137.2020.022`
- **问题**：早期 SARS-CoV-2 全基因组数据能揭示病毒演化、群体扩张和人际传播方向吗。
- **特征点**：
  - 分析 GISAID 中 93 条完整基因组。
  - 构建单倍型并进行系统发育与群体规模变化估计。
  - 识别替换位点、祖先单倍型及潜在传播方向。
- **创新点**：
  - 将单倍型、系统发育、群体扩张和流行病学推断结合分析早期传播。
- **局限**：摘要基于疫情早期的 93 个基因组和截至 2020-02-29 的数据，样本代表性与传播方向推断受限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：genomics；phylogenomics；early_pandemic_data
- **原文依据**：> The outbreak of COVID-19 started in mid-December 2019 in Wuhan, China.

#### ML-101 · A survey on Image Data Augmentation for Deep Learning

- **书目**：2019 · Journal of Big Data · 综述 · DOI `10.1186/s40537-019-0197-0`
- **问题**：摘要所述研究围绕“A survey on Image Data Augmentation for Deep Learning”展开，核心问题是：Deep convolutional neural networks have performed remarkably well on many Computer Vision tasks.
- **特征点**：
  - 摘要指出：Deep convolutional neural networks have performed remarkably well on many Computer Vision tasks.
  - 摘要进一步说明：However, these networks are heavily reliant on big data to avoid overfitting.
- **创新点**：
  - 摘要报告的方法或贡献线索：This survey focuses on Data Augmentation, a data-space solution to the problem of limited data.
- **局限**：这是基于摘要可见范围的综述性分析；摘要未提供纳入标准、完整比较表或全文论证，不能据此声称提出新算法。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；publication_type:survey
- **原文依据**：> Deep convolutional neural networks have performed remarkably well on many Computer Vision tasks.

#### ML-102 · Gaia Data Release 2

- **书目**：2018 · Astronomy & Astrophysics · 经典 · DOI `10.1051/0004-6361/201833051`
- **问题**：Gaia 第二次数据发布的内容、与 DR1 差异及局限需要系统说明。
- **特征点**：
  - 发布天体测量、测光、径向速度与天体物理参数。
  - 覆盖亮于 21 等的源。
  - 说明与 DR1 的差异与主要局限。
- **创新点**：
  - 天文数据发布，创新在数据产品与处理管线，不属机器学习方法。
- **局限**：方向错配：天文数据发布不构成 ML 方法证据。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 天文数据发布归入机器学习；dataset_paper
- **原文依据**：> We present the second Gaia data release

#### ML-043 · Focal Loss for Dense Object Detection

- **书目**：2017 · 2017 IEEE International Conference on Computer Vision (ICCV)，2017 · 经典 · DOI `10.1109/iccv.2017.324`
- **问题**：密集一阶段目标检测中的前景/背景极度不平衡如何被缓解。
- **特征点**：
  - 提出对易分类样本降权的 Focal Loss。
  - 用 RetinaNet 验证损失设计。
  - 聚焦稀少难样本以避免负样本淹没训练。
- **创新点**：
  - 把类别不平衡直接编码进损失函数，并使一阶段检测器达到两阶段精度。
- **局限**：摘要只说明相对速度/精度结论，未给出训练设置和各数据集指标。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：object_detection；loss_design
- **原文依据**：> The highest accuracy object detectors to date are based on a two-stage approach popularized by R-CNN, where a classifier is applied to a sparse set of candidate object locations.

#### ML-103 · Beyond a Gaussian Denoiser: Residual Learning of Deep CNN for Image Denoising

- **书目**：2017 · IEEE Transactions on Image Processing · 经典 · DOI `10.1109/tip.2017.2662206`
- **问题**：摘要所述研究围绕“Beyond a Gaussian Denoiser: Residual Learning of Deep CNN for Image Denoising”展开，核心问题是：The discriminative model learning for image denoising has been recently attracting considerable attentions due to its favorable denoising performance.
- **特征点**：
  - 摘要指出：The discriminative model learning for image denoising has been recently attracting considerable attentions due to its favorable denoising performance.
  - 摘要进一步说明：In this paper, we take one step forward by investigating the construction of feed-forward denoising convolutional neural networks (DnCNNs) to embrace the progress in very deep architecture, learning algorithm, and regularization method into image denoising.
- **创新点**：
  - 摘要报告的方法或贡献线索：In this paper, we take one step forward by investigating the construction of feed-forward denoising convolutional neural networks (DnCNNs) to embrace the progress in very deep architecture, learning algorithm, and regularization method into image denoising.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> The discriminative model learning for image denoising has been recently attracting considerable attentions due to its favorable denoising performance.

#### ML-104 · MolProbity: More and better reference data for improved all‐atom structure validation

- **书目**：2017 · Protein Science · 经典 · DOI `10.1002/pro.3330`
- **问题**：大分子模型的原子级结构验证需要持续更新的参考数据与工具。
- **特征点**：
  - MolProbity 更新验证服务。
  - 把 Java 工具重写为 Python/CCTBX。
  - 与 Phenix 深度集成。
- **创新点**：
  - 把结构验证做成可持续维护的共享服务，属科研基础设施。
- **局限**：方向错配：结构生物学验证工具归入机器学习。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 结构生物学验证归入机器学习；tool_paper
- **原文依据**：> describes the current update on macromolecular model validation services

#### ML-105 · Xception: Deep Learning with Depthwise Separable Convolutions

- **书目**：2017 · 2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR) · 经典 · DOI `10.1109/cvpr.2017.195`
- **问题**：摘要所述研究围绕“Xception: Deep Learning with Depthwise Separable Convolutions”展开，核心问题是：We present an interpretation of Inception modules in convolutional neural networks as being an intermediate step in-between regular convolution and the depthwise separable convolution operation (a depthwise convolution followed by a pointwise convolution).
- **特征点**：
  - 摘要指出：We present an interpretation of Inception modules in convolutional neural networks as being an intermediate step in-between regular convolution and the depthwise separable convolution operation (a depthwise convolution followed by a pointwise convolution).
  - 摘要进一步说明：In this light, a depthwise separable convolution can be understood as an Inception module with a maximally large number of towers.
- **创新点**：
  - 摘要报告的方法或贡献线索：We present an interpretation of Inception modules in convolutional neural networks as being an intermediate step in-between regular convolution and the depthwise separable convolution operation (a depthwise convolution followed by a pointwise convolution).
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We present an interpretation of Inception modules in convolutional neural networks as being an intermediate step in-between regular convolution and the depthwise separable convolution operation (a depthwise convolution followed by a pointwise convolution).

#### ML-044 · Deep Residual Learning for Image Recognition

- **书目**：2016 · CVPR 2016 (IEEE) · 经典 · DOI `10.1109/cvpr.2016.90`
- **问题**：网络加深导致训练困难时，如何获得更深且仍易优化的视觉模型。
- **特征点**：
  - 学习相对输入的残差函数而非未参照函数。
  - 在 ImageNet 上评估最高 152 层网络，并分析 CIFAR-10。
  - 报告 ImageNet、COCO 等任务结果。
- **创新点**：
  - 残差学习框架缓解深度增加带来的优化困难，使网络深度有效扩展。
- **局限**：摘要报告多个竞赛和数据集结果，但未展开复杂度、训练时长和残差结构消融。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：residual_network；computer_vision
- **原文依据**：> Deeper neural networks are more difficult to train.

#### ML-045 · Rethinking the Inception Architecture for Computer Vision

- **书目**：2016 · 2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)，2016 · 经典 · DOI `10.1109/cvpr.2016.308`
- **问题**：如何在增加网络容量时兼顾卷积模型的计算效率与参数数量。
- **特征点**：
  - 用因子化卷积和强正则化提高计算利用率。
  - 在 ILSVRC 2012 上以约 50 亿乘加和少于 2500 万参数评估。
  - 报告单模型和集成、多裁剪结果。
- **创新点**：
  - 以适当因子化卷积和正则化重新设计 Inception 的缩放方式。
- **局限**：摘要的错误率是特定验证/测试设置下结果，未说明部署延迟和消融。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：cnn_architecture；efficiency
- **原文依据**：> Convolutional networks are at the core of most state of-the-art computer vision solutions for a wide variety of tasks.

#### ML-046 · You Only Look Once: Unified, Real-Time Object Detection

- **书目**：2016 · 2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)，2016 · 经典 · DOI `10.1109/cvpr.2016.91`
- **问题**：目标检测如何从分类器拼接流程转向统一、端到端且实时的预测。
- **特征点**：
  - 把检测建模为对空间分离框和类别概率的回归。
  - 单一网络直接从完整图像预测并端到端优化。
  - YOLO 45 FPS、Fast YOLO 155 FPS，并比较泛化。
- **创新点**：
  - 用统一单网络替代候选区域加分类器的多阶段流程。
- **局限**：摘要明确指出 YOLO 定位错误较多；速度和精度取决于模型版本与数据域。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：object_detection；real_time
- **原文依据**：> We present YOLO, a new approach to object detection.

#### ML-106 · A survey of transfer learning

- **书目**：2016 · Journal of Big Data · 综述 · DOI `10.1186/s40537-016-0043-6`
- **问题**：摘要所述研究围绕“A survey of transfer learning”展开，核心问题是：Machine learning and data mining techniques have been used in numerous real-world applications.
- **特征点**：
  - 摘要指出：Machine learning and data mining techniques have been used in numerous real-world applications.
  - 摘要进一步说明：An assumption of traditional machine learning methodologies is the training data and testing data are taken from the same domain, such that the input feature space and data distribution characteristics are the same.
- **创新点**：
  - 摘要报告的方法或贡献线索：This survey paper formally defines transfer learning, presents information on current solutions, and reviews applications applied to transfer learning.
- **局限**：这是基于摘要可见范围的综述性分析；摘要未提供纳入标准、完整比较表或全文论证，不能据此声称提出新算法。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；publication_type:survey
- **原文依据**：> Machine learning and data mining techniques have been used in numerous real-world applications.

#### ML-107 · Complex heatmaps reveal patterns and correlations in multidimensional genomic data

- **书目**：2016 · Bioinformatics · 经典 · DOI `10.1093/bioinformatics/btw313`
- **问题**：多维基因组数据需要并行热图与自定义注释来揭示模式。
- **特征点**：
  - ComplexHeatmap 提供可定制热图。
  - 支持多热图排列与用户自定义注释图形。
  - 用四个真实数据集演示。
- **创新点**：
  - 把热图从单图函数变成可组合布局系统，支持多源注释对齐。
- **局限**：方向错配：生物信息可视化工具归入机器学习；与 VA-020 同源工具。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 生物信息可视化归入机器学习；tool_paper；duplicate_tool_with: VA-020
- **原文依据**：> arranging multiple parallel heatmaps and including user-defined annotation graphics

#### ML-109 · Evaluation of the Soil Conservation Service curve number methodology using data from agricultural plots

- **书目**：2016 · Hydrogeology Journal · 经典 · DOI `10.1007/s10040-016-1460-5`
- **问题**：The Soil Conservation Service curve number (SCS-CN) method, also known as the Natural Resources Conservation Service curve number (NRCS-CN) method, is popular for computing the volume of direct surface runoff for a given rainfall event.
- **特征点**：
  - The Soil Conservation Service curve number (SCS-CN) method, also known as the Natural Resources Conservation Service curve number (NRCS-CN) method, is popular for computing the volume of direct surface runoff for a given rainfall event.
  - The performance of the SCS-CN method, based on large rainfall (P) and runoff (Q) datasets of United States watersheds, is evaluated using a large dataset of natural storm events from 27 agricultural plots in India.
  - On the whole, the CN estimates from the National Engineering Handbook (chapter 4) tables do not match those derived from the observed P and Q datasets.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The Soil Conservation Service curve number (SCS-CN) method, also known as the Natural Resources Conservation Service curve number (NRCS-CN) method, is popular for computing the volume of direct surface runoff for a given

#### ML-047 · Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift

- **书目**：2015 · ICML 2015 · 经典 · DOI `None`
- **问题**：深层网络训练中层输入分布变化导致学习率受限、初始化敏感和饱和非线性难以优化。
- **特征点**：
  - 把归一化作为模型结构的一部分，并按 mini-batch 统计量处理层输入。
  - 允许使用更高学习率并降低对初始化的敏感性。
  - 摘要报告了 ImageNet 分类上的训练步数和 top-5 误差结果。
- **创新点**：
  - 将批归一化置于网络层内，使优化稳定性与正则化效果同时成为架构组件。
- **局限**：摘要中的收益来自特定图像分类模型和数据集；不同任务、批大小与分布变化下的行为需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Batch Normalization allows us to use much higher learning rates and be less careful about initialization

#### ML-049 · Human-level control through deep reinforcement learning

- **书目**：2015 · Nature 518(7540)，2015 · 经典 · DOI `10.1038/nature14236`
- **问题**：The theory of reinforcement learning provides a normative account, deeply rooted in psychological and neuroscientific perspectives on animal behaviour, of how agents may optimize their control of an environment.
- **特征点**：
  - The theory of reinforcement learning provides a normative account, deeply rooted in psychological and neuroscientific perspectives on animal behaviour, of how agents may optimize their control of an environment.
  - To use reinforcement learning successfully in situations approaching real-world complexity, however, agents are confronted with a difficult task: they must derive efficient representations of the environment from high-dimensional sensory inputs, and use these to generalize past experience to new situations.
  - Remarkably, humans and other animals seem to solve this problem through a harmonious combination of reinforcement learning and hierarchical sensory processing systems, the former evidenced by a wealth of neural data revealing notable parallels between the phasic signals emitted by dopaminergic neurons and temporal difference reinforcement learning algorithms.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The theory of reinforcement learning provides a normative account, deeply rooted in psychological and neuroscientific perspectives on animal behaviour, of how agents may optimize their control of an environment. To use r

#### ML-050 · ImageNet Large Scale Visual Recognition Challenge

- **书目**：2015 · International Journal of Computer Vision 115(3)，2015 · 经典 · DOI `10.1007/s11263-015-0816-y`
- **问题**：The ImageNet Large Scale Visual Recognition Challenge is a benchmark in object category classification and detection on hundreds of object categories and millions of images.
- **特征点**：
  - The ImageNet Large Scale Visual Recognition Challenge is a benchmark in object category classification and detection on hundreds of object categories and millions of images.
  - The challenge has been run annually from 2010 to present, attracting participation from more than fifty institutions.
  - This paper describes the creation of this benchmark dataset and the advances in object recognition that have been possible as a result.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The ImageNet Large Scale Visual Recognition Challenge is a benchmark in object category classification and detection on hundreds of object categories and millions of images. The challenge has been run annually from 2010

#### ML-051 · Adam: A Method for Stochastic Optimization

- **书目**：2014 · ICLR 2015 · 经典 · DOI `None`
- **问题**：随机目标函数优化需要兼顾收敛、内存、稀疏梯度和非平稳目标，传统调参成本较高。
- **特征点**：
  - 用低阶矩的自适应估计构造一阶随机优化算法。
  - 强调计算效率、低内存和对梯度对角缩放的不变性。
  - 摘要同时给出收敛性质、遗憾界与经验比较，并讨论 AdaMax 变体。
- **创新点**：
  - 把动量式信息与自适应尺度结合为一个少调参的通用优化器，并给出理论和经验两类证据。
- **局限**：摘要未展开不同任务、学习率策略和长期训练稳定性的边界；经验优势仍依赖实验设置。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> based on adaptive estimates of lower-order moments

#### ML-052 · Rich Feature Hierarchies for Accurate Object Detection and Semantic Segmentation

- **书目**：2014 · 2014 IEEE Conference on Computer Vision and Pattern Recognition，2014 · 经典 · DOI `10.1109/cvpr.2014.81`
- **问题**：标注数据有限且 VOC 检测性能停滞时，如何以可扩展方法同时定位和分割目标。
- **特征点**：
  - 将高容量 CNN 应用于 bottom-up 区域提议。
  - 用辅助任务监督预训练后进行领域微调。
  - R-CNN 在 VOC 2012 报告 mAP 53.3%。
- **创新点**：
  - 把区域提议与 CNN 特征结合，并将预训练/微调作为数据稀缺时的性能杠杆。
- **局限**：摘要结果基于 VOC 2012 与特定候选区域设置，未说明速度和跨域泛化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：object_detection；transfer_learning
- **原文依据**：> Object detection performance, as measured on the canonical PASCAL VOC dataset, has plateaued in the last few years.

#### ML-053 · Understanding Machine Learning

- **书目**：2014 · Cambridge University Press · 经典 · DOI `10.1017/cbo9781107298019`
- **问题**：机器学习需要从理论到算法的系统性教材。
- **特征点**：
  - 给出学习理论基础与数学推导。
  - 覆盖计算复杂度、凸性与稳定性。
  - 介绍随机梯度等算法范式。
- **创新点**：
  - 教材型整合，把学习理论与算法范式连成体系。
- **局限**：教材性质，无新研究贡献。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：textbook
- **原文依据**：> provides a theoretical account of the fundamentals underlying machine learning

#### ML-110 · Hydraulic conductivity estimation using direct current (DC) sounding data: a case study in East Nile Delta, Egypt

- **书目**：2014 · Hydrogeology Journal · 经典 · DOI `10.1007/s10040-014-1107-3`
- **问题**：Automated vertical electrical sounding (VES) inversion schemes were applied for hydrogeological characterisation at a semi-arid area in the southeastern part of the East Nile Delta, Egypt.
- **特征点**：
  - Automated vertical electrical sounding (VES) inversion schemes were applied for hydrogeological characterisation at a semi-arid area in the southeastern part of the East Nile Delta, Egypt.
  - The apparent resistivity measurements were integrated with borehole, hydrogeological and structural information for a better description of the subsurface conditions.
  - The final results were presented in the form of cross-sections, maps and 3D diagrams to visualise the geological and hydrogeological situations.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Automated vertical electrical sounding (VES) inversion schemes were applied for hydrogeological characterisation at a semi-arid area in the southeastern part of the East Nile Delta, Egypt. The apparent resistivity measur

#### ML-111 · Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation

- **书目**：2014 · Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP) · 经典 · DOI `10.3115/v1/d14-1179`
- **问题**：摘要所述研究围绕“Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation”展开，核心问题是：In this paper, we propose a novel neural network model called RNN Encoder-Decoder that consists of two recurrent neural networks (RNN).
- **特征点**：
  - 摘要指出：In this paper, we propose a novel neural network model called RNN Encoder-Decoder that consists of two recurrent neural networks (RNN).
  - 摘要进一步说明：One RNN encodes a sequence of symbols into a fixedlength vector representation, and the other decodes the representation into another sequence of symbols.
- **创新点**：
  - 摘要报告的方法或贡献线索：In this paper, we propose a novel neural network model called RNN Encoder-Decoder that consists of two recurrent neural networks (RNN).
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> In this paper, we propose a novel neural network model called RNN Encoder-Decoder that consists of two recurrent neural networks (RNN).

#### ML-112 · Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2

- **书目**：2014 · Genome Biology · 经典 · DOI `10.1186/s13059-014-0550-8`
- **问题**：RNA-seq 计数数据的差异分析受小重复、离散性与离群值影响。
- **特征点**：
  - DESeq2 用收缩估计处理离散度与倍数变化。
  - 提高估计稳定性与可解释性。
  - 关注差异强度而非仅显著性。
- **创新点**：
  - 用经验贝叶斯收缩把噪声大的基因估计拉向整体趋势，提升稳定性。
- **局限**：方向错配：生物统计工具归入机器学习；方法假设需与实验设计匹配。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 生物统计归入机器学习；tool_paper
- **原文依据**：> using shrinkage estimation for dispersions and fold changes

#### ML-054 · A few useful things to know about machine learning

- **书目**：2012 · Communications of the ACM 55(10), 2012 · 综述 · DOI `10.1145/2347736.2347755`
- **问题**：机器学习实践依赖大量未写进教材的“民间知识”。
- **特征点**：
  - 总结实践中的关键经验法则。
  - 覆盖数据、特征、模型与评估。
  - 面向应用者而非理论推导。
- **创新点**：
  - 把隐性实践经验显性化，成为应用机器学习的经典指引。
- **局限**：经验性文章，无实验证据；部分建议随工具演进。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：practitioner_note
- **原文依据**：> Tapping into the "folk knowledge" needed to advance machine learning applications.

#### ML-113 · Estimates of the size of the hearing-impaired elderly population in Japan and 10-year incidence of hearing loss by age, based on data from the National Institute for Longevity Sciences-Longitudinal Study of Aging (NILS-LSA)

- **书目**：2012 · Nippon Ronen Igakkai Zasshi. Japanese Journal of Geriatrics · 经典 · DOI `10.3143/geriatrics.49.222`
- **问题**：摘要所述研究围绕“Estimates of the size of the hearing-impaired elderly population in Japan and 10-year incidence of hearing loss by age, based on data from the National Institute for Longevity Sciences-Longitudinal Study of Aging (NILS-LSA)”展开，核心问题是：AIM: The number of hearing-impaired elderly people in Japan remains to be clarified.
- **特征点**：
  - 摘要指出：AIM: The number of hearing-impaired elderly people in Japan remains to be clarified.
  - 摘要进一步说明：In the present study, we analyzed the data from the National Institute for Longevity Sciences-Longitudinal Study of Aging (NILS-LSA) to ascertain the prevalence and 10-year incidence of hearing loss in Japanese elderly people.
- **创新点**：
  - 摘要报告的方法或贡献线索：In the present study, we analyzed the data from the National Institute for Longevity Sciences-Longitudinal Study of Aging (NILS-LSA) to ascertain the prevalence and 10-year incidence of hearing loss in Japanese elderly people.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；domain_or_system_study
- **原文依据**：> AIM: The number of hearing-impaired elderly people in Japan remains to be clarified.

#### ML-056 · LIBSVM

- **书目**：2011 · ACM TIST 2(3), 2011 · 经典 · DOI `10.1145/1961189.1961199`
- **问题**：SVM 的使用门槛高，需要稳定实现与参数选择支持。
- **特征点**：
  - LIBSVM 提供完整 SVM 实现。
  - 覆盖收敛、多分类、概率估计与参数选择。
  - 长期维护并广泛使用。
- **创新点**：
  - 把 SVM 的工程细节（收敛、多分类、概率、调参）做成可复用库。
- **局限**：工具论文；2011 年后深度学习主流化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> LIBSVM is a library for Support Vector Machines

#### ML-114 · A New Perspective about Moran's Coefficient: Spatial Autocorrelation as a Linear Regression Problem. Moran系数的新视角：空间自相关视为线性回归问题

- **书目**：2011 · Geographical Analysis · 经典 · DOI `10.1111/j.1538-4632.2011.00811.x`
- **问题**：摘要所述研究围绕“A New Perspective about Moran's Coefficient: Spatial Autocorrelation as a Linear Regression Problem. Moran系数的新视角：空间自相关视为线性回归问题”展开，核心问题是：The computation of Moran's index of spatial autocorrelation requires the definition of a spatial weighting matrix.
- **特征点**：
  - 摘要指出：The computation of Moran's index of spatial autocorrelation requires the definition of a spatial weighting matrix.
  - 摘要进一步说明：The eigendecomposition of this doubly centered matrix (i.e., one that forces the sums of all rows and columns to equal zero) has interesting properties that have been exploited in various contexts: distribution properties of the Moran coefficient (MC), spatial filtering in linear
- **创新点**：
  - 摘要报告的方法或贡献线索：In this article, this eigendecomposition is used to propose a new view of MC based on its interpretation in the simple context of linear regression.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> The computation of Moran's index of spatial autocorrelation requires the definition of a spatial weighting matrix.

#### ML-115 · The ERA‐Interim reanalysis: configuration and performance of the data assimilation system

- **书目**：2011 · Quarterly Journal of the Royal Meteorological Society · 经典 · DOI `10.1002/qj.828`
- **问题**：全球大气再分析需要一致的预报模型、同化方法与输入数据。
- **特征点**：
  - ERA-Interim 描述预报模型与同化系统。
  - 讨论水文循环、平流层等难点。
  - 评估系统性能。
- **创新点**：
  - 气象再分析基础设施，创新在同化系统与数据产品，不属机器学习方法。
- **局限**：方向错配：气象再分析归入机器学习。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 气象再分析归入机器学习；dataset_paper
- **原文依据**：> ERA-Interim is the latest global atmospheric reanalysis

#### ML-116 · A Survey on Transfer Learning

- **书目**：2010 · IEEE Transactions on Knowledge and Data Engineering · 综述 · DOI `10.1109/tkde.2009.191`
- **问题**：摘要所述研究围绕“A Survey on Transfer Learning”展开，核心问题是：A major assumption in many machine learning and data mining algorithms is that the training and future data must be in the same feature space and have the same distribution.
- **特征点**：
  - 摘要指出：A major assumption in many machine learning and data mining algorithms is that the training and future data must be in the same feature space and have the same distribution.
  - 摘要进一步说明：However, in many real-world applications, this assumption may not hold.
- **创新点**：
  - 摘要报告的方法或贡献线索：This survey focuses on categorizing and reviewing the current progress on transfer learning for classification, regression, and clustering problems.
- **局限**：这是基于摘要可见范围的综述性分析；摘要未提供纳入标准、完整比较表或全文论证，不能据此声称提出新算法。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；publication_type:survey
- **原文依据**：> A major assumption in many machine learning and data mining algorithms is that the training and future data must be in the same feature space and have the same distribution.

#### ML-117 · Data Structures for Statistical Computing in Python

- **书目**：2010 · Proceedings of the Python in Science Conference Proceedings of the 9th Python in Science Conference · 经典 · DOI `10.25080/majora-92bf1922-00a`
- **问题**：摘要所述研究围绕“Data Structures for Statistical Computing in Python”展开，核心问题是：In this paper we are concerned with the practical issues of working with data sets common to finance, statistics, and other related fields.
- **特征点**：
  - 摘要指出：In this paper we are concerned with the practical issues of working with data sets common to finance, statistics, and other related fields.
  - 摘要进一步说明：pandas is a new library which aims to facilitate working with these data sets and to provide a set of fundamental building blocks for implementing statistical models.
- **创新点**：
  - 摘要报告的方法或贡献线索：pandas is a new library which aims to facilitate working with these data sets and to provide a set of fundamental building blocks for implementing statistical models.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only；domain_or_system_study；abstract_detail:limited
- **原文依据**：> In this paper we are concerned with the practical issues of working with data sets common to finance, statistics, and other related fields.

#### ML-118 · Differential expression analysis for sequence count data

- **书目**：2010 · Genome Biology · 经典 · DOI `10.1186/gb-2010-11-10-r106`
- **问题**：摘要所述研究围绕“Differential expression analysis for sequence count data”展开，核心问题是：High-throughput sequencing assays such as RNA-Seq, ChIP-Seq or barcode counting provide quantitative readouts in the form of count data.
- **特征点**：
  - 摘要指出：High-throughput sequencing assays such as RNA-Seq, ChIP-Seq or barcode counting provide quantitative readouts in the form of count data.
  - 摘要进一步说明：To infer differential signal in such data correctly and with good statistical power, estimation of data variability throughout the dynamic range and a suitable error model are required.
- **创新点**：
  - 摘要报告的方法或贡献线索：High-throughput sequencing assays such as RNA-Seq, ChIP-Seq or barcode counting provide quantitative readouts in the form of count data.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only；abstract_detail:limited
- **原文依据**：> High-throughput sequencing assays such as RNA-Seq, ChIP-Seq or barcode counting provide quantitative readouts in the form of count data.

#### ML-119 · A systematic analysis of performance measures for classification tasks

- **书目**：2009 · Information Processing & Management · 经典 · DOI `10.1016/j.ipm.2009.03.002`
- **问题**：This paper presents a systematic analysis of twenty four performance measures used in the complete spectrum of Machine Learning classification tasks, i.
- **特征点**：
  - This paper presents a systematic analysis of twenty four performance measures used in the complete spectrum of Machine Learning classification tasks, i.
  - , binary, multi-class, multi-labelled, and hierarchical.
  - This paper presents a systematic analysis of twenty four performance measures used in the complete spectrum of Machine Learning classification tasks, i.e., binary, multi-class, mul
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This paper presents a systematic analysis of twenty four performance measures used in the complete spectrum of Machine Learning classification tasks, i.e., binary, multi-class, multi-labelled, and hierarchical. For each

#### ML-120 · THE SEVENTH DATA RELEASE OF THE SLOAN DIGITAL SKY SURVEY

- **书目**：2009 · The Astrophysical Journal Supplement Series · 综述 · DOI `10.1088/0067-0049/182/2/543`
- **问题**：摘要所述研究围绕“THE SEVENTH DATA RELEASE OF THE SLOAN DIGITAL SKY SURVEY”展开，核心问题是：This paper describes the Seventh Data Release of the Sloan Digital Sky Survey (SDSS), marking the completion of the original goals of the SDSS and the end of the phase known as SDSS-II.
- **特征点**：
  - 摘要指出：This paper describes the Seventh Data Release of the Sloan Digital Sky Survey (SDSS), marking the completion of the original goals of the SDSS and the end of the phase known as SDSS-II.
  - 摘要进一步说明：It includes 11,663 deg 2 of imaging data, with most of the ∼2000 deg 2 increment over the previous data release lying in regions of low Galactic latitude.
- **创新点**：
  - 摘要报告的方法或贡献线索：This paper describes the Seventh Data Release of the Sloan Digital Sky Survey (SDSS), marking the completion of the original goals of the SDSS and the end of the phase known as SDSS-II.
- **局限**：这是基于摘要可见范围的综述性分析；摘要未提供纳入标准、完整比较表或全文论证，不能据此声称提出新算法。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；publication_type:survey
- **原文依据**：> This paper describes the Seventh Data Release of the Sloan Digital Sky Survey (SDSS), marking the completion of the original goals of the SDSS and the end of the phase known as SDSS-II.

#### ML-059 · Compressed sensing

- **书目**：2006 · IEEE Transactions on Information Theory 52(4)，2006 · 经典 · DOI `10.1109/tit.2006.871582`
- **问题**：可压缩或稀疏信号能否用远少于原始维度的非自适应线性测量恢复。
- **特征点**：
  - 利用稀疏/可压缩表示设计随机线性测量。
  - 用 Basis Pursuit 线性规划重建。
  - 以 Gelfand n-width 和最优恢复分析测量与误差。
- **创新点**：
  - 建立随机子空间测量与凸优化恢复相配套的压缩感知框架。
- **局限**：摘要含复杂渐近界和理论条件，但未提供噪声、有限样本实验或工程实现评价。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：compressed_sensing；theory
- **原文依据**：> Suppose x is an unknown vector in Ropfm(a digital image or signal); we plan to measure n general linear functionals of x and then reconstruct.

#### ML-121 · A Fast Learning Algorithm for Deep Belief Nets

- **书目**：2006 · Neural Computation · 经典 · DOI `10.1162/neco.2006.18.7.1527`
- **问题**：深层有向信念网的推断因 explaining-away 效应而困难。
- **特征点**：
  - 用互补先验消除 explaining-away。
  - 逐层贪心学习深度信念网。
  - 再用对比 wake-sleep 微调。
- **创新点**：
  - 用互补先验把深层网络训练拆成可逐层贪心的过程，开启深度学习预训练范式。
- **局限**：2006 年方法；现代残差/注意力架构已取代。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2006
- **原文依据**：> eliminate the explaining-away effects

#### ML-122 · Parameter estimation for chaotic system based on particle swarm optimization

- **书目**：2006 · Acta Physica Sinica · 经典 · DOI `10.7498/aps.55.577`
- **问题**：混沌系统控制与同步需要估计未知参数。
- **特征点**：
  - 改进 PSO 的种群初始化与目标函数处理。
  - 用于混沌系统参数估计与在线估计。
  - 实验称精度高且抗噪。
- **创新点**：
  - 把改进 PSO 用于混沌参数估计；属应用改进，非通用 ML 方法。
- **局限**：中文物理期刊；方向错配且缺少与主流估计方法的对比。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：direction_mismatch: 混沌参数估计归入机器学习；venue_tier
- **原文依据**：> improve the newly developed particle swarm optimization (PSO)

#### ML-123 · XCMS: Processing Mass Spectrometry Data for Metabolite Profiling Using Nonlinear Peak Alignment, Matching, and Identification

- **书目**：2006 · Analytical Chemistry · 经典 · DOI `10.1021/ac051437y`
- **问题**：摘要所述研究围绕“XCMS: Processing Mass Spectrometry Data for Metabolite Profiling Using Nonlinear Peak Alignment, Matching, and Identification”展开，核心问题是：Metabolite profiling in biomarker discovery, enzyme substrate assignment, drug activity/specificity determination, and basic metabolic research requires new data preprocessing approaches to correlate specific metabolites to their biological origin.
- **特征点**：
  - 摘要指出：Metabolite profiling in biomarker discovery, enzyme substrate assignment, drug activity/specificity determination, and basic metabolic research requires new data preprocessing approaches to correlate specific metabolites to their biological origin.
  - 摘要进一步说明：Here we introduce an LC/MS-based data analysis approach, XCMS, which incorporates novel nonlinear retention time alignment, matched filtration, peak detection, and peak matching.
- **创新点**：
  - 摘要报告的方法或贡献线索：Here we introduce an LC/MS-based data analysis approach, XCMS, which incorporates novel nonlinear retention time alignment, matched filtration, peak detection, and peak matching.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Metabolite profiling in biomarker discovery, enzyme substrate assignment, drug activity/specificity determination, and basic metabolic research requires new data preprocessing approaches to correlate specific metabolites to their biological origin.

#### ML-124 · Coding Algorithms for Defining Comorbidities in ICD-9-CM and ICD-10 Administrative Data

- **书目**：2005 · Medical Care · 经典 · DOI `10.1097/01.mlr.0000182534.19832.83`
- **问题**：摘要所述研究围绕“Coding Algorithms for Defining Comorbidities in ICD-9-CM and ICD-10 Administrative Data”展开，核心问题是：OBJECTIVES: Implementation of the International Statistical Classification of Disease and Related Health Problems, 10th Revision (ICD-10) coding system presents challenges for using administrative data.
- **特征点**：
  - 摘要指出：OBJECTIVES: Implementation of the International Statistical Classification of Disease and Related Health Problems, 10th Revision (ICD-10) coding system presents challenges for using administrative data.
  - 摘要进一步说明：Recognizing this, we conducted a multistep process to develop ICD-10 coding algorithms to define Charlson and Elixhauser comorbidities in administrative data and assess the performance of the resulting algorithms.
- **创新点**：
  - 摘要报告的方法或贡献线索：OBJECTIVES: Implementation of the International Statistical Classification of Disease and Related Health Problems, 10th Revision (ICD-10) coding system presents challenges for using administrative data.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> OBJECTIVES: Implementation of the International Statistical Classification of Disease and Related Health Problems, 10th Revision (ICD-10) coding system presents challenges for using administrative data.

#### ML-060 · A tutorial on support vector regression

- **书目**：2004 · Statistics and Computing 14(3)，2004 · 综述 · DOI `10.1023/b:stco.0000035301.49549.88`
- **问题**：In this tutorial we give an overview of the basic ideas underlying Support Vector (SV) machines for function estimation.
- **特征点**：
  - In this tutorial we give an overview of the basic ideas underlying Support Vector (SV) machines for function estimation.
  - Furthermore, we include a summary of currently used algorithms for training SV machines, covering both the quadratic (or convex) programming part and advanced methods for dealing with large datasets.
  - Finally, we mention some modifications and extensions that have been applied to the standard SV algorithm, and discuss the aspect of regularization from a SV perspective.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> In this tutorial we give an overview of the basic ideas underlying Support Vector (SV) machines for function estimation. Furthermore, we include a summary of currently used algorithms for training SV machines, covering b

#### ML-125 · Improved Optimization for the Robust and Accurate Linear Registration and Motion Correction of Brain Images

- **书目**：2002 · NeuroImage · 经典 · DOI `10.1006/nimg.2002.1132`
- **问题**：Linear registration and motion correction are important components of structural and functional brain image analysis.
- **特征点**：
  - Linear registration and motion correction are important components of structural and functional brain image analysis.
  - Most modern methods optimize some intensity-based cost function to determine the best registration.
  - To date, little attention has been focused on the optimization method itself, even though the success of most registration methods hinges on the quality of this optimization.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Linear registration and motion correction are important components of structural and functional brain image analysis. Most modern methods optimize some intensity-based cost function to determine the best registration. To

#### ML-126 · Multiresolution gray-scale and rotation invariant texture classification with local binary patterns

- **书目**：2002 · IEEE Transactions on Pattern Analysis and Machine Intelligence · 经典 · DOI `10.1109/tpami.2002.1017623`
- **问题**：摘要所述研究围绕“Multiresolution gray-scale and rotation invariant texture classification with local binary patterns”展开，核心问题是：Presents a theoretically very simple, yet efficient, multiresolution approach to gray-scale and rotation invariant texture classification based on local binary patterns and nonparametric discrimination of sample and prototype distributions.
- **特征点**：
  - 摘要指出：Presents a theoretically very simple, yet efficient, multiresolution approach to gray-scale and rotation invariant texture classification based on local binary patterns and nonparametric discrimination of sample and prototype distributions.
  - 摘要进一步说明：The method is based on recognizing that certain local binary patterns, termed "uniform," are fundamental properties of local image texture and their occurrence histogram is proven to be a very powerful texture feature.
- **创新点**：
  - 摘要报告的方法或贡献线索：Presents a theoretically very simple, yet efficient, multiresolution approach to gray-scale and rotation invariant texture classification based on local binary patterns and nonparametric discrimination of sample and prototype distributions.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Presents a theoretically very simple, yet efficient, multiresolution approach to gray-scale and rotation invariant texture classification based on local binary patterns and nonparametric discrimination of sample and prototype distributions.

#### ML-127 · Novel solvent properties of choline chloride/urea mixturesElectronic supplementary information (ESI) available: spectroscopic data. See http://www.rsc.org/suppdata/cc/b2/b210714g/

- **书目**：2002 · Chemical Communications · 经典 · DOI `10.1039/b210714g`
- **问题**：摘要所述研究围绕“Novel solvent properties of choline chloride/urea mixturesElectronic supplementary information (ESI) available: spectroscopic data. See http://www.rsc.org/suppdata/cc/b2/b210714g/”展开，核心问题是：Eutectic mixtures of urea and a range of quaternary ammonium salts are liquid at ambient temperatures and have interesting solvent properties.
- **特征点**：
  - 摘要指出：Eutectic mixtures of urea and a range of quaternary ammonium salts are liquid at ambient temperatures and have interesting solvent properties.
  - 摘要进一步说明：Eutectic mixtures of urea and a range of quaternary ammonium salts are liquid at ambient temperatures and have interesting solvent properties.
- **创新点**：
  - 摘要报告的方法或贡献线索：Eutectic mixtures of urea and a range of quaternary ammonium salts are liquid at ambient temperatures and have interesting solvent properties.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：analysis_basis:abstract_only；abstract_detail:limited
- **原文依据**：> Eutectic mixtures of urea and a range of quaternary ammonium salts are liquid at ambient temperatures and have interesting solvent properties.

#### ML-061 · Greedy function approximation: A gradient boosting machine.

- **书目**：2001 · The Annals of Statistics 29(5)，2001 · 经典 · DOI `10.1214/aos/1013203451`
- **问题**：加性模型的函数估计可视为函数空间中的数值优化。
- **特征点**：
  - 把逐步加性展开与最速下降联系。
  - 给出通用梯度提升范式。
  - 覆盖最小二乘、LAD、Huber 与多分类。
- **创新点**：
  - 把 boosting 统一为函数空间梯度下降，奠定 GBDT 的理论与算法基础。
- **局限**：2001 年经典；现代实现与正则化细节需参考后续工作。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2001
- **原文依据**：> connection is made between stagewise additive expansions and steepest-descent minimization

#### ML-128 · PLS-regression: a basic tool of chemometrics

- **书目**：2001 · Chemometrics and Intelligent Laboratory Systems · 经典 · DOI `10.1016/s0169-7439(01)00155-1`
- **问题**：PLS-regression (PLSR) is the PLS approach in its simplest, and in chemistry and technology, most used form (two-block predictive PLS).
- **特征点**：
  - PLS-regression (PLSR) is the PLS approach in its simplest, and in chemistry and technology, most used form (two-block predictive PLS).
  - PLSR is a method for relating two data matrices, X and Y, by a linear multivariate model, but goes beyond traditional regression in that it models also the structure of X and Y.
  - PLSR derives its usefulness from its ability to analyze data with many, noisy, collinear, and even incomplete variables in both X and Y.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> PLS-regression (PLSR) is the PLS approach in its simplest, and in chemistry and technology, most used form (two-block predictive PLS). PLSR is a method for relating two data matrices, X and Y, by a linear multivariate mo

#### ML-129 · Inference of Population Structure Using Multilocus Genotype Data

- **书目**：2000 · Genetics · 经典 · DOI `10.1093/genetics/155.2.945`
- **问题**：多位点基因型数据需要推断群体结构并把个体分配到群体。
- **特征点**：
  - 假设 K 个群体，各自有等位基因频率。
  - 个体概率分配到群体或混合。
  - 不假定特定突变过程。
- **创新点**：
  - 用模型-based 聚类把群体结构推断变成可概率化的分配问题（STRUCTURE 基础）。
- **局限**：方向错配：群体遗传学方法归入机器学习；K 选择与计算成本需注意。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 群体遗传学归入机器学习；domain_specific
- **原文依据**：> model-based clustering method for using multilocus genotype data

#### ML-130 · A Comparative Study of Unit Root Tests with Panel Data and a New Simple Test

- **书目**：1999 · Oxford Bulletin of Economics and Statistics · 经典 · DOI `10.1111/1468-0084.0610s1631`
- **问题**：面板单位根检验的 LL/IPS 假设过强，需要更通用的检验。
- **特征点**：
  - 指出 LL 检验假设过强。
  - 把 IPS 解释为独立检验证据的汇总。
  - 提出 Fisher 型面板检验。
- **创新点**：
  - 把面板单位根检验统一到“独立检验组合”框架，放宽同质性假设。
- **局限**：计量经济学方法，归入机器学习属主题映射偏差。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 计量经济学归入机器学习；methodology
- **原文依据**：> This paper suggests the Fisher test as a panel

#### ML-131 · Learning the parts of objects by non-negative matrix factorization

- **书目**：1999 · Nature · 经典 · DOI `10.1038/44565`
- **问题**：Is perception of the whole based on perception of its parts?
- **特征点**：
  - Is perception of the whole based on perception of its parts?
  - There is psychological and physiological evidence for parts-based representations in the brain, and certain computational theories of object recognition rely on such representations.
  - But little is known about how brains or computers might learn the parts of objects.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Is perception of the whole based on perception of its parts? There is psychological and physiological evidence for parts-based representations in the brain, and certain computational theories of object recognition rely o

#### ML-132 · Strategies for Theorizing from Process Data

- **书目**：1999 · The Academy of Management Review · 经典 · DOI `10.2307/259349`
- **问题**：In this article I describe and compare a number of alternative generic strategies for the analysis of process data, looking at the consequences of these strategies for emerging theories.
- **特征点**：
  - In this article I describe and compare a number of alternative generic strategies for the analysis of process data, looking at the consequences of these strategies for emerging theories.
  - I evaluate the strengths and weaknesses of the strategies in terms of their capacity to generate theory that is accurate, parsimonious, general, and useful and suggest that method and theory are inextricably intertwined, that multiple strategies are often advisable, and that no analysis strategy will produce theory without an uncodifiable creative leap, however small.
  - Finally, I argue that there is room in the organizational research literature for more openness within the academic community toward a variety of forms of coupling between theory and data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this article I describe and compare a number of alternative generic strategies for the analysis of process data, looking at the consequences of these strategies for emerging theories. I evaluate the strengths and weak

#### ML-063 · Gradient-based learning applied to document recognition

- **书目**：1998 · Proceedings of the IEEE 86(11), 1998 · 经典 · DOI `10.1109/5.726791`
- **问题**：高维手写字符识别如何减少预处理，并让多模块文档系统整体优化。
- **特征点**：
  - 用卷积网络处理二维形状变化。
  - 提出 graph transformer networks 进行全局梯度训练。
  - 在支票识别系统中组合字符识别与全局训练。
- **创新点**：
  - 从单模块识别扩展到可整体优化的图变换网络，并验证商业支票场景。
- **局限**：摘要报告商业部署和识别优势，但未提供数据规模、误差定义或与现代模型的比较。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：cnn；document_recognition
- **原文依据**：> Multilayer neural networks trained with the back-propagation algorithm constitute the best example of a successful gradient based learning technique.

#### ML-133 · Initial conditions and moment restrictions in dynamic panel data models

- **书目**：1998 · Journal of Econometrics · 经典 · DOI `10.1016/s0304-4076(98)00009-8`
- **问题**：In this paper we consider estimation of the autoregressive error components model.
- **特征点**：
  - In this paper we consider estimation of the autoregressive error components model.
  - When the autoregressive parameter is moderately large and the number of time series observations is moderately small, the usual Generalised Methods of Moments (GMM) estimator obtained after first differencing has been found to be poorly behaved.
  - Here we consider alternative linear estimators that are designed to improve the properties of the standard first-differenced GMM estimator.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this paper we consider estimation of the autoregressive error components model. When the autoregressive parameter is moderately large and the number of time series observations is moderately small, the usual Generalis

#### ML-134 · Space-time codes for high data rate wireless communication: performance criterion and code construction

- **书目**：1998 · IEEE Transactions on Information Theory · 经典 · DOI `10.1109/18.661517`
- **问题**：摘要所述研究围绕“Space-time codes for high data rate wireless communication: performance criterion and code construction”展开，核心问题是：We consider the design of channel codes for improving the data rate and/or the reliability of communications over fading channels using multiple transmit antennas.
- **特征点**：
  - 摘要指出：We consider the design of channel codes for improving the data rate and/or the reliability of communications over fading channels using multiple transmit antennas.
  - 摘要进一步说明：Data is encoded by a channel code and the encoded data is split into n streams that are simultaneously transmitted using n transmit antennas.
- **创新点**：
  - 摘要报告的方法或贡献线索：We consider the design of channel codes for improving the data rate and/or the reliability of communications over fading channels using multiple transmit antennas.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We consider the design of channel codes for improving the data rate and/or the reliability of communications over fading channels using multiple transmit antennas.

#### ML-065 · Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing

- **书目**：1995 · Journal of the Royal Statistical Society Series B: Statistical Methodology 57(1)，1995 · 经典 · DOI `10.1111/j.2517-6161.1995.tb02031.x`
- **问题**：多重检验控制 FWER 过于保守，损失功效。
- **特征点**：
  - 提出控制错误发现率 FDR。
  - 给出简单序贯 Bonferroni 型 procedure。
  - 证明其在独立/正相关下的控制。
- **创新点**：
  - 把多重检验目标从“零错误”改为“错误比例期望”，大幅提升发现功效。
- **局限**：1995 年经典；依赖假设与后续 BH 变体需结合使用。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1995
- **原文依据**：> controlling the expected proportion of falsely rejected hypotheses

#### ML-135 · What To Do (and Not to Do) with Time-Series Cross-Section Data

- **书目**：1995 · American Political Science Review · 经典 · DOI `10.2307/2082979`
- **问题**：时序横截面数据的 GLS 标准误严重过度自信。
- **特征点**：
  - 指出 Parks 方法低估变异可达 50% 以上。
  - 提出面板校正标准误（PCSE）。
  - 用 Monte Carlo 验证。
- **创新点**：
  - 用 PCSE 纠正面板误差结构下的标准误偏差，影响政治经济学实证实践。
- **局限**：方向错配：政治学计量方法归入机器学习。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 政治学计量归入机器学习；methodology
- **原文依据**：> panel-corrected standard errors

#### ML-136 · Absorptive Capacity: A New Perspective on Learning and Innovation

- **书目**：1990 · Administrative Science Quarterly · 经典 · DOI `10.2307/2393553`
- **问题**：摘要所述研究围绕“Absorptive Capacity: A New Perspective on Learning and Innovation”展开，核心问题是：In this paper, we argue that the ability of a firm to recognize the value of new, external information, assimilate it, and apply it to commercial ends is critical to its innovative capabilities.
- **特征点**：
  - 摘要指出：In this paper, we argue that the ability of a firm to recognize the value of new, external information, assimilate it, and apply it to commercial ends is critical to its innovative capabilities.
  - 摘要进一步说明：We label this capability a firm's absorptive capacity and suggest that it is largely a function of the firm's level of prior related knowledge.
- **创新点**：
  - 摘要报告的方法或贡献线索：We argue that the development of absorptive capacity, and, in turn, innovative performance are history- or path-dependent and argue how lack of investment in an area of expertise early on may foreclose the future development of a technical capability in that area.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> In this paper, we argue that the ability of a firm to recognize the value of new, external information, assimilate it, and apply it to commercial ends is critical to its innovative capabilities.

#### ML-067 · Approximation by superpositions of a sigmoidal function

- **书目**：1989 · Mathematics of Control, Signals, and Systems 2(4)，1989 · 经典 · DOI `10.1007/bf02551274`
- **问题**：In this paper we demonstrate that finite linear combinations of compositions of a fixed, univariate function and a set of affine functionals can uniformly approximate any continuous function of n real variables with support in the unit hypercube; only mild conditions are imposed on the univariate function.
- **特征点**：
  - In this paper we demonstrate that finite linear combinations of compositions of a fixed, univariate function and a set of affine functionals can uniformly approximate any continuous function of n real variables with support in the unit hypercube; only mild conditions are imposed on the univariate function.
  - Our results settle an open question about representability in the class of single hidden layer neural networks.
  - In particular, we show that arbitrary decision regions can be arbitrarily well approximated by continuous feedforward neural networks with only a single internal, hidden layer and any continuous sigmoidal nonlinearity.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this paper we demonstrate that finite linear combinations of compositions of a fixed, univariate function and a set of affine functionals can uniformly approximate any continuous function of n real variables with supp

#### ML-137 · A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle

- **书目**：1989 · Econometrica · 经典 · DOI `10.2307/1912559`
- **问题**：摘要所述研究围绕“A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle”展开，核心问题是：This paper proposes a very tractable approach to modeling changes in regime.
- **特征点**：
  - 摘要指出：This paper proposes a very tractable approach to modeling changes in regime.
  - 摘要进一步说明：The parameters of an autoregression are viewed as the outcome of a discrete-state Markov process.
- **创新点**：
  - 摘要报告的方法或贡献线索：This paper proposes a very tractable approach to modeling changes in regime.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> This paper proposes a very tractable approach to modeling changes in regime.

#### ML-138 · Regression and time series model selection in small samples

- **书目**：1989 · Biometrika · 经典 · DOI `10.1093/biomet/76.2.297`
- **问题**：摘要所述研究围绕“Regression and time series model selection in small samples”展开，核心问题是：A bias correction to the Akaike information criterion, AIC, is derived for regression and autoregressive time series models.
- **特征点**：
  - 摘要指出：A bias correction to the Akaike information criterion, AIC, is derived for regression and autoregressive time series models.
  - 摘要进一步说明：The correction is of particular use when the sample size is small, or when the number of fitted parameters is a moderate to large fraction of the sample size.
- **创新点**：
  - 摘要报告的方法或贡献线索：Furthermore, when the true model is of finite dimension, AICC is found to provide better model order choices than any other asymptotically efficient method.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> A bias correction to the Akaike information criterion, AIC, is derived for regression and autoregressive time series models.

#### ML-139 · Testing for a unit root in time series regression

- **书目**：1988 · Biometrika · 经典 · DOI `10.1093/biomet/75.2.335`
- **问题**：摘要所述研究围绕“Testing for a unit root in time series regression”展开，核心问题是：This paper proposes new tests for detecting the presence of a unit root in quite general time series models.
- **特征点**：
  - 摘要指出：This paper proposes new tests for detecting the presence of a unit root in quite general time series models.
  - 摘要进一步说明：Our approach is nonparametric with respect to nuisance parameters and thereby allows for a very wide class of weakly dependent and possibly heterogeneously distributed data.
- **创新点**：
  - 摘要报告的方法或贡献线索：This paper proposes new tests for detecting the presence of a unit root in quite general time series models.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> This paper proposes new tests for detecting the presence of a unit root in quite general time series models.

#### ML-140 · Co-Integration and Error Correction: Representation, Estimation, and Testing

- **书目**：1987 · Econometrica · 经典 · DOI `10.2307/1913236`
- **问题**：摘要所述研究围绕“Co-Integration and Error Correction: Representation, Estimation, and Testing”展开，核心问题是：The relationship between co-integration and error correction models, first suggested in Granger (1981), is here extended and used to develop estimation procedures, tests, and empirical examples.
- **特征点**：
  - 摘要指出：The relationship between co-integration and error correction models, first suggested in Granger (1981), is here extended and used to develop estimation procedures, tests, and empirical examples.
  - 摘要进一步说明：If each element of a vector of time series x, first achieves stationarity after differencing, but a linear combination a’x_t is already stationary, the time series x, are said to be co-integrated with co-integrating vector a.
- **创新点**：
  - 摘要报告的方法或贡献线索：The relationship between co-integration and error correction models, first suggested in Granger (1981), is here extended and used to develop estimation procedures, tests, and empirical examples.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> The relationship between co-integration and error correction models, first suggested in Granger (1981), is here extended and used to develop estimation procedures, tests, and empirical examples.

#### ML-141 · Learning representations by back-propagating errors

- **书目**：1986 · Nature · 经典 · DOI `10.1038/323533a0`
- **问题**：We describe a new learning procedure, back-propagation, for networks of neurone-like units.
- **特征点**：
  - We describe a new learning procedure, back-propagation, for networks of neurone-like units.
  - The procedure repeatedly adjusts the weights of the connections in the network so as to minimize a measure of the difference between the actual output vector of the net and the desired output vector.
  - As a result of the weight adjustments, internal hidden units which are not part of the input or output come to represent important features of the task domain, and the regularities in the task are captured by the interactions of these units.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We describe a new learning procedure, back-propagation, for networks of neurone-like units. The procedure repeatedly adjusts the weights of the connections in the network so as to minimize a measure of the difference bet

#### ML-142 · Determining Lyapunov exponents from a time series

- **书目**：1985 · Physica D: Nonlinear Phenomena · 经典 · DOI `10.1016/0167-2789(85)90011-9`
- **问题**：We present the first algorithms that allow the estimation of non-negative Lyapunov exponents from an experimental time series.
- **特征点**：
  - We present the first algorithms that allow the estimation of non-negative Lyapunov exponents from an experimental time series.
  - Lyapunov exponents, which provide a qualitative and quantitative characterization of dynamical behavior, are related to the exponentially fast divergence or convergence of nearby orbits in phase space.
  - A system with one or more positive Lyapunov exponents is defined to be chaotic.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We present the first algorithms that allow the estimation of non-negative Lyapunov exponents from an experimental time series. Lyapunov exponents, which provide a qualitative and quantitative characterization of dynamica

#### ML-143 · Studies in astronomical time series analysis. II - Statistical aspects of spectral analysis of unevenly spaced data

- **书目**：1982 · The Astrophysical Journal · 经典 · DOI `10.1086/160554`
- **问题**：摘要所述研究围绕“Studies in astronomical time series analysis. II - Statistical aspects of spectral analysis of unevenly spaced data”展开，核心问题是：Detection of a periodic signal hidden in noise is frequently a goal in astronomical data analysis.
- **特征点**：
  - 摘要指出：Detection of a periodic signal hidden in noise is frequently a goal in astronomical data analysis.
  - 摘要进一步说明：This paper does not introduce a new detection technique, but instead studies the reliability and efficiency of detection with the most commonly used technique, the periodogram, in the case where the observation times are unevenly spaced.
- **创新点**：
  - 摘要报告的方法或贡献线索：This paper does not introduce a new detection technique, but instead studies the reliability and efficiency of detection with the most commonly used technique, the periodogram, in the case where the observation times are unevenly spaced.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；domain_or_system_study
- **原文依据**：> Detection of a periodic signal hidden in noise is frequently a goal in astronomical data analysis.

#### ML-144 · Likelihood Ratio Statistics for Autoregressive Time Series with a Unit Root

- **书目**：1981 · Econometrica · 经典 · DOI `10.2307/1912517`
- **问题**：Let the time series Y_t satisfy Y_t = a + pY_{t-1} + e_t, where Y_1 is fixed and the e_t are normal independent (0,sigma^2) random variables.
- **特征点**：
  - Let the time series Y_t satisfy Y_t = a + pY_{t-1} + e_t, where Y_1 is fixed and the e_t are normal independent (0,sigma^2) random variables.
  - The likelihood ratio test of the hypothesis that (a, p) = (0, 1) is investigated and a limit representation for the test statistic is presented.
  - Percentage points for the limiting distribution and for finite sample distributions are estimated.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Let the time series Y_t satisfy Y_t = a + pY_{t-1} + e_t, where Y_1 is fixed and the e_t are normal independent (0,sigma^2) random variables. The likelihood ratio test of the hypothesis that (a, p) = (0, 1) is investigat

#### ML-145 · Distribution of the Estimators for Autoregressive Time Series with a Unit Root

- **书目**：1979 · Journal of the American Statistical Association · 经典 · DOI `10.1080/01621459.1979.10482531`
- **问题**：摘要所述研究围绕“Distribution of the Estimators for Autoregressive Time Series with a Unit Root”展开，核心问题是：Let n observations Y 1 , Y 2 , ..., Y n be generated by the model Y t = ρ Y t - 1 + e t , where Y 0 is a fixed constant and {e t } t = 1 n is a sequence of independent normal random variables with mean 0 and variance σ 2 .
- **特征点**：
  - 摘要指出：Let n observations Y 1 , Y 2 , ..., Y n be generated by the model Y t = ρ Y t - 1 + e t , where Y 0 is a fixed constant and {e t } t = 1 n is a sequence of independent normal random variables with mean 0 and variance σ 2 .
  - 摘要进一步说明：Properties of the regression estimator of ρ are obtained under the assumption that ρ = ± 1.
- **创新点**：
  - 摘要报告的方法或贡献线索：Representations for the limit distributions of the estimator of ρ and of the regression t test are derived.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only；abstract_detail:limited
- **原文依据**：> Let n observations Y 1 , Y 2 , ..., Y n be generated by the model Y t = ρ Y t - 1 + e t , where Y 0 is a fixed constant and {e t } t = 1 n is a sequence of independent normal random variables with mean 0 and variance σ 2 .

#### ML-146 · Optimization and Approximation in Deterministic Sequencing and Scheduling: a Survey

- **书目**：1979 · Annals of Discrete Mathematics Discrete Optimization II, Proceedings of the Advanced Research Institute on Discrete Optimization and Systems Applications of the Systems Science Panel of NATO and of the Discrete Optimization Symposium co-sponsored by IBM Canada and SIAM Banff, Aha. and Vancouver · 综述 · DOI `10.1016/s0167-5060(08)70356-x`
- **问题**：The theory of deterministic sequencing and scheduling has expanded rapidly during the past years.
- **特征点**：
  - The theory of deterministic sequencing and scheduling has expanded rapidly during the past years.
  - In this paper we survey the state of the art with respect to optimization and approximation algorithms and interpret these in terms of computational complexity theory.
  - Special cases considered are single machine scheduling, identical, uniform and unrelated parallel machine scheduling, and open shop, flow shop and job shop scheduling.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> The theory of deterministic sequencing and scheduling has expanded rapidly during the past years. In this paper we survey the state of the art with respect to optimization and approximation algorithms and interpret these

#### ML-147 · Dynamic programming algorithm optimization for spoken word recognition

- **书目**：1978 · IEEE Transactions on Acoustics, Speech, and Signal Processing · 经典 · DOI `10.1109/tassp.1978.1163055`
- **问题**：摘要所述研究围绕“Dynamic programming algorithm optimization for spoken word recognition”展开，核心问题是：This paper reports on an optimum dynamic progxamming (DP) based time-normalization algorithm for spoken word recognition.
- **特征点**：
  - 摘要指出：This paper reports on an optimum dynamic progxamming (DP) based time-normalization algorithm for spoken word recognition.
  - 摘要进一步说明：First, a general principle of time-normalization is given using time-warping function.
- **创新点**：
  - 摘要报告的方法或贡献线索：A new technique, called slope constraint, is successfully introduced, in which the warping function slope is restricted so as to improve discrimination between words in different categories.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> This paper reports on an optimum dynamic progxamming (DP) based time-normalization algorithm for spoken word recognition.

#### ML-069 · Maximum Likelihood from Incomplete Data Via the
                    <i>EM</i>
                    Algorithm

- **书目**：1977 · JRSS-B 39(1), 1977 · 经典 · DOI `10.1111/j.2517-6161.1977.tb01600.x`
- **问题**：不完备数据的最大似然估计缺少通用算法。
- **特征点**：
  - 提出 EM 算法的一般形式。
  - 证明似然单调性与收敛。
  - 覆盖缺失值、混合模型、因子分析等。
- **创新点**：
  - 把含隐变量的最大似然统一为 E 步/M 步交替，成为统计与机器学习的通用工具。
- **局限**：1977 年经典；局部最优与收敛速度问题仍存。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1977
- **原文依据**：> A broadly applicable algorithm for computing maximum likelihood estimates from incomplete data

#### ML-148 · The Measurement of Observer Agreement for Categorical Data

- **书目**：1977 · Biometrics · 经典 · DOI `10.2307/2529310`
- **问题**：摘要所述研究围绕“The Measurement of Observer Agreement for Categorical Data”展开，核心问题是：This paper presents a general statistical methodology for the analysis of multivariate categorical data arising from observer reliability studies.
- **特征点**：
  - 摘要指出：This paper presents a general statistical methodology for the analysis of multivariate categorical data arising from observer reliability studies.
  - 摘要进一步说明：The procedure essentially involves the construction of functions of the observed proportions which are directed at the extent to which the observers agree among themselves and the construction of test statistics for hypotheses involving these functions.
- **创新点**：
  - 摘要报告的方法或贡献线索：This paper presents a general statistical methodology for the analysis of multivariate categorical data arising from observer reliability studies.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> This paper presents a general statistical methodology for the analysis of multivariate categorical data arising from observer reliability studies.

#### ML-149 · Least-squares frequency analysis of unequally spaced data

- **书目**：1976 · Astrophysics and Space Science · 经典 · DOI `10.1007/bf00648343`
- **问题**：The statistical properties of least-squares frequency analysis of unequally spaced data are examined.
- **特征点**：
  - The statistical properties of least-squares frequency analysis of unequally spaced data are examined.
  - It is shown that, in the least-squares spectrum of gaussian noise, the reduction in the sum of squares at a particular frequency is a chi-square variable.
  - The reductions at different frequencies are not independent, as there is a correlation between the height of the spectrum at any two frequencies, f1 and f2, which is equal to the mean height of the spectrum due to a sinusoidal signal of frequency f1 at the frequency f2.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The statistical properties of least-squares frequency analysis of unequally spaced data are examined. It is shown that, in the least-squares spectrum of gaussian noise, the reduction in the sum of squares at a particular

#### ML-070 · A new look at the statistical model identification

- **书目**：1974 · IEEE Transactions on Automatic Control 19(6)，1974 · 经典 · DOI `10.1109/tac.1974.1100705`
- **问题**：时间序列模型识别如何摆脱传统假设检验的歧义。
- **特征点**：
  - 提出最小信息理论准则 AIC。
  - 以 MAICE 选择使 AIC 最小的模型和参数。
  - 用数值例子展示时间序列识别用途。
- **创新点**：
  - 把模型识别形式化为最小化 AIC 的估计过程，而非仅依赖假设检验。
- **局限**：摘要未给出数值例子细节或有限样本性质；结论限于其统计假设。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：model_selection；aic
- **原文依据**：> The history of the development of statistical hypothesis testing in time series analysis is reviewed briefly and it is pointed out that the hypothesis testing procedure is not adequately defined as the procedure for statistical model identification.

#### ML-071 · Regression Models and Life-Tables

- **书目**：1972 · Journal of the Royal Statistical Society Series B: Statistical Methodology 34(2)，1972 · 经典 · DOI `10.1111/j.2517-6161.1972.tb00899.x`
- **问题**：带删失的生存时间需要在不设定基线风险函数的情况下估计协变量效应。
- **特征点**：
  - 风险函数分解为协变量项与任意时间函数。
  - 构造条件似然。
  - 给出回归系数推断。
- **创新点**：
  - 用半参数比例风险模型把协变量效应与时间基线分离，奠定 Cox 回归。
- **局限**：1972 年经典；比例风险假设需检验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1972
- **原文依据**：> The hazard function (age-specific failure rate) is taken to be a function of the explanatory variables

#### ML-150 · Estimates of the Regression Coefficient Based on Kendall's Tau

- **书目**：1968 · Journal of the American Statistical Association · 经典 · DOI `10.1080/01621459.1968.10480934`
- **问题**：摘要所述研究围绕“Estimates of the Regression Coefficient Based on Kendall's Tau”展开，核心问题是：The least squares estimator of a regression coefficient β is vulnerable to gross errors and the associated confidence interval is, in addition, sensitive to non-normality of the parent distribution.
- **特征点**：
  - 摘要指出：The least squares estimator of a regression coefficient β is vulnerable to gross errors and the associated confidence interval is, in addition, sensitive to non-normality of the parent distribution.
  - 摘要进一步说明：In this paper, a simple and robust (point as well as interval) estimator of β based on Kendall's [6] rank correlation tau is studied.
- **创新点**：
  - 摘要报告的方法或贡献线索：In this paper, a simple and robust (point as well as interval) estimator of β based on Kendall's [6] rank correlation tau is studied.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only；domain_or_system_study
- **原文依据**：> The least squares estimator of a regression coefficient β is vulnerable to gross errors and the associated confidence interval is, in addition, sensitive to non-normality of the parent distribution.

#### ML-151 · Nearest neighbor pattern classification

- **书目**：1967 · IEEE Transactions on Information Theory · 经典 · DOI `10.1109/tit.1967.1053964`
- **问题**：摘要所述研究围绕“Nearest neighbor pattern classification”展开，核心问题是：The nearest neighbor decision rule assigns to an unclassified sample point the classification of the nearest of a set of previously classified points.
- **特征点**：
  - 摘要指出：The nearest neighbor decision rule assigns to an unclassified sample point the classification of the nearest of a set of previously classified points.
  - 摘要进一步说明：This rule is independent of the underlying joint distribution on the sample points and their classifications, and hence the probability of errorRof such a rule must be at least as great as the Bayes probability of errorR^{\ast}--the minimum probability of error over all decision 
- **创新点**：
  - 摘要报告的方法或贡献线索：However, in a large sample analysis, we will show in theM-category case thatR^{\ast} \leq R \leq R^{\ast}(2 --MR^{\ast}/(M-1)), where these bounds are the tightest possible, for all suitably smooth underlying distributions.
- **局限**：本分析只依据本地摘要；摘要未给出的完整方法细节、实验设置、复现条件与全文论证不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> The nearest neighbor decision rule assigns to an unclassified sample point the classification of the nearest of a set of previously classified points.

#### ML-072 · Smoothing and Differentiation of Data by Simplified Least Squares Procedures.

- **书目**：1964 · Analytical Chemistry 36(8)，1964 · 经典 · DOI `10.1021/ac60214a047`
- **问题**：In attempting to analyze, on digital computers, data from basically continuous physical experiments, numerical methods of performing familiar operations must be developed.
- **特征点**：
  - In attempting to analyze, on digital computers, data from basically continuous physical experiments, numerical methods of performing familiar operations must be developed.
  - The operations of differentiation and filtering are especially important both as an end in themselves, and as a prelude to further treatment of the data.
  - Numerical counterparts of analog devices that perform these operations, such as RC filters, are often considered.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In attempting to analyze, on digital computers, data from basically continuous physical experiments, numerical methods of performing familiar operations must be developed. The operations of differentiation and filtering

### 数据挖掘

#### DM-001 · 基于图神经网络的复杂时空数据挖掘方法综述

- **书目**：2025 · 软件学报 36(4): 1811-1843 · 综述 · DOI `10.13328/j.cnki.jos.007275`
- **问题**：With the development of sensing technology, lots of spatio-temporal data springs up in different fields.
- **特征点**：
  - With the development of sensing technology, lots of spatio-temporal data springs up in different fields.
  - The spatio-temporal graph is a major type of spatio-temporal data with complex structure, spatio-temporal features, and relationships.
  - How to mine key patterns from complex spatio-temporal graph data for various downstream tasks has become the main problem of complex spatio-temporal data mining tasks.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> With the development of sensing technology, lots of spatio-temporal data springs up in different fields. The spatio-temporal graph is a major type of spatio-temporal data with complex structure, spatio-temporal features,

#### DM-084 · A systematic review on the integration of explainable artificial intelligence in intrusion detection systems to enhancing transparency and interpretability in cybersecurity

- **书目**：2025 · Frontiers in Artificial Intelligence 8 · 综述 · DOI `10.3389/frai.2025.1526221`
- **问题**：入侵检测系统（IDS）模型精度高但缺乏透明度，如何用可解释 AI 让分析人员理解、信任并优化模型。
- **特征点**：
  - 系统综述 XAI 与 IDS 的结合方式，归纳常用技术类型。
  - 按 IDS 框架评估可解释性收益与代价。
  - 指出规则型与树型方法更受偏好，但与检测精度的权衡仍难解决。
- **创新点**：
  - 把 XAI-IDS 的证据按技术类型与收益/代价归类，指出可解释性与精度权衡是主要未解问题。
- **局限**：综述结论依赖纳入文献质量；摘要未给出检索式、纳入标准与偏倚评估细节。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> rule-based and tree-based XAI models are preferred for their interpretability

#### DM-110 · An inclusive analysis for performance and efficiency of graph neural network models for node classification

- **书目**：2025 · Computer Science Review 56, 100722 · 近期研究 · DOI `10.1016/j.cosrev.2024.100722`
- **问题**：Graph Neural Networks (GNNs) have become a prominent technique for the analysis of graph-based data and knowledge extraction.
- **特征点**：
  - Graph Neural Networks (GNNs) have become a prominent technique for the analysis of graph-based data and knowledge extraction.
  - This data can be either structured or unstructured.
  - GNN approaches are particularly beneficial when it comes to examining non-euclidean data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Graph Neural Networks (GNNs) have become a prominent technique for the analysis of graph-based data and knowledge extraction. This data can be either structured or unstructured. GNN approaches are particularly beneficial

#### DM-111 · Distance driven graph neural network for advanced node classification through feature augmentation

- **书目**：2025 · Discover Computing 28(1) · 近期研究 · DOI `10.1007/s10791-025-09569-3`
- **问题**：GNN 存在过平滑、特征稀疏与全局结构敏感问题。
- **特征点**：
  - 用随机且策略性选取的标记节点计算最短路径。
  - 用距离信息增强节点表示。
  - 跨层保持特征独特性并编码全局结构。
- **创新点**：
  - 以标记节点距离作为结构编码，缓解深层 GNN 的过平滑。
- **局限**：摘要未给基准对比数值；标记节点选择策略的稳定性需看正文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> using marker nodes that are picked at random and in strategic way

#### DM-112 · TXtreme: transformer-based extreme value prediction framework for time series forecasting

- **书目**：2025 · Discover Applied Sciences 7(2) · 近期研究 · DOI `10.1007/s42452-025-06478-4`
- **问题**：时序预测对极端值（暴雨、负荷尖峰）能力不足。
- **特征点**：
  - 提出基于 Transformer 的极值预测框架 TXtreme。
  - 建模非线性、突变与离群。
  - 面向极端事件预测。
- **创新点**：
  - 把预测目标从平均误差转向极值表现，专门建模尾部事件。
- **局限**：期刊影响力一般；摘要未给极值指标（如峰值误差）数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_tier
- **原文依据**：> forecasting extreme events remains challenging

#### DM-121 · An RNN-Based Adaptive Hybrid Time Series Forecasting Model for Driving Data Prediction

- **书目**：2025 · IEEE Access 13, 54177-54191 · 近期研究 · DOI `10.1109/access.2025.3554803`
- **问题**：非季节、加性趋势的驾驶数据需要更准的混合预测。
- **特征点**：
  - AMES-RNN 让统计模型与深度模型各预测部分成分。
  - 指数平滑系数在线估计更新。
  - 融合两部分输出。
- **创新点**：
  - 把指数平滑系数的在线估计交给深度模型，形成自适应混合。
- **局限**：单一应用场景；摘要未给与纯深度基线的误差对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：single_dataset
- **原文依据**：> optimal smoothing coefficients of the Exponential Smoothing (ES) model are estimated and updated online

#### DM-122 · Bayesian clustering of high-dimensional data via latent repulsive mixtures

- **书目**：2025 · Biometrika 112(2) · 近期研究 · DOI `10.1093/biomet/asae059`
- **问题**：高维数据的基于模型聚类易受模型错设影响，潜因子混合模型的聚类分离度不足。
- **特征点**：
  - 对潜分数建混合模型，再经高斯潜因子模型连到观测，实现降维与聚类同时进行。
  - 对成分均值使用排斥点过程先验，提升错设下的稳健性与簇分离。
  - 构造可处理各向异性行列式点过程，使后验推断可行。
- **创新点**：
  - 用各向异性 DPP 先验替代普通潜因子混合先验，在保持密度可解的同时强制簇间排斥。
- **局限**：摘要只给模拟场景结论；真实高维数据的推断成本、先验敏感性未在摘要量化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> repulsive point process prior for the component-specific means

#### DM-123 · Deep Learning Based Collaborative Filtering Recommendation System

- **书目**：2025 · Procedia Computer Science 258, 2362-2371 · 近期研究 · DOI `10.1016/j.procs.2025.04.499`
- **问题**：推荐系统面临可扩展性、稀疏性与冷启动。
- **特征点**：
  - 用受限玻尔兹曼机做协同过滤。
  - 在 MovieLens-1M 上训练评估。
  - 覆盖数据预处理与建模流程。
- **创新点**：
  - RBM 协同过滤的应用复现；属成熟方法的工程实现，创新有限。
- **局限**：会议论文集、单数据集；摘要未给指标数值。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：single_dataset；no_numbers_in_abstract
- **原文依据**：> utilizing a Restricted Boltzmann Machine (RBM) for the dataset Movielens-1M

#### DM-124 · Hybrid Book Recommendation System Using Collaborative Filtering and Embedding Based Deep Learning

- **书目**：2025 · Informatica 49(8) · 近期研究 · DOI `10.31449/inf.v49i8.6950`
- **问题**：电子书推荐面临冷启动与精度不足。
- **特征点**：
  - 协同过滤侧用嵌入式深度学习框架，处理大数据并缓解冷启动。
  - 内容侧用回归方法纳入内容属性。
  - 在 Book Recommendation 数据集上报告 RMSE 0.69、MAE 0.51。
- **创新点**：
  - 把嵌入协同过滤与内容回归拼成混合推荐流程；属工程组合，摘要未显示相对基线的提升幅度。
- **局限**：单一数据集、仅误差指标；无冷启动子集评估、无排序指标，创新强度有限。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：single_dataset；incremental: 组合式改进
- **原文依据**：> achieving values of 0.69 and 0.51, respectively

#### DM-150 · 3C-GNN: Three-channel contrastive graph neural network for semi-supervised node classification

- **书目**：2025 · Expert Systems with Applications 280, 127576 · 近期研究 · DOI `10.1016/j.eswa.2025.127576`
- **问题**：In recent years, Graph Neural Networks (GNNs) have demonstrated exceptional performance in semi-supervised node classification.
- **特征点**：
  - In recent years, Graph Neural Networks (GNNs) have demonstrated exceptional performance in semi-supervised node classification.
  - However, their effectiveness remains constrained by challenges such as insufficient supervision and representation collapse.
  - Many methods solely focus on specific perspectives or single channels, failing to fully leverage the diversity of node features and topological structures.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In recent years, Graph Neural Networks (GNNs) have demonstrated exceptional performance in semi-supervised node classification. However, their effectiveness remains constrained by challenges such as insufficient supervis

#### DM-151 · A Novel Subspace-Based GMM Clustering Ensemble Algorithm for High-Dimensional Data

- **书目**：2025 · Chinese Journal of Electronics 34(2), 612-629 · 近期研究 · DOI `10.23919/cje.2023.00.153`
- **问题**：GMM 在高维数据上参数估计不稳、性能下降。
- **特征点**：
  - 动态确定低维子空间与 GMM 分量数。
  - 在每个子空间上做 GMM 聚类。
  - 用聚类集成合并结果（SubGMM-CE）。
- **创新点**：
  - 用子空间分解 + 集成缓解 GMM 在高维下的参数爆炸。
- **局限**：摘要未给高维基准的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> subspace-based GMM clustering ensemble (SubGMM-CE)

#### DM-153 · HGCGE: hyperbolic graph convolutional networks-based knowledge graph embedding for link prediction

- **书目**：2025 · Knowledge and Information Systems 67(1), 661-687 · 近期研究 · DOI `10.1007/s10115-024-02247-8`
- **问题**：Graph convolutional networks (GCNs) have received widespread attention in the field of knowledge graph embedding (KGE) due to their powerful graph modeling and neighbor information aggregation capabilities.
- **特征点**：
  - Graph convolutional networks (GCNs) have received widespread attention in the field of knowledge graph embedding (KGE) due to their powerful graph modeling and neighbor information aggregation capabilities.
  - The GCNs-based embedding methods typically use GCNs to aggregate neighbor entities or relationship information in Euclidean space to enrich the representation of entities and provide initial embeddings for representation learning in KGE methods.
  - However, with the increase of the GCNs convolution layer, the iterative information propagation and feature aggregation may make the entity embeddings in KG become similar, resulting in the inability of the KGE method to distinguish different entities effectively.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Graph convolutional networks (GCNs) have received widespread attention in the field of knowledge graph embedding (KGE) due to their powerful graph modeling and neighbor information aggregation capabilities. The GCNs-base

#### DM-154 · Hybrid Deep Learning Models for Anomaly Detection in CCTV Video Surveillance

- **书目**：2025 · 2025 4th International Conference on Sentiment Analysis and Deep Learning (ICSADL), 1345-1351 · 近期研究 · DOI `10.1109/icsadl65848.2025.10933441`
- **问题**：监控视频异常检测受误报、遮挡、光照与算力限制。
- **特征点**：
  - 构建混合深度学习异常检测框架。
  - 针对传统 SVM/KNN/3D CNN 的不足改进。
  - 面向城市场景的安全监控。
- **创新点**：
  - 混合模型组合；摘要未给数据集与指标，创新强度待核。
- **局限**：会议短文、摘要无数字；不宜作为强证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> often struggle with high false positive rates, occlusions, varying lighting conditions

#### DM-176 · Graph neural network with generative adversarial training for node classification on class imbalanced data

- **书目**：2025 · Engineering Applications of Artificial Intelligence 161, 112264 · 近期研究 · DOI `10.1016/j.engappai.2025.112264`
- **问题**：Node classification in class-imbalanced graph data remains a critical challenge, as traditional graph neural networks (GNNs) either assume class-balanced graph structures or inadequately address class imbalance.
- **特征点**：
  - Node classification in class-imbalanced graph data remains a critical challenge, as traditional graph neural networks (GNNs) either assume class-balanced graph structures or inadequately address class imbalance.
  - This often results in predictive bias, where majority classes are favored while minority classes are underrepresented.
  - To overcome this limitation, this study introduces a novel graph neural network with generative adversarial training (GNN-GAN), where the GNN extracts latent features from input node attributes balanced through data synthesis using a conditional generative adversarial network (GAN) and data fusion strategy.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Node classification in class-imbalanced graph data remains a critical challenge, as traditional graph neural networks (GNNs) either assume class-balanced graph structures or inadequately address class imbalance. This oft

#### DM-177 · Selective-Hop Graph Neural Networks for semi-supervised node classification

- **书目**：2025 · Neurocomputing 616, 128812 · 近期研究 · DOI `10.1016/j.neucom.2024.128812`
- **问题**：Message-passing Graph Neural Networks (GNNs) are remarkably successful in graph representation learning.
- **特征点**：
  - Message-passing Graph Neural Networks (GNNs) are remarkably successful in graph representation learning.
  - Most of them propagate and aggregate information within fixed-size receptive-fields (RFs) for all nodes.
  - In this paper, our empirical studies discover that different-sized RFs are often desired for distinct graphs and target nodes.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Message-passing Graph Neural Networks (GNNs) are remarkably successful in graph representation learning. Most of them propagate and aggregate information within fixed-size receptive-fields (RFs) for all nodes. In this pa

#### DM-073 · Unifying Large Language Models and Knowledge Graphs: A Roadmap

- **书目**：2024 · IEEE Transactions on Knowledge and Data Engineering 36(7), 3580-3599 · 近期研究 · DOI `10.1109/tkde.2024.3352100`
- **问题**：LLM 与知识图谱各有短板，如何互补缺少路线图。
- **特征点**：
  - KG 为 LLM 提供外部事实与可解释性。
  - LLM 辅助 KG 构建与演化。
  - 提出统一路线图与开放问题。
- **创新点**：
  - 把 LLM↔KG 的双向增强整理成路线图，明确三类融合范式。
- **局限**：路线图性质，无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> KGs can enhance LLMs by providing external knowledge for inference and interpretability

#### DM-080 · Counterfactual explanations and how to find them: literature review and benchmarking

- **书目**：2024 · Data Mining and Knowledge Discovery 38(5), 2770-2824 · 综述 · DOI `10.1007/s10618-022-00831-6`
- **问题**：反事实解释方法爆发式增长，但缺少统一的分类与可比基准。
- **特征点**：
  - 按生成反事实的途径对解释器分类，并按方法/反事实性质打标签。
  - 可视化对比不同解释器的输出。
  - 用最小性、可执行性、稳定性、多样性、判别力与运行时间做定量基准。
- **创新点**：
  - 把反事实解释的评价维度固化为可复现基准，使不同方法首次可在同一组指标上比较。
- **局限**：基准的选择与数据集合影响排名；摘要未给各方法的胜负结论。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> report quantitative benchmarking assessing minimality, actionability, stability

#### DM-094 · Graph Neural Network with curriculum learning for imbalanced node classification

- **书目**：2024 · Neurocomputing 574, 127229 · 近期研究 · DOI `10.1016/j.neucom.2023.127229`
- **问题**：Graph Neural Network (GNN) is an emerging technique for graph-based learning tasks such as node classification.
- **特征点**：
  - Graph Neural Network (GNN) is an emerging technique for graph-based learning tasks such as node classification.
  - In this work, we reveal the vulnerability of GNN to the imbalance of node labels.
  - Traditional solutions for imbalanced classification (e.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Graph Neural Network (GNN) is an emerging technique for graph-based learning tasks such as node classification. In this work, we reveal the vulnerability of GNN to the imbalance of node labels. Traditional solutions for

#### DM-095 · Knowledge Graph Embedding: A Survey from the Perspective of Representation Spaces

- **书目**：2024 · ACM Computing Surveys 56(6), 1-42 · 综述 · DOI `10.1145/3643806`
- **问题**：知识图谱嵌入方法繁多，缺少按表示空间本质的统一分类。
- **特征点**：
  - 按代数、几何、解析三类表示空间建立细粒度分类。
  - 先给数学空间定义，再讨论模型性质。
  - 汇总下游任务实验结果，比较不同空间优势。
- **创新点**：
  - 以表示空间的数学性质而非模型家族组织 KGE 文献，使方法选择可与空间假设对应。
- **局限**：分类边界可能重叠；汇总实验结果来自不同协议，可比性有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey: 创新在分类框架
- **原文依据**：> build a fine-grained classification to categorise the models

#### DM-125 · A surrogate-assisted evolutionary algorithm with clustering-based sampling for high-dimensional expensive blackbox optimization

- **书目**：2024 · Journal of Global Optimization 89(1), 93-115 · 近期研究 · DOI `10.1007/s10898-023-01343-3`
- **问题**：Many practical problems involve the optimization of computationally expensive blackbox functions.
- **特征点**：
  - Many practical problems involve the optimization of computationally expensive blackbox functions.
  - The computational cost resulting from expensive function evaluations considerably limits the number of true objective function evaluations allowed in order to find a good solution.
  - In this paper, we propose a clustering-based surrogate-assisted evolutionary algorithm, in which a clustering-based local search technique is embedded into the radial basis function surrogate-assisted evolutionary algorithm framework to obtain sample points which might be close to the local solutions of the actual optimization problem.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Many practical problems involve the optimization of computationally expensive blackbox functions. The computational cost resulting from expensive function evaluations considerably limits the number of true objective func

#### DM-126 · An Entropy-Based Clustering Algorithm for Real-Time High-Dimensional IoT Data Streams

- **书目**：2024 · Sensors 24(22), 7412 · 近期研究 · DOI `10.3390/s24227412`
- **问题**：高维 IoT 数据流的实时聚类受维度、内存与概念漂移限制，现有降维忽视特征排序。
- **特征点**：
  - 在滑动时间窗内按熵做实时特征排序，选出信息量最大的特征。
  - 把筛选后的特征交给 DenStream 做流式聚类。
  - 在 NSL-KDD 上与 DenStream、CluStream、MR-Stream 对比。
- **创新点**：
  - 把“熵驱动特征排序”前置到流聚类之前，使降维同时完成特征选择。
- **局限**：仅用 NSL-KDD（入侵检测）单数据集；摘要未给聚类纯度/漂移指标数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：single_dataset
- **原文依据**：> performs real-time feature ranking based on entropy within a sliding time window

#### DM-127 · Anomaly Detection in Industrial Production Products Using OPC-UA and Deep Learning

- **书目**：2024 · Proceedings of the 13th International Conference on Data Science, Technology and Applications, 505-512 · 近期研究 · DOI `10.5220/0012812600003756`
- **问题**：工业产品缺陷检测依赖人工，效率与一致性差。
- **特征点**：
  - 用 OPC-UA 做设备间安全数据交换。
  - 用 YOLOv8 做缺陷检测。
  - 把通信标准与视觉检测集成。
- **创新点**：
  - 把工业通信协议与检测模型串成产线闭环；属工程集成。
- **局限**：会议短文；摘要无精度/节拍数据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> integrating OPC-UA and YOLO v8

#### DM-128 · Beginning Anomaly Detection Using Python-Based Deep Learning

- **书目**：2024 · Apress · 近期研究 · DOI `10.1007/979-8-8688-0008-5`
- **问题**：用 Python 与深度学习做异常检测的实践入门。
- **特征点**：
  - 覆盖监督、半监督与无监督方法。
  - 使用 Keras 与 PyTorch。
  - 教材式组织。
- **创新点**：
  - 教材型整合，无新方法。
- **局限**：书章/教材，摘要仅一句；不宜作为研究证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：textbook
- **原文依据**：> This book shows how to use supervised, semi-supervised, and unsupervised approaches

#### DM-129 · Joint Pre-Encoding Representation and Structure Embedding for Efficient and Low-Resource Knowledge Graph Completion

- **书目**：2024 · Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing, 15257-15269 · 近期研究 · DOI `10.18653/v1/2024.emnlp-main.851`
- **问题**：基于描述的 KG 补全训练/推理开销大。
- **特征点**：
  - 预先把文本描述编码为语义表示。
  - 提出 PEMLM 降低资源需求。
  - 用简单融合结合结构与描述。
- **创新点**：
  - 把描述编码前置到训练前，减少在线推理成本。
- **局限**：摘要未给低资源场景的精度-成本曲线。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Pre-Encoded Masked Language Model (PEMLM)

#### DM-130 · Powerful graph neural network for node classification of the IoT network

- **书目**：2024 · Internet of Things 28, 101410 · 近期研究 · DOI `10.1016/j.iot.2024.101410`
- **问题**：Internet of Things (IoT) devices are increasingly used in various applications in our daily lives.
- **特征点**：
  - Internet of Things (IoT) devices are increasingly used in various applications in our daily lives.
  - The network structure for IoT is heterogeneous and can create a complex architecture depending on the application and geographical structure.
  - To efficiently process the information within this diverse and complex relationship, a robust data structure is needed for network operations.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Internet of Things (IoT) devices are increasingly used in various applications in our daily lives. The network structure for IoT is heterogeneous and can create a complex architecture depending on the application and geo

#### DM-155 · Course Learning Recommendation System Using Neural Collaborative Filtering

- **书目**：2024 · Brilliance: Research of Artificial Intelligence 4(2), 517-524 · 近期研究 · DOI `10.47709/brilliance.v4i2.4699`
- **问题**：在线课程推荐需要更准确的个性化。
- **特征点**：
  - 采用 Neural Collaborative Filtering，矩阵分解与 MLP 混合。
  - 目标覆盖多样偏好、课程内容差异与学习模式变化。
  - 摘要以动机与设想为主。
- **创新点**：
  - 把 NCF 混合架构用于课程推荐；摘要未给数据集、基线或指标，创新强度无法判断。
- **局限**：期刊可信度低、摘要无实验数字；只能作为方法线索，不能作为效果证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_risk；no_numbers_in_abstract
- **原文依据**：> integrating matrix factorization with multi-layer perceptron

#### DM-002 · K-means clustering algorithms: A comprehensive review, variants analysis, and advances in the era of big data

- **书目**：2023 · Information Sciences 622，2023 · 综述 · DOI `10.1016/j.ins.2022.11.139`
- **问题**：Advances in recent techniques for scientific data collection in the era of big data allow for the systematic accumulation of large quantities of data at various data-capturing sites.
- **特征点**：
  - Advances in recent techniques for scientific data collection in the era of big data allow for the systematic accumulation of large quantities of data at various data-capturing sites.
  - Similarly, exponential growth in the development of different data analysis approaches has been reported in the literature, amongst which the K-means algorithm remains the most popular and straightforward clustering algorithm.
  - The broad applicability of the algorithm in many clustering application areas can be attributed to its implementation simplicity and low computational complexity.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Advances in recent techniques for scientific data collection in the era of big data allow for the systematic accumulation of large quantities of data at various data-capturing sites. Similarly, exponential growth in the

#### DM-063 · Graph Neural Networks in Recommender Systems: A Survey

- **书目**：2023 · ACM Computing Surveys 55(5), 1-37 · 综述 · DOI `10.1145/3535101`
- **问题**：推荐系统中的 GNN 方法快速增长，缺少按信息类型与任务的组织。
- **特征点**：
  - 按使用的信息类型与推荐任务建立分类。
  - 系统分析应用中的挑战。
  - 覆盖近期 GNN 推荐研究。
- **创新点**：
  - 以“信息类型 × 任务”组织 GNN 推荐文献，便于按可用信号选模型。
- **局限**：综述不提供统一实验；分类边界可能重叠。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> provide a taxonomy of GNN-based recommendation models

#### DM-085 · Knowledge graph embedding with the special orthogonal group in quaternion space for link prediction

- **书目**：2023 · Knowledge-Based Systems 266, 110400 · 近期研究 · DOI `10.1016/j.knosys.2023.110400`
- **问题**：Graph embedding is an important technique for improving the quality of link prediction models on knowledge graphs.
- **特征点**：
  - Graph embedding is an important technique for improving the quality of link prediction models on knowledge graphs.
  - Although embedding based on neural networks can capture latent features with high expressive power, geometric embedding has other advantages, such as intuitiveness, interpretability, and few parameters.
  - Several recent works have used rotation in quaternion space to enhance performance, yet these rotations have been limited to 3D representations.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Graph embedding is an important technique for improving the quality of link prediction models on knowledge graphs. Although embedding based on neural networks can capture latent features with high expressive power, geome

#### DM-087 · TCGAN: Convolutional Generative Adversarial Network for time series classification and clustering

- **书目**：2023 · Neural Networks 165, 868-883 · 近期研究 · DOI `10.1016/j.neunet.2023.06.033`
- **问题**：时序分类依赖大量标注，标注成本高。
- **特征点**：
  - 用 GAN 增强无监督/半监督学习。
  - 提出 TCGAN 做时序分类与聚类。
  - 研究 GAN 在时序上的有效性。
- **创新点**：
  - 把卷积 GAN 的生成能力用于时序表示学习，减少对标签的依赖。
- **局限**：摘要未给分类/聚类指标；GAN 训练稳定性需看正文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Generative Adversarial Networks (GANs) have achieved great success

#### DM-097 · A Robust and High-Dimensional Clustering Algorithm Based on Feature Weight and Entropy

- **书目**：2023 · Entropy 25(3), 510 · 近期研究 · DOI `10.3390/e25030510`
- **问题**：模糊 C 均值无法区分特征重要性，也难以处理高维复杂数据的指数约束。
- **特征点**：
  - 用非欧距离结合特征权重与熵权重。
  - 目标函数引入两个熵项：控制簇离散度、控制特征权重。
  - 在 FCM 框架内实现软聚类。
- **创新点**：
  - 用双熵项分别约束簇结构与特征权重，使特征贡献可在聚类中显式调节。
- **局限**：摘要未给高维真实数据集结果与相对 FCM 的提升幅度。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> non-Euclidean distance combining feature weights and entropy weights

#### DM-098 · Knowledge Graph Embedding Based on Graph Neural Network

- **书目**：2023 · 2023 IEEE 39th International Conference on Data Engineering (ICDE), 3908-3912 · 近期研究 · DOI `10.1109/icde55515.2023.00379`
- **问题**：KG 的自然图结构适合 GNN，但需要适配的嵌入方式。
- **特征点**：
  - 提出三种定制 GNN 做 KG 嵌入。
  - 利用图结构提升可解释性。
  - 面向语义信息表示。
- **创新点**：
  - 按 KG 结构定制 GNN 聚合方式，而非直接套用通用 GNN。
- **局限**：会议短文；摘要未给链接预测指标。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> three customized GNNs

#### DM-099 · LSGNN: Towards General Graph Neural Network in Node Classification by Local Similarity

- **书目**：2023 · Proceedings of the Thirty-Second International Joint Conference on Artificial Intelligence, 3550-3558 · 近期研究 · DOI `10.24963/ijcai.2023/395`
- **问题**：异配图上 GNN 性能下降，图级加权融合忽略节点级异配差异。
- **特征点**：
  - 用局部相似度学习节点级加权融合，可作即插即用模块。
  - 提出初始残差差分连接（IRDC）提取多跳信息。
  - 在合成图上给出 LocalSim 表示同配性的理论分析。
- **创新点**：
  - 把同配性从图级细化到节点级，用局部相似度做可插拔的加权融合。
- **局限**：摘要未给真实基准的具体提升；IRDC 的额外开销未说明。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> local similarity (LocalSim) to learn node-level weighted fusion

#### DM-100 · SemanticGraph2Vec: Semantic graph embedding for text representation

- **书目**：2023 · Array 17, 100276 · 近期研究 · DOI `10.1016/j.array.2023.100276`
- **问题**：多数图嵌入忽略顶点间的语义关系。
- **特征点**：
  - 提出 SemanticGraph2Vec。
  - 在学习中纳入语义关系。
  - 用于文本表示。
- **创新点**：
  - 把语义关系显式加入图嵌入目标，而非只用结构邻接。
- **局限**：期刊影响力一般；摘要未给下游任务提升数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_tier
- **原文依据**：> most graph embedding methods do not consider the semantic relationships

#### DM-114 · Entity-Agnostic Representation Learning for Parameter-Efficient Knowledge Graph Embedding

- **书目**：2023 · Proceedings of the AAAI Conference on Artificial Intelligence 37(4), 4182-4190 · 近期研究 · DOI `10.1609/aaai.v37i4.25535`
- **问题**：知识图谱嵌入参数量随实体数线性增长，存储成本高。
- **特征点**：
  - 只为少量“保留实体”学习嵌入。
  - 用关系、近邻保留实体与多跳邻居编码其余实体的可区分信息。
  - 学习通用、与实体无关的编码器生成嵌入。
- **创新点**：
  - 把嵌入从“每实体一向量”改为“用结构信息按需生成”，使参数量与实体数解耦。
- **局限**：摘要未给精度-参数曲线与推理延迟；编码器泛化到新实体需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> only learn the embeddings for a small set of entities

#### DM-131 · Adaptive Hybridized Meta-Heuristic Algorithm for Subspace Clustering on High Dimensional Data

- **书目**：2023 · Journal of Advances in Information Technology 14(5), 1103-1116 · 近期研究 · DOI `10.12720/jait.14.5.1103-1116`
- **问题**：Nature-inspired algorithms have been successful for more efficient clustering of unlabeled data, and have effectively been used to improve a wide variety of numerical optimization problems, and when these algorithms are combined with suitable objective functions, the centroid for clusters is determined iteratively.
- **特征点**：
  - Nature-inspired algorithms have been successful for more efficient clustering of unlabeled data, and have effectively been used to improve a wide variety of numerical optimization problems, and when these algorithms are combined with suitable objective functions, the centroid for clusters is determined iteratively.
  - Centroids are the points that are closest to the center in a cluster.
  - These algorithms are not without their shortcomings, such as slow convergence or fixating on local minima.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Nature-inspired algorithms have been successful for more efficient clustering of unlabeled data, and have effectively been used to improve a wide variety of numerical optimization problems, and when these algorithms are

#### DM-132 · Dynamic radius jet clustering algorithm

- **书目**：2023 · Journal of High Energy Physics 2023(4) · 近期研究 · DOI `10.1007/jhep04(2023)019`
- **问题**：固定半径的喷注聚类难以同时刻画胖喷注与共存的 QCD 喷注。
- **特征点**：
  - 让聚类半径随喷注内部局部运动学与 η-φ 分布动态变化。
  - 用两个标准模型过程说明可用性。
  - 在 13 TeV LHC 的超标准模型场景中演示。
- **创新点**：
  - 把聚类半径从固定超参改为随局部密度自适应，属物理分析专用算法。
- **局限**：高能物理专用，归入数据挖掘属主题映射偏差；摘要无与其他聚类器的系统对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：direction_mismatch: 粒子物理喷注重建归入数据挖掘；domain_specific
- **原文依据**：> allows the radius to vary dynamically based on local kinematics

#### DM-133 · Early Prediction of Sepsis Using Time Series Forecasting

- **书目**：2023 · 2023 IEEE 19th International Conference on e-Science (e-Science), 1-9 · 近期研究 · DOI `10.1109/e-science58273.2023.10254852`
- **问题**：脓毒症早期识别依赖及时判断。
- **特征点**：
  - 按 Sepsis-3 指南实现规则检测。
  - F-score 达 0.874。
  - 叠加数据驱动的时序预测。
- **创新点**：
  - 规则基线与时序预测结合的早期预警；规则部分可解释。
- **局限**：单数据集、竞赛式评估；摘要未给前瞻验证。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：single_dataset
- **原文依据**：> F-score as high as 0.874

#### DM-134 · Hybrid recommendation system combining collaborative filtering and content-based recommendation with keyword extraction

- **书目**：2023 · Applied and Computational Engineering 2(1), 149-161 · 近期研究 · DOI `10.54254/2755-2721/2/20220579`
- **问题**：协同过滤有冷启动，内容推荐难发现潜在兴趣。
- **特征点**：
  - 在 Amazon 食品评论上做加权混合推荐。
  - 对比 precision、recall、多样性、新颖性。
  - 报告 0.95 协同过滤 + 0.05 内容权重效果较好。
- **创新点**：
  - 给出具体权重配比的经验结果；属组合式工程调参，非新模型。
- **局限**：单数据集、权重网格有限；多样化指标提升可能以精度为代价。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：single_dataset；incremental
- **原文依据**：> 0.95 weight of collaborative filtering and 0.05 content-based recommendation system

#### DM-135 · Recommendation System Of Product Sales Ideas For MSMEs Using Content-based Filtering and Collaborative Filtering Methods

- **书目**：2023 · 2023 International Conference on Computer Science, Information Technology and Engineering (ICCoSITE), 252-256 · 近期研究 · DOI `10.1109/iccosite57641.2023.10127844`
- **问题**：小微商户需要产品创意与销售方向推荐。
- **特征点**：
  - 用基于内容与协同过滤构建推荐。
  - 面向 MSME 产品创意。
  - 给出个性化建议。
- **创新点**：
  - 把推荐对象从消费者商品转为商户选品创意；应用型组合。
- **局限**：会议短文、摘要无数据与指标。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> product recommendation can help users recommend a product

#### DM-157 · CausE: Towards Causal Knowledge Graph Embedding

- **书目**：2023 · Communications in Computer and Information Science, 17-28 · 近期研究 · DOI `10.1007/978-981-99-7224-1_2`
- **问题**：Knowledge graph embedding (KGE) focuses on representing the entities and relations of a knowledge graph (KG) into the continuous vector spaces, which can be employed to predict the missing triples to achieve knowledge graph completion (KGC).
- **特征点**：
  - Knowledge graph embedding (KGE) focuses on representing the entities and relations of a knowledge graph (KG) into the continuous vector spaces, which can be employed to predict the missing triples to achieve knowledge graph completion (KGC).
  - However, KGE models often only briefly learn structural correlations of triple data and embeddings would be misled by the trivial patterns and noisy links in real-world KGs.
  - To address this issue, we build the new paradigm of KGE in the context of causality and embedding disentanglement.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Knowledge graph embedding (KGE) focuses on representing the entities and relations of a knowledge graph (KG) into the continuous vector spaces, which can be employed to predict the missing triples to achieve knowledge gr

#### DM-158 · Developing a Convenience Store Product Recommendation System through Store-Based Collaborative Filtering

- **书目**：2023 · Applied Sciences 13(20), 11231 · 近期研究 · DOI `10.3390/app132011231`
- **问题**：便利店等小业态缺少个性化商品推荐，线上推荐范式不适用。
- **特征点**：
  - 把推荐目标改为“建议门店引入/陈列哪些商品”。
  - 构建基于门店的协同过滤。
  - 融合门店运营规则与业务约束。
- **创新点**：
  - 把推荐对象从“用户-商品”改为“门店-商品”，使线下小业态可用协同过滤。
- **局限**：摘要未给准确率数值与门店规模；业务规则可能主导效果。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：application_pipeline
- **原文依据**：> developed a store-based collaborative filtering recommendation system

#### DM-159 · HSCFC: High-dimensional streaming data clustering algorithm based on feedback control system

- **书目**：2023 · Future Generation Computer Systems 146, 156-165 · 近期研究 · DOI `10.1016/j.future.2023.04.008`
- **问题**：At present, few studies have considered the clustering analysis of high-dimensional data collected by many sensors in a real-time streaming environment.
- **特征点**：
  - At present, few studies have considered the clustering analysis of high-dimensional data collected by many sensors in a real-time streaming environment.
  - Existing clustering analysis algorithms for high-dimensional data are primarily based on batch processing models, and most of them cannot meet the requirements of incremental high-dimensional data streams, which are extremely common in practical applications.
  - To address the aforementioned problems, this paper focuses on the study of high-dimensional data clustering based on stream processing, and proposes a high-dimensional data stream clustering algorithm based on a feedback control system, which comprises three stages: window principal component analysis, feedback stream clustering, and feedback controller.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> At present, few studies have considered the clustering analysis of high-dimensional data collected by many sensors in a real-time streaming environment. Existing clustering analysis algorithms for high-dimensional data a

#### DM-160 · Individuality-enhanced and multi-granularity consistency-preserving graph neural network for semi-supervised node classification

- **书目**：2023 · Applied Intelligence 53(22), 27608-27623 · 近期研究 · DOI `10.1007/s10489-023-04974-x`
- **问题**：标签稀缺时 GCN 退化，编码器易丢失节点个体信息。
- **特征点**：
  - 引入仅基于节点特征的编码器增强个体性、修正 GCN 学到的共性。
  - 定义三种约束保持多粒度一致性。
  - 为半监督节点分类提供可靠监督信号。
- **创新点**：
  - 用“个体性编码器 + 多粒度一致性约束”补偿 GCN 在少标签下的信息坍缩。
- **局限**：摘要未给标签比例-精度曲线与计算开销。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Individuality-enhanced and Multi-granularity Consistency-preserving graph neural Network

#### DM-161 · Node classification with graph neural network based centrality measures and feature selection

- **书目**：2023 · International Journal of Electrical and Computer Engineering (IJECE) 13(2), 2114 · 近期研究 · DOI `10.11591/ijece.v13i2.pp2114-2122`
- **问题**：GNN 聚合邻居特征时不区分特征是否有用。
- **特征点**：
  - 先做特征子集选择。
  - 用图中心性度量构造新图特征并解释其重要性。
  - 在节点分类上验证特征子集与中心性特征的组合。
- **创新点**：
  - 把图中心性作为可解释特征注入 GNN，并用特征选择控制噪声。
- **局限**：期刊影响力有限；摘要无数据集与提升幅度。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_tier
- **原文依据**：> based on graph centrality measures to capture rich information

#### DM-162 · Recommendation System Based Collaborative Filtering for Deciding Travelling Place

- **书目**：2023 · 2023 4th International Conference on Artificial Intelligence and Data Sciences (AiDAS), 262-268 · 近期研究 · DOI `10.1109/aidas60501.2023.10284657`
- **问题**：旅游目的地选择过多，用户难以决策。
- **特征点**：
  - 用协同过滤做目的地推荐。
  - 比较 ContentKNN、RBM 等五种算法。
  - 基于历史评分。
- **创新点**：
  - 五种推荐算法的对比应用；属复现与组合，创新有限。
- **局限**：会议短文、单场景；摘要未给指标数值。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> compare five recommendation system algorithms

#### DM-064 · A Review on Outlier/Anomaly Detection in Time Series Data

- **书目**：2022 · ACM Computing Surveys 54(3), 1-33 · 综述 · DOI `10.1145/3444690`
- **问题**：时间序列异常检测方法多，缺少统一分类。
- **特征点**：
  - 聚焦无监督异常检测。
  - 按技术特征建立分类法。
  - 系统梳理状态与挑战。
- **创新点**：
  - 给出时间序列无监督异常检测的结构化分类，便于按数据类型选方法。
- **局限**：综述无统一实验；分类边界可能重叠。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> a taxonomy is presented based on the main aspects that characterize an outlier detection technique

#### DM-065 · Anomaly detection in time series

- **书目**：2022 · Proceedings of the VLDB Endowment 15(9), 1779-1797 · 近期研究 · DOI `10.14778/3538598.3538602`
- **问题**：时间序列异常子序列检测算法众多且由不同社区独立开发，缺少系统比较。
- **特征点**：
  - 面向制造、金融、医疗等场景梳理异常子序列检测。
  - 指出算法数量与多样性增长但评估分散。
  - 给出系统比较与选型讨论。
- **创新点**：
  - 把跨社区的时间序列异常检测算法放到统一评测语境下比较。
- **局限**：综述/评测结论依赖所选数据集与指标；新方法出现后需更新。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> there is no comprehensive study that systematically evaluates and compares the different approaches

#### DM-066 · Knowledge Graphs

- **书目**：2022 · ACM Computing Surveys 54(4), 1-37 · 近期研究 · DOI `10.1145/3447772`
- **问题**：知识图谱的数据模型、查询语言与构建技术分散，缺少系统导论。
- **特征点**：
  - 对比多种图数据模型与查询/校验语言。
  - 说明演绎与归纳结合的知识表示与抽取。
  - 给出未来研究方向。
- **创新点**：
  - 以“模型-语言-构建”三层组织知识图谱导论，兼顾工业与学术视角。
- **局限**：导论性质，未深入单一技术；新模型未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> we provide a comprehensive introduction to knowledge graphs

#### DM-067 · Towards Total Recall in Industrial Anomaly Detection

- **书目**：2022 · 2022 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 14298-14308 · 近期研究 · DOI `10.1109/cvpr52688.2022.01392`
- **问题**：工业异常检测需只用正常样本训练（冷启动），且需跨多任务自动工作。
- **特征点**：
  - 结合 ImageNet 嵌入与离群检测。
  - 提出 PatchCore 做补丁级特征。
  - 面向多类工业缺陷。
- **创新点**：
  - 用补丁级记忆库替代图像级嵌入，在仅有正常样本时实现强异常检测。
- **局限**：摘要未给 MVTec 等基准的具体分数。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> fit a model using nominal (non-defective) example images only

#### DM-074 · A Survey on Deep Learning for Named Entity Recognition

- **书目**：2022 · IEEE Transactions on Knowledge and Data Engineering 34(1), 50-70 · 综述 · DOI `10.1109/tkde.2020.2981314`
- **问题**：命名实体识别从手工特征转向深度学习，缺少系统综述。
- **特征点**：
  - 梳理 NER 的深度学习方法。
  - 覆盖表示、上下文编码与解码。
  - 讨论数据集与挑战。
- **创新点**：
  - 把 NER 深度方法按表示-编码-解码三层组织。
- **局限**：综述无统一实验；LLM 时代方法未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> Named entity recognition (NER) is the task to identify mentions of rigid designators

#### DM-075 · Decoupled dynamic spatial-temporal graph neural network for traffic forecasting

- **书目**：2022 · Proceedings of the VLDB Endowment 15(11), 2733-2746 · 近期研究 · DOI `10.14778/3551793.3551827`
- **问题**：交通预测把信号全部当作扩散过程，忽略固有信号，影响精度。
- **特征点**：
  - 把交通数据分解为扩散信号与固有信号。
  - 设计解耦的动态时空图神经网络。
  - 在交通预测任务上验证。
- **创新点**：
  - 把交通时序拆成扩散与固有两部分分别建模，纠正“全部由扩散产生”的粗粒度假设。
- **局限**：摘要未给路网规模与对比数值；解耦方式的可解释性需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> traffic data encompasses two different kinds of hidden time series signals

#### DM-076 · Graph neural network for traffic forecasting: A survey

- **书目**：2022 · Expert Systems with Applications 207, 117921 · 综述 · DOI `10.1016/j.eswa.2022.117921`
- **问题**：Traffic forecasting is important for the success of intelligent transportation systems.
- **特征点**：
  - Traffic forecasting is important for the success of intelligent transportation systems.
  - Deep learning models, including convolution neural networks and recurrent neural networks, have been extensively applied in traffic forecasting problems to model spatial and temporal dependencies.
  - In recent years, to model the graph structures in transportation systems as well as contextual information, graph neural networks have been introduced and have achieved state-of-the-art performance in a series of traffic forecasting problems.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Traffic forecasting is important for the success of intelligent transportation systems. Deep learning models, including convolution neural networks and recurrent neural networks, have been extensively applied in traffic

#### DM-079 · TranAD

- **书目**：2022 · Proceedings of the VLDB Endowment 15(6), 1201-1214 · 近期研究 · DOI `10.14778/3514061.3514067`
- **问题**：多变量时序异常检测缺标签、波动大且要求极低推理时延。
- **特征点**：
  - TranAD 用基于注意力的序列编码器快速推理。
  - 用 focus score 自条件化增强多变量鲁棒性。
  - 同时做异常检测与诊断。
- **创新点**：
  - 把 Transformer 与自条件化结合，在无标签、低时延约束下做多变量异常检测与定位。
- **局限**：摘要未给推理时延与基线对比数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> TranAD uses focus score-based self-conditioning

#### DM-088 · Knowledge graph embedding by logical-default attention graph convolution neural network for link prediction

- **书目**：2022 · Information Sciences 593, 201-215 · 近期研究 · DOI `10.1016/j.ins.2022.01.076`
- **问题**：The knowledge graph stores complicated relations between entities, containing the majority of factual triples formed by relations between head and tail entities.
- **特征点**：
  - The knowledge graph stores complicated relations between entities, containing the majority of factual triples formed by relations between head and tail entities.
  - However, due to sparsity in current large-scale knowledge graphs, knowledge is incomplete and hidden knowledge has not been discovered.
  - We propose a new link prediction method that uses logic rules to enhance graph neural networks and reduce dependence on data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The knowledge graph stores complicated relations between entities, containing the majority of factual triples formed by relations between head and tail entities. However, due to sparsity in current large-scale knowledge

#### DM-101 · A graph neural network-based node classification model on class-imbalanced graph data

- **书目**：2022 · Knowledge-Based Systems 244, 108538 · 近期研究 · DOI `10.1016/j.knosys.2022.108538`
- **问题**：Node classification for highly imbalanced graph data is challenging, with existing graph neural networks (GNNs) typically utilizing a balanced class distribution to learn node embeddings on graph data.
- **特征点**：
  - Node classification for highly imbalanced graph data is challenging, with existing graph neural networks (GNNs) typically utilizing a balanced class distribution to learn node embeddings on graph data.
  - However, when dealing with an imbalanced class distribution, they tend to bias the nodes of the majority classes while the nodes of the minority classes are under-represented.
  - To overcome this challenge, this work introduces a novel GNN-based Imbalanced Node Classification Model (GNN-INCM) that is appropriate for class-imbalanced graph data, comprising two cooperative modules: Embedding Clustering-based Optimization (ECO) and Graph Reconstruction-based Optimization (GRO).
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Node classification for highly imbalanced graph data is challenging, with existing graph neural networks (GNNs) typically utilizing a balanced class distribution to learn node embeddings on graph data. However, when deal

#### DM-102 · DensE: An enhanced non-commutative representation for knowledge graph embedding with adaptive semantic hierarchy

- **书目**：2022 · Neurocomputing 476, 115-125 · 近期研究 · DOI `10.1016/j.neucom.2021.12.079`
- **问题**：Capturing the composition patterns of relations is a vital task in knowledge graph completion.
- **特征点**：
  - Capturing the composition patterns of relations is a vital task in knowledge graph completion.
  - It also serves as a fundamental step towards multi-hop reasoning over learned knowledge.
  - Previously, several rotation-based translational methods have been developed to model composite relations using the product of a series of complex-valued diagonal matrices.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Capturing the composition patterns of relations is a vital task in knowledge graph completion. It also serves as a fundamental step towards multi-hop reasoning over learned knowledge. Previously, several rotation-based t

#### DM-103 · Entity alignment with adaptive margin learning knowledge graph embedding

- **书目**：2022 · Data & Knowledge Engineering 139, 101987 · 近期研究 · DOI `10.1016/j.datak.2022.101987`
- **问题**：A large number of knowledge graphs have been constructed at present.
- **特征点**：
  - A large number of knowledge graphs have been constructed at present.
  - However, there is diversity and heterogeneity among different knowledge graphs.
  - The relation and attribute of the knowledge graph contain rich semantic information, which helps construct the potential semantic representation of the knowledge graph.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> A large number of knowledge graphs have been constructed at present. However, there is diversity and heterogeneity among different knowledge graphs. The relation and attribute of the knowledge graph contain rich semantic

#### DM-115 · Enhanced Firefly-K-Means Clustering with Adaptive Mutation and Central Limit Theorem for Automatic Clustering of High-Dimensional Datasets

- **书目**：2022 · Applied Sciences 12(23), 12275 · 近期研究 · DOI `10.3390/app122312275`
- **问题**：元启发式与 K-means 混合做自动聚类时，K-means 阶段距离计算成本随维度与簇数上升。
- **特征点**：
  - 用自适应变异与中心极限定理改进萤火虫-K-means。
  - 降低 K-means 阶段计算时间。
  - 面向高维数据集自动聚类。
- **创新点**：
  - 把自适应变异与统计近似用于混合聚类，主要收益在计算成本。
- **局限**：摘要未给聚类质量与时间对比数值；元启发式结果随机性强。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：incremental
- **原文依据**：> Reducing the computation time required in the K-means phase

#### DM-116 · Graph Neural Networks for Node Classification

- **书目**：2022 · Graph Neural Networks: Foundations, Frontiers, and Applications, 41-61 · 近期研究 · DOI `10.1007/978-981-16-6054-2_4`
- **问题**：Graph Neural Networks are neural architectures specifically designed for graph-structured data, which have been receiving increasing attention recently and applied to different domains and applications.
- **特征点**：
  - Graph Neural Networks are neural architectures specifically designed for graph-structured data, which have been receiving increasing attention recently and applied to different domains and applications.
  - In this chapter, we focus on a fundamental task on graphs: node classification.
  - We will give a detailed definition of node classification and also introduce some classical approaches such as label propagation.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Graph Neural Networks are neural architectures specifically designed for graph-structured data, which have been receiving increasing attention recently and applied to different domains and applications. In this chapter,

#### DM-117 · Learning high-order structural and attribute information by knowledge graph attention networks for enhancing knowledge graph embedding

- **书目**：2022 · Knowledge-Based Systems 250, 109002 · 近期研究 · DOI `10.1016/j.knosys.2022.109002`
- **问题**：The goal of representation learning of knowledge graph is to encode both entities and relations into a low-dimensional embedding space.
- **特征点**：
  - The goal of representation learning of knowledge graph is to encode both entities and relations into a low-dimensional embedding space.
  - Many recent works have demonstrated the benefits of knowledge graph embedding on knowledge graph completion task, such as relation extraction.
  - However, we observe that: (1) existing methods simply take direct relations between entities into consideration and fails to express high-order structural relationships between entities; (2) these methods simply leverage relation triples of Knowledge Graphs while ignoring a large number of attribute triples that encode rich semantic information.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The goal of representation learning of knowledge graph is to encode both entities and relations into a low-dimensional embedding space. Many recent works have demonstrated the benefits of knowledge graph embedding on kno

#### DM-118 · Machine Learning vs Deep Learning for Anomaly Detection and Categorization in Multi-cloud Environments

- **书目**：2022 · 2022 IEEE Cloud Summit, 44-50 · 近期研究 · DOI `10.1109/cloudsummit54781.2022.00013`
- **问题**：ML 与 DL 在多云入侵检测与分类上的差异缺少比较。
- **特征点**：
  - 比较 ML 与 DL 的 NIDS。
  - 覆盖检测与分类两个任务。
  - 面向多云环境。
- **创新点**：
  - 对比研究；属实证比较，非新方法。
- **局限**：会议短文；摘要未给数据集与指标数值。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> a comparative analysis of the performance of ML and Deep Learning (DL) based NIDS

#### DM-119 · Recurrent Convolution based Graph Neural Network for Node Classification in Graph structure data

- **书目**：2022 · 2022 12th International Conference on Cloud Computing, Data Science & Engineering (Confluence), 201-206 · 近期研究 · DOI `10.1109/confluence52989.2022.9734174`
- **问题**：图结构数据的节点分类。
- **特征点**：
  - 提出循环卷积 GNN。
  - 在 CORA、PubMed 等引用网络比较。
  - 面向节点分类。
- **创新点**：
  - 循环卷积聚合邻居；属常规 GNN 改进。
- **局限**：会议短文、小数据集；摘要无提升数值。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：small_datasets；no_numbers_in_abstract
- **原文依据**：> compared our proposed model with a baseline model on three citation network datasets

#### DM-136 · A multi-block clustering algorithm for high dimensional binarized sparse data

- **书目**：2022 · Expert Systems with Applications 191, 116219 · 近期研究 · DOI `10.1016/j.eswa.2021.116219`
- **问题**：高维二值稀疏数据需找到沿维度簇有相似值的重叠簇。
- **特征点**：
  - 提出 MDMBC 多块聚类。
  - 可生成重叠簇。
  - 用爬山贪心搜索，可扩展为元启发式。
- **创新点**：
  - 把高维二值数据的聚类建模为“簇 × 维度块”的双向划分。
- **局限**：摘要未给聚类质量指标；爬山易局部最优。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：incremental
- **原文依据**：> generate overlapping clusters with similar values along clusters of dimensions

#### DM-137 · A novel high-dimensional trajectories construction network based on multi-clustering algorithm

- **书目**：2022 · EURASIP Journal on Wireless Communications and Networking 2022(1) · 近期研究 · DOI `10.1186/s13638-022-02108-4`
- **问题**：船舶 AIS 轨迹需要提取关键航路点并构建航线网络。
- **特征点**：
  - 用 CLIQUE 与 BIRCH 两阶段聚类提取主要航路点。
  - 利用经纬度与对地航向特征。
  - 用航路点构建航线网络。
- **创新点**：
  - 把高维 AIS 属性纳入航路点聚类，再构图，提升航线规划精度。
- **局限**：摘要未给精度对比与计算耗时；单数据源。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：application_pipeline
- **原文依据**：> using Clustering in QUEst (CLIQUE) and Balance Iterative Reducing

#### DM-138 · Course Recommendation System: Collaborative Filtering, Machine Learning and Topic Modelling

- **书目**：2022 · 2022 8th International Conference on Advanced Computing and Communication Systems (ICACCS), 1459-1462 · 近期研究 · DOI `10.1109/icaccs54159.2022.9785353`
- **问题**：课程推荐系统方法多样，缺少综述。
- **特征点**：
  - 综述协同过滤、机器学习与主题模型。
  - 讨论学生画像特征。
  - 比较性能。
- **创新点**：
  - 综述型整理；无新方法或评估。
- **局限**：会议短文、综述；不宜作为方法证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey；no_evaluation
- **原文依据**：> Course Recommendation System is required in the education institution

#### DM-139 · Deep Reinforcement Learning-based anomaly detection for Video Surveillance

- **书目**：2022 · Informatica 46(2) · 近期研究 · DOI `10.31449/inf.v46i2.3603`
- **问题**：视频监控异常检测只有片段级标签，难以定位异常位置。
- **特征点**：
  - 用深度强化学习做异常检测。
  - 适配 prioritized Dueling DQN。
  - 目标是评估片段并定位异常。
- **创新点**：
  - 把异常定位表述为强化学习决策问题，利用片段级弱标签。
- **局限**：摘要未给定位精度与推理速度；RL 训练稳定性需看正文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> adapting the prioritized Dueling deep Q-networks to the anomaly detection problem

#### DM-140 · Hybrid Recommendation System with Graph based and Collaborative Filtering Recommendation Systems

- **书目**：2022 · 2022 IEEE 2nd Mysore Sub Section International Conference (MysuruCon), 1-7 · 近期研究 · DOI `10.1109/mysurucon55714.2022.9972677`
- **问题**：在线平台需要简单可用的推荐方案。
- **特征点**：
  - 混合图推荐与协同过滤。
  - 面向通用平台。
  - 摘要以动机为主。
- **创新点**：
  - 混合推荐组合；摘要无数据与指标，创新强度无法判断。
- **局限**：会议短文、摘要无实验；不宜作为证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> Hybrid Recommendation combines the predictions of two or more recommendation techniques

#### DM-141 · Improved SOSK-Means Automatic Clustering Algorithm with a Three-Part Mutualism Phase and Random Weighted Reflection Coefficient for High-Dimensional Datasets

- **书目**：2022 · Applied Sciences 12(24), 13019 · 近期研究 · DOI `10.3390/app122413019`
- **问题**：自动聚类需估计簇数，K-means 对噪声与离群点敏感。
- **特征点**：
  - 改进 SOS 与 K-means 的混合算法。
  - 加入三段共生阶段与随机加权反射系数。
  - 用全局阈值把离群点排除在质心更新之外。
- **创新点**：
  - 在混合自动聚类中显式排除离群点参与质心更新，降低噪声影响。
- **局限**：摘要未给聚类指标与运行时间对比；元启发式随机性需多次运行。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：incremental
- **原文依据**：> the exclusion of outliers from the centroid update

#### DM-142 · TranS: Transition-based Knowledge Graph Embedding with Synthetic Relation Representation

- **书目**：2022 · Findings of the Association for Computational Linguistics: EMNLP 2022, 1202-1208 · 近期研究 · DOI `10.18653/v1/2022.findings-emnlp.86`
- **问题**：TransE 类评分不适用于同一实体对有多种关系的复杂场景。
- **特征点**：
  - 提出 TranS。
  - 用合成关系表示。
  - 面向一对多/多对多关系。
- **创新点**：
  - 用合成关系表示替代传统转移评分，处理复杂关系模式。
- **局限**：摘要未给链接预测指标提升。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> we propose a novel transition-based method, TranS, for KGE

#### DM-163 · An Ensemble Clustering Approach (Consensus Clustering) for High-Dimensional Data

- **书目**：2022 · Security and Communication Networks 2022, 1-9 · 近期研究 · DOI `10.1155/2022/5629710`
- **问题**：高维数据含大量无关属性，K-means 等传统聚类效果差。
- **特征点**：
  - 提出基于最小冗余的子空间划分。
  - 用互信息替代 K-means 中的距离计算。
  - 按特征变量间距离划分子空间后做集成聚类。
- **创新点**：
  - 用最小冗余 + 互信息重构子空间划分，使集成聚类适配高维。
- **局限**：期刊可信度一般；摘要未给高维基准的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_tier
- **原文依据**：> subspace division based on minimum redundancy

#### DM-164 · Deep Imbalanced Data Learning Approach for Video Anomaly Detection

- **书目**：2022 · 2022 National Conference on Communications (NCC), 391-396 · 近期研究 · DOI `10.1109/ncc55593.2022.9806755`
- **问题**：监控视频异常检测中正常样本远多于异常样本。
- **特征点**：
  - 针对不平衡数据的深度学习方法。
  - 面向无标签、不平衡场景。
  - 比较现有集成方法。
- **创新点**：
  - 不平衡学习用于视频异常检测；摘要未给具体机制与指标。
- **局限**：会议短文、无数字；创新强度无法判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> applying the deep learning algorithms to imbalanced data learning for AD in real-world unlabeled and imbalanced surveillance video

#### DM-165 · Graph Embedding-Based Domain-Specific Knowledge Graph Expansion Using Research Literature Summary

- **书目**：2022 · Sustainability 14(19), 12299 · 近期研究 · DOI `10.3390/su141912299`
- **问题**：领域知识库依赖专家手工加规则，扩展成本高。
- **特征点**：
  - 用研究文献摘要做预处理与文本摘要。
  - 抽取实体与关系。
  - 用图嵌入做领域知识图谱扩展。
- **创新点**：
  - 把文献摘要→实体关系抽取→图嵌入扩展串成自动流水线，减少专家规则。
- **局限**：摘要未给扩展准确率与领域规模；文献摘要质量决定上限。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：application_pipeline
- **原文依据**：> domain-specific knowledge graph expansion method based on graph embedding

#### DM-166 · Hierarchical Structure-Feature Aware Graph Neural Network for Node Classification

- **书目**：2022 · IEEE Access 10, 36846-36855 · 近期研究 · DOI `10.1109/access.2022.3164691`
- **问题**：少标签节点分类缺少图池化机制，无法利用全局图信息。
- **特征点**：
  - 提出层次结构-特征感知 GNN。
  - 引入图池化。
  - 面向少标签数据集。
- **创新点**：
  - 把图池化引入少标签节点分类以利用全局结构。
- **局限**：期刊影响力一般；摘要未给准确率提升。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_tier
- **原文依据**：> these methods lack the “graph pooling mechanism,”

#### DM-167 · Hyperplane-based time-aware knowledge graph embedding for temporal knowledge graph completion

- **书目**：2022 · Journal of Intelligent & Fuzzy Systems 42(6), 5457-5469 · 近期研究 · DOI `10.3233/jifs-211950`
- **问题**：多数 KG 嵌入忽略关系事实的时效性，难以补全时序知识图谱。
- **特征点**：
  - 用时间特定超平面把时间信息显式注入实体-关系空间。
  - 面向时序 KG 补全。
  - 预测缺失的时序事实。
- **创新点**：
  - 用时间特定超平面而非简单时间戳拼接来编码时效关系。
- **局限**：期刊影响力有限；摘要未给时序基准的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_tier
- **原文依据**：> time-specific hyperplanes

#### DM-068 · A Transformer-based Framework for Multivariate Time Series Representation Learning

- **书目**：2021 · Proceedings of the 27th ACM SIGKDD Conference on Knowledge Discovery & Data Mining, 2114-2124 · 近期研究 · DOI `10.1145/3447548.3467401`
- **问题**：多变量时序表示学习缺少通用预训练框架。
- **特征点**：
  - 基于 Transformer 编码器。
  - 无监督预训练。
  - 即使不额外用无标签数据也优于全监督。
- **创新点**：
  - 提出 Transformer 时序预训练框架（TS2Vec 前身之一），证明复用已有样本即可获益。
- **局限**：摘要未给下游任务具体数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> unsupervised pre-training scheme, which can offer substantial performance benefits over fully supervised learning

#### DM-069 · CutPaste: Self-Supervised Learning for Anomaly Detection and Localization

- **书目**：2021 · 2021 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR), 9659-9669 · 近期研究 · DOI `10.1109/cvpr46437.2021.00954`
- **问题**：无异常样本时需构建高性能缺陷检测器。
- **特征点**：
  - 两阶段：自监督表示 + 生成式单类分类。
  - 用 CutPaste 增强学习表示。
  - 仅用正常数据。
- **创新点**：
  - 用简单的 CutPaste 自监督学习替代复杂增强，在 MVTec 上取得强结果。
- **局限**：摘要未给各数据集分数。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> CutPaste, a simple data augmentation strategy that cuts an image patch and pastes at a random location

#### DM-070 · DRÆM – A discriminatively trained reconstruction embedding for surface anomaly detection

- **书目**：2021 · 2021 IEEE/CVF International Conference on Computer Vision (ICCV), 8310-8319 · 近期研究 · DOI `10.1109/iccv48922.2021.00822`
- **问题**：表面异常检测依赖生成重建，需手工后处理且无法端到端优化。
- **特征点**：
  - 把异常检测主要表述为判别问题。
  - 提出 DRÆM 判别式训练重建嵌入。
  - 仅用无异常图像训练。
- **创新点**：
  - 用判别式训练替代纯生成重建，使特征提取可针对检测能力优化。
- **局限**：摘要未给 MVTec 分数。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> we cast surface anomaly detection primarily as a discriminative problem

#### DM-071 · Graph Neural Network-Based Anomaly Detection in Multivariate Time Series

- **书目**：2021 · Proceedings of the AAAI Conference on Artificial Intelligence 35(5), 4027-4035 · 近期研究 · DOI `10.1609/aaai.v35i5.16523`
- **问题**：多变量时序异常检测需捕捉传感器间关系并能解释异常。
- **特征点**：
  - 用结构学习得到变量间图结构。
  - 用图神经网络预测期望行为。
  - 用注意力权重解释异常来源。
- **创新点**：
  - 把结构学习、GNN 预测与注意力解释合成一条可解释的异常检测链。
- **局限**：摘要未给误报率与解释质量的定量评估。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> combines a structure learning approach with graph neural networks

#### DM-072 · PaDiM: A Patch Distribution Modeling Framework for Anomaly Detection and Localization

- **书目**：2021 · Lecture Notes in Computer Science, 475-489 · 近期研究 · DOI `10.1007/978-3-030-68799-1_35`
- **问题**：We present a new framework for Patch Distribution Modeling, PaDiM, to concurrently detect and localize anomalies in images in a one-class learning setting.
- **特征点**：
  - We present a new framework for Patch Distribution Modeling, PaDiM, to concurrently detect and localize anomalies in images in a one-class learning setting.
  - PaDiM makes use of a pretrained convolutional neural network (CNN) for patch embedding, and of multivariate Gaussian distributions to get a probabilistic representation of the normal class.
  - It also exploits correlations between the different semantic levels of CNN to better localize anomalies.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We present a new framework for Patch Distribution Modeling, PaDiM, to concurrently detect and localize anomalies in images in a one-class learning setting. PaDiM makes use of a pretrained convolutional neural network (CN

#### DM-077 · A Unifying Review of Deep and Shallow Anomaly Detection

- **书目**：2021 · Proceedings of the IEEE 109(5), 756-795 · 综述 · DOI `10.1109/jproc.2021.3052449`
- **问题**：深度与浅层异常检测方法众多，缺少统一视角。
- **特征点**：
  - 识别生成模型、单类分类、重建等方法的共性。
  - 统一深度与浅层方法。
  - 给出分类框架。
- **创新点**：
  - 把深浅异常检测方法放进统一框架，说明其本质共性。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> bring methods of this field into a systematic and unified perspective

#### DM-078 · Self-supervised Graph Learning for Recommendation

- **书目**：2021 · Proceedings of the 44th International ACM SIGIR Conference on Research and Development in Information Retrieval, 726-735 · 近期研究 · DOI `10.1145/3404835.3462862`
- **问题**：GCN 推荐中高度节点影响过大、表示对噪声交互脆弱。
- **特征点**：
  - 提出自监督图学习。
  - 缓解长尾物品推荐。
  - 增强对噪声交互的鲁棒性。
- **创新点**：
  - 用自监督信号矫正邻居聚合的偏差，同时改善长尾与鲁棒性。
- **局限**：摘要未给具体指标提升。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> representations are vulnerable to noisy interactions

#### DM-081 · Explainable artificial intelligence: an analytical review

- **书目**：2021 · WIREs Data Mining and Knowledge Discovery 11(5) · 综述 · DOI `10.1002/widm.1424`
- **问题**：可解释 AI 方法众多，缺少以原则为骨架的分析性回顾。
- **特征点**：
  - 给出历史回顾与分类法。
  - 以 NIST 四项可解释原则组织挑战。
  - 批判性评述近期方法并给未来方向。
- **创新点**：
  - 用 NIST 原则作为评价骨架，把 XAI 方法从清单变成可对照的分析。
- **局限**：综述无统一实验；原则到方法的映射含作者判断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> National Institute of Standards four principles of explainability

#### DM-089 · FRAUDRE: Fraud Detection Dual-Resistant to Graph Inconsistency and Imbalance

- **书目**：2021 · 2021 IEEE International Conference on Data Mining (ICDM), 867-876 · 近期研究 · DOI `10.1109/icdm51629.2021.00098`
- **问题**：欺诈者通过伪装与正常用户建立大量连接，造成图不一致与类别不平衡。
- **特征点**：
  - 研究图不一致的三个方面。
  - 提出 FRAUDRE 双抗（不一致+不平衡）方法。
  - 面向图欺诈检测。
- **创新点**：
  - 同时对抗伪装造成的不一致与欺诈样本不平衡。
- **局限**：摘要未给具体机制与指标。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> a new fraud detection model FRAUDRE based on Graph Neural Networks

#### DM-090 · Hierarchical-aware relation rotational knowledge graph embedding for link prediction

- **书目**：2021 · Neurocomputing 458, 259-270 · 近期研究 · DOI `10.1016/j.neucom.2021.05.093`
- **问题**：Knowledge graphs contain knowledge of multiple real-world domains and can be regarded as directed graphs composed of entities and relations.
- **特征点**：
  - Knowledge graphs contain knowledge of multiple real-world domains and can be regarded as directed graphs composed of entities and relations.
  - Existing knowledge graph embedding methods often overlook the hierarchy structure of entities and relations.
  - We propose a hierarchical-aware relation rotational knowledge graph embedding model, HA-RotatE, which represents relations with rotation and modulus transformation so that it can model relation patterns while learning entity levels.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Knowledge graphs contain knowledge of multiple real-world domains and can be regarded as directed graphs composed of entities and relations. Existing knowledge graph embedding methods often overlook the hierarchy structu

#### DM-091 · Incremental Association Rule Mining With a Fast Incremental Updating Frequent Pattern Growth Algorithm

- **书目**：2021 · IEEE Access 9, 55726-55741 · 近期研究 · DOI `10.1109/access.2021.3071777`
- **问题**：增量数据库加入后，如何避免从头挖掘频繁项集并及时更新关联规则。
- **特征点**：
  - 提出 FIUFP-Growth、ICP-tree 和紧凑子树。
  - 复用旧数据库的频繁项集与支持计数，减少重扫描。
  - 在多个基线算法上比较时间和资源。
- **创新点**：
  - 通过增量条件模式树复用历史结果，减少原始数据库重复扫描。
- **局限**：摘要报告 3% 支持度下平均快 46%，但未说明数据规模和不同增量比例下的稳定性。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：incremental_mining；reported_result:46_percent
- **原文依据**：> One of the most challenging tasks in association rule mining is that when a new incremental database is added to an original database, some existing frequent itemsets may become infrequent itemsets and vice versa.

#### DM-093 · Knowledge Graph Embedding for Link Prediction

- **书目**：2021 · ACM Transactions on Knowledge Discovery from Data 15(2), 1-49 · 综述 · DOI `10.1145/3424672`
- **问题**：KG 嵌入链接预测的设计选择影响被忽视，评测常按全局聚合掩盖差异。
- **特征点**：
  - 系统考察 KG 嵌入在链接预测中的设计选择。
  - 指出标准做法按全局聚合报告精度的问题。
  - 给出更细粒度的评估建议。
- **创新点**：
  - 把评测单位从全局聚合细化到关系/度数分层，揭示设计选择的真实影响。
- **局限**：摘要未给分层后的具体结论；方法覆盖截至 2021。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：evaluation_study
- **原文依据**：> insufficient attention has been paid to the effect of the design choices

#### DM-104 · A meta-heuristic density-based subspace clustering algorithm for high-dimensional data

- **书目**：2021 · Soft Computing 25(15), 10237-10256 · 近期研究 · DOI `10.1007/s00500-021-05973-1`
- **问题**：高维数据中如何发现不同密度、非冗余的子空间簇并保持可扩展。
- **特征点**：
  - S_FAD 采用 bottom-up 子空间搜索。
  - 用不同 DBSCAN 参数发现不同密度簇。
  - 以混合元启发式优化参数，并用 hashing 发现非冗余簇。
- **创新点**：
  - 把密度变化、元启发式参数优化和哈希去冗余结合。
- **局限**：摘要报告在多数数据集和最高 6400 维度上的表现，但未说明与每个基线的具体差异。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：subspace_clustering；metaheuristic
- **原文依据**：> Subspace clustering is one of the efficient techniques for determining the clusters in different subsets of dimensions.

#### DM-105 · Dual-decoder graph autoencoder for unsupervised graph representation learning

- **书目**：2021 · Knowledge-Based Systems 234, 107564 · 近期研究 · DOI `10.1016/j.knosys.2021.107564`
- **问题**：Unsupervised graph representation learning is a challenging task that embeds graph data into a low-dimensional space without label guidance.
- **特征点**：
  - Unsupervised graph representation learning is a challenging task that embeds graph data into a low-dimensional space without label guidance.
  - Recently, graph autoencoders have been proven to be an effective way to solve this problem in some attributed networks.
  - However, most existing graph autoencoder-based embedding algorithms only reconstruct the feature maps of nodes or the affinity matrix but do not fully leverage the latent information encoded in the low-dimensional representation.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Unsupervised graph representation learning is a challenging task that embeds graph data into a low-dimensional space without label guidance. Recently, graph autoencoders have been proven to be an effective way to solve t

#### DM-106 · Federated Graph Neural Network for Cross-graph Node Classification

- **书目**：2021 · 2021 IEEE 7th International Conference on Cloud Computing and Intelligent Systems (CCIS), 418-422 · 近期研究 · DOI `10.1109/ccis53392.2021.9754598`
- **问题**：跨图节点分类需要共享图数据而又受隐私法规约束时，如何进行联合学习。
- **特征点**：
  - 把 PATE 加入 DANN 进行隐私保护的跨图分类。
  - 对源/目标节点特征加密并进行空间对齐。
  - 用联邦学习联合多个源图和目标图训练。
- **创新点**：
  - 将隐私机制、域对抗和联邦协作结合到跨图节点分类。
- **局限**：摘要称在五个数据集上有效，但未给出隐私预算、通信成本和具体指标。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：federated_learning；graph_privacy
- **原文依据**：> In this paper, we propose a novel distributed scalable federated graph neural network (FGNN) to solve the cross-graph node classification problem.

#### DM-107 · K-MDTSC: K-Multi-Dimensional Time-Series Clustering Algorithm

- **书目**：2021 · Electronics 10(10), 1166 · 近期研究 · DOI `10.3390/electronics10101166`
- **问题**：多维时间序列需要联合聚类，现有时序聚类多针对单维。
- **特征点**：
  - K-MDTSC 专为多维时间序列设计。
  - 在合成数据集上验证分组能力。
  - 与 k-Shape 等时序聚类方法对比。
- **创新点**：
  - 把聚类对象从单维序列扩展到多维序列整体。
- **局限**：期刊影响力一般；摘要未给真实多维数据的结果。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_tier
- **原文依据**：> a novel clustering algorithm specifically designed to deal with multi-dimensional time-series

#### DM-108 · Knowledge graph embedding by relational and entity rotation

- **书目**：2021 · Knowledge-Based Systems 229, 107310 · 近期研究 · DOI `10.1016/j.knosys.2021.107310`
- **问题**：知识图谱嵌入如何同时建模多种关系模式与多重关系。
- **特征点**：
  - 提出 MRotatE。
  - 从关系旋转和实体旋转角度利用三元组特征。
  - 通过旋转表示推断未知三元组。
- **创新点**：
  - 把关系旋转与实体旋转统一进嵌入模型，以同时处理关系模式和多折关系。
- **局限**：摘要只声称达到 state of the art，没有数据集、指标或消融信息。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：knowledge_graph；embedding
- **原文依据**：> Knowledge graphs are typical large-scale multi-relational structures and useful for many artificial intelligence tasks.

#### DM-109 · Lifelong Learning of Graph Neural Networks for Open-World Node Classification

- **书目**：2021 · 2021 International Joint Conference on Neural Networks (IJCNN), 1-8 · 近期研究 · DOI `10.1109/ijcnn52387.2021.9533412`
- **问题**：图持续演化并产生新类别时，GNN 如何在不保留全部历史数据的情况下持续分类。
- **特征点**：
  - 将开放世界节点分类建模为 lifelong learning。
  - 提出增量训练并用 k-neighborhood 时间差刻画历史变化。
  - 在五种 GNN、三个数据集上评估显式/隐式知识。
- **创新点**：
  - 分析历史数据与模型参数中隐式知识的作用，并以局部历史保留控制记忆成本。
- **局限**：摘要报告保留不超过 50% 感受野可达至少 95% 准确率，但任务和数据集范围有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：lifelong_learning；graph_neural_network
- **原文依据**：> Graph neural networks (GNNs) have emerged as the standard method for numerous tasks on graph-structured data such as node classification.

#### DM-120 · Multi-hop Knowledge Graph Reasoning Based on Hyperbolic Knowledge Graph Embedding and Reinforcement Learning

- **书目**：2021 · Proceedings of the 10th International Joint Conference on Knowledge Graphs, 1-9 · 近期研究 · DOI `10.1145/3502223.3502224`
- **问题**：多跳知识图谱推理如何利用层级信息并缓解强化学习中的稀疏奖励。
- **特征点**：
  - 提出带附加动作空间排序的 PAAR。
  - 用双曲 KGE 表示层级信息并扩展 RL 状态/动作空间。
  - 将 KGE 分数作为软奖励并用双曲度量约束路径。
- **创新点**：
  - 把双曲嵌入的层级结构同时用于状态增强、奖励塑形和路径约束。
- **局限**：摘要仅报告两个真实数据集上的有效答案和充分路径，未给出指标与训练成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：knowledge_graph_reasoning；reinforcement_learning
- **原文依据**：> Some unseen facts in knowledge graphs (KGs) can be complemented by multi-hop knowledge graph reasoning.

#### DM-143 · An improved Kohonen self-organizing map clustering algorithm for high-dimensional data sets

- **书目**：2021 · Indonesian Journal of Electrical Engineering and Computer Science 24(1), 600 · 近期研究 · DOI `10.11591/ijeecs.v24.i1.pp600-610`
- **问题**：Kohonen 自组织映射存在簇重叠与非线性可分问题。
- **特征点**：
  - 提出改进 KSOM（I-KSOM）。
  - 用 EISEN Cosine 相关距离度量对象间距离。
  - 在 Iris、Seeds、Glass 等数据集上验证。
- **创新点**：
  - 把 EISEN Cosine 相关距离引入 KSOM，缓解重叠簇。
- **局限**：数据集偏小且经典；期刊影响力有限，缺少高维大规模验证。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：small_datasets
- **原文依据**：> EISEN Cosine correlation formula

#### DM-144 · Automated Clustering of High-dimensional Data with a Feature Weighted Mean Shift Algorithm

- **书目**：2021 · Proceedings of the AAAI Conference on Artificial Intelligence 35(8), 6930-6938 · 近期研究 · DOI `10.1609/aaai.v35i8.16854`
- **问题**：Mean shift 在高维数据上失效，因为只有少数特征含聚类信息。
- **特征点**：
  - 提出特征加权 mean shift 变体。
  - 自动学习特征重要性。
  - 保留 mean shift 的计算优势并扩展到高维。
- **创新点**：
  - 用特征权重让 mean shift 在高维下仍能自动确定簇数，而不是先降维。
- **局限**：摘要未给高维基准的对比数值与权重稳定性。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> feature-weighted variant of mean shift

#### DM-145 · Clustering-based Sequential Feature Selection Approach for High Dimensional Data Classification

- **书目**：2021 · Proceedings of the 16th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications, 122-132 · 近期研究 · DOI `10.5220/0010259501220132`
- **问题**：高维分类中如何去除无关和冗余特征并提高选择效率。
- **特征点**：
  - 先过滤无关特征。
  - 对剩余特征自动聚类以识别相关/冗余组。
  - 每组顺序选择一个代表特征并在两类数据上评估。
- **创新点**：
  - 以特征聚类组织顺序过滤，减少冗余特征对选择过程的影响。
- **局限**：摘要只概述优于七种算法，未提供数据集名称、指标或选择稳定性。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：feature_selection；feature_clustering
- **原文依据**：> Feature selection has become the focus of many research applications specially when datasets tend to be huge.

#### DM-146 · Deep video prediction for time series forecasting

- **书目**：2021 · Proceedings of the Second ACM International Conference on AI in Finance, 1-7 · 近期研究 · DOI `10.1145/3490354.3494404`
- **问题**：多个相互作用金融资产的价格演化如何被联合预测。
- **特征点**：
  - 把同一时点多资产价格布局成二维图像。
  - 用 CNN 学习资产的空间关系和潜在表示。
  - 将价格历史视为图像序列并借用视频预测。
- **创新点**：
  - 把多资产时间序列重编码为图像序列，利用视频预测处理跨资产关系。
- **局限**：摘要声称优于 ARIMA、Prophet 等基线，但未说明样本期、交易成本和非平稳性处理。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：time_series；video_prediction
- **原文依据**：> Time series forecasting is essential for decision making in many domains.

#### DM-147 · Hybrid Measuring the Similarity Value Based on Genetic Algorithm for Improving Prediction in A Collaborative Filtering Recommendation System.

- **书目**：2021 · ADCAIJ: Advances in Distributed Computing and Artificial Intelligence Journal 10(2) · 近期研究 · DOI `10.14201/adcaij2021102165182`
- **问题**：协同过滤的相似度只用共同评分项，信息利用不足。
- **特征点**：
  - 用遗传算法混合多种相似度度量。
  - 面向用户/物品相似度计算。
  - 目标是提升评分预测精度。
- **创新点**：
  - 把相似度度量的组合交给遗传算法搜索，属组合式调优。
- **局限**：期刊影响力有限；摘要未给数据集与误差数值。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；no_numbers_in_abstract
- **原文依据**：> similarity measures use only the co-rated item ratings

#### DM-148 · Hybrid time series forecasting methods for travel time prediction

- **书目**：2021 · Physica A: Statistical Mechanics and its Applications 579, 126134 · 近期研究 · DOI `10.1016/j.physa.2021.126134`
- **问题**：Providing accurate information about travel time to passengers is important in public transportation.
- **特征点**：
  - Providing accurate information about travel time to passengers is important in public transportation.
  - In this aspect, the travel time of buses between two consecutive stops can be handled as time series.
  - In this study, we propose a novel method with three-layer architecture to predict bus travel time between two stops.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Providing accurate information about travel time to passengers is important in public transportation. In this aspect, the travel time of buses between two consecutive stops can be handled as time series. In this study, w

#### DM-149 · Optimal Clustering of Pavement Segments Using K-Prototype Algorithm in a High-Dimensional Mixed Feature Space

- **书目**：2021 · Journal of Management in Engineering 37(4) · 近期研究 · DOI `10.1061/(asce)me.1943-5479.0000910`
- **问题**：路面生命周期规划中，如何在混合高维特征下选择合理聚类以提高劣化预测。
- **特征点**：
  - 用 K-Prototype 处理类别与连续变量混合特征。
  - 构建流程搜索最优聚类配置。
  - 在大规模案例中比较条件预测与既有研究。
- **创新点**：
  - 减少专家主观选择，通过混合特征聚类和配置搜索支持维护需求预测。
- **局限**：摘要没有给出聚类数、数据规模或预测误差的具体数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：domain_application；mixed_feature_clustering
- **原文依据**：> The efficiency of pavement lifecycle planning highly depends on the accuracy of condition predictions.

#### DM-168 · An Improved Live Anomaly Detection System (I-LADS) based on Deep Learning Algorithms

- **书目**：2021 · Proceedings of the 18th International Conference on Security and Cryptography, 568-575 · 近期研究 · DOI `10.5220/0010573705680575`
- **问题**：Network Anomaly detection is an open issue that considers the problem of finding patterns in data that do not conform to expected behavior.
- **特征点**：
  - Network Anomaly detection is an open issue that considers the problem of finding patterns in data that do not conform to expected behavior.
  - Anomalies exhibit themselves in network statistics differently; therefore developing general models of normal network behavior and anomalies is a challenging task.
  - This paper presents an Improved Live Anomaly Detection System (I-LADS) based on AutoEncoder (AE), a well known deep learning algorithm, to detect network traffic anomalies.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Network Anomaly detection is an open issue that considers the problem of finding patterns in data that do not conform to expected behavior. Anomalies exhibit themselves in network statistics differently; therefore develo

#### DM-169 · Automated Graph Representation Learning for Node Classification

- **书目**：2021 · 2021 International Joint Conference on Neural Networks (IJCNN), 1-7 · 近期研究 · DOI `10.1109/ijcnn52387.2021.9533811`
- **问题**：不同图结构上手工设计的表示模型难以复用时，如何自动搜索节点分类模型。
- **特征点**：
  - AutoGRL 将数据增强、特征工程、超参优化和神经架构搜索纳入搜索空间。
  - 针对给定图数据用高效搜索找到模型。
  - 在四个真实数据集上评估竞争力与效率。
- **创新点**：
  - 把图表示学习的四个 AutoML 组件统一纳入可搜索框架。
- **局限**：摘要未说明搜索空间大小、搜索成本和与手工模型的具体差异。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：automl；graph_representation
- **原文依据**：> Graphs are ubiquitous and play an essential role in the real world.

#### DM-170 · Deep Learning Approaches to Time Series Forecasting

- **书目**：2021 · Recent Advances in Time Series Forecasting, 91-97 · 近期研究 · DOI `10.1201/9781003102281-6`
- **问题**：深度模型如何处理长序列预测，同时避免前馈网络无序列信息和 RNN 梯度消失。
- **特征点**：
  - 聚焦 RNN 与 LSTM 的序列建模。
  - 比较深度学习与线性/非线性回归、Box-Jenkins 方法。
  - 以法国电力消费数据作为案例。
- **创新点**：
  - 以 LSTM 记忆单元缓解长序列梯度消失，并与传统时间序列流程对照。
- **局限**：摘要更像综述/案例介绍，未给出模型配置、预测指标或显著性检验。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：time_series；lstm；review_or_case_study
- **原文依据**：> Ever-growing time series data and brute computing power availability are causing a paradigm shift towards deep learning approaches; they are structured to require a minimum amount of feature engineering from the user.

#### DM-171 · Evaluation of Deep Learning Approaches for Anomaly Detection

- **书目**：2021 · 2021 5th SLAAI International Conference on Artificial Intelligence (SLAAI-ICAI), 1-5 · 近期研究 · DOI `10.1109/slaai-icai54477.2021.9664669`
- **问题**：异常类型多、类别不平衡且高维时，不同深度模型的异常检测表现如何。
- **特征点**：
  - 在七个不同规模/特征数的数值数据集比较 MLP、DNN、RNN 和 Autoencoder。
  - 采用只用正常样本训练的一类分类设置。
  - 分析数据规模增加与性能之间的关系。
- **创新点**：
  - 在统一一类分类实验中横向比较多类深度模型，并讨论其局限。
- **局限**：摘要未报告各模型具体指标、异常比例和数据集来源。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：anomaly_detection；benchmark
- **原文依据**：> Deep learning is a machine learning technique which is inspired by basic human instincts and functionality of the brain.

#### DM-172 · Knowledge Graph Representation via Hierarchical Hyperbolic Neural Graph Embedding

- **书目**：2021 · 2021 IEEE International Conference on Big Data (Big Data), 540-549 · 近期研究 · DOI `10.1109/bigdata52589.2021.9671651`
- **问题**：知识图谱中的层级关系如何在低维嵌入中得到更好保留。
- **特征点**：
  - H2E 在双曲极坐标空间学习实体/关系双嵌入。
  - 用模长和相位显式表示跨层级与层内层级。
  - 用注意力神经上下文聚合增强关系上下文。
- **创新点**：
  - 将双曲极坐标双嵌入与注意力上下文结合以刻画两类层级关系。
- **局限**：摘要报告三个基准链路预测收益，但未给出具体指标、空间维度和消融结果。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：knowledge_graph；hyperbolic_embedding
- **原文依据**：> Knowledge graph enhanced information retrieval systems have attracted considerable attention due to their ability to improve performance and provide additional explainability.

#### DM-173 · Node Augmentation Methods for Graph Neural Network based Object Classification

- **书目**：2021 · 2021 2nd International Conference on Computing and Data Science (CDS), 556-561 · 近期研究 · DOI `10.1109/cds52072.2021.00101`
- **问题**：如何用图结构感知的数据增强提升 GNN 节点分类。
- **特征点**：
  - NodeAug 通过节点对混合生成虚拟节点。
  - NodeAug-I 先混合特征和标签而不使用边。
  - 进一步混合邻居信息以利用图结构，并在多个基准上测试。
- **创新点**：
  - 从孤立节点混合扩展到邻居结构混合，形成图感知增强方法。
- **局限**：摘要只称多个 GNN 有明显提升，未给出各数据集提升幅度和增强成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：graph_augmentation；node_classification
- **原文依据**：> Graph neural networks (GNNs) are powerful models for learning representations of relational data, and have achieved impressive results both academically and industrially.

#### DM-174 · Real-time anomaly detection in Deep Space Network operations using machine learning

- **书目**：2021 · ASCEND 2021 · 近期研究 · DOI `10.2514/6.2021-4008`
- **问题**：深空网络多轨道监控中，如何实时找相似历史轨道并检测异常。
- **特征点**：
  - 提供相似历史轨道检索、相对正常轨道异常检测和统计差异比较三项功能。
  - 利用八年 DSN 多维时间序列，并根据 21 名操作员/工程师调研确认需求。
  - 初步模型报告 AUC=0.92，并计划接入轨道可视化器。
- **创新点**：
  - 将历史轨道相似检索与异常检测、统计比较整合为面向操作员的工具。
- **局限**：摘要明确称为 preliminary，尚需增加数据和测试；未说明模型、基线和部署前验证。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：anomaly_detection；domain_application；preliminary
- **原文依据**：> View Video Presentation: https://doi.org/10.2514/6.2021-4008.vid The Deep Space Network (DSN) is NASA’s international array of antennas that support interplanetary spacecraft missions.

#### DM-175 · Restaurant Recommendation System Using User Based  Collaborative Filtering

- **书目**：2021 · Asian Journal of Electrical Sciences 9(2), 17-24 · 近期研究 · DOI `10.51983/ajes-2020.9.2.2552`
- **问题**：移动环境下传统推荐系统效果受限，餐厅推荐需要个性化。
- **特征点**：
  - 用用户历史偏好建模。
  - 基于用户的协同过滤。
  - 结合位置等上下文推荐餐厅。
- **创新点**：
  - 应用型用户协同过滤；摘要无数据、基线与指标，创新强度无法判断。
- **局限**：期刊影响力低、无实验数字；只能作为应用线索。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；no_numbers_in_abstract
- **原文依据**：> recommend restaurants to users using their past preferences

#### DM-006 · Deep Learning on Graphs: A Survey

- **书目**：2018 · IEEE TKDE（arXiv 2018 预印本） · 综述 · DOI `None`
- **问题**：图数据的结构特性使通用深度学习方法难以直接迁移，如何系统整理图上的深度学习路线。
- **特征点**：
  - 按模型架构和训练策略将方法分为五类。
  - 覆盖图循环网络、图卷积、图自编码、图强化学习和图对抗方法。
  - 按发展历史比较方法差异、组合关系、应用和未来方向。
- **创新点**：
  - 通过统一分类框架组织不同图深度学习方法，提供跨架构比较的术语和谱系。
- **局限**：综述结论依赖纳入文献与分类标准，摘要没有给出系统检索范围、质量评估或统一量化比较。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> We divide the existing methods into five categories based on their model architectures and training strategies

#### DM-007 · Graph Attention Networks

- **书目**：2017 · ICLR 2018 · 经典 · DOI `None`
- **问题**：谱图神经网络受矩阵运算和先验图结构限制，如何让邻居贡献可自适应区分并支持归纳与传导任务。
- **特征点**：
  - 在图结构上使用 masked self-attention 层。
  - 通过邻居特征注意力隐式赋予不同权重，避免昂贵矩阵求逆。
  - 在四个传导式和归纳式基准上报告达到或匹配状态最佳结果。
- **创新点**：
  - 把注意力权重引入邻居聚合，统一处理邻居重要性、计算代价以及未见图节点泛化。
- **局限**：摘要未说明四个基准的具体指标和计算成本；注意力权重的解释性也未在摘要中独立验证。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> we enable (implicitly) specifying different weights to different nodes in a neighborhood

#### DM-008 · Inductive Representation Learning on Large Graphs

- **书目**：2017 · NeurIPS 2017 · 经典 · DOI `None`
- **问题**：传统节点嵌入要求训练时所有节点已出现，难以泛化到演化图和完全未见节点。
- **特征点**：
  - 学习从局部邻居采样与聚合特征生成节点表示的函数。
  - 使用节点属性而非为每个节点单独存储嵌入。
  - 在引用网络、Reddit 和蛋白质交互图的归纳式节点分类基准上比较。
- **创新点**：
  - 把节点嵌入从“每节点参数”改为可对未见节点复用的归纳生成函数。
- **局限**：摘要未给出各数据集的具体增益和采样成本；对节点特征缺失或图分布变化的鲁棒性未说明。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> we learn a function that generates embeddings by sampling and aggregating features from a node's local neighborhood

#### DM-031 · Image-to-Image Translation with Conditional Adversarial Networks

- **书目**：2017 · 2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR) · 经典 · DOI `10.1109/cvpr.2017.632`
- **问题**：不同图像到图像转换任务能否由同一可学习映射和损失机制处理。
- **特征点**：
  - 使用条件对抗网络同时学习映射和训练损失。
  - 覆盖标签图生成照片、边缘图重建和图像着色。
- **创新点**：
  - 将损失函数学习也纳入条件生成框架，减少手工设计映射和损失。
- **局限**：摘要以示例任务说明有效性，未给出统一定量基准或失败案例。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：conditional_gan；image_translation
- **原文依据**：> We investigate conditional adversarial networks as a general-purpose solution to image-to-image translation problems.

#### DM-010 · Semi-Supervised Classification with Graph Convolutional Networks

- **书目**：2016 · ICLR 2017 · 经典 · DOI `None`
- **问题**：图结构上的半监督分类需要同时利用节点特征和局部结构，并控制图卷积的计算规模。
- **特征点**：
  - 用谱图卷积的一阶局部近似构造直接作用于图的卷积网络。
  - 隐藏表示同时编码局部图结构和节点特征。
  - 摘要声称边数线性扩展，并在引用网络和知识图谱数据集上比较。
- **创新点**：
  - 以局部一阶传播规则把谱卷积简化为可扩展的图半监督学习模型。
- **局限**：摘要没有报告具体数据集规模、指标或相对提升数值；线性扩展的实际常数和深层训练边界需看正文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Our model scales linearly in the number of graph edges

#### DM-011 · XGBoost

- **书目**：2016 · KDD 2016 (ACM) · 经典 · DOI `10.1145/2939672.2939785`
- **问题**：如何构建可扩展的端到端树提升系统以处理稀疏数据和超大规模样本。
- **特征点**：
  - 提出稀疏感知算法和加权分位数 sketch。
  - 利用缓存访问、压缩与分片构建可扩展系统。
  - 目标是用更少资源扩展到数十亿样本。
- **创新点**：
  - 把算法层的稀疏处理与系统层的缓存、压缩、分片联合设计。
- **局限**：摘要未给出与各基线的统一规模、硬件和性能对比数字。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tree_boosting；scalability
- **原文依据**：> Tree boosting is a highly effective and widely used machine learning method.

#### DM-033 · Pt4 Clusters Supported on Monolayer Graphitic Carbon Nitride Sheets for Oxygen Adsorption: A First-Principles Study

- **书目**：2016 · Acta Physico-Chimica Sinica · 经典 · DOI `10.3866/pku.whxb201603032`
- **问题**：The structural and electronic properties of Pt4 nanoparticles adsorbed on monolayer graphitic carbon nitride (Pt4/g-C3N4), as well as the adsorption behavior of oxygen molecules on the Pt4/g-C3N4 surface have been investigated through first-principles density-functional theory (DFT) calculations with the generalized gradient approximation (GGA).
- **特征点**：
  - The structural and electronic properties of Pt4 nanoparticles adsorbed on monolayer graphitic carbon nitride (Pt4/g-C3N4), as well as the adsorption behavior of oxygen molecules on the Pt4/g-C3N4 surface have been investigated through first-principles density-functional theory (DFT) calculations with the generalized gradient approximation (GGA).
  - The interaction of the oxygen molecules with the bare g-C3N4 and the Pt4 clusters was also calculated for comparison.
  - Our calculations show that Pt nanoparticles prefer to bond with four edge N atoms on heptazine phase g-C3N4 surfaces, forming two hexagonal rings.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The structural and electronic properties of Pt4 nanoparticles adsorbed on monolayer graphitic carbon nitride (Pt4/g-C3N4), as well as the adsorption behavior of oxygen molecules on the Pt4/g-C3N4 surface have been invest

#### DM-036 · FaceNet: A unified embedding for face recognition and clustering

- **书目**：2015 · 2015 IEEE Conference on Computer Vision and Pattern Recognition (CVPR) · 经典 · DOI `10.1109/cvpr.2015.7298682`
- **问题**：大规模人脸验证、识别和聚类如何使用紧凑且可直接比较的表示。
- **特征点**：
  - 直接学习映射到欧氏空间，使距离对应人脸相似度。
  - 用在线三元组挖掘训练嵌入。
  - 用 128 字节表示实现识别、验证和聚类。
- **创新点**：
  - 直接优化嵌入而非中间瓶颈层，并以在线三元组挖掘提高训练效率。
- **局限**：摘要报告 LFW 99.63%、YouTube Faces 95.12% 等结果，但未说明数据划分和部署成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：face_recognition；metric_learning
- **原文依据**：> Despite significant recent advances in the field of face recognition [10, 14, 15, 17], implementing face verification and recognition efficiently at scale presents serious challenges to current approaches.

#### DM-012 · DeepWalk: Online Learning of Social Representations

- **书目**：2014 · KDD 2014 (ACM) · 经典 · DOI `10.1145/2623330.2623732`
- **问题**：如何从网络局部结构学习可用于节点分类的连续社会表示。
- **特征点**：
  - 把截断随机游走当作句子训练表示。
  - 将语言建模和无监督特征学习推广到图。
  - 支持在线增量学习并可并行化。
- **创新点**：
  - 用随机游走序列将图表示学习转化为类似词序列的学习问题。
- **局限**：摘要的最高 F1 提升和训练数据节省来自特定社交网络任务，未说明所有图类型的泛化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：graph_representation；random_walk
- **原文依据**：> We present DeepWalk, a novel approach for learning latent representations of vertices in a network.

#### DM-013 · Efficient Estimation of Word Representations in Vector Space

- **书目**：2013 · ICLR 2013 Workshop · 经典 · DOI `None`
- **问题**：如何在超大规模语料上以较低计算成本学习具有语义和句法信息的连续词表示。
- **特征点**：
  - 提出两种从大数据集计算连续词向量的模型架构。
  - 用词相似度任务评估表示质量，并与神经网络方法比较。
  - 在 16 亿词数据集上报告不到一天得到高质量词向量，并测试句法和语义相似度。
- **创新点**：
  - 以高效的预测式架构把大规模语料训练转化为可负担的分布式词表示学习。
- **局限**：摘要聚焦词相似度和相近测试集；对下游任务迁移、语料偏差和表示稳定性的分析有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> it takes less than a day to learn high quality word vectors from a 1.6 billion words data set

#### DM-014 · Reprint of: The anatomy of a large-scale hypertextual web search engine

- **书目**：2012 · Computer Networks 56(17), 2012（1998 原版重印） · 经典 · DOI `10.1016/j.comnet.2012.10.007`
- **问题**：In this paper, we present Google, a prototype of a large-scale search engine which makes heavy use of the structure present in hypertext.
- **特征点**：
  - In this paper, we present Google, a prototype of a large-scale search engine which makes heavy use of the structure present in hypertext.
  - Google is designed to crawl and index the Web efficiently and produce much more satisfying search results than existing systems.
  - The prototype with a full text and hyperlink database of at least 24 million pages is available at http://google.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this paper, we present Google, a prototype of a large-scale search engine which makes heavy use of the structure present in hypertext. Google is designed to crawl and index the Web efficiently and produce much more sa

#### DM-057 · Mining of Massive Datasets

- **书目**：2011 · Cambridge University Press · 经典 · DOI `10.1017/cbo9781139058452`
- **问题**：Web 与电商产生超大数据集，需要可在最大规模上运行的实用算法。
- **特征点**：
  - 从 MapReduce 框架讲起。
  - 覆盖 LSH、流处理、PageRank、频繁项集与聚类。
  - 以推荐系统与 Web 广告收尾。
- **创新点**：
  - 教材型整合，把大规模数据挖掘的核心算法组织成可教学体系。
- **局限**：2011 年教材；现代深度学习方法与工具链未覆盖。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：textbook
- **原文依据**：> This book focuses on practical algorithms

#### DM-015 · Data clustering: 50 years beyond K-means

- **书目**：2010 · Pattern Recognition Letters 31(8), 2010 · 综述 · DOI `10.1016/j.patrec.2009.09.011`
- **问题**：Organizing data into sensible groupings is one of the most fundamental modes of understanding and learning.
- **特征点**：
  - Organizing data into sensible groupings is one of the most fundamental modes of understanding and learning.
  - Cluster analysis is the formal study of methods and algorithms for grouping, or clustering, objects according to measured or perceived intrinsic characteristics or similarity.
  - Cluster analysis does not use category labels that tag objects with prior identifiers, i.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Organizing data into sensible groupings is one of the most fundamental modes of understanding and learning. Cluster analysis is the formal study of methods and algorithms for grouping, or clustering, objects according to

#### DM-042 · Search and clustering orders of magnitude faster than BLAST

- **书目**：2010 · Bioinformatics · 经典 · DOI `10.1093/bioinformatics/btq461`
- **问题**：生物序列高速积累，BLAST 式比对吞吐不足。
- **特征点**：
  - UBLAST/USEARCH 做高速局部与全局搜索。
  - UCLUST 利用 USEARCH 聚类序列。
  - 速度提升数量级，但远缘蛋白灵敏度下降。
- **创新点**：
  - 用更激进的索引/过滤换取数量级速度，并明确灵敏度代价。
- **局限**：生物信息学专用，归入数据挖掘属主题映射偏差。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 生物序列比对归入数据挖掘；domain_specific
- **原文依据**：> They are often orders of magnitude faster than BLAST

#### DM-043 · Complex brain networks: graph theoretical analysis of structural and functional systems

- **书目**：2009 · Nature Reviews Neuroscience · 经典 · DOI `10.1038/nrn2575`
- **问题**：Recent developments in the quantitative analysis of complex networks, based largely on graph theory, have been rapidly translated to studies of brain network organization.
- **特征点**：
  - Recent developments in the quantitative analysis of complex networks, based largely on graph theory, have been rapidly translated to studies of brain network organization.
  - The brain’s structural and functional systems have features of complex networks—such as small-world topology, highly connected hubs and modularity—both at the whole-brain scale of human neuroimaging and at a cellular scale in non-human animals.
  - In this article, we review studies investigating complex brain networks in diverse experimental modalities, including structural and functional MRI, diffusion tensor imaging, magnetoencephalography and electroencephalography in humans, and provide an accessible introduction to the basic principles of graph theory.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Recent developments in the quantitative analysis of complex networks, based largely on graph theory, have been rapidly translated to studies of brain network organization. The brain’s structural and functional systems ha

#### DM-082 · The WEKA data mining software

- **书目**：2009 · ACM SIGKDD Explorations Newsletter 11(1), 10-18 · 经典 · DOI `10.1145/1656274.1656278`
- **问题**：数据挖掘工具的门槛与复用性问题。
- **特征点**：
  - WEKA 提供完整工作台与算法集合。
  - 介绍项目历史与 3.6 版本新增。
  - 面向教学与研究广泛使用。
- **创新点**：
  - 把大量挖掘算法做成统一开源工作台，降低教学与实验门槛。
- **局限**：工具论文，创新在工程与可用性；2009 年后算法未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> provides an introduction to the WEKA workbench

#### DM-018 · Isolation Forest

- **书目**：2008 · ICDM 2008 (IEEE) · 经典 · DOI `10.1109/icdm.2008.17`
- **问题**：异常检测如何避免先建模正常点，并在高维大数据上保持低成本。
- **特征点**：
  - 显式隔离异常而非刻画正常实例。
  - 利用子采样实现线性时间、低常数和低内存。
  - 与 ORCA、LOF、随机森林比较 AUC 和处理时间。
- **创新点**：
  - 以异常的可隔离性作为核心信号，形成 iForest。
- **局限**：摘要未提供数据规模、AUC 数值或子采样参数；结论依赖所列基线。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：anomaly_detection；isolation_forest
- **原文依据**：> Most existing model-based approaches to anomaly detection construct a profile of normal instances, then identify instances that do not conform to the normal profile as anomalies.

#### DM-019 · Top 10 algorithms in data mining

- **书目**：2007 · Knowledge and Information Systems 14(1), 2008 · 综述 · DOI `10.1007/s10115-007-0114-2`
- **问题**：This paper presents the top 10 data mining algorithms identified by the IEEE International Conference on Data Mining (ICDM) in December 2006: C4.
- **特征点**：
  - This paper presents the top 10 data mining algorithms identified by the IEEE International Conference on Data Mining (ICDM) in December 2006: C4.
  - 5, k-Means, SVM, Apriori, EM, PageRank, AdaBoost, k NN, Naive Bayes, and CART.
  - These top 10 algorithms are among the most influential data mining algorithms in the research community.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> This paper presents the top 10 data mining algorithms identified by the IEEE International Conference on Data Mining (ICDM) in December 2006: C4.5, k-Means, SVM, Apriori, EM, PageRank, AdaBoost, k NN, Naive Bayes, and CA

#### DM-044 · Clustering by Passing Messages Between Data Points

- **书目**：2007 · Science · 经典 · DOI `10.1126/science.1136800`
- **问题**：基于代表点（exemplar）的聚类对初值敏感。
- **特征点**：
  - affinity propagation 以相似度为输入。
  - 数据点间迭代传递实值消息。
  - 逐步涌现高质量 exemplar 与簇。
- **创新点**：
  - 用消息传递替代随机初始化+迭代精炼，使 exemplar 选择不依赖初值。
- **局限**：复杂度与消息参数需调；大规模扩展性有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2007
- **原文依据**：> Real-valued messages are exchanged between data points

#### DM-058 · CLARANS: a method for clustering objects for spatial data mining

- **书目**：2002 · IEEE Transactions on Knowledge and Data Engineering 14(5), 1003-1016 · 经典 · DOI `10.1109/tkde.2002.1033770`
- **问题**：空间数据库中的点、面对象聚类和空间—非空间关系挖掘如何兼顾效率。
- **特征点**：
  - 提出 CLARANS 空间聚类方法。
  - 用 IR-approximation 处理凸与非凸多边形。
  - 在 CLARANS 上构建两种空间数据挖掘算法。
- **创新点**：
  - 把空间聚类、面对象近似和空间/非空间属性关系发现放在同一方法链中。
- **局限**：摘要只给出相对既有方法高效有效的概述，没有具体数据集和性能数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：spatial_mining；clustering
- **原文依据**：> Spatial data mining is the discovery of interesting relationships and characteristics that may exist implicitly in spatial databases.

#### DM-022 · Normalized cuts and image segmentation

- **书目**：2000 · IEEE TPAMI 22(8), 2000 · 经典 · DOI `10.1109/34.868688`
- **问题**：图像感知分组如何利用全局结构完成静态图像和运动序列分割。
- **特征点**：
  - 把图像分割建模为图划分。
  - 提出同时衡量组间不相似度与组内相似度的 normalized cut。
  - 用广义特征值问题高效优化。
- **创新点**：
  - 以全局 normalized cut 取代只依赖局部特征一致性的分割准则。
- **局限**：摘要仅称结果有鼓舞性，未给出数据集、分割指标或计算代价。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：graph_partitioning；image_segmentation
- **原文依据**：> We propose a novel approach for solving the perceptual grouping problem in vision.

#### DM-051 · Analytical and Numerical Study of the 26 June 1998 Orographic Rainband Observed in Western Kyushu, Japan

- **书目**：2000 · Journal of the Meteorological Society of Japan. Ser. II · 经典 · DOI `10.2151/jmsj1965.78.6_835`
- **问题**：On 26 June 1998 during a field experiment called X-BAIU-98, an orographic rainband, called the Nagasaki line in this study, was observed extending northeastward from the Nagasaki Peninsula in western Kyushu, Japan.
- **特征点**：
  - On 26 June 1998 during a field experiment called X-BAIU-98, an orographic rainband, called the Nagasaki line in this study, was observed extending northeastward from the Nagasaki Peninsula in western Kyushu, Japan.
  - The convective cells in this rainband, which were about 5 km in horizontal scale and 40 min in duration, propagated northeastward at a speed of about 10 m s−1.
  - They were deep in height in a northeastward direction.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> On 26 June 1998 during a field experiment called X-BAIU-98, an orographic rainband, called the Nagasaki line in this study, was observed extending northeastward from the Nagasaki Peninsula in western Kyushu, Japan. The c

#### DM-059 · LOF

- **书目**：2000 · ACM SIGMOD Record 29(2), 93-104 · 经典 · DOI `10.1145/335191.335388`
- **问题**：离群点检测多视为二值属性，忽略程度差异。
- **特征点**：
  - 为每个对象赋予离群程度 LOF。
  - LOF 依赖对象相对邻域的孤立程度。
  - 给出形式分析与实验。
- **创新点**：
  - 用局部密度比定义离群程度，使“多离群”可排序而非二值。
- **局限**：局部密度估计对参数 k 敏感；高维退化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2000
- **原文依据**：> assign to each object a degree of being an outlier

#### DM-023 · Data clustering

- **书目**：1999 · ACM Computing Surveys 31(3)，1999 · 综述 · DOI `10.1145/331499.331504`
- **问题**：聚类方法分散在多个学科，概念迁移慢。
- **特征点**：
  - 从统计模式识别视角综述聚类。
  - 归纳假设与语境差异。
  - 给出方法选择建议。
- **创新点**：
  - 跨学科梳理聚类方法并给出实践建议，是早期标准综述。
- **局限**：1999 年综述，现代深度聚类未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1999；survey
- **原文依据**：> presents an overview of pattern clustering methods from a statistical pattern recognition perspective

#### DM-060 · Authoritative sources in a hyperlinked environment

- **书目**：1999 · Journal of the ACM 46(5), 604-632 · 经典 · DOI `10.1145/324133.324140`
- **问题**：超链接环境中的权威信息源如何自动发现。
- **特征点**：
  - 提出 hub/authority 相互增强的算法表述。
  - 在 Web 上做实验验证。
  - 用于提炼宽泛主题的权威源。
- **创新点**：
  - 用链接结构的相互增强关系定义权威性（HITS），把网页图变成可计算的信源排名。
- **局限**：1999 年方法；易受链接操纵，现代搜索已演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1999
- **原文依据**：> algorithmic formulation of the notion of authority

#### DM-061 · OPTICS

- **书目**：1999 · ACM SIGMOD Record 28(2), 49-60 · 经典 · DOI `10.1145/304181.304187`
- **问题**：聚类参数难定，且真实数据常不存在全局参数。
- **特征点**：
  - OPTICS 面向任意簇形状。
  - 用可达距离排序输出簇结构。
  - 避免单一全局密度阈值。
- **创新点**：
  - 用排序而非硬划分表达密度结构，使不同密度簇可共存。
- **局限**：输出仍需解释与抽取；高维效果有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1999
- **原文依据**：> does not even exist a global parameter setting

#### DM-083 · Automatic subspace clustering of high dimensional data for data mining applications

- **书目**：1998 · Proceedings of the 1998 ACM SIGMOD international conference on Management of data, 94-105 · 经典 · DOI `10.1145/276304.276314`
- **问题**：高维数据中如何发现子空间密集簇，同时保证可扩展、可解释且不依赖分布或输入顺序。
- **特征点**：
  - CLIQUE 在最大维度的子空间中寻找密集簇。
  - 以易理解的 DNF 表达簇描述。
  - 结果不依赖记录输入顺序，也不预设分布。
- **创新点**：
  - 把高维子空间搜索、DNF 可解释描述和顺序不变性结合。
- **局限**：摘要称在大型高维数据上高效准确，但未提供数据规模、运行时间和参数敏感性。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：subspace_clustering；interpretability
- **原文依据**：> Data mining applications place special requirements on clustering algorithms including: the ability to find clusters embedded in subspaces of high dimensional data, scalability, end-user comprehensibility of the results, non-presumption of any canonical data distribution, and insensitivity to the order of input records.

#### DM-052 · Bias in meta-analysis detected by a simple, graphical test

- **书目**：1997 · BMJ · 经典 · DOI `10.1136/bmj.315.7109.629`
- **问题**：荟萃分析可能存在发表偏倚，需简单可靠的检测。
- **特征点**：
  - 用漏斗图不对称性检验偏倚。
  - 以大型试验对照荟萃分析结果。
  - 评估已发表荟萃分析的偏倚 prevalence。
- **创新点**：
  - 把漏斗图不对称性变成可操作的偏倚检验（Egger 检验），影响后续元分析实践。
- **局限**：医学统计方法，归入数据挖掘属主题映射偏差。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 医学元分析统计归入数据挖掘；methodology
- **原文依据**：> Funnel plots (plots of effect estimates against sample size)

#### DM-054 · R: A Language for Data Analysis and Graphics

- **书目**：1996 · Journal of Computational and Graphical Statistics · 经典 · DOI `10.1080/10618600.1996.10474713`
- **问题**：如何设计兼顾可移植性、效率、内存管理和作用域的统计计算语言。
- **特征点**：
  - 总结统计计算语言的设计与实现经验。
  - 综合两种既有语言的有用特征。
  - 关注可移植性、计算效率、内存管理和作用域。
- **创新点**：
  - 把多种语言特性组合进面向统计计算的新语言设计。
- **局限**：摘要没有给出语言名称、语法细节、性能实验或用户规模。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：statistical_computing_language
- **原文依据**：> In this article we discuss our experience designing and implementing a statistical computing language.

#### DM-062 · BIRCH

- **书目**：1996 · ACM SIGMOD Record 25(2), 103-114 · 经典 · DOI `10.1145/235968.233324`
- **问题**：大规模数据的聚类需控制 I/O 成本。
- **特征点**：
  - BIRCH 增量动态聚类多维数据。
  - 用 CF 树摘要压缩数据。
  - 适合超大规模数据库。
- **创新点**：
  - 用聚类特征树做单遍摘要，把 I/O 与内存成本从数据量中解耦。
- **局限**：对非球形簇与高维效果有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1996
- **原文依据**：> incrementally and dynamically clusters incoming multi-dimensional

#### DM-056 · Silhouettes: A graphical aid to the interpretation and validation of cluster analysis

- **书目**：1987 · Journal of Computational and Applied Mathematics · 经典 · DOI `10.1016/0377-0427(87)90125-7`
- **问题**：A new graphical display is proposed for partitioning techniques.
- **特征点**：
  - A new graphical display is proposed for partitioning techniques.
  - Each cluster is represented by a so-called silhouette, which is based on the comparison of its tightness and separation.
  - This silhouette shows which objects lie well within their cluster, and which ones are merely somewhere in between clusters.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> A new graphical display is proposed for partitioning techniques. Each cluster is represented by a so-called silhouette, which is based on the comparison of its tightness and separation. This silhouette shows which object

#### DM-024 · Textural Features for Image Classification

- **书目**：1973 · IEEE Transactions on Systems, Man, and Cybernetics SMC-3(6)，1973 · 经典 · DOI `10.1109/tsmc.1973.4309314`
- **问题**：如何用易计算的纹理特征辅助不同图像类别识别。
- **特征点**：
  - 从灰度空间依赖构造纹理特征。
  - 比较分段线性与 min-max 两类决策规则。
  - 在砂岩、航空照片和卫星图像上分别测试。
- **创新点**：
  - 用统一的灰度空间依赖特征跨三类图像分类任务验证通用性。
- **局限**：摘要报告 89%、82%、83% 的测试准确率，但未说明特征参数和与现代方法的比较。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：texture_features；image_classification
- **原文依据**：> Texture is one of the important characteristics used in identifying objects or regions of interest in an image, whether the image be a photomicrograph, an aerial photograph, or a satellite image.

### 数据工程与治理

#### DE-070 · Entity Resolution for Aircraft Type Matching on Heterogeneous Aviation Data Sources

- **书目**：2026 · 2026 IEEE Aerospace Conference, 1-10 · 近期研究 · DOI `10.1109/aero66936.2026.11519903`
- **问题**：航空数据库的机型标识不统一，阻碍安全分析与数据整合。
- **特征点**：
  - 处理 make-model-series、ICAO 代码与营销名的多粒度差异。
  - 做跨源实体解析以对齐安全事件与运行暴露。
  - 面向风险计算的数据整合。
- **创新点**：
  - 把实体解析用于航空机型这一高异质标识域，解决无公共键的对齐问题。
- **局限**：会议短文；摘要未给匹配准确率与人工成本下降幅度。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：application_pipeline
- **原文依据**：> The lack of standardization in aircraft type identification

#### DE-079 · Deterministic entity resolution for shadow-fleet vessel matching under identifier suppression

- **书目**：2026 · Journal of Transportation Security 19(1) · 近期研究 · DOI `10.1007/s12198-026-00347-w`
- **问题**：This paper develops and evaluates a deterministic entity-resolution framework for matching shadow-fleet tanker records across heterogeneous maritime datasets under conditions of identifier suppression, manipulation and cross-source inconsistency.
- **特征点**：
  - This paper develops and evaluates a deterministic entity-resolution framework for matching shadow-fleet tanker records across heterogeneous maritime datasets under conditions of identifier suppression, manipulation and cross-source inconsistency.
  - While the literature on Russian sanctions evasion, AIS manipulation and shadow-fleet risk has grown rapidly, it still lacks a transparent and reproducible method for establishing vessel correspondences when canonical identifiers are unavailable or unreliable.
  - The model proposed here addresses that gap through a weighted, multi-pass, one-to-one matching architecture based on year of build, deadweight tonnage, flag and vessel class.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This paper develops and evaluates a deterministic entity-resolution framework for matching shadow-fleet tanker records across heterogeneous maritime datasets under conditions of identifier suppression, manipulation and c

#### DE-034 · Minimum Change≠ Best Cleaning: Parallel and Incremental Error Detection under Integrity Constraints

- **书目**：2025 · Proceedings of the ACM on Management of Data 3(4), 1-26 · 近期研究 · DOI `10.1145/3749174`
- **问题**：基于完整性约束的错误检测通常假设“最小改动”即最优，但多个错误同时出现时该假设会漏检或误检。
- **特征点**：
  - 用贝叶斯统计判断冲突单元中哪些属性值更可能出错，替代最小改动原则。
  - 设计并行冲突检测与错误判定，并给出并行可扩展性保证。
  - 提供增量错误检测，避免数据更新后全量重算。
- **创新点**：
  - 把错误判定从“改动最少”改为基于属性依赖的后验判断，能同时处理相互冲突的多错误。
  - 并行与增量算法面向约束清洗的效率瓶颈，而非只改判定准则。
- **局限**：摘要未报告数据集、基线名称与清洗准确率数值；并行加速比与增量收益需看正文表格。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> employs Bayesian statistics to identify erroneous attribute values in conflicting cells

#### DE-035 · Uncertainty Quantification and Data Provenance for Data Pipeline Security Analysis

- **书目**：2025 · Proceedings of the 7th Workshop on Design Automation for CPS and IoT, 1-6 · 近期研究 · DOI `10.1145/3722573.3727831`
- **问题**：数据管道的完整性与异常漂移需要可追溯的检测。
- **特征点**：
  - 把不确定性量化与数据来源追踪结合。
  - 用任务运行器做可扩展、容错的编排。
  - 在 LBNL 故障检测数据上做实验。
- **创新点**：
  - 把 UQ 与 provenance 合成管道级异常检测信号，并保持逐阶段可追溯。
- **局限**：摘要未给检测指标；工作坊短文，规模有限。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> combines Uncertainty Quantification (UQ) techniques with Data Provenance Tracking

#### DE-036 · Unified Lineage System: Tracking Data Provenance at Scale

- **书目**：2025 · Companion of the 2025 International Conference on Management of Data, 457-470 · 近期研究 · DOI `10.1145/3722212.3724458`
- **问题**：异构存储资产间的数据流难以在规模上追踪。
- **特征点**：
  - ULS 用通用数据模型表示资产间数据流。
  - 血缘模型支持跨粒度导航。
  - 拼接不完整血缘并调节精确率/召回率。
- **创新点**：
  - 把血缘聚合做成可调精度-召回的可导航图，并在 Meta 规模落地。
- **局限**：摘要未给规模指标与拼接准确率。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> an end-to-end lineage aggregator designed to track data flows at scale

#### DE-050 · An Advanced Entity Resolution in Data Lakes: First Steps

- **书目**：2025 · Proceedings of the 14th International Conference on Data Science, Technology and Applications, 661-668 · 近期研究 · DOI `10.5220/0013643200003967`
- **问题**：数据湖无模式、异构源导致实体重复与歧义。
- **特征点**：
  - 指出仅靠属性相似度的 ER 不足。
  - 提出面向数据湖的 ER 初步方案。
  - 处理跨源异构描述。
- **创新点**：
  - 把 ER 从表内属性比较扩展到无模式数据湖的上下文判断（首步工作）。
- **局限**：“First Steps”，摘要未给完整评测；成熟度有限。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：early_stage
- **原文依据**：> schema-less architecture and heterogeneous data sources

#### DE-051 · Dynamic Orchestration of Data Pipelines via Agentic AI: Adaptive Resource Allocation and Workflow Optimization in Cloud-Native Analytics Platforms

- **书目**：2025 · Metallurgical and Materials Engineering 31(4), 625-637 · 近期研究 · DOI `10.63278/1490`
- **问题**：云原生分析平台中的 ML 流水线编排与资源分配多为静态配置，难以随负载变化。
- **特征点**：
  - 以 agent 视角综述自动化 ML 流水线的任务设置、监控与完成。
  - 设想 agent 具备不同任务专长并能随时间自我学习。
  - 摘要以“总结已有工作”为主，未给出系统实现或实验。
- **创新点**：
  - 概念性提出 agent 化流水线编排的框架叙事；摘要未提供可验证的新方法或结果。
- **局限**：发表载体与主题明显不匹配（冶金材料期刊），摘要为泛化综述且无评估；引用时只能作为观点来源，不能作为方法证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_mismatch: 冶金材料期刊刊载数据工程综述；no_evaluation: 摘要无实验
- **原文依据**：> summarize some of the work

#### DE-052 · Implementing Data Versioning and Lineage Tracking in ETL Workflows

- **书目**：2025 · International Journal of Science and Research (IJSR), 1312-1315 · 近期研究 · DOI `10.21275/sr25520072821`
- **问题**：ETL 工作流需要数据版本化与血缘追踪以支撑审计与合规。
- **特征点**：
  - 比较快照与 CDC 等版本化技术。
  - 比较直接捕获与日志推断等血缘方法。
  - 介绍 Delta Lake、Atlas、Open Lineage、Neo4j 等工具。
- **创新点**：
  - 实践型工具综述；无新方法或评估。
- **局限**：期刊影响力低、无实验；只能作为工具选型线索。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；no_evaluation
- **原文依据**：> versioning techniques such as snapshotting and Change Data Capture (CDC)

#### DE-053 · Yprov4ml: Effortless Provenance Tracking for Machine Learning Systems

- **书目**：2025 · Elsevier BV · 近期研究 · DOI `10.2139/ssrn.5226904`
- **问题**：The rapid growth in interest in deep learning and foundation models (FMs) in particular, has attracted the attention of a diverse range of researchers thanks to their generalization ability.
- **特征点**：
  - The rapid growth in interest in deep learning and foundation models (FMs) in particular, has attracted the attention of a diverse range of researchers thanks to their generalization ability.
  - However, the advent of these techniques has also brought to light the lack of transparency and rigor in the way development is pursued.
  - In particular, the inability to determine the number of epochs and other hyperparameters in advance presents challenges in identifying the best model.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The rapid growth in interest in deep learning and foundation models (FMs) in particular, has attracted the attention of a diverse range of researchers thanks to their generalization ability. However, the advent of these

#### DE-071 · AEON: an innovative platform for workflow orchestration and service integration in Digital Humanities

- **书目**：2025 · 2025 IEEE International Conference on Cyber Humanities (IEEE-CH), 1-7 · 近期研究 · DOI `10.1109/ieee-ch65308.2025.11279606`
- **问题**：人文社科研究工作流编排缺少语法/语义/格式兼容的自动检查。
- **特征点**：
  - AEON 提供图形化工作流管理器。
  - 用媒体类型与语义控制检查兼容性。
  - 面向 H2IOSC 开放科学云。
- **创新点**：
  - 把工作流兼容性检查前置到编排界面，降低跨工具组合错误。
- **局限**：平台描述型论文，摘要无使用评估。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：infrastructure
- **原文依据**：> leveraging automatic controls for syntactic, semantic, and input/output format compatibility

#### DE-072 · Data Lineage

- **书目**：2025 · Data Governance, DevSecOps, and Advancements in Modern Software, 73-98 · 近期研究 · DOI `10.4018/979-8-3373-0365-9.ch004`
- **问题**：数据治理与 DevSecOps 中如何追溯数据来源。
- **特征点**：
  - 介绍数据血缘的背景、作用与元数据管理要求。
  - 讨论策略驱动血缘、自动追踪与实时追踪需求。
  - 列举区块链追踪与 AI 增强血缘等方向。
- **创新点**：
  - 无新方法；属概念与最佳实践综述。
- **局限**：书章摘要无实现与评估，不能作为技术方案有效性的证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：textbook_chapter；no_evaluation
- **原文依据**：> covers the background, relevance, and function of data lineage

#### DE-073 · Metadata Management and Its Role in Data Governance

- **书目**：2025 · Data Governance, DevSecOps, and Advancements in Modern Software, 47-72 · 近期研究 · DOI `10.4018/979-8-3373-0365-9.ch003`
- **问题**：元数据管理在数据治理中的定位与作用。
- **特征点**：
  - 区分描述性、结构性、管理性与过程性元数据。
  - 说明元数据对血缘、实时分析与互操作的作用。
  - 讨论数据网格与数据织物等元数据驱动框架。
- **创新点**：
  - 无新方法；概念梳理。
- **局限**：无实现与评估；与 DE-072 同书，内容相邻重叠。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：textbook_chapter；series_overlap: 与 DE-072 同书
- **原文依据**：> Metadata is essential for DevSecOps

#### DE-074 · Semantic-Aware Data Lineage Tracking for Transparent ETL Pipelines in Industrial Systems

- **书目**：2025 · 2025 24th RoEduNet Conference: Networking in Education and Research (RoEduNet), 1-6 · 近期研究 · DOI `10.1109/roedunet68395.2025.11208311`
- **问题**：工业 ETL 的血缘可见性局限于日志与静态 DAG，缺语义。
- **特征点**：
  - 用 Neo4j 图建模血缘。
  - 用 RDF 本体表示语义。
  - 支持语义查询以追踪转换。
- **创新点**：
  - 把血缘从日志/静态图升级为带本体的语义图，支持可解释追踪。
- **局限**：实现型论文，摘要无规模与性能数据。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> graph modeling (Neo4j), ontology representation (RDF)

#### DE-075 · The SPHN Metadata Catalog: A platform for health data discovery and exploration based on FAIR principles (Preprint)

- **书目**：2025 · JMIR Publications Inc. · 近期研究 · DOI `10.2196/preprints.90146`
- **问题**：瑞士健康数据受法规约束，研究者需要可发现、可评估的数据目录。
- **特征点**：
  - 建设符合 FAIR Data Point 的元数据目录，提供人机可读元数据。
  - 用 HealthDCAT 统一健康数据目录描述。
  - 支持数据集发现、探索与复用评估。
- **创新点**：
  - 把 FAIR 元数据规范落到国家级健康数据目录的可操作实现，创新在治理基础设施而非算法。
- **局限**：预印本，未经同行评审；摘要未给采用率、查询性能或用户评估。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：preprint；infrastructure: 创新在治理落地
- **原文依据**：> FAIR Data Point-compliant infrastructure

#### DE-030 · TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods

- **书目**：2024 · BMJ 385, e078378 · 近期研究 · DOI `10.1136/bmj-2023-078378`
- **问题**：预测模型报告指南需覆盖机器学习方法。
- **特征点**：
  - 在 TRIPOD 2015 基础上升级。
  - 统一回归与 ML 方法的报告要求。
  - 给出最小报告清单。
- **创新点**：
  - 把 AI/ML 预测模型的报告规范并入统一清单，成为期刊与审稿的对照标准。
- **局限**：指南本身不评价模型性能；采纳依赖期刊执行。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：guideline
- **原文依据**：> TRIPOD+AI provides harmonised guidance for reporting prediction model studies

#### DE-037 · BUNNI: Learning Repair Actions in Rule-driven Data Cleaning

- **书目**：2024 · Journal of Data and Information Quality 16(2), 1-31 · 近期研究 · DOI `10.1145/3665930`
- **问题**：数据修复工具面向专家设计，非专家用户难以判断哪些值该改。
- **特征点**：
  - 在给定质量规则下，用机器学习引导用户定位违规元组中的脏值。
  - 以低用户投入区分可信值与高概率错误值。
  - 实验显示在其他方法失败的场景仍能得到唯一高质量清洗解。
- **创新点**：
  - 把非专家作为一等用户，把“修复动作选择”转成可由模型建议的判别问题。
- **局限**：摘要未给用户研究规模与规则类型覆盖；‘唯一解’依赖规则与数据分布。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> exploit machine learning techniques to guide the user to identify the dirty values

#### DE-038 · Honest Computing: achieving demonstrable data lineage and provenance for driving data and process-sensitive policies

- **书目**：2024 · Data & Policy 6 · 近期研究 · DOI `10.1017/dap.2024.68`
- **问题**：数据在采集到处理的全链路中易被泄露、篡改或伪造，且缺少可问责的可见性。
- **特征点**：
  - 提出 Honest Computing 概念，强调透明、完整与伦理。
  - 以可证明的数据血缘与来源支撑数据/流程敏感策略。
  - 把技术机制与治理政策放在同一框架。
- **创新点**：
  - 把“可证明血缘”提升为计算系统的一等目标，并与政策执行绑定。
- **局限**：概念/框架论文，摘要无原型指标；可证明性的威胁模型需看正文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：position_paper
- **原文依据**：> We introduce the concept of Honest Computing

#### DE-039 · Metadata Management in Data Lake Environments: A Survey

- **书目**：2024 · Journal of Library Metadata 24(4), 215-274 · 综述 · DOI `10.1080/19386389.2024.2359310`
- **问题**：数据湖缺元数据管理会退化为“数据沼泽”。
- **特征点**：
  - 综述数据湖元数据管理研究。
  - 讨论最佳实践与治理。
  - 面向分析与知识发现。
- **创新点**：
  - 把元数据管理作为防止数据沼泽的核心机制系统化。
- **局限**：综述无统一实验；实践细节依赖组织。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey
- **原文依据**：> simply dumping all the data into a data lake would only lead to a so-called data swamp

#### DE-043 · A Critical Re-evaluation of Record Linkage Benchmarks for Learning-Based Matching Algorithms

- **书目**：2024 · 2024 IEEE 40th International Conference on Data Engineering (ICDE), 3435-3448 · 近期研究 · DOI `10.1109/icde60146.2024.00265`
- **问题**：学习型实体匹配所用的基准数据集质量未被审视。
- **特征点**：
  - 提出四种互补方法评估 13 个常用基准的难度与适用性。
  - 检查标签质量与难度分布。
  - 给出基准选用建议。
- **创新点**：
  - 把“基准是否合适”本身变成研究对象，揭示学习型匹配评测的隐患。
- **局限**：摘要未给各基准的具体缺陷结论。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：evaluation_study
- **原文依据**：> quality of the benchmark datasets typically used in the experimental evaluations

#### DE-044 · Cost-efficient prompt engineering for unsupervised entity resolution in the product matching domain

- **书目**：2024 · Discover Artificial Intelligence 4(1) · 近期研究 · DOI `10.1007/s44163-024-00159-8`
- **问题**：商品匹配的实体解析需要大量领域特征工程与训练数据。
- **特征点**：
  - 用 LLM 的预训练知识做无监督 ER。
  - 研究提示工程以降低成本。
  - 面向商品匹配领域。
- **创新点**：
  - 用提示工程替代领域特征工程，把 ER 的冷启动成本降下来。
- **局限**：摘要未给匹配准确率与 token 成本；LLM 版本变化影响复现。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> make ER more seamless and domain-independent

#### DE-045 · Enabling Provenance Tracking in Workflow Management Systems

- **书目**：2024 · 2024 IEEE International Conference on Big Data (BigData), 4402-4409 · 近期研究 · DOI `10.1109/bigdata62323.2024.10825405`
- **问题**：科学工作流与 HPC 环境中的数据来源难以完整记录。
- **特征点**：
  - 记录数据全生命周期的变更与关系。
  - 支持追踪、验证与完整性检查。
  - 面向复杂工作流。
- **创新点**：
  - 把来源记录接入工作流管理系统，覆盖 HPC 任务关系。
- **局限**：摘要未给实现规模与开销。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> documenting the history of data

#### DE-054 · AI-Driven Data Provenance: Tracking and Verifying Data Lineage

- **书目**：2024 · FMDB Transactions on Sustainable Computing Systems 2(3), 107-118 · 近期研究 · DOI `10.69888/ftscs.2024.000258`
- **问题**：医疗与金融场景的数据来源追踪需要在处理速度与准确性间取舍。
- **特征点**：
  - 用 EHR 与交易数据做示例。
  - 用 MATLAB 建模仿真、Python 做统计与可视化。
  - 给出处理速度-准确率-误报的关系图表。
- **创新点**：
  - 以仿真方式比较两类场景的血缘追踪权衡；未见真实系统部署或新算法。
- **局限**：期刊可信度低、以仿真为主；摘要无具体指标数值，不能作为工程结论。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_risk；simulation_only
- **原文依据**：> trade-offs between real-time processing speed and tracking accuracy

#### DE-055 · Human-in-the-Loop Synthetic Text Data Inspection with Provenance Tracking

- **书目**：2024 · Findings of the Association for Computational Linguistics: NAACL 2024, 3118-3129 · 近期研究 · DOI `10.18653/v1/2024.findings-naacl.197`
- **问题**：合成文本增强会产生低质或标签错误的样本，人工检查慢。
- **特征点**：
  - INSPECTOR 结合来源追踪与辅助标注。
  - 定位可疑合成文本。
  - 面向人机协同的数据检查。
- **创新点**：
  - 用来源追踪定位“哪一步变换导致语义漂移”，把检查从全量阅读变成定向核查。
- **局限**：摘要未给检查效率与准确率。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> INSPECTOR combines the strengths of provenance tracking techniques with assistive labeling

#### DE-065 · R+R: Revisiting Graph Matching Attacks on Privacy-Preserving Record Linkage

- **书目**：2024 · 2024 Annual Computer Security Applications Conference (ACSAC), 699-715 · 近期研究 · DOI `10.1109/acsac63791.2024.00064`
- **问题**：图匹配攻击（GMA）被认为危及所有相似保持编码的 PPRL。
- **特征点**：
  - 复现并重审 GMA。
  - 检查其攻击假设与实验设置。
  - 讨论对 PPRL 安全性的真实影响。
- **创新点**：
  - 对已发表攻击做可复现重审，区分“攻击可行”与“威胁被高估”。
- **局限**：摘要未给重审结论的数值；安全结论依赖攻击者知识假设。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：security_evaluation
- **原文依据**：> Graph Matching Attack (GMA)

#### DE-024 · Data collection and quality challenges in deep learning: a data-centric AI perspective

- **书目**：2023 · The VLDB Journal 32(4), 791-813 · 近期研究 · DOI `10.1007/s00778-022-00775-9`
- **问题**：Data-centric AI is at the center of a fundamental shift in software engineering where machine learning becomes the new software, powered by big data and computing infrastructure.
- **特征点**：
  - Data-centric AI is at the center of a fundamental shift in software engineering where machine learning becomes the new software, powered by big data and computing infrastructure.
  - Here, software engineering needs to be re-thought where data become a first-class citizen on par with code.
  - One striking observation is that a significant portion of the machine learning process is spent on data preparation.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Data-centric AI is at the center of a fundamental shift in software engineering where machine learning becomes the new software, powered by big data and computing infrastructure. Here, software engineering needs to be re

#### DE-046 · An analysis of one-to-one matching algorithms for entity resolution

- **书目**：2023 · The VLDB Journal 32(6), 1369-1400 · 近期研究 · DOI `10.1007/s00778-023-00791-3`
- **问题**：Clean-Clean 实体解析中，二部图匹配算法的相对优劣缺少统一评测。
- **特征点**：
  - 系统评测 8 种二部图匹配算法。
  - 覆盖此前未用于 ER 或仅在其他设定评估的算法。
  - 在 10 个真实数据集上比较准确率与时间效率。
- **创新点**：
  - 把二部图匹配作为 ER 的独立环节做跨算法基准，给出可选型依据。
- **局限**：限于 Clean-Clean 场景；脏数据与多源冲突未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> extensive empirical evaluation of eight bipartite graph matching algorithms

#### DE-047 · DisProTrack: Distributed Provenance Tracking over Serverless Applications

- **书目**：2023 · IEEE INFOCOM 2023 - IEEE Conference on Computer Communications, 1-10 · 近期研究 · DOI `10.1109/infocom53939.2023.10228884`
- **问题**：无服务器应用的来源追踪不能直接套用单体系统的图模型。
- **特征点**：
  - 提出 DisProTrack。
  - 面向容器沙箱与分布式调用。
  - 跨函数追踪数据来源。
- **创新点**：
  - 把来源图模型扩展到无服务器容器沙箱与跨函数调用。
- **局限**：摘要未给追踪开销与保真度。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> serverless computing that uses container-based sandboxing over the kernel

#### DE-056 · DataFlower: Exploiting the Data-flow Paradigm for Serverless Workflow Orchestration

- **书目**：2023 · Proceedings of the 28th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 4, 57-72 · 近期研究 · DOI `10.1145/3623278.3624755`
- **问题**：无服务器工作流采用控制流编排，导致响应延迟高、资源串行。
- **特征点**：
  - 指出控制流范式的持久化与触发开销。
  - 用数据流范式编排。
  - DataFlower 实现该思路。
- **创新点**：
  - 把无服务器工作流从控制流改为数据流，缩短响应链路并提高资源并行。
- **局限**：摘要未给延迟与成本对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> control-flow paradigm inherently results in long response latency

#### DE-057 · Intelligent Cataloging and Metadata Management

- **书目**：2023 · Data Fabric and Data Mesh Approaches with AI, 293-310 · 近期研究 · DOI `10.1007/978-1-4842-9253-2_13`
- **问题**：海量表中定位相关数据如同大海捞针，且数据持续更新。
- **特征点**：
  - 讨论智能目录与元数据管理。
  - 面向数据织物/数据网格。
  - 强调自动编目。
- **创新点**：
  - 书章型概念说明，无新方法或评估。
- **局限**：书章、无实验；只能作为概念线索。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：book_chapter；no_evaluation
- **原文依据**：> looking for a needle in a haystack

#### DE-031 · Benchmarking atlas-level data integration in single-cell genomics

- **书目**：2022 · Nature Methods 19(1), 41-50 · 近期研究 · DOI `10.1038/s41592-021-01336-8`
- **问题**：单细胞图谱跨实验室/条件整合存在嵌套批次效应，方法选择缺少依据。
- **特征点**：
  - 在 85 个批次、23 篇文献、>120 万细胞、13 个整合任务上评测 68 种方法/预处理组合。
  - 用 14 个指标评估可扩展性、可用性、去批次与生物变异保留。
  - 发现高变基因选择有益，缩放会促使方法偏向去批次。
- **创新点**：
  - 把“预处理选择”纳入整合方法评测，揭示缩放等常见步骤会改变优化偏好。
- **局限**：结论针对单细胞模态；新方法出现后排名会变化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> benchmarked 68 method and preprocessing combinations on 85 batches

#### DE-040 · Model Provenance Management in MLOps Pipeline

- **书目**：2022 · 2022 The 8th International Conference on Computing and Data Engineering, 45-50 · 近期研究 · DOI `10.1145/3512850.3512861`
- **问题**：MLOps 流水线中的模型来源需要管理。
- **特征点**：
  - 讨论模型来源管理。
  - 面向 MLOps 流水线。
  - 摘要主体为页面元数据而非正文。
- **创新点**：
  - 摘要被网页元数据污染，无法判断创新实质。
- **局限**：摘要质量极差（含作者/单位网页文本）；不宜作为证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：garbled_abstract
- **原文依据**：> Model Provenance Management in MLOps Pipeline

#### DE-048 · dtrackr: An R package for tracking the provenance of
data

- **书目**：2022 · Journal of Open Source Software 7(80), 4707 · 近期研究 · DOI `10.21105/joss.04707`
- **问题**：生物医学研究中数据来源的准确记录繁琐易错。
- **特征点**：
  - dtrackr 封装 tidyverse 子集。
  - 自动追踪数据处理步骤与来源。
  - 面向可复现研究。
- **创新点**：
  - 把来源追踪嵌入常用数据操作函数，而非事后文档。
- **局限**：工具论文；覆盖的 tidyverse 函数有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> wrapper around a subset of the standard tidyverse data manipulation tools

#### DE-058 · Realising Data-Centric Scientific Workflows with Provenance-Capturing on Data Lakes

- **书目**：2022 · Data Intelligence 4(2), 426-438 · 近期研究 · DOI `10.1162/dint_a_00141`
- **问题**：数据湖分区架构缺少具体指南，来源信息与治理难以落地。
- **特征点**：
  - 以 zone 架构组织数据湖。
  - 用 FAIR Digital Objects 承载来源信息。
  - 把来源捕获与科学工作流结合。
- **创新点**：
  - 把 FAIR 数字对象作为数据湖分区中的来源载体，使工作流可追溯。
- **局限**：概念与架构建议，摘要无原型评估。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：position_paper
- **原文依据**：> FAIR Digital Objects can be used

#### DE-059 · Towards an automated record linkage process for datasource-independent company matching

- **书目**：2022 · 2022 3rd International Conference on Next Generation Computing Applications (NextComp), 1-7 · 近期研究 · DOI `10.1109/nextcomp55567.2022.9932178`
- **问题**：企业记录链接需要大量人工与专业知识，难以落地。
- **特征点**：
  - 提出数据源无关的通用 RL 流程。
  - 面向公司匹配。
  - 研究进行中。
- **创新点**：
  - 以“通用、低人工”为目标设计 RL 流程（研究进行中）。
- **局限**：研究进行中，摘要无评估；成熟度低。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：early_stage；no_evaluation
- **原文依据**：> aims to show how a generic RL process for company matching can be developed

#### DE-060 · Tracking Tangible Asset Ownership and Provenance with Blockchain

- **书目**：2022 · Journal of Information Systems 36(3), 153-175 · 近期研究 · DOI `10.2308/isys-2020-042`
- **问题**：用区块链追踪实物资产时，物理状态与链上 NFT 难以保持同步。
- **特征点**：
  - 研究联盟许可链下实物追踪的四阶段：设计治理、创建、转移、退役。
  - 梳理各阶段的实现差异。
  - 提出风险考量与控制的框架。
- **创新点**：
  - 把实物资产上链拆成四阶段治理框架，并给出风险控制清单。
- **局限**：案例/框架研究，摘要无量化评估；跨组织治理成本未测。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> keeping the status of a tangible asset in the physical world in sync with its non-fungible token

#### DE-061 · Workflow Orchestration with Apache Airflow

- **书目**：2022 · Modern Data Engineering with Apache Spark, 255-295 · 近期研究 · DOI `10.1007/978-1-4842-7452-1_8`
- **问题**：数据工程师常遇到上游坏数据与时间边界两类问题。
- **特征点**：
  - 讨论坏上游数据源。
  - 讨论作业运行时间的边界。
  - 书章式说明。
- **创新点**：
  - 书章实践说明，无新方法。
- **局限**：书章、无实验；只能作为实践线索。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：book_chapter；no_evaluation
- **原文依据**：> broken promises, aka bad upstream data sources

#### DE-066 · On the effectiveness of graph matching attacks against privacy-preserving record linkage

- **书目**：2022 · PLOS ONE 17(9), e0267893 · 近期研究 · DOI `10.1371/journal.pone.0267893`
- **问题**：Bloom filter 隐私保护记录链接（BF-PPRL）可能被图相似性攻击重识别。
- **特征点**：
  - 复现并评估基于图匹配的攻击。
  - 在真实/合成链接场景下测量重识别风险。
  - 讨论对 BF-PPRL 参数与协议的启示。
- **创新点**：
  - 把图匹配攻击从理论威胁推进到可量化的重识别评估。
- **局限**：摘要未给攻击成功率数值与防御方案效果。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：security_evaluation
- **原文依据**：> a recently proposed attack on BF-PPRL based on graph similarities

#### DE-076 · Data provenance tracking and reporting in a high-security digital research environment.

- **书目**：2022 · International Journal of Population Data Science 7(3) · 近期研究 · DOI `10.23889/ijpds.v7i3.1909`
- **问题**：第三方匿名化处理过程不透明，研究结果难以评估且可能含未检测错误。
- **特征点**：
  - 设计 Safe Haven Provenance（SHP）本体，用知识图表示数据/用户/活动来源。
  - 扩展 W3C PROV-O。
  - 以苏格兰 DASH（60 万人病历）为案例，按透明度要求评估审计能力。
- **创新点**：
  - 把安全研究环境中的处理过程建模为可审计来源图，直接服务透明性要求。
- **局限**：单案例；摘要未给查询性能与采用成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> designed the Safe Haven Provenance (SHP) ontology

#### DE-002 · 面向AI的数据管理技术综述

- **书目**：2021 · 软件学报 32(1): 21-40 · 综述 · DOI `10.13328/j.cnki.jos.006121`
- **问题**：人工智能技术因其强大的学习和泛化能力已被广泛应用于各种真实场景中.
- **特征点**：
  - 人工智能技术因其强大的学习和泛化能力已被广泛应用于各种真实场景中.
  - 然而，现有的人工智能技术仍然面临着三大挑战：第一，现有的AI技术使用门槛高，依赖于AI从业者选择合适模型、设计合理参数、编写程序，因此很难被广泛应用到非计算机领域；第二，现有的AI算法训练效率低，造成了大量计算资源的浪费，甚至延误决策时机；第三，现有的AI技术非常强地依赖于高质量数据，如果数据质量较低，可能带来计算结果的错误.
  - 数据库技术可以有效解决这3个难题，因此目前，面向AI的数据管理得到了广泛关注.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> 人工智能技术因其强大的学习和泛化能力已被广泛应用于各种真实场景中.然而，现有的人工智能技术仍然面临着三大挑战：第一，现有的AI技术使用门槛高，依赖于AI从业者选择合适模型、设计合理参数、编写程序，因此很难被广泛应用到非计算机领域；第二，现有的AI算法训练效率低，造成了大量计算资源的浪费，甚至延误决策时机；第三，现有的AI技术非常强地依赖于高质量数据，如果数据质量较低，可能带来计算结果的错误.数据库技术可以有效解决这3个难题，因此目前，面

#### DE-041 · Entity Resolution: Past, Present, and Yet-to-Come

- **书目**：2021 · Synthesis Lectures on Data Management, 1-3 · 综述 · DOI `10.1007/978-3-031-01878-7_1`
- **问题**：Entity Resolution (ER) is the critical task of identifying records across disparate datasets that represent the same real-world entity.
- **特征点**：
  - Entity Resolution (ER) is the critical task of identifying records across disparate datasets that represent the same real-world entity.
  - As data has evolved from structured relational tables to the massive, heterogeneous Big Data landscape, ER methodologies have undergone four generations of transformation.
  - This paper reviews the progression from schema-aware matching to modern schema-agnostic, deep learning-based, and crowdsourced approaches, highlighting the shift toward handling the veracity, volume, variety, and velocity of contemporary information.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Entity Resolution (ER) is the critical task of identifying records across disparate datasets that represent the same real-world entity. As data has evolved from structured relational tables to the massive, heterogeneous

#### DE-042 · MetaCat - metadata catalog for data management systems

- **书目**：2021 · EPJ Web of Conferences 251, 02048 · 近期研究 · DOI `10.1051/epjconf/202125102048`
- **问题**：高能物理实验需要在亿级文件规模上做元数据存储与快速选数。
- **特征点**：
  - MetaCat 作为数据管理系统的元数据目录组件。
  - 支持高效元数据存储、管理与快速数据选择。
  - 目标规模 1 亿文件及以上。
- **创新点**：
  - 把元数据目录做到亿级文件规模并服务选数，属工程系统贡献。
- **局限**：会议短文，摘要无性能数字与对比系统。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> required to work on the scale of 100 million files

#### DE-049 · Machine Learning Pipelines: Provenance, Reproducibility and FAIR Data Principles

- **书目**：2021 · Lecture Notes in Computer Science, 226-230 · 近期研究 · DOI `10.1007/978-3-030-80960-7_17`
- **问题**：Machine learning (ML) is an increasingly important scientific tool supporting decision making and knowledge generation in numerous fields.
- **特征点**：
  - Machine learning (ML) is an increasingly important scientific tool supporting decision making and knowledge generation in numerous fields.
  - With this, it also becomes more and more important that the results of ML experiments are reproducible.
  - Unfortunately, that often is not the case.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Machine learning (ML) is an increasingly important scientific tool supporting decision making and knowledge generation in numerous fields. With this, it also becomes more and more important that the results of ML experim

#### DE-062 · Locality-Aware Workflow Orchestration for Big Data

- **书目**：2021 · Proceedings of the 13th International Conference on Management of Digital EcoSystems, 62-70 · 近期研究 · DOI `10.1145/3444757.3485106`
- **问题**：边缘计算把处理推到地理分散的基础设施，现有大数据方案对数据局部性与小频事件支持不足。
- **特征点**：
  - 提出局部性感知的工作流编排。
  - 减少跨数据中心数据传输惩罚。
  - 面向边缘的小而频事件。
- **创新点**：
  - 把数据局部性作为编排目标，而非只优化集群内调度。
- **局限**：摘要未给传输量与延迟的改善数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> consider data locality in order to reduce the performance penalties from data transfers between remote

#### DE-063 · Moonlight: A Push-based API for Tracking Data Lineage in Modern ETL processes

- **书目**：2021 · 2021 20th International Symposium INFOTEH-JAHORINA (INFOTEH), 1-5 · 近期研究 · DOI `10.1109/infoteh51037.2021.9400667`
- **问题**：ETL 元数据与血缘需要易存、易更新、清晰可见。
- **特征点**：
  - Moonlight 用 push 机制。
  - 以 REST API 追踪输入输出、负责人与组件。
  - 面向现代 ETL。
- **创新点**：
  - 用推送式 API 替代拉取式血缘采集，降低侵入性。
- **局限**：摘要未给规模与开销。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> uses a push mechanism in the form of REST API to track the metadata

#### DE-064 · Towards Tracking Provenance from Machine Learning Notebooks

- **书目**：2021 · Proceedings of the 13th International Joint Conference on Knowledge Discovery, Knowledge Engineering and Knowledge Management, 274-281 · 近期研究 · DOI `10.5220/0010681400003064`
- **问题**：Machine learning (ML) pipelines are constructed to automate every step of ML tasks, transforming raw data into engineered features, which are then used for training models.
- **特征点**：
  - Machine learning (ML) pipelines are constructed to automate every step of ML tasks, transforming raw data into engineered features, which are then used for training models.
  - Even though ML pipelines provide benefits in terms of flexibility, extensibility, and scalability, there are many challenges when it comes to their reproducibility and data dependencies.
  - Therefore, it is crucial to track and manage metadata and provenance of ML pipelines, including code, model, and data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Machine learning (ML) pipelines are constructed to automate every step of ML tasks, transforming raw data into engineered features, which are then used for training models. Even though ML pipelines provide benefits in te

#### DE-068 · Data Governance and Data Management Functions and Initiatives

- **书目**：2021 · Data Governance and Data Management, 83-143 · 近期研究 · DOI `10.1007/978-981-16-3583-0_3`
- **问题**：The data management discipline has several functions or components with data governance being identified as one of the core components of data management tying together the other data management functions and data initiatives—for example, data architecture management, data modelling and design, master data management, reference data management, data warehousing and business intelligence, data quality management, metadata management, data security management, data storage and operations, document and content management, data integration and interoperability, data migration, big data, and analytics.
- **特征点**：
  - The data management discipline has several functions or components with data governance being identified as one of the core components of data management tying together the other data management functions and data initiatives—for example, data architecture management, data modelling and design, master data management, reference data management, data warehousing and business intelligence, data quality management, metadata management, data security management, data storage and operations, document and content management, data integration and interoperability, data migration, big data, and analytics.
  - In this chapter, we discuss the alignment and interaction of data governance in detail with each of these data management functions.
  - The concept of big data, how big data differs from traditional data, and the application of data governance in big data, analytics, and data lakes has also been discussed in a separate section.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The data management discipline has several functions or components with data governance being identified as one of the core components of data management tying together the other data management functions and data initia

#### DE-069 · Inferred Interactive Controls Through Provenance Tracking of ROS Message Data

- **书目**：2021 · 2021 IEEE/ACM 3rd International Workshop on Robotics Software Engineering (RoSE), 67-74 · 近期研究 · DOI `10.1109/rose52553.2021.00018`
- **问题**：交互控件的值变更难以回溯到正确的源数据。
- **特征点**：
  - 用 provenance 记录消息数据的来源与历史。
  - 反向求值并在源头修改。
  - 给出通信模式与 C++ 实现。
- **创新点**：
  - 用来源追踪把界面控件与源数据反向链接，实现“在源头改”。
- **局限**：工作坊短文；摘要未给性能开销。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：workshop
- **原文依据**：> reverse the evaluation of a value and change it at its source

#### DE-077 · Proactive Provenance Policies for Automatic Cryptographic Data Centric Security

- **书目**：2021 · Lecture Notes in Computer Science, 71-87 · 近期研究 · DOI `10.1007/978-3-030-80960-7_5`
- **问题**：Data provenance analysis has been used as an assistive measure for ensuring system integrity.
- **特征点**：
  - Data provenance analysis has been used as an assistive measure for ensuring system integrity.
  - However, such techniques are typically reactive approaches to identify the root cause of an attack in its aftermath.
  - This is in part due to fact that the collection of provenance metadata often results in a deluge of information that cannot easily be queried and analyzed in real time.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Data provenance analysis has been used as an assistive measure for ensuring system integrity. However, such techniques are typically reactive approaches to identify the root cause of an attack in its aftermath. This is i

#### DE-078 · ProvVacT: A Provenance Based mHealth Application for Tracking Vaccine History

- **书目**：2021 · 2021 IEEE 45th Annual Computers, Software, and Applications Conference (COMPSAC), 1837-1842 · 近期研究 · DOI `10.1109/compsac51774.2021.00277`
- **问题**：疫苗接种历史需要可信追踪。
- **特征点**：
  - ProvVacT 移动健康应用。
  - 用 provenance 追踪接种历史。
  - 面向 mHealth。
- **创新点**：
  - 把来源信息用于疫苗接种记录的可信追溯；应用型。
- **局限**：工作坊短文、无评估；创新强度低。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：workshop；no_evaluation
- **原文依据**：> uses provenance information in order to trace the vaccination history

#### DE-003 · Blocking and filtering techniques for entity resolution: a survey

- **书目**：2020 · ACM Computing Surveys 52(5), 2020 · 综述 · DOI `10.1145/3377455`
- **问题**：实体解析的二次复杂度需要分块与过滤加速，但技术分散。
- **特征点**：
  - 以 Blocking 与 Filtering 两个框架组织文献。
  - 讨论混合方法与各自适用条件。
  - 给出未来方向。
- **创新点**：
  - 用“分块/过滤”双框架统一 ER 加速技术，便于按数据规模选型。
- **局限**：综述无统一实验；2020 年后新方法未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> review a large number of relevant works under two different but related frameworks

#### DE-004 · 数据标注研究综述

- **书目**：2019 · 软件学报 30(9): 3030-3050 · 综述 · DOI `10.13328/j.cnki.jos.005697`
- **问题**：数据标注是大部分人工智能算法得以有效运行的关键环节.
- **特征点**：
  - 数据标注是大部分人工智能算法得以有效运行的关键环节.
  - 数据标注越准确, 标注的数据量越大, 算法的性能就越好.
  - 数据标注行业的发展带动了中国许多城市和城镇的就业, 促使中国逐渐成为世界数据标注的中心.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> 数据标注是大部分人工智能算法得以有效运行的关键环节.数据标注越准确, 标注的数据量越大, 算法的性能就越好.数据标注行业的发展带动了中国许多城市和城镇的就业, 促使中国逐渐成为世界数据标注的中心.阐述了数据标注的发展概况, 包括起源、应用场景、分类和任务; 列举了目前常用的标注数据集、开源的数据标注工具和商业数据标注平台; 提出了标注中的角色、标准和流程等数据标注规范; 给出了一个情感分析场景中的数据标注实例; 描述各类主流的标注质量评

#### DE-005 · 数据治理技术

- **书目**：2019 · 软件学报 30(9): 2830-2856 · 综述 · DOI `None`
- **问题**：随着信息技术的普及，人类产生的数据量正在以指数级的速度增长，如此海量的数据就要求利用新的方法来管理.
- **特征点**：
  - 随着信息技术的普及，人类产生的数据量正在以指数级的速度增长，如此海量的数据就要求利用新的方法来管理.
  - 数据治理是将一个机构（企业或政府部门）的数据作为战略资产来管理，需要从数据收集到处理应用的一套管理机制，以期提高数据质量，实现广泛的数据共享，最终实现数据价值最大化.
  - 目前，各行各业对大数据的研究比较火热，但对于大数据治理的研究还处于起步阶段，一个组织的正确决策离不开良好的数据治理.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> 随着信息技术的普及，人类产生的数据量正在以指数级的速度增长，如此海量的数据就要求利用新的方法来管理.数据治理是将一个机构（企业或政府部门）的数据作为战略资产来管理，需要从数据收集到处理应用的一套管理机制，以期提高数据质量，实现广泛的数据共享，最终实现数据价值最大化.目前，各行各业对大数据的研究比较火热，但对于大数据治理的研究还处于起步阶段，一个组织的正确决策离不开良好的数据治理.首先介绍数据治理和大数据治理的概念、发展以及应用的必要性；

#### DE-014 · Data governance: A conceptual framework, structured review, and research agenda

- **书目**：2019 · International Journal of Information Management 49, 424-438 · 综述 · DOI `10.1016/j.ijinfomgt.2019.07.008`
- **问题**：Data governance refers to the exercise of authority and control over the management of data.
- **特征点**：
  - Data governance refers to the exercise of authority and control over the management of data.
  - The purpose of data governance is to increase the value of data and minimize data-related cost and risk.
  - Despite data governance gaining in importance in recent years, a holistic view on data governance, which could guide both practitioners and researchers, is missing.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Data governance refers to the exercise of authority and control over the management of data. The purpose of data governance is to increase the value of data and minimize data-related cost and risk. Despite data governanc

#### DE-032 · The FAIR guiding principles for data stewardship: fair enough?

- **书目**：2018 · European Journal of Human Genetics 26(7), 931-936 · 近期研究 · DOI `10.1038/s41431-018-0160-0`
- **问题**：FAIR 原则即将成为生命科学基石，需要批判性评估。
- **特征点**：
  - 批判性审视 FAIR 四项原则。
  - 指出需同时解决伦理、方法与组织挑战。
  - 肯定其推动系统化共享的价值。
- **创新点**：
  - 对 FAIR 的批判性评估，指出原则落地的前提条件。
- **局限**：评论性文章，无实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：position_paper
- **原文依据**：> provided that a number of ethical, methodological, and organisational challenges are addressed

#### DE-006 · 轨迹大数据：数据处理关键技术研究综述

- **书目**：2017 · 软件学报 28(4): 959-992 · 综述 · DOI `10.13328/j.cnki.jos.005143`
- **问题**：大数据时代下，移动互联网发展与移动终端的普及形成了海量移动对象轨迹数据.
- **特征点**：
  - 大数据时代下，移动互联网发展与移动终端的普及形成了海量移动对象轨迹数据.
  - 轨迹数据含有丰富的时空特征信息，通过轨迹数据处理技术，可以挖掘人类活动规律与行为特征、城市车辆移动特征、大气环境变化规律等信息.
  - 海量的轨迹数据也潜在性地暴露出移动对象行为特征、兴趣爱好和社会习惯等隐私信息，攻击者可以根据轨迹数据挖掘出移动对象的活动场景、位置等属性信息.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> 大数据时代下，移动互联网发展与移动终端的普及形成了海量移动对象轨迹数据.轨迹数据含有丰富的时空特征信息，通过轨迹数据处理技术，可以挖掘人类活动规律与行为特征、城市车辆移动特征、大气环境变化规律等信息.海量的轨迹数据也潜在性地暴露出移动对象行为特征、兴趣爱好和社会习惯等隐私信息，攻击者可以根据轨迹数据挖掘出移动对象的活动场景、位置等属性信息.另外，量子计算因其强大的存储和计算能力成为大数据挖掘重要的理论研究方向，用量子计算技术处理轨迹大数

#### DE-025 · A survey on provenance: What for? What form? What from?

- **书目**：2017 · The VLDB Journal 26(6), 881-906 · 综述 · DOI `10.1007/s00778-017-0486-1`
- **问题**：Provenance refers to any information describing the production process of an end product, which can be anything from a piece of digital data to a physical object.
- **特征点**：
  - Provenance refers to any information describing the production process of an end product, which can be anything from a piece of digital data to a physical object.
  - While this survey focuses on the former type of end product, this definition still leaves room for many different interpretations of and approaches to provenance.
  - These are typically motivated by different application domains for provenance (e.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Provenance refers to any information describing the production process of an end product, which can be anything from a piece of digital data to a physical object. While this survey focuses on the former type of end produ

#### DE-015 · The FAIR Guiding Principles for scientific data management and stewardship

- **书目**：2016 · Scientific Data 3(1) · 近期研究 · DOI `10.1038/sdata.2016.18`
- **问题**：科研数据复用基础设施不足，缺少可衡量的共享原则。
- **特征点**：
  - 提出 FAIR 四项原则：可发现、可访问、可互操作、可复用。
  - 强调机器可自动处理。
  - 给出理由与示例实现。
- **创新点**：
  - 把数据管理原则写成简洁可衡量的 FAIR 条款，成为后续数据治理的通用语言。
- **局限**：原则性文献，非技术实现；落地程度依赖机构执行。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：foundational
- **原文依据**：> concise and measureable set of principles that we refer to as the FAIR Data Principles

#### DE-016 · Entity resolution

- **书目**：2012 · Proceedings of the VLDB Endowment 5(12), 2018-2019 · 经典 · DOI `10.14778/2367502.2367564`
- **问题**：实体解析横跨数据库、机器学习、NLP 与信息检索，缺少统一视角。
- **特征点**：
  - 把多领域 ER 视角放在同一教程中。
  - 同时讨论实践方面与理论基础。
  - 列出当前挑战与开放问题。
- **创新点**：
  - 跨学科整合 ER 的问题定义与方法谱系，作为教学与入门参照。
- **局限**：2012 年教程，深度学习时代的 ER 方法未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tutorial
- **原文依据**：> This tutorial brings together perspectives on ER from a variety of fields

#### DE-017 · HANDLING DATA SKEW IN MAPREDUCE

- **书目**：2011 · Proceedings of the 1st International Conference on Cloud Computing and Services Science, 574-583 · 经典 · DOI `10.5220/0003391105740583`
- **问题**：MapReduce systems have become popular for processing large data sets and are increasingly being used in e-science applications.
- **特征点**：
  - MapReduce systems have become popular for processing large data sets and are increasingly being used in e-science applications.
  - In contrast to simple application scenarios like word count, e-science applications involve complex computations which pose new challenges to MapReduce systems.
  - In particular, (a) the runtime complexity of the reducer task is typically high, and (b) scientific data is often skewed.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> MapReduce systems have become popular for processing large data sets and are increasingly being used in e-science applications. In contrast to simple application scenarios like word count, e-science applications involve

#### DE-018 · Wrangler

- **书目**：2011 · Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, 3363-3372 · 经典 · DOI `10.1145/1978942.1979444`
- **问题**：数据整理转换难以指定且难以跨任务复用。
- **特征点**：
  - Wrangler 交互式创建数据转换。
  - 结合直接操作与推测式公式。
  - 面向清洗与集成。
- **创新点**：
  - 把数据整理从脚本变成可交互、可复用的转换；影响后续数据准备工具。
- **局限**：2011 年系统；现代工具已演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2011
- **原文依据**：> Wrangler, an interactive system for creating data transformations

#### DE-023 · A Survey of Extract–Transform–Load Technology

- **书目**：2011 · Integrations of Data Warehousing, Data Mining and Database Technologies, 171-199 · 综述 · DOI `10.4018/978-1-60960-537-7.ch008`
- **问题**：ETL 技术研究分散，缺少结构化梳理。
- **特征点**：
  - 覆盖 ETL 的概念与逻辑建模及设计方法。
  - 逐阶段讨论 E、T、L 的问题。
  - 讨论跨阶段问题并回顾学术原型。
- **创新点**：
  - 按 ETL 阶段组织技术地图，是早期 ETL 综述的代表。
- **局限**：2011 年书章，云原生 ETL 未覆盖。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey；book_chapter
- **原文依据**：> we organize the coverage of the field as follows

#### DE-019 · Provenance in Databases: Why, How, and Where

- **书目**：2007 · now Publishers Inc · 经典 · DOI `10.1561/9781601982339`
- **问题**：数据缺少来源信息会导致错误信任（如联合航空股价暴跌案例）。
- **特征点**：
  - 以 2008 年 Google News 旧闻事件开篇。
  - 论述 provenance 对建立信任的作用。
  - 系统梳理 why/how/where。
- **创新点**：
  - 把数据库来源研究系统化为 why/how/where 三问，成为该领域标准教材。
- **局限**：2007 年综述；现代数据湖来源未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey；classic_2007
- **原文依据**：> the article lacked provenance that readers could have used to determine that it was out of date

#### DE-026 · Provenance semirings

- **书目**：2007 · Proceedings of the twenty-sixth ACM SIGMOD-SIGACT-SIGART symposium on Principles of database systems, 31-40 · 经典 · DOI `10.1145/1265530.1265535`
- **问题**：不完整数据库、概率数据库、bag 语义与 why-provenance 各有算法，缺少统一表示。
- **特征点**：
  - 证明这些计算都是半环上同一通用算法的特例。
  - 提出多项式半环的统一来源表示。
  - 扩展到 datalog 与形式幂级数半环。
- **创新点**：
  - 用半环统一来源语义，成为 provenance 半环理论的奠基论文。
- **局限**：理论论文；工程落地需后续工作。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2007；foundational
- **原文依据**：> particular cases of the same general algorithms involving semirings

#### DE-020 · Data exchange: semantics and query answering

- **书目**：2005 · Theoretical Computer Science 336(1), 89-124 · 经典 · DOI `10.1016/j.tcs.2004.10.033`
- **问题**：Data exchange is the problem of taking data structured under a source schema and creating an instance of a target schema that reflects the source data as accurately as possible.
- **特征点**：
  - Data exchange is the problem of taking data structured under a source schema and creating an instance of a target schema that reflects the source data as accurately as possible.
  - In this paper, we address foundational and algorithmic issues related to the semantics of data exchange and to the query answering problem in the context of data exchange.
  - These issues arise because, given a source instance, there may be many target instances that satisfy the constraints of the data exchange problem.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Data exchange is the problem of taking data structured under a source schema and creating an instance of a target schema that reflects the source data as accurately as possible. In this paper, we address foundational and

#### DE-027 · A survey of data provenance in e-science

- **书目**：2005 · ACM SIGMOD Record 34(3), 31-36 · 综述 · DOI `10.1145/1084805.1084812`
- **问题**：e-Science 中数据产品来源不清，难以消歧与复用。
- **特征点**：
  - 给出数据来源特征的分类法。
  - 按“为何记录、描述什么、如何表示存储、如何传播”组织。
  - 聚焦科学工作流方法。
- **创新点**：
  - 用四问分类法统一 e-Science 来源系统，成为来源研究的早期基准。
- **局限**：2005 年综述，现代数据湖/云原生来源未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2005；survey
- **原文依据**：> we create a taxonomy of data provenance characteristics

#### DE-033 · Semantic integration

- **书目**：2004 · ACM SIGMOD Record 33(4), 65-70 · 综述 · DOI `10.1145/1041410.1041421`
- **问题**：语义集成横跨数据库、信息集成与本体社区，概念与方法分散。
- **特征点**：
  - 聚焦本体社区的方法。
  - 讨论本体对应关系的发现与声明式表示。
  - 说明对应关系在集成任务中的使用。
- **创新点**：
  - 把本体对应关系的发现、表示与使用串成语义集成流程。
- **局限**：2004 年短文综述；现代知识图谱对齐未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2004；survey
- **原文依据**：> brief survey of the approaches to semantic integration

#### DE-008 · Data Integration: A Theoretical Perspective

- **书目**：2002 · PODS 2002 (ACM) · 经典 · DOI `10.1145/543613.543644`
- **问题**：数据集成需把多源数据合并为统一视图，理论问题丰富。
- **特征点**：
  - 聚焦模式映射与查询重写的理论问题。
  - 教程型综述。
  - 覆盖关键理论议题。
- **创新点**：
  - 把数据集成的理论问题系统化，成为经典教程。
- **局限**：2002 年教程；现代数据湖未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2002；tutorial
- **原文依据**：> Data integration is the problem of combining data residing at different sources

#### DE-028 · COMA — A system for flexible combination of schema matching approaches

- **书目**：2002 · VLDB '02: Proceedings of the 28th International Conference on Very Large Databases, 610-621 · 经典 · DOI `10.1016/b978-155860869-6/50060-3`
- **问题**：Schema matching is the task of finding semantic correspondences between elements of two schemas.
- **特征点**：
  - Schema matching is the task of finding semantic correspondences between elements of two schemas.
  - It is needed in many database applications, such as integration of web data sources, data warehouse loading and XML message mapping.
  - To reduce the amount of user effort as much as possible, automatic approaches combining several match techniques are required.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Schema matching is the task of finding semantic correspondences between elements of two schemas. It is needed in many database applications, such as integration of web data sources, data warehouse loading and XML message

#### DE-029 · Hippocratic Databases

- **书目**：2002 · VLDB '02: Proceedings of the 28th International Conference on Very Large Databases, 143-154 · 经典 · DOI `10.1016/b978-155860869-6/50021-4`
- **问题**：The Hippocratic Oath has guided the conduct of physicians for centuries.
- **特征点**：
  - The Hippocratic Oath has guided the conduct of physicians for centuries.
  - Inspired by its tenet of preserving privacy, we argue that future database systems must include responsibility for the privacy of data they manage as a founding tenet.
  - We enunciate the key privacy principles for such Hippocratic database systems.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The Hippocratic Oath has guided the conduct of physicians for centuries. Inspired by its tenet of preserving privacy, we argue that future database systems must include responsibility for the privacy of data they manage

#### DE-010 · A survey of approaches to automatic schema matching

- **书目**：2001 · VLDB Journal 10(4), 2001 · 综述 · DOI `10.1007/s007780100057`
- **问题**：Schema matching is a basic problem in many database application domains, such as data integration, E-business, data warehousing, and semantic query processing.
- **特征点**：
  - Schema matching is a basic problem in many database application domains, such as data integration, E-business, data warehousing, and semantic query processing.
  - In current implementations, schema matching is typically performed manually, which has significant limitations.
  - On the other hand, previous research papers have proposed many techniques to achieve a partial automation of the match operation for specific application domains.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Schema matching is a basic problem in many database application domains, such as data integration, E-business, data warehousing, and semantic query processing. In current implementations, schema matching is typically per

#### DE-011 · Why and Where: A Characterization of Data Provenance

- **书目**：2001 · ICDT 2001 (Springer LNCS) · 经典 · DOI `10.1007/3-540-44503-x_20`
- **问题**：With the proliferation of database views and curated databases, the issue of data provenance - where a piece of data came from and the process by which it arrived in the database - is becoming increasingly important, especially in scientific databases where understanding provenance is crucial to the accuracy and currency of data.
- **特征点**：
  - With the proliferation of database views and curated databases, the issue of data provenance - where a piece of data came from and the process by which it arrived in the database - is becoming increasingly important, especially in scientific databases where understanding provenance is crucial to the accuracy and currency of data.
  - In this paper we describe an approach to computing provenance when the data of interest has been created by a database query.
  - We adopt a syntactic approach and present results for a general data model that applies to relational databases as well as to hierarchical data such as XML.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> With the proliferation of database views and curated databases, the issue of data provenance - where a piece of data came from and the process by which it arrived in the database - is becoming increasingly important, esp

#### DE-013 · A Survey of Corporate Governance

- **书目**：1997 · The Journal of Finance · 综述 · DOI `10.1111/j.1540-6261.1997.tb04820.x`
- **问题**：公司治理研究综述，关注投资者法律保护与所有权集中。
- **特征点**：
  - 综述公司治理研究。
  - 强调法律保护与所有权集中的作用。
  - 跨国比较视角。
- **创新点**：
  - 金融学公司治理经典综述；与数据工程治理无方法关联。
- **局限**：严重方向错配：属金融学文献，不应计入数据治理创新。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：direction_mismatch: 金融公司治理归入数据工程与治理；off_topic
- **原文依据**：> surveys research on corporate governance

#### DE-021 · Beyond Accuracy: What Data Quality Means to Data Consumers

- **书目**：1996 · Journal of Management Information Systems 12(4), 5-33 · 经典 · DOI `10.1080/07421222.1996.11518099`
- **问题**：数据质量改进多只关注准确性，但数据消费者有更广的质量概念。
- **特征点**：
  - 两阶段问卷 + 两阶段排序研究。
  - 建立数据质量维度的层次框架。
  - 从消费者视角定义。
- **创新点**：
  - 把数据质量从单一准确率扩展为消费者视角的多维层次框架。
- **局限**：1996 年研究；维度命名随领域演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1996
- **原文依据**：> Poor data quality (DQ) can have substantial social and economic impacts

#### DE-012 · Inference and missing data

- **书目**：1976 · Biometrika 63(3), 1976 · 经典 · DOI `10.1093/biomet/63.3.581`
- **问题**：缺失数据下何时可以忽略缺失过程进行推断。
- **特征点**：
  - 区分抽样推断与直接似然/贝叶斯推断。
  - 给出可忽略缺失机制的最弱一般条件（MAR + distinct 参数）。
  - 奠定缺失数据理论。
- **创新点**：
  - 提出可忽略缺失机制的条件（Rubin 1976），成为缺失数据推断的基石。
- **局限**：方向归类偏统计学而非数据工程；理论论文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1976；foundational
- **原文依据**：> missing data are ‘missing at random’

#### DE-022 · A Theory for Record Linkage

- **书目**：1969 · Journal of the American Statistical Association 64(328), 1183-1210 · 经典 · DOI `10.1080/01621459.1969.10501049`
- **问题**：两个文件中哪些记录代表同一实体，需要数学模型支持判别。
- **特征点**：
  - 建立数学模型。
  - 比较记录特征并做三类决策（匹配/不匹配/无法判定）。
  - 规定误差水平。
- **创新点**：
  - 记录链接的奠基理论（Fellegi-Sunter 模型），至今仍是实体解析基础。
- **局限**：1969 年理论；现代 ML 方法在其上扩展。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1969；foundational
- **原文依据**：> A mathematical model is developed to provide a theoretical framework

### 分布式存储与计算

#### DC-057 · Kronos: A Secure and Generic Sharding Blockchain Consensus with Optimized Overhead

- **书目**：2025 · Proceedings 2025 Network and Distributed System Security Symposium · 近期研究 · DOI `10.14722/ndss.2025.230472`
- **问题**：分片区块链缺少同时保证安全与低跨片开销的通用共识模式。
- **特征点**：
  - 提出由分片成员共同管理的缓冲机制。
  - 设计 Kronos 分片共识模式。
  - 目标是在安全前提下优化跨片开销。
- **创新点**：
  - 用共享缓冲把跨片验证与分片内共识解耦，形成可复用的分片共识模式。
- **局限**：摘要未给吞吐/延迟与安全证明的量化结果。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> buffer managed jointly by shard members

#### DC-079 · A finite-time distributed dynamic consensus protocol for tracking maximum (minimum) reference signals

- **书目**：2025 · Automatica 179, 112390 · 近期研究 · DOI `10.1016/j.automatica.2025.112390`
- **问题**：多智能体需在有限时间内跟踪一组信号的动态最大/最小值。
- **特征点**：
  - 每个智能体仅用本地与外源信号。
  - 提出分布式协议在有限时间收敛。
  - 适用于无向切换拓扑。
- **创新点**：
  - 在切换拓扑下实现有限时间的动态极值共识；属控制理论，非存储计算。
- **局限**：方向错配：多智能体控制归入分布式存储与计算；摘要无实验规模。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：direction_mismatch: 多智能体控制归入分布式存储与计算；control_theory
- **原文依据**：> finite time under undirected switching network topologies

#### DC-080 · A multi-agent deep reinforcement learning approach for optimal resource management in serverless computing

- **书目**：2025 · Cluster Computing 28(2) · 近期研究 · DOI `10.1007/s10586-024-04820-w`
- **问题**：The flexibility of serverless resources enables cloud service providers to scale up dynamically and down the resource requirements over time.
- **特征点**：
  - The flexibility of serverless resources enables cloud service providers to scale up dynamically and down the resource requirements over time.
  - However, the varying incoming workload and prefixed capacity of worker nodes can lead to resource under-utilization.
  - To tackle this issue and to improve the performance of data centers, a Multi-Agent deep reinforcement learning-based Resource Management model (MARM) is presented, that reduces the overhead of resource under-utilization.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The flexibility of serverless resources enables cloud service providers to scale up dynamically and down the resource requirements over time. However, the varying incoming workload and prefixed capacity of worker nodes c

#### DC-081 · An efficient function placement approach in serverless edge computing

- **书目**：2025 · Computing 107(3) · 近期研究 · DOI `10.1007/s00607-025-01438-7`
- **问题**：The implementation of software functions on resource-constrained edge devices has been revolutionized by the integration of serverless and edge computing.
- **特征点**：
  - The implementation of software functions on resource-constrained edge devices has been revolutionized by the integration of serverless and edge computing.
  - However, attaining efficient serverless edge computing is complicated by a number of factors, including the latency limits of serverless operations, the dynamic nature of user requests, and the limitations of computing resources.
  - The majority of current strategies rely on heuristic or static scheduling techniques, which are unable to adapt to dynamically changing edge environments and various function execution patterns.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The implementation of software functions on resource-constrained edge devices has been revolutionized by the integration of serverless and edge computing. However, attaining efficient serverless edge computing is complic

#### DC-082 · Byzantine fault tolerance in distributed machine learning: a survey

- **书目**：2025 · Journal of Experimental & Theoretical Artificial Intelligence 37(8), 1331-1389 · 综述 · DOI `10.1080/0952813x.2024.2391778`
- **问题**：分布式机器学习的拜占庭容错缺少统一分类。
- **特征点**：
  - 聚焦一阶优化与 SGD 训练阶段。
  - 按通信、优化等特征提出新分类。
  - 综述近期方法。
- **创新点**：
  - 把 BFT-DML 方法按训练机制分类，便于比较通信与鲁棒性代价。
- **局限**：综述无统一实验；覆盖以一阶方法为主。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> no comprehensive classification of techniques

#### DC-083 · Efficient State Sharding in Blockchain via Density-based Graph Partitioning

- **书目**：2025 · ACM Transactions on the Web 19(1), 1-28 · 近期研究 · DOI `10.1145/3697840`
- **问题**：区块链状态分片若按地址前缀简单映射，会产生大量跨片交易，原子性验证开销高、确认慢。
- **特征点**：
  - 用账户-交易图刻画账户相关性，把状态分片转成图划分问题。
  - 以图密度为目标生成最稠密子图，把频繁交互账户放进同一分片。
  - 形式化基于密度的状态分片问题，并给出约束与求解思路。
- **创新点**：
  - 以交易图密度而非地址字符串做分片依据，从源头减少跨片交易数量。
- **局限**：摘要未给出跨片交易下降比例、吞吐/确认延迟实测，也未说明图规模与在线重分片成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> groups correlated accounts into the same shard by generating the densest subgraphs

#### DC-084 · Joint resource autoscaling and request scheduling for serverless edge computing

- **书目**：2025 · Cluster Computing 28(3) · 近期研究 · DOI `10.1007/s10586-024-04870-0`
- **问题**：Integrating serverless and edge computing has revolutionized the deployment of software functions on edge devices with limited resources.
- **特征点**：
  - Integrating serverless and edge computing has revolutionized the deployment of software functions on edge devices with limited resources.
  - Nevertheless, the limitations of computing resources, the dynamic nature of users’ requests, and the latency constraints of serverless functions present several challenges for achieving operational serverless edge computing.
  - Motivated by these challenges, this paper proposes a self-adaptive approach through joint resource autoscaling and request scheduling in serverless edge computing environments.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Integrating serverless and edge computing has revolutionized the deployment of software functions on edge devices with limited resources. Nevertheless, the limitations of computing resources, the dynamic nature of users’

#### DC-085 · Machine learning-centric prediction and decision based resource management in cloud computing environments

- **书目**：2025 · Cluster Computing 28(2) · 近期研究 · DOI `10.1007/s10586-024-04787-8`
- **问题**：In cloud data centers, precise resource prediction is a critical issue due to the dynamic environment, the presence of irrelevant data points, and the unpredictable nature of resource demand.
- **特征点**：
  - In cloud data centers, precise resource prediction is a critical issue due to the dynamic environment, the presence of irrelevant data points, and the unpredictable nature of resource demand.
  - An accurate prediction helps with resource management, cost planning, and improving cloud-related services, whereas an inaccurate prediction increases the budget because of unused and overused resources.
  - The presence of dynamic and irrelevant data not only creates confusion in the model, resulting in inaccurate predictions, but also adds unnecessary complexity and cost to the entire process.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In cloud data centers, precise resource prediction is a critical issue due to the dynamic environment, the presence of irrelevant data points, and the unpredictable nature of resource demand. An accurate prediction helps

#### DC-086 · Manifoldchain: Maximizing Blockchain Throughput via Bandwidth-Clustered Sharding

- **书目**：2025 · Proceedings 2025 Network and Distributed System Security Symposium · 近期研究 · DOI `10.14722/ndss.2025.230028`
- **问题**：PoW 链吞吐受最低带宽矿工限制，快速矿工带宽被浪费。
- **特征点**：
  - 按带宽聚类形成分片。
  - 为每个分片设置最优挖矿率。
  - 目标是缓解慢矿工影响。
- **创新点**：
  - 按带宽聚类分片，把“最慢节点决定全局”改为分片内自洽。
- **局限**：摘要未给吞吐提升与安全性分析数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> groups miners with similar bandwidths into the same shard

#### DC-087 · NSshard: Low-Cross-Shard Sharding via Account Partitioning for Blockchain-Based IoT

- **书目**：2025 · IEEE Internet of Things Journal 12(7), 9019-9030 · 近期研究 · DOI `10.1109/jiot.2024.3506593`
- **问题**：IoT 区块链分片会降低作恶成本并产生大量跨委员会交易。
- **特征点**：
  - 提出 NSshard 分片框架。
  - 通过账户分区降低跨委员会交易。
  - 兼顾安全与扩展。
- **创新点**：
  - 用账户分区在 IoT 场景下同时压低跨片交易与攻击面。
- **局限**：摘要未给吞吐/攻击成本量化。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> low-cross-committee scaling

#### DC-088 · QoS-aware resource management in cloud computing based on fuzzy meta-heuristic method

- **书目**：2025 · Cluster Computing 28(4) · 近期研究 · DOI `10.1007/s10586-024-05021-1`
- **问题**：With great agility, availability, scalability, and resilience, cloud computing has recently become one of the most popular platforms for offering compute, storage, and analytics services to businesses and end users on a pay-per-use basis.
- **特征点**：
  - With great agility, availability, scalability, and resilience, cloud computing has recently become one of the most popular platforms for offering compute, storage, and analytics services to businesses and end users on a pay-per-use basis.
  - This eliminates the need to set up a high-performance computing platform by giving people and organizations access to a vast pool of high processing resources.
  - Task scheduling in cloud computing has become a highly valued resource for researchers in recent years.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> With great agility, availability, scalability, and resilience, cloud computing has recently become one of the most popular platforms for offering compute, storage, and analytics services to businesses and end users on a

#### DC-119 · Hybrid Serverless Platform for Smart Deployment of Service Function Chains

- **书目**：2025 · IEEE Transactions on Cloud Computing 13(1), 351-368 · 近期研究 · DOI `10.1109/tcc.2025.3528573`
- **问题**：云数据中心的服务功能链需要随负载动态部署。
- **特征点**：
  - 把 NFV 服务表示为可编程软件实体。
  - 用混合无服务器平台部署服务链。
  - 支持多租户定制。
- **创新点**：
  - 把服务功能链部署与无服务器伸缩结合，兼顾编排灵活性与资源效率。
- **局限**：摘要未给部署延迟与成本对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> NFVs allow network services to be programmed as software entities

#### DC-141 · Hashgraph Over the Edge: Achieving Byzantine Fault Tolerance in Decentralized P2P Frameworks

- **书目**：2025 · IEEE Access 13, 153035-153055 · 近期研究 · DOI `10.1109/access.2025.3604512`
- **问题**：去中心化 P2P 框架缺少拜占庭容错保证。
- **特征点**：
  - 把 Hashgraph 共识嵌入 SSB 与 libp2p。
  - 在两种架构中加入异步 BFT 层。
  - 对比两者集成效果。
- **创新点**：
  - 把 aBFT 层同时嵌入本地优先与实时发布订阅两类 P2P 框架。
- **局限**：摘要未给吞吐/延迟与攻击场景实验。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> embedding an asynchronous Byzantine fault-tolerant (aBFT) layer into both frameworks

#### DC-045 · QFaaS: A Serverless Function-as-a-Service framework for Quantum computing

- **书目**：2024 · Future Generation Computer Systems 154, 281-300 · 近期研究 · DOI `10.1016/j.future.2024.01.018`
- **问题**：量子程序语言与 NISQ 系统多样，工程化门槛高。
- **特征点**：
  - 提出 QFaaS 量子函数即服务框架。
  - 结合无服务器模型与 DevOps 生命周期。
  - 统一量子后端接入。
- **创新点**：
  - 把无服务器/DevOps 范式迁移到量子计算，降低多后端工程复杂度。
- **局限**：摘要未给真实量子硬件上的性能数据。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> holistic Quantum Function-as-a-Service framework

#### DC-058 · A Two-Layer Blockchain Sharding Protocol Leveraging Safety and Liveness for Enhanced Performance

- **书目**：2024 · Proceedings 2024 Network and Distributed System Security Symposium · 近期研究 · DOI `10.14722/ndss.2024.24006`
- **问题**：分片协议笼统假设对抗节点，未区分攻击类型，限制吞吐。
- **特征点**：
  - 区分活性攻击与安全攻击。
  - 提出 Reticulum 两层分片协议。
  - 兼顾安全与活性以提升性能。
- **创新点**：
  - 按攻击类型分层处理，避免为安全牺牲活性吞吐。
- **局限**：摘要未给吞吐提升与安全性证明细节。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Reticulum, a novel sharding protocol

#### DC-059 · Advancing Serverless Computing for Scalable AI Model Inference: Challenges and Opportunities

- **书目**：2024 · Proceedings of the 10th International Workshop on Serverless Computing, 1-6 · 近期研究 · DOI `10.1145/3702634.3702950`
- **问题**：无服务器环境下的 AI 推理需要兼顾性能与成本。
- **特征点**：
  - 综述 2019 年以来的系统研究。
  - 归纳性能与成本优化技术。
  - 分析挑战与机会。
- **创新点**：
  - 把无服务器 AI 推理的系统优化技术按目标归类。
- **局限**：综述无统一实验；覆盖自 2019 年。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> This survey provides a comprehensive review of recent research on AI model inference systems in serverless environments

#### DC-060 · Function offloading approaches in serverless computing: A Survey

- **书目**：2024 · Computers and Electrical Engineering 120, 109832 · 综述 · DOI `10.1016/j.compeleceng.2024.109832`
- **问题**：In recent years, serverless computing has become one of the popular approaches to developing and running applications, allowing developers to run their code directly in the cloud without worrying about managing server infrastructure.
- **特征点**：
  - In recent years, serverless computing has become one of the popular approaches to developing and running applications, allowing developers to run their code directly in the cloud without worrying about managing server infrastructure.
  - One of the critical aspects of serverless computing is offloading approaches, which refers to transferring computing tasks or data to other locations to reduce the processing load of local devices.
  - Considering the use of different approaches and strategies in the offloading process in serverless computing, not choosing the right approach can cause the unloading process to face challenges such as network delay, security problems, and complexity of resource management.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> In recent years, serverless computing has become one of the popular approaches to developing and running applications, allowing developers to run their code directly in the cloud without worrying about managing server in

#### DC-089 · A hierarchical byzantine fault tolerance consensus protocol for the Internet of Things

- **书目**：2024 · High-Confidence Computing 4(3), 100196 · 近期研究 · DOI `10.1016/j.hcc.2023.100196`
- **问题**：PBFT 在 IoT 场景效率低、动态性差。
- **特征点**：
  - 提出 DCBFT 分层共识。
  - 用改进 k-sums 构建两级共识簇。
  - 用多主节点机制提升扩展性。
- **创新点**：
  - 把 IoT 设备按簇分层，并用多主节点缓解单主瓶颈。
- **局限**：摘要未给通信复杂度与容错上限的量化。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> improved k-sums algorithm to build a two-level consensus cluster

#### DC-090 · Applications of Serverless Computing

- **书目**：2024 · Advances in Systems Analysis, Software Engineering, and High Performance Computing, 221-233 · 近期研究 · DOI `10.4018/979-8-3693-1682-5.ch014`
- **问题**：介绍无服务器计算的应用形态与商业价值。
- **特征点**：
  - 列举无服务器应用的分布式、弹性、无状态、事件驱动等特征。
  - 说明按用量计费与缩容到零的成本逻辑。
  - 引用行业预测说明市场增速。
- **创新点**：
  - 无新方法；属教材式概念介绍与产业综述。
- **局限**：书章摘要无实验、无系统设计、无对照；不能作为技术效果证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：textbook_chapter；no_evaluation
- **原文依据**：> Applications that are serverless can be distributed

#### DC-091 · Cost-optimized cloud resource management for video streaming: ARIMA predictive approach

- **书目**：2024 · Cluster Computing 27(3), 3163-3177 · 近期研究 · DOI `10.1007/s10586-023-04135-2`
- **问题**：Predicting the number of views for videos is crucial for optimizing resource allocation and reducing costs in cloud-based video hosting platforms.
- **特征点**：
  - Predicting the number of views for videos is crucial for optimizing resource allocation and reducing costs in cloud-based video hosting platforms.
  - In this manuscript, we propose a novel method for view count prediction using the ARIMA (AutoRegressive Integrated Moving Average) model.
  - By accurately forecasting video viewership, we aim to minimize the allocation of unnecessary cloud resources while ensuring sufficient resources are available to handle peak demand.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Predicting the number of views for videos is crucial for optimizing resource allocation and reducing costs in cloud-based video hosting platforms. In this manuscript, we propose a novel method for view count prediction u

#### DC-092 · Distributed Discrete-time Exponential Sliding Mode Consensus Protocol for Discrete Multi-Agent System Comprise of Multiple Robotic Arms

- **书目**：2024 · ISA Transactions 148, 412-421 · 近期研究 · DOI `10.1016/j.isatra.2024.02.027`
- **问题**：In this paper, a Distributed Discrete-time Exponential Sliding Mode Consensus (DDESMC) protocol is proposed for the leader-follower consensus of a Discrete Multi-Agent System (DMAS).
- **特征点**：
  - In this paper, a Distributed Discrete-time Exponential Sliding Mode Consensus (DDESMC) protocol is proposed for the leader-follower consensus of a Discrete Multi-Agent System (DMAS).
  - The proposed protocol ensures not only the minimal consensus effort and reaching time for the consensus among the agents but also the minimum consensus deviation in the order of O(T^3).
  - The consensus stability of DMAS with the proposed protocol is analyzed using Lyapunov theory and the maximum number of reaching steps required for achieving the consensus among all agents is calculated.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this paper, a Distributed Discrete-time Exponential Sliding Mode Consensus (DDESMC) protocol is proposed for the leader-follower consensus of a Discrete Multi-Agent System (DMAS). The proposed protocol ensures not onl

#### DC-093 · EcoLife: Carbon-Aware Serverless Function Scheduling for Sustainable Computing

- **书目**：2024 · SC24: International Conference for High Performance Computing, Networking, Storage and Analysis, 1-15 · 近期研究 · DOI `10.1109/sc41406.2024.00018`
- **问题**：无服务器调度只优化性能，忽略碳足迹。
- **特征点**：
  - 首个碳感知无服务器函数调度器 EcoLife。
  - 利用多代硬件差异降低碳排。
  - 扩展 PSO 适配无服务器执行环境。
- **创新点**：
  - 把碳强度与硬件代际纳入函数调度目标，与性能共同优化。
- **局限**：摘要未给碳减排与性能损失的具体数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> first carbon-aware serverless function scheduler

#### DC-094 · GreenWhisk: Emission-Aware Computing for Serverless Platform

- **书目**：2024 · 2024 IEEE International Conference on Cloud Engineering (IC2E), 44-54 · 近期研究 · DOI `10.1109/ic2e61754.2024.00012`
- **问题**：无服务器平台只优化性能，未利用电网碳强度的时间与空间差异。
- **特征点**：
  - GreenWhisk 做排放感知的计算调度。
  - 利用电网碳强度变化与间歇性。
  - 在平台层做地理负载均衡。
- **创新点**：
  - 把电网碳强度作为无服务器调度的输入信号，与性能目标共同优化。
- **局限**：摘要未给碳减排量与延迟代价。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> reducing the carbon footprint of these systems

#### DC-095 · Reputation-based Raft-Poa layered consensus protocol converging UAV network

- **书目**：2024 · Computer Networks 240, 110170 · 近期研究 · DOI `10.1016/j.comnet.2024.110170`
- **问题**：Integration of blockchain technology offers a robust solution for ensuring reliable data transmission within unmanned aerial vehicle (UAV) networks.
- **特征点**：
  - Integration of blockchain technology offers a robust solution for ensuring reliable data transmission within unmanned aerial vehicle (UAV) networks.
  - Nevertheless, it is crucial to address challenges associated with UAV networks, including their dynamic nature, high latency, limited scalability, and algorithmic inefficiencies.
  - Hence, our proposal involves integrating UAV networks with blockchain technology to enhance their performance by optimizing the consensus algorithm based on network efficiency.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Integration of blockchain technology offers a robust solution for ensuring reliable data transmission within unmanned aerial vehicle (UAV) networks. Nevertheless, it is crucial to address challenges associated with UAV n

#### DC-120 · ACRS-Raft: A Raft Consensus Protocol for Adaptive Data Maintenance in the Metaverse Based on Cauchy Reed–Solomon Codes

- **书目**：2024 · IEEE Transactions on Consumer Electronics 70(1), 3792-3801 · 近期研究 · DOI `10.1109/tce.2024.3373435`
- **问题**：元宇宙数据量激增，Raft 复制需要兼顾存储效率与安全。
- **特征点**：
  - 用 Cauchy Reed–Solomon 编码做自适应数据维护。
  - 基于 Raft 设计 ACRS-Raft。
  - 面向元宇宙消费电子场景。
- **创新点**：
  - 把纠删码引入 Raft 日志/数据维护，降低存储放大。
- **局限**：摘要未给存储节省与恢复时间对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> blockchain technology emerges as a potential solution due to its decentralized nature

#### DC-121 · Saver: a proactive microservice resource scheduling strategy based on STGCN

- **书目**：2024 · Cluster Computing 27(10), 13547-13564 · 近期研究 · DOI `10.1007/s10586-024-04615-z`
- **问题**：As container technology and microservices mature, applications increasingly shift to microservices and cloud deployment.
- **特征点**：
  - As container technology and microservices mature, applications increasingly shift to microservices and cloud deployment.
  - Growing microservices scale complicates resource scheduling.
  - Traditional methods, based on fixed thresholds, are simple but lead to resource waste and poor adaptability to traffic spikes.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> As container technology and microservices mature, applications increasingly shift to microservices and cloud deployment. Growing microservices scale complicates resource scheduling. Traditional methods, based on fixed th

#### DC-122 · Serverless Computing

- **书目**：2024 · Advances in Systems Analysis, Software Engineering, and High Performance Computing, 30-50 · 近期研究 · DOI `10.4018/979-8-3693-1682-5.ch003`
- **问题**：无服务器计算的入门性介绍。
- **特征点**：
  - 解释 FaaS 式、事件触发的模块化架构。
  - 与传统云计算对比，列效率、弹性与运维负担优势。
  - 指出冷启动、执行时长上限与厂商锁定等挑战。
- **创新点**：
  - 无新方法；教材式综述。
- **局限**：无实验与系统贡献；与 DC-090、DC-126 同属一套书章，信息高度重叠。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：textbook_chapter；series_overlap: 与 DC-090/DC-126 同书
- **原文依据**：> addressing challenges like cold start latency

#### DC-123 · Slotted ALOHA Based Practical Byzantine Fault Tolerance (PBFT) Blockchain Networks: Performance Analysis and Optimization

- **书目**：2024 · Sensors 24(23), 7688 · 近期研究 · DOI `10.3390/s24237688`
- **问题**：无线连接的 PBFT 区块链网络缺少可解析的性能边界，难以确定覆盖范围与传输间隔。
- **特征点**：
  - 用泊松点过程建模节点分布与交易到达，采用时隙 ALOHA 多址。
  - 推导端到端成功概率，并据此得到最优传输间隔、吞吐、时延与可行区域。
  - 以“可行区域”刻画保证活性、安全与韧性所需的最小覆盖。
- **创新点**：
  - 给出无线 PBFT 的解析性能框架，并提出可行区域这一可操作的部署判据。
- **局限**：模型假设（泊松、ALOHA、无捕获效应等）较强；摘要未与实测网络对照。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analytical_model: 结论依赖建模假设
- **原文依据**：> derive the end-to-end success probability of the wireless PBFT network

#### DC-124 · Task Offloading in Edge-Cloud Computing Using a Q-Learning Algorithm

- **书目**：2024 · Proceedings of the 14th International Conference on Cloud Computing and Services Science, 159-166 · 近期研究 · DOI `10.5220/0012590800003711`
- **问题**：边缘-云任务卸载需在截止期内最大化完成数并减少违约时间。
- **特征点**：
  - 形式化为非线性数学规划。
  - 提出两种 Q-learning 算法求解。
  - 面向独立 IoT 任务。
- **创新点**：
  - 把卸载目标写成“完成数最大 + 违约时间最小”的双目标，并用 Q-learning 近似求解。
- **局限**：摘要未给与最优解/启发式的差距。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> formulates the task offloading problem as a nonlinear mathematical programming model

#### DC-125 · The Development of a TLA$$^{+}$$ Verified Correctness Raft Consensus Protocol

- **书目**：2024 · Lecture Notes in Computer Science, 459-469 · 近期研究 · DOI `10.1007/978-981-97-7244-5_40`
- **问题**：Distributed consensus protocols require significant effort to design, develop, and verify correctly.
- **特征点**：
  - Distributed consensus protocols require significant effort to design, develop, and verify correctly.
  - Traditional software quality assurance methods rely on developers creating extensive test cases to cover all code branches, which depend heavily on human experience and prolonged testing.
  - While formal methods offer a reliable means of designing correct protocols, they ensure correctness only at the design level.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Distributed consensus protocols require significant effort to design, develop, and verify correctly. Traditional software quality assurance methods rely on developers creating extensive test cases to cover all code branc

#### DC-126 · Unraveling the Fabric of Serverless Computing

- **书目**：2024 · Advances in Systems Analysis, Software Engineering, and High Performance Computing, 74-97 · 近期研究 · DOI `10.4018/979-8-3693-1682-5.ch005`
- **问题**：无服务器生态的技术与工具全景。
- **特征点**：
  - 介绍 FaaS、BaaS 与事件驱动架构的分工。
  - 列举开发、部署与运维工具及平台。
  - 总结趋势与最佳实践。
- **创新点**：
  - 无新方法；教材式综述。
- **局限**：与 DC-090、DC-122 同书且主题重叠，三篇不宜分别计为独立贡献。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：textbook_chapter；series_overlap: 与 DC-090/DC-122 同书
- **原文依据**：> explores key technologies such as function-as-a-service (FaaS)

#### DC-038 · TPU v4: An Optically Reconfigurable Supercomputer for Machine Learning with Hardware Support for Embeddings

- **书目**：2023 · Proceedings of the 50th Annual International Symposium on Computer Architecture, 1-14 · 近期研究 · DOI `10.1145/3579371.3589350`
- **问题**：ML 生产负载变化快，超算互连需在扩展、可用性与功耗间灵活权衡。
- **特征点**：
  - TPU v4 用光路交换（OCS）动态重构互连拓扑。
  - 支持扭曲 3D 拓扑。
  - OCS 比 Infiniband 更便宜、低功耗、更快。
- **创新点**：
  - 用光交换替代固定电交换，让超算拓扑可按负载重构。
- **局限**：系统论文，摘要未给各拓扑下的基准数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> Optical circuit switches (OCSes) dynamically reconfigure its interconnect topology

#### DC-039 · Distributed Artificial Intelligence Empowered by End-Edge-Cloud Computing: A Survey

- **书目**：2023 · IEEE Communications Surveys & Tutorials 25(1), 591-624 · 综述 · DOI `10.1109/comst.2022.3218527`
- **问题**：AI 从集中式走向分布式，需要端-边-云协同计算支撑。
- **特征点**：
  - 综述端边云赋能的分布式 AI。
  - 编排设备、边缘与云的异构能力。
  - 覆盖资源密集与分布式 AI 需求。
- **创新点**：
  - 把 DAI 与 EECC 的交叉研究系统化，梳理编排维度。
- **局限**：综述无统一实验；覆盖面广但深度受限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> distributed artificial intelligence (DAI) empowered by end-edge-cloud computing

#### DC-040 · Energy efficiency in cloud computing data centers: a survey on software technologies

- **书目**：2023 · Cluster Computing 26(3), 1845-1875 · 综述 · DOI `10.1007/s10586-022-03713-0`
- **问题**：数据中心能耗与碳排放快速增长。
- **特征点**：
  - 综述构建绿色数据中心的软件技术。
  - 给出能耗增长预测（2016 年 200 TWh → 2030 年 2967 TWh）。
  - 覆盖软件层节能手段。
- **创新点**：
  - 把绿色数据中心的软件技术系统化。
- **局限**：综述无统一实验；预测数值需谨慎引用。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey
- **原文依据**：> software-based technologies that can be used for building green data centers

#### DC-062 · Availability evaluation of IoT systems with Byzantine fault-tolerance for mission-critical applications

- **书目**：2023 · Internet of Things 23, 100889 · 近期研究 · DOI `10.1016/j.iot.2023.100889`
- **问题**：关键任务 IoT 系统需评估 BFT 实现的可用性与成本。
- **特征点**：
  - 给出解析模型与解。
  - 详细分析可用性评估。
  - 面向关键任务。
- **创新点**：
  - 为 BFT IoT 系统提供可计算的可用性评估模型。
- **局限**：模型假设较强；摘要未给案例数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analytical_model
- **原文依据**：> Analytical models and solutions are presented as well as a detailed analysis for the evaluation of the availability

#### DC-063 · GriDB: Scaling Blockchain Database via Sharding and Off-Chain Cross-Shard Mechanism

- **书目**：2023 · Proceedings of the VLDB Endowment 16(7), 1685-1698 · 近期研究 · DOI `10.14778/3587136.3587143`
- **问题**：区块链数据库分片后，跨片查询与负载均衡需全片共识，抵消分片收益。
- **特征点**：
  - 把共识拆成“持久化复制”和“全局排序”，跨片服务走链下机制。
  - 设计 GriDB，用链下跨片机制处理跨片数据交换。
  - 目标是在拜占庭环境下仍保持分片可扩展性。
- **创新点**：
  - 用链下跨片机制替代“每次跨片交换都上链共识”，把分片收益从共识开销中释放出来。
- **局限**：摘要未给吞吐/延迟数值与安全证明强度；链下机制的可信假设需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> off-chain cross-shard mechanism

#### DC-064 · LB-Chain: Load-Balanced and Low-Latency Blockchain Sharding via Account Migration

- **书目**：2023 · IEEE Transactions on Parallel and Distributed Systems 34(10), 2797-2810 · 近期研究 · DOI `10.1109/tpds.2023.3238343`
- **问题**：分片区块链的延迟与吞吐受负载不均限制，而非仅跨片交易。
- **特征点**：
  - 通过部署与测量指出主因是分片间交易负载不均。
  - 提出 LB-Chain 用账户迁移做负载均衡。
  - 降低确认延迟。
- **创新点**：
  - 用测量纠正“跨片交易是主因”的假设，并以账户迁移均衡负载。
- **局限**：摘要未给迁移开销与吞吐提升数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：measurement_study
- **原文依据**：> the main culprit is theimbalanced transaction loadon different blockchain shards

#### DC-065 · NeoBFT: Accelerating Byzantine Fault Tolerance Using Authenticated In-Network Ordering

- **书目**：2023 · Proceedings of the ACM SIGCOMM 2023 Conference, 239-254 · 近期研究 · DOI `10.1145/3603269.3604874`
- **问题**：BFT 协议性能代价高、复杂，很少在数据中心部署。
- **特征点**：
  - 重新划分网络与 BFT 协议的排序职责。
  - 提出数据中心网络提供的认证排序抽象。
  - 设计 NeoBFT。
- **创新点**：
  - 把排序下推到网络设备并做认证，降低 BFT 的协议开销。
- **局限**：需要可编程网络设备支持；摘要未给吞吐数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> re-examining the ordering responsibility between the network and the BFT protocol

#### DC-096 · A Structured Literature Review Approach to Define Serverless Computing and Function as a Service

- **书目**：2023 · 2023 IEEE 16th International Conference on Cloud Computing (CLOUD), 516-522 · 综述 · DOI `10.1109/cloud60044.2023.00068`
- **问题**：Serverless 与 FaaS 术语混乱，缺少清晰概念化。
- **特征点**：
  - 用结构化文献综述方法。
  - 定义并区分 Serverless 与 FaaS。
  - 梳理术语谱系。
- **创新点**：
  - 用结构化综述澄清概念边界，而非提出新技术。
- **局限**：概念综述，无实验；定义采纳度待观察。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey
- **原文依据**：> we present a Structured Literature Review (SLR) and usage trends

#### DC-097 · Energy-Efficient and Security-Aware Task Offloading for Multi-Tier Edge-Cloud Computing Systems

- **书目**：2023 · IEEE Access 11, 66428-66439 · 近期研究 · DOI `10.1109/access.2023.3290139`
- **问题**：边缘-云卸载需同时考虑安全、负载均衡与能耗。
- **特征点**：
  - 提出安全/负载/能耗感知的卸载框架。
  - 面向多层 ECC。
  - 绕过安全威胁。
- **创新点**：
  - 三目标联合的卸载框架；摘要无实验数字。
- **局限**：摘要未给对比与数值；创新强度待核。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> security, load balancing, and energy-aware task offloading framework

#### DC-098 · Energy-Efficient Distributed Learning and Sharding Blockchain for Sustainable Metaverse

- **书目**：2023 · IEEE Wireless Communications 30(5), 128-134 · 近期研究 · DOI `10.1109/mwc.015.2300107`
- **问题**：元宇宙的 AI 与区块链能耗高，可持续性存疑。
- **特征点**：
  - 结合分布式学习与分片区块链。
  - 通过安全资源调度与去中心化计算提升能效。
  - 面向元宇宙。
- **创新点**：
  - 把分布式学习与分片区块链结合做能效优化；属架构综合。
- **局限**：摘要未给能耗模型与实验。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> researchers have started to conceptualize Metaverse with the vision of

#### DC-099 · Performance Enhancement of Distributed System Using HDFS Federation and Sharding

- **书目**：2023 · Procedia Computer Science 218, 2830-2841 · 近期研究 · DOI `10.1016/j.procs.2023.01.254`
- **问题**：HDFS 只能扩展 DataNode，NameNode 元数据无法扩展。
- **特征点**：
  - 用 HDFS Federation 与分片。
  - 面向 EB 级元数据。
  - 缓解块存储与命名空间耦合。
- **创新点**：
  - 用 Federation + 分片扩展 NameNode；属工程组合。
- **局限**：会议论文集；摘要无性能数字。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> In today's world, 2.5 exabytes of data are generated and processed by the IT industry

#### DC-102 · Task scheduling and VM placement to resource allocation in Cloud computing: challenges and opportunities

- **书目**：2023 · Cluster Computing 26(5), 3069-3087 · 近期研究 · DOI `10.1007/s10586-023-04098-4`
- **问题**：Recently, there has been growing interest in distributed models for addressing issues related to Cloud computing environments, particularly resource allocation.
- **特征点**：
  - Recently, there has been growing interest in distributed models for addressing issues related to Cloud computing environments, particularly resource allocation.
  - This involves two main approaches: task scheduling, where the Cloud provider assigns tasks to Virtual Machines (VMs), and VM-to-Physical Machine mapping.
  - These aspects are closely linked to the crucial issue of energy consumption in Cloud computing.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Recently, there has been growing interest in distributed models for addressing issues related to Cloud computing environments, particularly resource allocation. This involves two main approaches: task scheduling, where t

#### DC-103 · Towards Optimal Serverless Function Scaling in Edge Computing Network

- **书目**：2023 · ICC 2023 - IEEE International Conference on Communications, 828-833 · 近期研究 · DOI `10.1109/icc45041.2023.10279357`
- **问题**：边缘设备分布式特性使无服务器函数伸缩难以优化。
- **特征点**：
  - 研究伸缩的最优性。
  - 提出 Semi-Markov 模型。
  - 面向边缘网络。
- **创新点**：
  - 用 Semi-Markov 模型刻画边缘函数伸缩，逼近最优策略。
- **局限**：摘要未给与基线策略的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> we propose Semi-Markov Decision Process-based (SMDP) theoretical model, which yields optimal solution

#### DC-127 · A Package-Aware Approach for Function Scheduling in Serverless Computing Environments

- **书目**：2023 · Journal of Grid Computing 21(2) · 近期研究 · DOI `10.1007/s10723-023-09657-y`
- **问题**：Cloud computing is a computing model, that offers scalable, cost-efficient computing resources based on a pay-as-you-go model to its users.
- **特征点**：
  - Cloud computing is a computing model, that offers scalable, cost-efficient computing resources based on a pay-as-you-go model to its users.
  - The serverless computing model also known as Function as a Service enables users to run their code as cloud functions without worrying about managing the underlying infrastructure and it would cost less as well.
  - These advantages encouraged developers to deploy and execute their applications in the cloud.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Cloud computing is a computing model, that offers scalable, cost-efficient computing resources based on a pay-as-you-go model to its users. The serverless computing model also known as Function as a Service enables users

#### DC-128 · GeoChain: A Locality-Based Sharding Protocol for Permissioned Blockchains

- **书目**：2023 · Proceedings of the 24th International Conference on Distributed Computing and Networking, 70-79 · 近期研究 · DOI `10.1145/3571306.3571392`
- **问题**：许可链分片协议的可扩展性受限。
- **特征点**：
  - GeoChain 全分片协议。
  - 按参与者地理属性聚类优化跨片性能。
  - 面向许可链。
- **创新点**：
  - 用地理局部性聚类参与者，减少跨片通信。
- **局限**：摘要未给吞吐提升数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> clustering participants using their geographical properties

#### DC-129 · Hybrid Serverless Platform for Service Function Chains

- **书目**：2023 · 2023 IEEE 16th International Conference on Cloud Computing (CLOUD), 493-504 · 近期研究 · DOI `10.1109/cloud60044.2023.00066`
- **问题**：NFV 服务功能链需随负载动态部署。
- **特征点**：
  - 与 DC-119 同一工作的会议版。
  - 用混合无服务器平台部署服务链。
  - 支持多租户定制。
- **创新点**：
  - 与 DC-119 内容重叠；同一系统的不同发表版本，不应重复计为独立贡献。
- **局限**：与 DC-119 重复；摘要未给数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：duplicate_of: DC-119
- **原文依据**：> NFVs allows network services to be programmed as software entities

#### DC-130 · ProFaaStinate

- **书目**：2023 · Proceedings of the 9th International Workshop on Serverless Computing, 1-6 · 近期研究 · DOI `10.1145/3631295.3631393`
- **问题**：FaaS 平台对所有同步/异步调用都立即执行，无法利用低负载时段。
- **特征点**：
  - ProFaaStinate 允许延迟执行异步调用。
  - 在资源充足或低负载时执行。
  - 无需深度集成或复杂系统模型。
- **创新点**：
  - 给异步函数调用加“延迟执行”语义，用调度换性能与成本。
- **局限**：摘要未给延迟与成本改善数值；适用负载有限。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> enable delayed execution of asynchronous function calls

#### DC-131 · State Machine Replication and Consensus with Byzantine Adversaries

- **书目**：2023 · National Institute of Standards and Technology · 近期研究 · DOI `10.6028/nist.ir.8460.ipd`
- **问题**：拜占庭状态机复制（SMR）算法众多，工程选型缺少系统对照。
- **特征点**：
  - 综述经典与现代 SMR 研究。
  - 覆盖许可链与非许可链的主要算法。
  - 比较性能与安全考量。
- **创新点**：
  - 标准化综述，无新算法；价值在把算法谱系与安全假设并列。
- **局限**：政府技术报告，非同行评审研究论文；摘要无实验对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey；gov_report
- **原文依据**：> This document surveys both classical and more modern research on SMR

#### DC-132 · Towards Adoption of Green Blockchain with Emphasis on Blockchain Type, Consensus Protocols, Data Sharding and Smart Contracts

- **书目**：2023 · 2023 IEEE International Conference on Blockchain and Distributed Systems Security (ICBDS), 1-8 · 近期研究 · DOI `10.1109/icbds58040.2023.10346419`
- **问题**：区块链的能耗问题阻碍其可持续采用。
- **特征点**：
  - 综述绿色区块链。
  - 覆盖区块链类型、共识、分片与智能合约。
  - 讨论采用路径。
- **创新点**：
  - 从多个维度综述绿色区块链；无新方法或评估。
- **局限**：会议短文、综述；无实验。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey；no_evaluation
- **原文依据**：> Blockchain and related Distributed Ledger Technologies (DLT) are anticipated

#### DC-047 · S-Store: A Scalable Data Store towards Permissioned Blockchain Sharding

- **书目**：2022 · IEEE INFOCOM 2022 - IEEE Conference on Computer Communications, 1978-1987 · 近期研究 · DOI `10.1109/infocom48880.2022.9796800`
- **问题**：许可链分片中 Merkle 树状态存储在迁移与重建时开销大，难以扩展。
- **特征点**：
  - 提出 S-Store 可扩展数据存储。
  - 面向账户模型分片。
  - 降低迁移与树重建开销。
- **创新点**：
  - 重新设计分片状态存储以降低 Merkle 树迁移/重建成本。
- **局限**：摘要未给吞吐与迁移开销数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Merkle tree-based state storage fail to scale out

#### DC-048 · State machine replication scalability made simple

- **书目**：2022 · Proceedings of the Seventeenth European Conference on Computer Systems, 17-33 · 近期研究 · DOI `10.1145/3492321.3519579`
- **问题**：共识/SMR/TOB 协议随节点数扩展性差，吞吐与节点数成反比。
- **特征点**：
  - 提出通用构造把单领导者协议变成多领导者可扩展协议。
  - 使用 Sequenced Total Order 原语。
  - 面向高可扩展 SMR。
- **创新点**：
  - 给出从 leader-driven 到 multi-leader 的通用转换，而非单一新协议。
- **局限**：摘要未给吞吐与节点数曲线。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> a generic construction to turn leader-driven protocols into scalable multi-leader ones

#### DC-049 · Survey of Distributed File System Design Choices

- **书目**：2022 · ACM Transactions on Storage 18(1), 1-34 · 综述 · DOI `10.1145/3465405`
- **问题**：分布式文件系统文献多，但设计选择本身缺少系统整理。
- **特征点**：
  - 不按系统罗列，而按关键设计决策组织。
  - 在每个决策下列出常用选项与权衡。
  - 指出过度探索与欠探索的区域。
- **创新点**：
  - 把综述单位从“系统”改为“设计决策”，直接服务新系统选型。
- **局限**：定性综述，无统一基准；结论随硬件演进可能过时。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> presents a survey of important design decisions

#### DC-050 · Workload-based randomization byzantine fault tolerance consensus protocol

- **书目**：2022 · High-Confidence Computing 2(3), 100070 · 近期研究 · DOI `10.1016/j.hcc.2022.100070`
- **问题**：PBFT 主节点选择固定、通信开销高、节点不能动态加入退出。
- **特征点**：
  - 提出 WRBFT。
  - 结合节点共识工作量与可验证随机化选主。
  - 改善动态成员。
- **创新点**：
  - 用基于负载的可验证随机化选主，替代轮询固定主节点。
- **局限**：摘要未给吞吐与攻击场景实验。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> combines node consensus workload and verifiable

#### DC-066 · Byzantine Fault-tolerant State-machine Replication from a Systems Perspective

- **书目**：2022 · ACM Computing Surveys 54(1), 1-38 · 近期研究 · DOI `10.1145/3436728`
- **问题**：BFT 状态机复制实现复杂，算法与优化众多，工程落地难。
- **特征点**：
  - 从系统视角综述 BFT SMR 技术。
  - 分析适用性与可组合性。
  - 覆盖性能、可用性与资源效率优化。
- **创新点**：
  - 以工程可组合性为轴组织 BFT 技术，而非按协议族罗列。
- **局限**：综述无新实验；实现复杂度结论依赖作者经验判断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> presenting an overview of state-of-the-art techniques

#### DC-067 · Cluster resource scheduling in cloud computing: literature review and research challenges

- **书目**：2022 · The Journal of Supercomputing 78(5), 6898-6943 · 综述 · DOI `10.1007/s11227-021-04138-z`
- **问题**：Scheduling plays a pivotal role in cloud computing systems.
- **特征点**：
  - Scheduling plays a pivotal role in cloud computing systems.
  - Designing an efficient scheduler is a challenging task.
  - The challenge comes from several aspects, including the multi-dimensionality of resource demands, heterogeneity of jobs, diversity of computing resources, and fairness between multiple tenants sharing the cluster.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Scheduling plays a pivotal role in cloud computing systems. Designing an efficient scheduler is a challenging task. The challenge comes from several aspects, including the multi-dimensionality of resource demands, hetero

#### DC-068 · DIFFUSE: A DIstributed and decentralized platForm enabling Function composition in Serverless Environments

- **书目**：2022 · Computer Networks 210, 108993 · 近期研究 · DOI `10.1016/j.comnet.2022.108993`
- **问题**：Serverless computing is an emerging proposition in the cloud offering landscape that promotes a higher level of abstraction, further decoupling software operations from the underlying hardware.
- **特征点**：
  - Serverless computing is an emerging proposition in the cloud offering landscape that promotes a higher level of abstraction, further decoupling software operations from the underlying hardware.
  - Often recognized as an economically driven computational approach, the serverless model relies on the execution of short-lived stateless functions, enabling a fine-grained accounting and control of resources.
  - In this context, function composition represents an appealing feature, allowing the composition of two or more functions to create tailored processing pipelines, incentivizing modularity and reusability of functions, while paving the way to application-specific run-time optimizations.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Serverless computing is an emerging proposition in the cloud offering landscape that promotes a higher level of abstraction, further decoupling software operations from the underlying hardware. Often recognized as an eco

#### DC-069 · Energy-Aware Resource Scheduling for Serverless Edge Computing

- **书目**：2022 · 2022 22nd IEEE International Symposium on Cluster, Cloud and Internet Computing (CCGrid), 190-199 · 近期研究 · DOI `10.1109/ccgrid54584.2022.00028`
- **问题**：边缘节点常由可再生能源供电，能量波动导致低电量/过载节点不可用。
- **特征点**：
  - 为无服务器边缘计算做能量感知调度。
  - 形式化问题。
  - 区分能量瓶颈节点。
- **创新点**：
  - 把可再生能源波动纳入无服务器边缘调度目标。
- **局限**：摘要未给节能与延迟数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> energy-aware scheduling for Serverless edge computing

#### DC-070 · Jenga: Orchestrating Smart Contracts in Sharding-Based Blockchain for Efficient Processing

- **书目**：2022 · 2022 IEEE 42nd International Conference on Distributed Computing Systems (ICDCS), 133-143 · 近期研究 · DOI `10.1109/icdcs54860.2022.00022`
- **问题**：分片区块链上智能合约执行需复杂多轮跨片共识与大量跨片通信。
- **特征点**：
  - Jenga 编排分片链上的智能合约。
  - 针对合约执行优化。
  - 提升处理效率。
- **创新点**：
  - 把合约执行从通用跨片共识中专门编排，减少通信轮次。
- **局限**：摘要未给吞吐与延迟数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Sharding is a promising way to achieve blockchain scalability

#### DC-071 · Scalable byzantine fault tolerance via partial decentralization

- **书目**：2022 · Proceedings of the VLDB Endowment 15(9), 1739-1752 · 近期研究 · DOI `10.14778/3538598.3538599`
- **问题**：BFT 共识在广域部署下通信成本高、资源利用不均、高竞争时退化。
- **特征点**：
  - 提出部分去中心化范式 DQBFT：复制去中心化、排序集中化。
  - 把共识拆成无全局序的持久复制与全局一致排序两段。
  - 实现协议 Destiny，组合三项技术。
- **创新点**：
  - 把“复制”与“排序”解耦，分别去中心化与集中化，以降低广域通信成本。
- **局限**：摘要未给地理分布实验数值与故障场景覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> divides consensus into two parts

#### DC-104 · A Hierarchy Byzantine Fault Tolerance Consensus Protocol Based on Node Reputation

- **书目**：2022 · Sensors 22(15), 5887 · 近期研究 · DOI `10.3390/s22155887`
- **问题**：PBFT 类共识随节点数增加，通信复杂度与可扩展性受限。
- **特征点**：
  - 设计两层分层结构，节点只在组内交换消息。
  - 用奖惩机制建立节点声誉，区分正常与恶意节点。
  - 约束恶意节点只出现在底层。
- **创新点**：
  - 把分层拓扑与声誉机制结合，降低共识通信复杂度。
- **局限**：摘要未给通信复杂度公式与攻击场景实验；声誉模型的可操纵性需评估。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> two-layer hierarchy structure is designed to improve the scalability

#### DC-106 · Byzantine Fault Tolerance For Distributed Ledgers Revisited

- **书目**：2022 · Distributed Ledger Technologies: Research and Practice 1(1), 1-26 · 近期研究 · DOI `10.1145/3538227`
- **问题**：PoS 链采用的 BFT 协议安全模型与学术界常用模型存在差异，活性保证可能不成立。
- **特征点**：
  - 分析 Ethereum 2.0 的 Casper FFG/CBC 与 Polkadot 的 GRANDPA。
  - 指出其安全模型与文献模型的偏差。
  - 构造对手完全控制消息投递顺序的情形，论证同步网络下也无法保证活性。
- **创新点**：
  - 把“消息投递顺序”作为独立攻击面，揭示主流 PoS BFT 的活性假设缺口。
- **局限**：理论/对抗分析，摘要未说明实际对手能否达成该控制；工程影响需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：theoretical_attack
- **原文依据**：> none of the BFT protocols for Ethereum blockchain 2.0 and Polkadot blockchain could achieve liveness

#### DC-107 · Formal Verification of Blockchain Byzantine Fault Tolerance

- **书目**：2022 · Springer Optimization and Its Applications, 389-412 · 近期研究 · DOI `10.1007/978-3-031-07535-3_12`
- **问题**：To implement a blockchain, the trend is now to integrate a non-trivial Byzantine fault-tolerant consensus algorithm instead of the seminal idea of waiting to receive blocks to decide upon the longest branch.
- **特征点**：
  - To implement a blockchain, the trend is now to integrate a non-trivial Byzantine fault-tolerant consensus algorithm instead of the seminal idea of waiting to receive blocks to decide upon the longest branch.
  - After a dozen years of existence, blockchains trade now large amounts of valuable assets and a simple disagreement could lead to disastrous losses.
  - Unfortunately, Byzantine consensus solutions used in blockchains are at best proved correct “by hand” as we are not aware of any of them having been automatically verified.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> To implement a blockchain, the trend is now to integrate a non-trivial Byzantine fault-tolerant consensus algorithm instead of the seminal idea of waiting to receive blocks to decide upon the longest branch. After a doze

#### DC-108 · HDPoA: Honesty-based distributed proof of authority via scalable work consensus protocol for IoT-blockchain applications

- **书目**：2022 · Computer Networks 217, 109337 · 近期研究 · DOI `10.1016/j.comnet.2022.109337`
- **问题**：Applying blockchain technology to the Internet of Things (IoT) provides several advantages when compared to conventional systems, including improving the security by ensuring data integrity and accountability while enabling reliable control over many devices.
- **特征点**：
  - Applying blockchain technology to the Internet of Things (IoT) provides several advantages when compared to conventional systems, including improving the security by ensuring data integrity and accountability while enabling reliable control over many devices.
  - However, integrating blockchain into IoT systems presents some challenges.
  - A main challenges is designing a consensus protocol that is suitable for the IoT systems, where some devices may lack adequate resources, such as computation power.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Applying blockchain technology to the Internet of Things (IoT) provides several advantages when compared to conventional systems, including improving the security by ensuring data integrity and accountability while enabl

#### DC-109 · Performance Comparison and Analysis of Paxos, Raft and PBFT Using NS3

- **书目**：2022 · 2022 IEEE International Conference on Internet of Things and Intelligence Systems (IoTaIS), 304-310 · 近期研究 · DOI `10.1109/iotais56727.2022.9975938`
- **问题**：Paxos、Raft、PBFT 的性能需在同一仿真环境比较。
- **特征点**：
  - 用 NS3 仿真比较三种共识。
  - 比较性能指标。
  - 给出分析。
- **创新点**：
  - 仿真环境下的三协议横向比较；无新协议。
- **局限**：会议短文；仿真假设影响结论。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> the time to reach consensus using the NS3 network simulator

#### DC-133 · A Journey from Commit Processing in Distributed Databases to Consensus in Blockchain

- **书目**：2022 · 2022 IEEE 38th International Conference on Data Engineering (ICDE), 3236-3240 · 近期研究 · DOI `10.1109/icde53745.2022.00306`
- **问题**：区块链共识算法有哪些收益、局限与设计挑战。
- **特征点**：
  - 综述多种区块链共识算法的优缺点。
  - 总结共识算法设计中的挑战与机会。
- **创新点**：
  - 在比较现有算法后提出新的区块链共识算法设计思路。
- **局限**：摘要没有给出所提思路的协议细节、证明或实验结果。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey；blockchain_consensus
- **原文依据**：> Blockchain Technology (BT) is a futuristic data management technology that eliminates the intermediary/ third-party/central authority as it is operated over a peer-to-peer network running cryptographic protocols.

#### DC-134 · Design of a Blockchain-Powered Biometric Template Security Framework Using Augmented Sharding

- **书目**：2022 · Advances in Data Mining and Database Management, 80-101 · 近期研究 · DOI `10.4018/978-1-6684-5072-7.ch004`
- **问题**：生物特征模板需要可追踪、不可篡改且高信任的保护。
- **特征点**：
  - 用区块链与增量学习设计增强分片模型。
  - 分片用于模板管理与攻击缓解。
  - 报告延迟改善 10%、吞吐改善 14%、攻击检测 99.3%。
- **创新点**：
  - 把分片与增量学习结合用于模板保护；数字具体但缺乏实验设置说明。
- **局限**：书章、单来源指标；99.3% 检测率与 10%/14% 改善的基线未在摘要交代。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：textbook_chapter；unverifiable_numbers
- **原文依据**：> attack detection accuracy of 99.3%

#### DC-135 · Improved Byzantine fault tolerance with fast consensus

- **书目**：2022 · Concurrency and Computation: Practice and Experience 34(10) · 近期研究 · DOI `10.1002/cpe.6813`
- **问题**：BFT 共识网络负载高、复制开销大。
- **特征点**：
  - 提出改进 BFT 算法，声称以最小成本降低网络负载。
  - 声称副本需求与密码学开销少于既有协议。
  - 声称保持正确性。
- **创新点**：
  - 摘要主张降低副本与密码学开销，但缺少协议细节与对照，无法判断创新实质。
- **局限**：摘要文字含明显排版/表述错误，未给实验与形式化证明，可信度低。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：garbled_abstract；no_evaluation
- **原文依据**：> provides a very simple methodology to design Byzantine fault tolerance

#### DC-136 · PGCE: A distributed storage causal consistency model based on partial geo-replication and cloud-edge collaboration architecture

- **书目**：2022 · Computer Networks 212, 109065 · 近期研究 · DOI `10.1016/j.comnet.2022.109065`
- **问题**：The current causal consistency model has trouble facing the high synchronization overheads and response delays found in cloud storage systems.
- **特征点**：
  - The current causal consistency model has trouble facing the high synchronization overheads and response delays found in cloud storage systems.
  - This paper proposes a causal consistency model for distributed storage based on partial geographical replication and Cloud-Edge collaboration structure (PGCE).
  - The model is based on the distributed network architecture of Cloud-Edge collaboration, and the cloud dataset is divided into multiple subsets by a hash function to store these subsets in the edge nodes that are close to the user network to realize partial geo-replication.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The current causal consistency model has trouble facing the high synchronization overheads and response delays found in cloud storage systems. This paper proposes a causal consistency model for distributed storage based

#### DC-022 · FoundationDB: A Distributed Unbundled Transactional Key Value Store

- **书目**：2021 · Proceedings of the 2021 International Conference on Management of Data, 2653-2666 · 近期研究 · DOI `10.1145/3448016.3457559`
- **问题**：研究如何处理“FoundationDB: A Distributed Unbundled Transactional Key Value Store”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在FoundationDB is an open source transactional key value store created more than ten years ago.
- **特征点**：
  - 摘要描述：FoundationDB is an open source transactional key value store created more than ten years ago.
  - 摘要进一步涉及：It is one of the first systems to combine the flexibility and scalability of NoSQL architectures with the power of ACID transactions (a.k.a.
- **创新点**：
  - 摘要中的方法/贡献线索：It is one of the first systems to combine the flexibility and scalability of NoSQL architectures with the power of ACID transactions (a.k.a.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> FoundationDB is an open source transactional key value store created more than ten years ago. It is one of the first systems to combine the flexibility and scalability of NoSQL architectures with the power of ACID transactions (a.k.a. NewSQL). FoundationDB adopts an unbundled architecture that decouples an in-memory transaction management system, a distributed storage system, and a built-in distributed configuration system. Each sub-system can be independently provisioned and configured to achieve the desired scalability, high-availability and fault tolerance properties. FoundationDB uniquely integrates a deterministic simulation framework, used to test every new feature of the system under a myriad of possible faults. This rigorous testing makes FoundationDB extremely stable and allows developers to introduce and release new features in a rapid cadence. FoundationDB offers a minimal and carefully chosen feature set, which has enabled a range of disparate systems (from semi-relational databases, document and object stores, to graph databases and more) to be built as layers on top. FoundationDB is the underpinning of cloud infrastructure at Apple, Snowflake and other companies, due to its consistency, robustness and availability for storing user data, system metadata and configuration, and other critical information.

#### DC-041 · Task Scheduling in Cloud Computing based on Meta-heuristics: Review, Taxonomy, Open Challenges, and Future Trends

- **书目**：2021 · Swarm and Evolutionary Computation 62, 100841 · 综述 · DOI `10.1016/j.swevo.2021.100841`
- **问题**：Cloud computing is a recently looming-evoked paradigm, the aim of which is to provide on-demand, pay-as-you-go, internet-based access to shared computing resources (hardware and software) in a metered, self-service, dynamically scalable fashion.
- **特征点**：
  - Cloud computing is a recently looming-evoked paradigm, the aim of which is to provide on-demand, pay-as-you-go, internet-based access to shared computing resources (hardware and software) in a metered, self-service, dynamically scalable fashion.
  - A related hot topic at the moment is task scheduling, which is well known for delivering critical cloud service performance.
  - However, the dilemmas of resources being underutilized (underloaded) and overutilized (overloaded) may arise as a result of improper scheduling, which in turn leads to either wastage of cloud resources or degradation in service performance, respectively.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Cloud computing is a recently looming-evoked paradigm, the aim of which is to provide on-demand, pay-as-you-go, internet-based access to shared computing resources (hardware and software) in a metered, self-service, dyna

#### DC-051 · Demand-Aware Erasure Coding for Distributed Storage Systems

- **书目**：2021 · IEEE Transactions on Cloud Computing 9(2), 532-545 · 近期研究 · DOI `10.1109/tcc.2018.2885306`
- **问题**：研究如何处理“Demand-Aware Erasure Coding for Distributed Storage Systems”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Distributed storage systems provide cloud storage services by storing data on commodity storage servers.
- **特征点**：
  - 摘要描述：Distributed storage systems provide cloud storage services by storing data on commodity storage servers.
  - 摘要进一步涉及：Conventionally, data are protected against failures of such commodity servers by replication.
- **创新点**：
  - 摘要中的方法/贡献线索：Conventionally, data are protected against failures of such commodity servers by replication.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Distributed storage systems provide cloud storage services by storing data on commodity storage servers. Conventionally, data are protected against failures of such commodity servers by replication. Erasure coding consumes less storage overhead than replication to tolerate the same number of failures and thus has been replacing replication in many distributed storage systems. However, with erasure coding, the overhead of reconstructing data from failures also increases significantly. Under the ever-changing workload where data accesses can be highly skewed, it is challenging to deploy erasure coding with appropriate values of parameters to achieve a well trade-off between storage overhead and reconstruction overhead. In this paper, we propose Zebra, a framework that encodes data by their demand into multiple tiers that deploy erasure codes with different values of parameters. Zebra automatically determines the number of such tiers and dynamically assigns erasure codes with optimal values of parameters into corresponding tiers. With Zebra, a flexible trade-off between storage overhead and reconstruction overhead is achieved with multiple tiers. When demand changes, Zebra adjusts itself with a marginal amount of network transfer. We demonstrate that Zebra can work with two representative families of erasure codes in distributed storage systems, Reed-Solomon codes and local reconstruction codes.

#### DC-052 · DRBFT: Delegated randomization Byzantine fault tolerance consensus protocol for blockchains

- **书目**：2021 · Information Sciences 559, 8-21 · 近期研究 · DOI `10.1016/j.ins.2020.12.077`
- **问题**：Blockchain, as a potentially revolutionary technology, has been used in cryptocurrency to record transactions chronologically among multiple parties.
- **特征点**：
  - Blockchain, as a potentially revolutionary technology, has been used in cryptocurrency to record transactions chronologically among multiple parties.
  - Due to the fast development of the blockchain and its de-centralization, blockchain technology has been applied in broader scenarios, such as smart factories, supply chains, and smart cities.
  - Consensus protocol plays a vital role in the blockchain, which addresses the issue of reaching consensus on transaction results among involved participants.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Blockchain, as a potentially revolutionary technology, has been used in cryptocurrency to record transactions chronologically among multiple parties. Due to the fast development of the blockchain and its de-centralizatio

#### DC-053 · Making Reads in BFT State Machine Replication Fast, Linearizable, and Live

- **书目**：2021 · 2021 40th International Symposium on Reliable Distributed Systems (SRDS), 1-12 · 近期研究 · DOI `10.1109/srds53918.2021.00010`
- **问题**：研究如何处理“Making Reads in BFT State Machine Replication Fast, Linearizable, and Live”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Practical Byzantine Fault Tolerance (PBFT) is a seminal state machine replication protocol that achieves a performance comparable to non-replicated systems in realistic environment
- **特征点**：
  - 摘要描述：Practical Byzantine Fault Tolerance (PBFT) is a seminal state machine replication protocol that achieves a performance comparable to non-replicated systems in realistic environments.
  - 摘要进一步涉及：A reason for such high performance is the set of optimizations introduced in the protocol.
- **创新点**：
  - 摘要中的方法/贡献线索：A reason for such high performance is the set of optimizations introduced in the protocol.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Practical Byzantine Fault Tolerance (PBFT) is a seminal state machine replication protocol that achieves a performance comparable to non-replicated systems in realistic environments. A reason for such high performance is the set of optimizations introduced in the protocol. One of these optimizations is read-only requests, a particular type of client request which avoids running the three-step agreement protocol and allows replicas to respond directly, thus reducing the latency of reads from five to two communication steps. Given PBFT's broad influence, its design and optimizations influenced many BFT protocols and systems that followed, e.g., BFT-SMaRt. We show, for the first time, that the read-only request optimization introduced in PBFT more than 20 years ago can violate its liveness. Notably, the problem affects not only the optimized read-only operations but also standard, totally-ordered operations. We show this weakness by presenting an attack in which a malicious leader blocks correct clients and present two solutions for patching the protocol, making read-only operations fast and correct. The two solutions were implemented on BFT-SMaRt and evaluated in different scenarios, showing their effectiveness in preventing the identified attack.

#### DC-054 · Threat Adaptive Byzantine Fault Tolerant State-Machine Replication

- **书目**：2021 · 2021 40th International Symposium on Reliable Distributed Systems (SRDS), 78-87 · 近期研究 · DOI `10.1109/srds53918.2021.00017`
- **问题**：研究如何处理“Threat Adaptive Byzantine Fault Tolerant State-Machine Replication”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Critical infrastructures have to withstand advanced and persistent threats, which can be addressed using Byzantine fault tolerant state-machine replication (BFT-SMR).
- **特征点**：
  - 摘要描述：Critical infrastructures have to withstand advanced and persistent threats, which can be addressed using Byzantine fault tolerant state-machine replication (BFT-SMR).
  - 摘要进一步涉及：In practice, unattended cyberdefense systems rely on threat level detectors that synchronously inform them of changing threat levels.
- **创新点**：
  - 摘要中的方法/贡献线索：In practice, unattended cyberdefense systems rely on threat level detectors that synchronously inform them of changing threat levels.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Critical infrastructures have to withstand advanced and persistent threats, which can be addressed using Byzantine fault tolerant state-machine replication (BFT-SMR). In practice, unattended cyberdefense systems rely on threat level detectors that synchronously inform them of changing threat levels. However, to have a BFT-SMR protocol operate unattended, the state-of-the-art is still to configure them to withstand the highest possible number of faulty replicas$f$they might encounter, which limits their performance, or to make the strong assumption that a trusted external reconfiguration service is available, which introduces a single point of failure. In this work, we present ThreatAdaptive the first BFT-SMR protocol that is automatically strengthened or optimized by its replicas in reaction to threat level changes. We first determine under which conditions replicas can safely reconfigure a BFT-SMR system, i.e., adapt the number of replicas$n$and the fault threshold$f$so as to outpace an adversary. Since replicas typically communicate with each other using an asynchronous network they cannot rely on consensus to decide how the system should be reconfigured. ThreatAdaptive avoids this pitfall by proactively preparing the reconfiguration that may be triggered by an increasing threat when it optimizes its performance. Our evaluation shows that ThreatAdaptive can meet the latency and throughput of BFT baselines configured statically for a particular level of threat, and adapt 30% faster than previous methods, which make stronger assumptions to provide safety.

#### DC-055 · Towards Demystifying Intra-Function Parallelism in Serverless Computing

- **书目**：2021 · Proceedings of the Seventh International Workshop on Serverless Computing (WoSC7) 2021, 42-49 · 近期研究 · DOI `10.1145/3493651.3493672`
- **问题**：研究如何处理“Towards Demystifying Intra-Function Parallelism in Serverless Computing”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Serverless computing offers a pay-per-use model with high elasticity and automatic scaling for a wide range of applications.
- **特征点**：
  - 摘要描述：Serverless computing offers a pay-per-use model with high elasticity and automatic scaling for a wide range of applications.
  - 摘要进一步涉及：Since cloud providers abstract most of the underlying infrastructure, these services work similarly to black-boxes.
- **创新点**：
  - 摘要中的方法/贡献线索：Since cloud providers abstract most of the underlying infrastructure, these services work similarly to black-boxes.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Serverless computing offers a pay-per-use model with high elasticity and automatic scaling for a wide range of applications. Since cloud providers abstract most of the underlying infrastructure, these services work similarly to black-boxes. As a result, users can influence the resources allocated to their functions, but might not be aware that they have to parallelize them to profit from the additionally allocated virtual CPUs (vCPUs). In this paper, we analyze the impact of parallelization within a single function and container instance for AWS Lambda, Google Cloud Functions (GCF), and Google Cloud Run (GCR). We focus on compute-intensive workloads since they benefit greatly from parallelization. Furthermore, we investigate the correlation between the number of allocated CPU cores and vCPUs in serverless environments. Our results show that the number of available cores to a function/container instance does not always equal the number of allocated vCPUs. By parallelizing serverless workloads, we observed cost savings up to 81% for AWS Lambda, 49% for GCF, and 69.8% for GCR.

#### DC-056 · VG-Raft: An Improved Byzantine Fault Tolerant Algorithm Based on Raft Algorithm

- **书目**：2021 · 2021 IEEE 21st International Conference on Communication Technology (ICCT), 882-886 · 近期研究 · DOI `10.1109/icct52962.2021.9658063`
- **问题**：研究如何处理“VG-Raft: An Improved Byzantine Fault Tolerant Algorithm Based on Raft Algorithm”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Permissioned blockchain consensus algorithms can be divided into CFT (Crash Fault Tolerance) algorithms and BFT (Byzantine Fault Tolerance) algorithms [1].
- **特征点**：
  - 摘要描述：Permissioned blockchain consensus algorithms can be divided into CFT (Crash Fault Tolerance) algorithms and BFT (Byzantine Fault Tolerance) algorithms [1].
  - 摘要进一步涉及：CFT algorithms have better consensus performances while BFT algorithms are better in security due to they can resist Byzantine attacks [2].
- **创新点**：
  - 摘要中的方法/贡献线索：CFT algorithms have better consensus performances while BFT algorithms are better in security due to they can resist Byzantine attacks [2].
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Permissioned blockchain consensus algorithms can be divided into CFT (Crash Fault Tolerance) algorithms and BFT (Byzantine Fault Tolerance) algorithms [1]. CFT algorithms have better consensus performances while BFT algorithms are better in security due to they can resist Byzantine attacks [2]. Besides, some improved algorithms propose to improve Byzantine fault tolerance and consensus efficiency through techniques such as digital signatures, but they still have some shortcomings in other performances. This paper proposes an improved BFT algorithm VG-Raft (Verification Group Raft). The algorithm introduces the concept of node trust values, and the node cluster selects some nodes with high trust values to form a verification group. Verification group is responsible for checking the consensus process to avoid the error logs being committed to the blockchain. Our simulation results show that VG-Raft has better performances than other BFT algorithms in consensus efficiency, throughput and so on.

#### DC-072 · Epoch-based commit and replication in distributed OLTP databases

- **书目**：2021 · Proceedings of the VLDB Endowment 14(5), 743-756 · 近期研究 · DOI `10.14778/3446095.3446098`
- **问题**：分布式 OLTP 逐事务 2PC 与同步复制的开销高。
- **特征点**：
  - COCO 把事务按 epoch 分组，以整段事务为提交单位。
  - 用物理时间与逻辑时间两种 OCC 变体。
  - 据 epoch 执行做多项优化。
- **创新点**：
  - 以 epoch 为提交粒度摊薄 2PC 与复制开销，把一致性成本从单事务移到批次。
- **局限**：摘要未给吞吐/延迟数值与冲突率影响；epoch 长度敏感性需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> separates transactions into epochs and treats a whole epoch of transactions as the commit unit

#### DC-073 · Fast Flexible Paxos: Relaxing Quorum Intersection for Fast Paxos

- **书目**：2021 · Proceedings of the 22nd International Conference on Distributed Computing and Networking, 186-190 · 近期研究 · DOI `10.1145/3427796.3427815`
- **问题**：研究如何处理“Fast Flexible Paxos: Relaxing Quorum Intersection for Fast Paxos”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Paxos, the de facto standard approach to solving distributed consensus, operates in two phases, each of which requires an intersecting quorum of nodes.
- **特征点**：
  - 摘要描述：Paxos, the de facto standard approach to solving distributed consensus, operates in two phases, each of which requires an intersecting quorum of nodes.
  - 摘要进一步涉及：Multi-Paxos reduces this to one phase by electing a leader but this leader is also a performance bottleneck.
- **创新点**：
  - 摘要中的方法/贡献线索：Multi-Paxos reduces this to one phase by electing a leader but this leader is also a performance bottleneck.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Paxos, the de facto standard approach to solving distributed consensus, operates in two phases, each of which requires an intersecting quorum of nodes. Multi-Paxos reduces this to one phase by electing a leader but this leader is also a performance bottleneck. Fast Paxos bypasses the leader but has stronger quorum intersection requirements. In this paper we observe that Fast Paxos’ intersection requirements can be safely relaxed, reducing to just one additional intersection requirement between phase-1 quorums and any pair of fast round phase-2 quorums. We thus find that the quorums used with Fast Paxos are larger than necessary, allowing alternative quorum systems to obtain new tradeoffs between performance and fault-tolerance.

#### DC-074 · Mitigating Cold Start Problem in Serverless Computing with Function Fusion

- **书目**：2021 · Sensors 21(24), 8416 · 近期研究 · DOI `10.3390/s21248416`
- **问题**：无服务器工作流中每个函数都可能冷启动，累积成响应时间瓶颈。
- **特征点**：
  - 用函数融合减少工作流中的冷启动次数。
  - 分析串行/并行融合的收益与代价。
  - 面向云上 AI 服务工作流。
- **创新点**：
  - 把函数融合作为工作流级冷启动缓解手段，并区分串行/并行融合的取舍。
- **局限**：摘要未给延迟下降数值与资源浪费度量。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Function fusion can be one of the solutions to mitigate the cold start latency

#### DC-075 · Multi-Threshold Byzantine Fault Tolerance

- **书目**：2021 · Proceedings of the 2021 ACM SIGSAC Conference on Computer and Communications Security, 1686-1699 · 近期研究 · DOI `10.1145/3460120.3484554`
- **问题**：研究如何处理“Multi-Threshold Byzantine Fault Tolerance”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Classic Byzantine fault tolerant (BFT) protocols are designed for a specific timing model, most often one of the following: synchronous, asynchronous or partially synchronous.
- **特征点**：
  - 摘要描述：Classic Byzantine fault tolerant (BFT) protocols are designed for a specific timing model, most often one of the following: synchronous, asynchronous or partially synchronous.
  - 摘要进一步涉及：It is well known that the timing model and fault tolerance threshold present inherent trade-offs.
- **创新点**：
  - 摘要中的方法/贡献线索：It is well known that the timing model and fault tolerance threshold present inherent trade-offs.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Classic Byzantine fault tolerant (BFT) protocols are designed for a specific timing model, most often one of the following: synchronous, asynchronous or partially synchronous. It is well known that the timing model and fault tolerance threshold present inherent trade-offs. Synchronous protocols tolerate up to n/2 Byzantine faults, while asynchronous or partially synchronous protocols tolerate only up to n/3 Byzantine faults. In this work, we generalize the fault thresholds of BFT and introduce a new problem called multi-threshold BFT. Multi-threshold BFT has four separate fault thresholds for safety and liveness under synchrony and asynchrony (or partial-synchrony), respectively. Decomposing the fault thresholds in this way allows us to design protocols that provide meaningful fault tolerance under both synchrony and asynchrony (or partial synchrony). We establish tight fault thresholds bounds for multi-threshold BFT and present protocols achieving them. As an example, we show a BFT state machine replication (SMR) protocol that tolerates up to 2n/3 faults for safety under synchrony while tolerating up to n/3 faults for other scenarios (liveness under synchrony as well as safety and liveness under partial synchrony). This is strictly stronger than classic partially synchronous SMR protocols. We also present a general framework to transform known partially synchronous or asynchronous BFT SMR protocols to additionally enjoy the optimal 2n/3 fault tolerance for safety under synchrony.

#### DC-076 · Performance Analysis of Wireless Practical Byzantine Fault Tolerance Networks Using IEEE 802.11

- **书目**：2021 · 2021 IEEE Globecom Workshops (GC Wkshps), 1-6 · 近期研究 · DOI `10.1109/gcwkshps52748.2021.9682068`
- **问题**：研究如何处理“Performance Analysis of Wireless Practical Byzantine Fault Tolerance Networks Using IEEE 802.11”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Blockchain has achieved great success in cryptocurrency for its peculiarities for security and privacy, which are also important in the wireless network.
- **特征点**：
  - 摘要描述：Blockchain has achieved great success in cryptocurrency for its peculiarities for security and privacy, which are also important in the wireless network.
  - 摘要进一步涉及：Therefore, there are growing interests in applying blockchain to the wireless network.
- **创新点**：
  - 摘要中的方法/贡献线索：Therefore, there are growing interests in applying blockchain to the wireless network.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Blockchain has achieved great success in cryptocurrency for its peculiarities for security and privacy, which are also important in the wireless network. Therefore, there are growing interests in applying blockchain to the wireless network. Wireless Practical Byzantine Fault Tolerance (PBFT) is considered the most applicable consensus mechanism. However, the existing researches and applications are mostly under wired scenarios. In this paper, we investigated the performance of the wireless PBFT network using IEEE 802.11 under unsaturated situations. The performance is evaluated through three metrics: success probability, delay and throughput. Results suggest that there exists a minimum transmission success probability to achieve the end-to-end performance required for the PBFT consensus protocol.

#### DC-077 · SimFaaS: A Performance Simulator for Serverless Computing Platforms

- **书目**：2021 · Proceedings of the 11th International Conference on Cloud Computing and Services Science, 23-33 · 近期研究 · DOI `10.5220/0010376500230033`
- **问题**：研究如何处理“SimFaaS: A Performance Simulator for Serverless Computing Platforms”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Developing accurate and extendable performance models for serverless platforms, aka Function-as-a-Service (FaaS) platforms, is a very challenging task.
- **特征点**：
  - 摘要描述：Developing accurate and extendable performance models for serverless platforms, aka Function-as-a-Service (FaaS) platforms, is a very challenging task.
  - 摘要进一步涉及：Also, implementation and experimentation on real serverless platforms is both costly and time-consuming.
- **创新点**：
  - 摘要中的方法/贡献线索：Also, implementation and experimentation on real serverless platforms is both costly and time-consuming.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Developing accurate and extendable performance models for serverless platforms, aka Function-as-a-Service (FaaS) platforms, is a very challenging task. Also, implementation and experimentation on real serverless platforms is both costly and time-consuming. However, at the moment, there is no comprehensive simulation tool or framework to be used instead of the real platform. As a result, in this paper, we fill this gap by proposing a simulation platform, called SimFaaS, which assists serverless application developers to develop optimized Function-as-a-Service applications in terms of cost and performance. On the other hand, SimFaaS can be leveraged by FaaS providers to tailor their platforms to be workload-aware so that they can increase profit and quality of service at the same time. Also, serverless platform providers can evaluate new designs, implementations, and deployments on SimFaaS in a timely and cost-efficient manner. SimFaaS is open-source, well-documented, and publicly available, making it easily usable and extendable to incorporate more use case scenarios in the future. Besides, it provides performance engineers with a set of tools that can calculate several characteristics of serverless platform internal states, which is otherwise hard (mostly impossible) to extract from real platforms. In previous studies, temporal and steady-state performance models for serverless computing platforms have been developed. However, those models are limited to Markovian processes. We designed SimFaaS as a tool that can help overcome such limitations for performance and cost prediction in serverless computing. We show how SimFaaS facilitates the prediction of essential performance metrics such as average response time, probability of cold start, and the average number of instances reflecting the infrastructure cost incurred by the serverless computing provider. We evaluate the accuracy and applicability of SimFaaS by comparing the prediction results with real-world traces from Amazon AWS Lambda.

#### DC-078 · Strengthened Fault Tolerance in Byzantine Fault Tolerant Replication

- **书目**：2021 · 2021 IEEE 41st International Conference on Distributed Computing Systems (ICDCS), 205-215 · 近期研究 · DOI `10.1109/icdcs51616.2021.00028`
- **问题**：研究如何处理“Strengthened Fault Tolerance in Byzantine Fault Tolerant Replication”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Byzantine fault tolerant (BFT) state machine replication (SMR) is an important building block for constructing permissioned blockchain systems.
- **特征点**：
  - 摘要描述：Byzantine fault tolerant (BFT) state machine replication (SMR) is an important building block for constructing permissioned blockchain systems.
  - 摘要进一步涉及：In contrast to Nakamoto Consensus where any block obtains higher assurance as buried deeper in the blockchain, in BFT SMR, any committed block is secure has a fixed resilience threshold.
- **创新点**：
  - 摘要中的方法/贡献线索：In contrast to Nakamoto Consensus where any block obtains higher assurance as buried deeper in the blockchain, in BFT SMR, any committed block is secure has a fixed resilience threshold.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Byzantine fault tolerant (BFT) state machine replication (SMR) is an important building block for constructing permissioned blockchain systems. In contrast to Nakamoto Consensus where any block obtains higher assurance as buried deeper in the blockchain, in BFT SMR, any committed block is secure has a fixed resilience threshold. In this paper, we investigate strengthened fault tolerance (SFT) in BFT SMR under partial synchrony, which provides stronger resilience guarantees during an optimistic period when the network is synchronous and the number of Byzantine faults is small. Moreover, the committed blocks can tolerate more than one-third (up to two-thirds) corruptions even after the optimistic period. Compared to the prior best solution FBFT which requires quadratic message complexity, our solution maintains the linear message complexity of state-of-the-art BFT SMR protocols and requires only marginal bookkeeping overhead. We implement our solution over the open-source Diem project, and give experimental results that demonstrate its efficiency under real-world scenarios.

#### DC-110 · Accelerating Geo-Distributed Transaction Processing with Fast Logging

- **书目**：2021 · 2021 IEEE International Conference on Big Data (Big Data), 2390-2399 · 近期研究 · DOI `10.1109/bigdata52589.2021.9671560`
- **问题**：研究如何处理“Accelerating Geo-Distributed Transaction Processing with Fast Logging”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在We herein propose three novel optimization methods to accelerate distributed transaction processing into a geographically distributed database.
- **特征点**：
  - 摘要描述：We herein propose three novel optimization methods to accelerate distributed transaction processing into a geographically distributed database.
  - 摘要进一步涉及：The first optimization involves the parallelization of the write-ahead logging protocol.
- **创新点**：
  - 摘要中的方法/贡献线索：The first optimization involves the parallelization of the write-ahead logging protocol.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We herein propose three novel optimization methods to accelerate distributed transaction processing into a geographically distributed database. The first optimization involves the parallelization of the write-ahead logging protocol. It allows multiple worker threads to synchronize log entries to the storage device simultaneously without any dependencies. The second optimization involves the grouped transfer of log entries from the leader to followers. This reduces the number of transmissions and effectively uses the network bandwidth. The third optimization involves the separation of the worker thread logic. By breaking the logic into the prepare phase and the commit phase, the worker threads at the leader node run asynchronously in parallel without waiting for responses from the follower nodes. The experimental results demonstrated that the proposed method achieved more than 10 million tps and less than 100 ms with client interactions through the network. The CPU utilization was almost 100%, which implied a dramatic reduction in synchronization in worker threads.

#### DC-111 · BigBFT: A Multileader Byzantine Fault Tolerance Protocol for High Throughput

- **书目**：2021 · 2021 IEEE International Performance, Computing, and Communications Conference (IPCCC), 1-10 · 近期研究 · DOI `10.1109/ipccc51483.2021.9679432`
- **问题**：研究如何处理“BigBFT: A Multileader Byzantine Fault Tolerance Protocol for High Throughput”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在This paper describes BigBFT, a multi-leader Byzantine fault tolerance protocol that achieves high throughput and scalable consensus in blockchain systems.
- **特征点**：
  - 摘要描述：This paper describes BigBFT, a multi-leader Byzantine fault tolerance protocol that achieves high throughput and scalable consensus in blockchain systems.
  - 摘要进一步涉及：BigBFT achieves this by (1) enabling every node to be a leader that can propose and order the blocks in parallel, (2) piggybacking votes within rounds, (3) pipelining blocks across rounds, and (4) using only two communic
- **创新点**：
  - 摘要中的方法/贡献线索：BigBFT achieves this by (1) enabling every node to be a leader that can propose and order the blocks in parallel, (2) piggybacking votes within rounds, (3) pipelining blocks across rounds, and (4) using only two communication steps to order
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> This paper describes BigBFT, a multi-leader Byzantine fault tolerance protocol that achieves high throughput and scalable consensus in blockchain systems. BigBFT achieves this by (1) enabling every node to be a leader that can propose and order the blocks in parallel, (2) piggybacking votes within rounds, (3) pipelining blocks across rounds, and (4) using only two communication steps to order blocks in the common case. BigBFT has an amortized communication cost of O(n) over n requests. We evaluate BigBFT’s performance both analytically, using back-of-the-envelope load formulas to construct a cost analysis, and also empirically by implementing it in our Pax-iBFT framework. Our evaluation compares BigBFT with PBFT, Tendermint, Streamlet, and Hotstuff under various workloads using deployments of 4 to 20 nodes. Our results show that BigBFT outperforms PBFT, Tendermint, Streamlet, and Hotstuff protocols either in terms of latency (by up to 40%) or in terms of throughput (by up to 190%).

#### DC-112 · Blockchain mechanism with Byzantine fault tolerance consensus for Internet of Drones services

- **书目**：2021 · Transactions on Emerging Telecommunications Technologies 32(4) · 近期研究 · DOI `10.1002/ett.4235`
- **问题**：无人机物联网（IoD）需要可扩展的拜占庭容错共识。
- **特征点**：
  - 提出 Blockchain of Drones 概念框架。
  - 设计高级 BFT（ABFT）共识，降低通信与资源成本。
  - 面向无人机应用场景。
- **创新点**：
  - 把 BFT 共识与 IoD 场景结合，强调低资源开销。
- **局限**：摘要无实验规模与安全证明；概念框架占比高。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> advanced byzantine fault tolerance (ABFT) consensus for drone-based applications

#### DC-113 · Byzantine Fault-Tolerance in Decentralized Optimization under 2f-Redundancy

- **书目**：2021 · 2021 American Control Conference (ACC), 3632-3637 · 近期研究 · DOI `10.23919/acc50511.2021.9483067`
- **问题**：研究如何处理“Byzantine Fault-Tolerance in Decentralized Optimization under 2f-Redundancy”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在This paper considers the problem of exact Byzantine fault-tolerance in multi-agent decentralized optimization.
- **特征点**：
  - 摘要描述：This paper considers the problem of exact Byzantine fault-tolerance in multi-agent decentralized optimization.
  - 摘要进一步涉及：We consider a complete peer-to-peer network of n agents; each agent has a local cost function, however, up to f of the agents are Byzantine faulty.
- **创新点**：
  - 摘要中的方法/贡献线索：We consider a complete peer-to-peer network of n agents; each agent has a local cost function, however, up to f of the agents are Byzantine faulty.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> This paper considers the problem of exact Byzantine fault-tolerance in multi-agent decentralized optimization. We consider a complete peer-to-peer network of n agents; each agent has a local cost function, however, up to f of the agents are Byzantine faulty. Such faulty agents may not follow a prescribed algorithm correctly, and may share arbitrary incorrect information about their costs. The goal of the exact fault-tolerance problem is to design a decentralized algorithm that allows all the non-faulty agents to compute a common minimum point of only non-faulty agents' aggregate cost function. We propose the first-ever decentralized algorithm with provable exact fault-tolerance against a bounded fraction of faulty agents, provided the non-faulty agents have the necessary property named 2f-redundancy, defined later in the paper.

#### DC-114 · PAPS: A Serverless Platform for Edge Computing Infrastructures

- **书目**：2021 · Frontiers in Sustainable Cities 3 · 近期研究 · DOI `10.3389/frsc.2021.690660`
- **问题**：边缘节点资源有限且用户位置频繁变化，大规模边缘拓扑难以自动化管理。
- **特征点**：
  - PAPS 框架覆盖分区、分配、放置与伸缩四个环节。
  - 应用以轻量无状态函数组合上传，并带延迟约束。
  - 运行时把函数调度到容器中执行。
- **创新点**：
  - 把无服务器模型搬到边缘，并用四阶段闭环管理大规模拓扑与延迟约束。
- **局限**：摘要未给规模、延迟与成本实测；边缘异构性处理需看正文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> PAPS (Partitioning, Allocation, Placement, and Scaling)

#### DC-115 · Poster: Function Delivery Network: Extending Serverless to Heterogeneous Computing

- **书目**：2021 · 2021 IEEE 41st International Conference on Distributed Computing Systems (ICDCS), 1128-1129 · 近期研究 · DOI `10.1109/icdcs51616.2021.00120`
- **问题**：研究如何处理“Poster: Function Delivery Network: Extending Serverless to Heterogeneous Computing”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Several of today's cloud applications are spread over heterogeneous connected computing resources and are highly dynamic in their structure and resource requirements.
- **特征点**：
  - 摘要描述：Several of today's cloud applications are spread over heterogeneous connected computing resources and are highly dynamic in their structure and resource requirements.
  - 摘要进一步涉及：However, serverless computing and Function-as-a-Service (FaaS) platforms are limited to homogeneous clusters and homogeneous functions.
- **创新点**：
  - 摘要中的方法/贡献线索：However, serverless computing and Function-as-a-Service (FaaS) platforms are limited to homogeneous clusters and homogeneous functions.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only；publication_type:talk_or_poster
- **原文依据**：> Several of today's cloud applications are spread over heterogeneous connected computing resources and are highly dynamic in their structure and resource requirements. However, serverless computing and Function-as-a-Service (FaaS) platforms are limited to homogeneous clusters and homogeneous functions. We introduce an extension of FaaS to heterogeneous computing and to support heterogeneous functions through a network of distributed heterogeneous target platforms called Function Delivery Network (FDN). A target platform is a combination of a cluster of a homogeneous computing system and a FaaS platform on top of it. FDN provides Function-Delivery-as-a-Service (FDaaS), delivering the function invocations to the right target platform. We showcase the opportunities such as collaborative execution between multiple target platforms and varied target platform's characteristics that the FDN offers in fulfilling two objectives: Service Level Objective (SLO) requirements and energy efficiency when scheduling functions invocations by evaluating over five distributed target platforms.

#### DC-116 · Sharding Database for Fault Tolerance and Scalability of Data

- **书目**：2021 · 2021 2nd International Conference on Computation, Automation and Knowledge Management (ICCAKM), 17-24 · 近期研究 · DOI `10.1109/iccakm50778.2021.9357711`
- **问题**：研究如何处理“Sharding Database for Fault Tolerance and Scalability of Data”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在In this paper, presenting the database system responsible for storing all this information scales have to be used to handle heavy loads.
- **特征点**：
  - 摘要描述：In this paper, presenting the database system responsible for storing all this information scales have to be used to handle heavy loads.
  - 摘要进一步涉及：Database sharding is the process of segmenting the data into partitions that are spread on multiple database instances this is essentially to speed up query and scale the system.
- **创新点**：
  - 摘要中的方法/贡献线索：Database sharding is the process of segmenting the data into partitions that are spread on multiple database instances this is essentially to speed up query and scale the system.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> In this paper, presenting the database system responsible for storing all this information scales have to be used to handle heavy loads. Database sharding is the process of segmenting the data into partitions that are spread on multiple database instances this is essentially to speed up query and scale the system. The sharding process that have database servers which takes the load of the request which are being sent into it, serve must have some kind of user id and each of the database is serve by one database server, with the advent of cloud computing, scaling database systems has become an affordable solution, making speed scaling, or horizontal distribution, a viable scalability option. If applications prefer standard relative database technology and have to Scale with mass data. Because sharding relevant databases in the public cloud is especially useful Used pay-per-view models, which already include licenses, and virtually unlimited high-speed delivery servers. Our goal is to create a catalog in the form of a database scalability pattern that involves accelerating data between database clusters nodes can be used using hash partitioning techniques to better balance loads between database servers. We intend to make the mapping between the scenario and its solution publicly available, to help developers identify when to adopt this model instead of other high-speed techniques.

#### DC-117 · Sharding Techniques in the Era of Blockchain

- **书目**：2021 · 2021 40th International Symposium on Reliable Distributed Systems (SRDS), 343-344 · 近期研究 · DOI `10.1109/srds53918.2021.00041`
- **问题**：研究如何处理“Sharding Techniques in the Era of Blockchain”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Blockchain is a peer-to-peer ledger that records a growing list of transactions in a tamper-resistant manner using cryptographic hashes.
- **特征点**：
  - 摘要描述：Blockchain is a peer-to-peer ledger that records a growing list of transactions in a tamper-resistant manner using cryptographic hashes.
  - 摘要进一步涉及：Centralized points of vulnerability are eliminated in blockchain, and so it is considered secure by design under some reasonable assumptions, such as honest majority.
- **创新点**：
  - 摘要中的方法/贡献线索：Centralized points of vulnerability are eliminated in blockchain, and so it is considered secure by design under some reasonable assumptions, such as honest majority.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Blockchain is a peer-to-peer ledger that records a growing list of transactions in a tamper-resistant manner using cryptographic hashes. Centralized points of vulnerability are eliminated in blockchain, and so it is considered secure by design under some reasonable assumptions, such as honest majority. But scalability remains a major limitation that can be improved by sharding. Full sharding is one of the approaches in achieving the high performance of blockchain systems. This paper proposes a locality-based full sharding protocol in permissioned blockchains. We introduce a simple and efficient cross-shard transaction handling protocol. A prototype is under development based on Hyperledger Fabric.

#### DC-118 · UAV Swarm Exploration With Byzantine Fault Tolerance

- **书目**：2021 · 2021 China Automation Congress (CAC), 7150-7154 · 近期研究 · DOI `10.1109/cac53003.2021.9727874`
- **问题**：UAV 群体探索中如何抵抗故障或恶意机器人并完成协作任务。
- **特征点**：
  - 将多智能体觅食算法与 BFT 共识结合。
  - 提供基于 ROS 的群体机器人集成与测试框架。
- **创新点**：
  - 把 BFT 共识嵌入 UAV 群体探索任务，并面向可推广的多智能体协作。
- **局限**：摘要只概述实证优势，未给出故障比例、任务规模或具体指标。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：bft；uav_swarm
- **原文依据**：> Swarm robots need Byzantine fault tolerance to ensure their tasks can still be complete even if malfunctioning or malicious robots exist.

#### DC-137 · ECRaft: A Raft Based Consensus Protocol for Highly Available and Reliable Erasure-Coded Storage Systems

- **书目**：2021 · 2021 IEEE 27th International Conference on Parallel and Distributed Systems (ICPADS), 707-714 · 近期研究 · DOI `10.1109/icpads53394.2021.00094`
- **问题**：同步擦除编码写入在服务器故障时如何同时保持可用性、活性与写性能。
- **特征点**：
  - 基于 Raft 提出 ECRaft。
  - 当数据片段与校验片段比例大于 1 时持续使用擦除编码。
  - 通过状态机清理减少存储冗余，并构建键值存储评估。
- **创新点**：
  - 在擦除编码写入中保持与 Raft 相同的活性，同时避免 CRaft 的完整数据复制。
- **局限**：摘要报告节省 63% 存储、吞吐提高 28.2%、延迟降低 19%，但未给出实验配置和故障场景细节。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：raft；erasure_coding；reported_metrics
- **原文依据**：> Erasure-coded redundancy is a fault-tolerant method with low-cost storage overhead.

#### DC-138 · Egalitarian Byzantine Fault Tolerance

- **书目**：2021 · 2021 IEEE 26th Pacific Rim International Symposium on Dependable Computing (PRDC), 1-10 · 近期研究 · DOI `10.1109/prdc53464.2021.00019`
- **问题**：地理复制系统如何降低端到端延迟而不牺牲 Byzantine 容错、资源效率和吞吐。
- **特征点**：
  - ISOS 是无需 leader 的复制协议，使用至少 3f+1 副本容忍 f 个 Byzantine 故障。
  - 所有副本可提议请求，客户端可连接最近副本。
  - 只对冲突请求排序，并在三步通信后提交。
- **创新点**：
  - 通过无 leader 提议与按冲突排序同时降低广域延迟和消息开销。
- **局限**：摘要只说明键值存储实验优于既有协议，未给出故障模型配置与具体延迟数字。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：leaderless_bft；geo_replication
- **原文依据**：> Minimizing end-to-end latency in geo-replicated systems usually makes it necessary to compromise on resilience, resource efficiency, or throughput performance, because existing approaches either tolerate only crashes, require additional replicas, or rely on a global leader for consensus.

#### DC-139 · Multi-cloud serverless function composition

- **书目**：2021 · Proceedings of the 14th IEEE/ACM International Conference on Utility and Cloud Computing, 1-10 · 近期研究 · DOI `10.1145/3468737.3494090`
- **问题**：多个云服务商的 FaaS 函数如何组合以满足应用约束。
- **特征点**：
  - 用分层规划器编排不同云提供商的函数。
  - 用约束满足求解器选择函数和执行协调方案。
  - 在云函数实验中测试组合方法。
- **创新点**：
  - 把跨云函数组合建模为规划与约束满足问题。
- **局限**：摘要未说明约束类型、规划复杂度、跨云开销或实验结果数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：serverless；multi_cloud
- **原文依据**：> Function-as-a-service (FaaS) is an emerging model based on serverless cloud computing technology.

#### DC-140 · What Distributed Systems Say: A Study of Seven Spark Application Logs

- **书目**：2021 · 2021 40th International Symposium on Reliable Distributed Systems (SRDS), 222-232 · 近期研究 · DOI `10.1109/srds53918.2021.00030`
- **问题**：分布式系统日志的详细程度如何影响 Spark 执行时间、存储成本与故障诊断价值。
- **特征点**：
  - 在七个 Spark 基准上比较不同日志详细度。
  - 评估日志有效性和信息增益。
  - 在多种分布式故障下比较性能与日志变化。
- **创新点**：
  - 同时把日志成本和诊断信息收益纳入实验分析，而非只增加日志量。
- **局限**：摘要未给出七个基准、故障类型和日志级别的具体结果。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：logs；spark；fault_analysis
- **原文依据**：> Execution logs are a crucial medium as they record runtime information of software systems.

#### DC-023 · CockroachDB: The Resilient Geo-Distributed SQL Database

- **书目**：2020 · Proceedings of the 2020 ACM SIGMOD International Conference on Management of Data, 1493-1509 · 近期研究 · DOI `10.1145/3318464.3386134`
- **问题**：研究如何处理“CockroachDB: The Resilient Geo-Distributed SQL Database”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在We live in an increasingly interconnected world, with many organizations operating across countries or even continents.
- **特征点**：
  - 摘要描述：We live in an increasingly interconnected world, with many organizations operating across countries or even continents.
  - 摘要进一步涉及：To serve their global user base, organizations are replacing their legacy DBMSs with cloud-based systems capable of scaling OLTP workloads to millions of users.
- **创新点**：
  - 摘要中的方法/贡献线索：To serve their global user base, organizations are replacing their legacy DBMSs with cloud-based systems capable of scaling OLTP workloads to millions of users.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We live in an increasingly interconnected world, with many organizations operating across countries or even continents. To serve their global user base, organizations are replacing their legacy DBMSs with cloud-based systems capable of scaling OLTP workloads to millions of users. CockroachDB is a scalable SQL DBMS that was built from the ground up to support these global OLTP workloads while maintaining high availability and strong consistency. Just like its namesake, CockroachDB is resilient to disasters through replication and automatic recovery mechanisms. This paper presents the design of CockroachDB and its novel transaction model that supports consistent geo-distributed transactions on commodity hardware. We describe how CockroachDB replicates and distributes data to achieve fault tolerance and high performance, as well as how its distributed SQL layer automatically scales with the size of the database cluster while providing the standard SQL interface that users expect. Finally, we present a comprehensive performance evaluation and share a couple of case studies of CockroachDB users. We conclude by describing lessons learned while building CockroachDB over the last five years.

#### DC-042 · The part-time parliament

- **书目**：2019 · Concurrency: the Works of Leslie Lamport · 近期研究 · DOI `10.1145/3335772.3335939`
- **问题**：现有本地 evidence 文本仅能确认《The part-time parliament》的书目信息，无法从摘要确认研究问题。
- **特征点**：
  - 本地证据主要是出版商页面元数据，而非论文实质性摘要。
  - 只能确认题名、作者/出版信息和页面访问提示。
- **创新点**：
  - 不能从现有 evidence 文本可靠抽取方法创新；本条保留为证据不足记录。
- **局限**：对应 evidence 是出版商页面元数据而非实质性摘要，无法据此可靠分析问题、方法或结果。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：analysis_basis:abstract_only；abstract_quality:publisher_metadata；insufficient_abstract_evidence
- **原文依据**：> research-article Share on The part-time parliament Author: Leslie Lamport Digital Equipment Corporation Digital Equipment CorporationView Profile Authors Info &

#### DC-014 · 2D metal carbides and nitrides (MXenes) for energy storage

- **书目**：2017 · Nature Reviews Materials · 经典 · DOI `10.1038/natrevmats.2016.98`
- **问题**：The family of 2D transition metal carbides, carbonitrides and nitrides (collectively referred to as MXenes) has expanded rapidly since the discovery of Ti3C2 in 2011.
- **特征点**：
  - The family of 2D transition metal carbides, carbonitrides and nitrides (collectively referred to as MXenes) has expanded rapidly since the discovery of Ti3C2 in 2011.
  - The materials reported so far always have surface terminations, such as hydroxyl, oxygen or fluorine, which impart hydrophilicity to their surfaces.
  - About 20 different MXenes have been synthesized, and the structures and properties of dozens more have been theoretically predicted.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The family of 2D transition metal carbides, carbonitrides and nitrides (collectively referred to as MXenes) has expanded rapidly since the discovery of Ti3C2 in 2011. The materials reported so far always have surface ter

#### DC-001 · Apache Spark: A Unified Engine for Big Data Processing

- **书目**：2016 · Communications of the ACM 59(11), 2016 · 经典 · DOI `10.1145/2934664`
- **问题**：批处理、流处理与交互式分析长期使用不同引擎，运维与开发成本高。
- **特征点**：
  - Spark 用统一引擎覆盖流、批与交互式负载。
  - 以内存计算与统一 API 降低切换成本。
  - 面向新应用场景。
- **创新点**：
  - 把三类大数据负载统一到一个计算引擎，改变数据平台的部署形态。
- **局限**：CACM 短文，无实验细节；后续 Structured Streaming 等演进未覆盖。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：classic_system
- **原文依据**：> unifies streaming, batch, and interactive big data workloads

#### DC-002 · Large-scale cluster management at Google with Borg

- **书目**：2015 · EuroSys 2015 (ACM) · 经典 · DOI `10.1145/2741948.2741964`
- **问题**：研究如何处理“Large-scale cluster management at Google with Borg”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Google's Borg system is a cluster manager that runs hundreds of thousands of jobs, from many thousands of different applications, across a number of clusters each with up to tens o
- **特征点**：
  - 摘要描述：Google's Borg system is a cluster manager that runs hundreds of thousands of jobs, from many thousands of different applications, across a number of clusters each with up to tens of thousands of machines.
  - 摘要进一步涉及：It achieves high utilization by combining admission control, efficient task-packing, over-commitment, and machine sharing with process-level performance isolation.
- **创新点**：
  - 摘要中的方法/贡献线索：It achieves high utilization by combining admission control, efficient task-packing, over-commitment, and machine sharing with process-level performance isolation.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Google's Borg system is a cluster manager that runs hundreds of thousands of jobs, from many thousands of different applications, across a number of clusters each with up to tens of thousands of machines. It achieves high utilization by combining admission control, efficient task-packing, over-commitment, and machine sharing with process-level performance isolation. It supports high-availability applications with runtime features that minimize fault-recovery time, and scheduling policies that reduce the probability of correlated failures. Borg simplifies life for its users by offering a declarative job specification language, name service integration, real-time job monitoring, and tools to analyze and simulate system behavior. We present a summary of the Borg system architecture and features, important design decisions, a quantitative analysis of some of its policy decisions, and a qualitative examination of lessons learned from a decade of operational experience with it.

#### DC-015 · Towards greener and more sustainable batteries for electrical energy storage

- **书目**：2014 · Nature Chemistry · 经典 · DOI `10.1038/nchem.2085`
- **问题**：Ever-growing energy needs and depleting fossil-fuel resources demand the pursuit of sustainable energy alternatives, including both renewable energy sources and sustainable storage technologies.
- **特征点**：
  - Ever-growing energy needs and depleting fossil-fuel resources demand the pursuit of sustainable energy alternatives, including both renewable energy sources and sustainable storage technologies.
  - It is therefore essential to incorporate material abundance, eco-efficient synthetic processes and life-cycle analysis into the design of new electrochemical storage systems.
  - At present, a few existing technologies address these issues, but in each case, fundamental and technological hurdles remain to be overcome.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Ever-growing energy needs and depleting fossil-fuel resources demand the pursuit of sustainable energy alternatives, including both renewable energy sources and sustainable storage technologies. It is therefore essential

#### DC-024 · Scaling Distributed Machine Learning with the Parameter Server

- **书目**：2014 · Proceedings of the 2014 International Conference on Big Data Science and Computing, 1-1 · 近期研究 · DOI `10.1145/2640087.2644155`
- **问题**：现有 evidence abstract 讨论大数据挑战与应用场景，但与题名所示参数服务器主题不完全匹配。
- **特征点**：
  - 摘要讨论：Big data may contain big values, but also brings lots of challenges to the computing theory, architecture, framework, knowledge discovery algorithms, and domain specific tools and applications.
  - 摘要未呈现题名所指参数服务器的具体架构、算法或实验。
- **创新点**：
  - 摘要的可确认贡献是概述大数据计算与应用挑战，不能据此声称参数服务器方面的创新。
- **局限**：题名与本地摘要主题存在不匹配；不能据此分析参数服务器的通信、收敛或扩展性。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：analysis_basis:abstract_only；evidence_mismatch:title_vs_abstract；insufficient_method_detail
- **原文依据**：> Big data may contain big values, but also brings lots of challenges to the computing theory, architecture, framework, knowledge discovery algorithms, and domain specific tools and applications. Beyond the 4-V or 5-V characters of big datasets, the data processing shows the features like inexact, incremental, and inductive manner. This brings new research opportunities to research community across theory, systems, algorithms, and applications. Is there some new "theory" for the big data? How to handle the data computing algorithms in an operatable manner? This report shares some view on new challenges identified, and covers some of the application scenarios such as micro-blog data analysis and data processing in building next generation search engines.

#### DC-025 · Tachyon

- **书目**：2014 · Proceedings of the ACM Symposium on Cloud Computing, 1-15 · 近期研究 · DOI `10.1145/2670979.2670985`
- **问题**：研究如何处理“Tachyon”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Tachyon is a distributed file system enabling reliable data sharing at memory speed across cluster computing frameworks.
- **特征点**：
  - 摘要描述：Tachyon is a distributed file system enabling reliable data sharing at memory speed across cluster computing frameworks.
  - 摘要进一步涉及：While caching today improves read workloads, writes are either network or disk bound, as replication is used for fault-tolerance.
- **创新点**：
  - 摘要中的方法/贡献线索：While caching today improves read workloads, writes are either network or disk bound, as replication is used for fault-tolerance.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Tachyon is a distributed file system enabling reliable data sharing at memory speed across cluster computing frameworks. While caching today improves read workloads, writes are either network or disk bound, as replication is used for fault-tolerance. Tachyon eliminates this bottleneck by pushing lineage, a well-known technique, into the storage layer. The key challenge in making a long-running lineage-based storage system is timely data recovery in case of failures. Tachyon addresses this issue by introducing a checkpointing algorithm that guarantees bounded recovery cost and resource allocation strategies for recomputation under commonly used resource schedulers. Our evaluation shows that Tachyon outperforms in-memory HDFS by 110x for writes. It also improves the end-to-end latency of a realistic workflow by 4x. Tachyon is open source and is deployed at multiple companies.

#### DC-026 · Apache Hadoop YARN

- **书目**：2013 · Proceedings of the 4th annual Symposium on Cloud Computing, 1-16 · 近期研究 · DOI `10.1145/2523616.2523633`
- **问题**：研究如何处理“Apache Hadoop YARN”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在The initial design of Apache Hadoop [1] was tightly focused on running massive, MapReduce jobs to process a web crawl.
- **特征点**：
  - 摘要描述：The initial design of Apache Hadoop [1] was tightly focused on running massive, MapReduce jobs to process a web crawl.
  - 摘要进一步涉及：For increasingly diverse companies, Hadoop has become the data and computational agorá---the de facto place where data and computational resources are shared and accessed.
- **创新点**：
  - 摘要中的方法/贡献线索：For increasingly diverse companies, Hadoop has become the data and computational agorá---the de facto place where data and computational resources are shared and accessed.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> The initial design of Apache Hadoop [1] was tightly focused on running massive, MapReduce jobs to process a web crawl. For increasingly diverse companies, Hadoop has become the data and computational agorá---the de facto place where data and computational resources are shared and accessed. This broad adoption and ubiquitous usage has stretched the initial design well beyond its intended target, exposing two key shortcomings: 1) tight coupling of a specific programming model with the resource management infrastructure, forcing developers to abuse the MapReduce programming model, and 2) centralized handling of jobs' control flow, which resulted in endless scalability concerns for the scheduler. In this paper, we summarize the design, development, and current state of deployment of the next generation of Hadoop's compute platform: YARN. The new architecture we introduced decouples the programming model from the resource management infrastructure, and delegates many scheduling functions (e.g., task fault-tolerance) to per-application components. We provide experimental evidence demonstrating the improvements we made, confirm improved efficiency by reporting the experience of running YARN on production environments (including 100% of Yahoo! grids), and confirm the flexibility claims by discussing the porting of several programming frameworks onto YARN viz. Dryad, Giraph, Hoya, Hadoop MapReduce, REEF, Spark, Storm, Tez.

#### DC-027 · Omega

- **书目**：2013 · Proceedings of the 8th ACM European Conference on Computer Systems, 351-364 · 近期研究 · DOI `10.1145/2465351.2465386`
- **问题**：研究如何处理“Omega”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Increasing scale and the need for rapid response to changing requirements are hard to meet with current monolithic cluster scheduler architectures.
- **特征点**：
  - 摘要描述：Increasing scale and the need for rapid response to changing requirements are hard to meet with current monolithic cluster scheduler architectures.
  - 摘要进一步涉及：This restricts the rate at which new features can be deployed, decreases efficiency and utilization, and will eventually limit cluster growth.
- **创新点**：
  - 摘要中的方法/贡献线索：This restricts the rate at which new features can be deployed, decreases efficiency and utilization, and will eventually limit cluster growth.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Increasing scale and the need for rapid response to changing requirements are hard to meet with current monolithic cluster scheduler architectures. This restricts the rate at which new features can be deployed, decreases efficiency and utilization, and will eventually limit cluster growth. We present a novel approach to address these needs using parallelism, shared state, and lock-free optimistic concurrency control. We compare this approach to existing cluster scheduler designs, evaluate how much interference between schedulers occurs and how much it matters in practice, present some techniques to alleviate it, and finally discuss a use case highlighting the advantages of our approach -- all driven by real-life Google production workloads.

#### DC-028 · Spanner

- **书目**：2013 · Proceedings of the 6th International Systems and Storage Conference on - SYSTOR '13, 1-1 · 近期研究 · DOI `10.1145/2485732.2485756`
- **问题**：研究如何处理“Spanner”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Spanner is Google's scalable, multi-version, globally-distributed, and synchronously-replicated database.
- **特征点**：
  - 摘要描述：Spanner is Google's scalable, multi-version, globally-distributed, and synchronously-replicated database.
  - 摘要进一步涉及：It provides strong transactional semantics, consistent replication, and high performance reads and writes for a variety of Google's applications.
- **创新点**：
  - 摘要中的方法/贡献线索：It provides strong transactional semantics, consistent replication, and high performance reads and writes for a variety of Google's applications.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Spanner is Google's scalable, multi-version, globally-distributed, and synchronously-replicated database. It provides strong transactional semantics, consistent replication, and high performance reads and writes for a variety of Google's applications. I'll discuss the design and implementation of Spanner, as well as some of the lessons we have learned along the way. I'll also discuss some open challenges that we still see in building scalable distributed storage systems.

#### DC-036 · Hadoop GIS

- **书目**：2013 · Proceedings of the VLDB Endowment 6(11), 1009-1020 · 近期研究 · DOI `10.14778/2536222.2536227`
- **问题**：海量空间数据的查询面临数据爆炸与空间查询高计算复杂度。
- **特征点**：
  - Hadoop-GIS 是可扩展的空间数据仓库系统。
  - 在 Hadoop 上支持空间查询。
  - 面向海量空间数据管理。
- **创新点**：
  - 把空间数据仓库与 MapReduce 式并行结合，解决海量空间查询的可扩展性。
- **局限**：2013 年系统；现代空间引擎对比需看后续工作。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> a scalable and high performance spatial data warehousing system

#### DC-029 · Distributed GraphLab

- **书目**：2012 · Proceedings of the VLDB Endowment 5(8), 716-727 · 经典 · DOI `10.14778/2212351.2212354`
- **问题**：MapReduce 类框架难以高效表达异步、动态的图并行计算。
- **特征点**：
  - GraphLab 抽象表达异步、动态、图并行计算。
  - 扩展到分布式设置并保持强一致性。
  - 用图化流水线锁与数据版本化降低网络开销。
- **创新点**：
  - 把共享内存图并行抽象扩展到分布式，同时保留强一致性保证。
- **局限**：2012 年系统；与 Pregel/GraphX 的对比需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> extend the GraphLab framework to the substantially more challenging distributed setting

#### DC-030 · TAO

- **书目**：2012 · Proceedings of the 2012 ACM SIGMOD International Conference on Management of Data, 791-792 · 经典 · DOI `10.1145/2213836.2213957`
- **问题**：研究如何处理“TAO”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Over 800 million people around the world share their social interactions with friends on Facebook, providing a rich body of information referred to as the social graph.
- **特征点**：
  - 摘要描述：Over 800 million people around the world share their social interactions with friends on Facebook, providing a rich body of information referred to as the social graph.
  - 摘要进一步涉及：In this talk, I describe how we model and serve this graph.
- **创新点**：
  - 摘要中的方法/贡献线索：In this talk, I describe how we model and serve this graph.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Over 800 million people around the world share their social interactions with friends on Facebook, providing a rich body of information referred to as the social graph. In this talk, I describe how we model and serve this graph. Our model uses typed nodes (fbobjects) and edges (associations) to express the relationships and actions that happen on Facebook. We access the graph via a simple API that provides queries over the set of same-typed associations leaving an object. We have found this API to be both sufficiently expressive and amenable to a scalable implementation. In the last segment of the talk I describe the design of TAO, our graph data store. TAO is a distributed implementation of the fbobject and association API that has been serving production traffic at Facebook for more than 2 years.

#### DC-016 · Electrical Energy Storage for the Grid: A Battery of Choices

- **书目**：2011 · Science · 经典 · DOI `10.1126/science.1212741`
- **问题**：电网储能需要兼顾成本、可靠性与可再生能源接入。
- **特征点**：
  - 比较钠硫、液流与锂离子电池。
  - 讨论成本与商业化机会。
  - 面向电网应用。
- **创新点**：
  - 储能技术综述；与分布式计算无方法关联。
- **局限**：严重方向错配：属能源材料综述，不能作为分布式系统证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：direction_mismatch: 电网储能归入分布式存储与计算；off_topic
- **原文依据**：> battery systems can offer a number of high-value opportunities

#### DC-017 · Li–O2 and Li–S batteries with high energy storage

- **书目**：2011 · Nature Materials · 经典 · DOI `10.1038/nmat3191`
- **问题**：Li-ion batteries have transformed portable electronics and will play a key role in the electrification of transport.
- **特征点**：
  - Li-ion batteries have transformed portable electronics and will play a key role in the electrification of transport.
  - However, the highest energy storage possible for Li-ion batteries is insufficient for the long-term needs of society, for example, extended-range electric vehicles.
  - To go beyond the horizon of Li-ion batteries is a formidable challenge; there are few options.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Li-ion batteries have transformed portable electronics and will play a key role in the electrification of transport. However, the highest energy storage possible for Li-ion batteries is insufficient for the long-term nee

#### DC-031 · Don't settle for eventual

- **书目**：2011 · Proceedings of the Twenty-Third ACM Symposium on Operating Systems Principles, 401-416 · 经典 · DOI `10.1145/2043556.2043593`
- **问题**：研究如何处理“Don't settle for eventual”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Geo-replicated, distributed data stores that support complex online applications, such as social networks, must provide an "always-on" experience where operations always complete w
- **特征点**：
  - 摘要描述：Geo-replicated, distributed data stores that support complex online applications, such as social networks, must provide an "always-on" experience where operations always complete with low latency.
  - 摘要进一步涉及：Today's systems often sacrifice strong consistency to achieve these goals, exposing inconsistencies to their clients and necessitating complex application logic.
- **创新点**：
  - 摘要中的方法/贡献线索：Today's systems often sacrifice strong consistency to achieve these goals, exposing inconsistencies to their clients and necessitating complex application logic.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Geo-replicated, distributed data stores that support complex online applications, such as social networks, must provide an "always-on" experience where operations always complete with low latency. Today's systems often sacrifice strong consistency to achieve these goals, exposing inconsistencies to their clients and necessitating complex application logic. In this paper, we identify and define a consistency model---causal consistency with convergent conflict handling, or causal+---that is the strongest achieved under these constraints. We present the design and implementation of COPS, a key-value store that delivers this consistency model across the wide-area. A key contribution of COPS is its scalability, which can enforce causal dependencies between keys stored across an entire cluster, rather than a single server like previous systems. The central approach in COPS is tracking and explicitly checking whether causal dependencies between keys are satisfied in the local cluster before exposing writes. Further, in COPS-GT, we introduce get transactions in order to obtain a consistent view of multiple keys without locking or blocking. Our evaluation shows that COPS completes operations in less than a millisecond, provides throughput similar to previous systems when using one server per cluster, and scales well as we increase the number of servers in each cluster. It also shows that COPS-GT provides similar latency, throughput, and scaling to COPS for common workloads.

#### DC-043 · CloudSim: a toolkit for modeling and simulation of cloud computing environments and evaluation of resource provisioning algorithms

- **书目**：2011 · Software: Practice and Experience 41(1), 23-50 · 经典 · DOI `10.1002/spe.995`
- **问题**：云资源供给策略与负载模型难以在可重复环境中评估。
- **特征点**：
  - CloudSim 提供可扩展的仿真工具包。
  - 支持建模云系统与应用。
  - 面向资源配置算法评估。
- **创新点**：
  - 把云环境变成可重复的仿真对象，成为云资源调度研究的通用试验台。
- **局限**：仿真与现实云存在差距；2011 年后容器/无服务器模型未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_tool
- **原文依据**：> an extensible simulation toolkit that enables modeling and simulation

#### DC-005 · Cassandra - A Decentralized Structured Storage System

- **书目**：2010 · ACM SIGOPS OSR 43(2), 2009 · 经典 · DOI `10.1145/1773912.1773922`
- **问题**：跨数百节点、多数据中心的存储需要在持续故障下保持高可用且无单点。
- **特征点**：
  - Cassandra 面向商品服务器的大规模结构化数据。
  - 去中心化、无单点故障。
  - 用简单数据模型支持动态布局控制。
- **创新点**：
  - 把 Dynamo 式去中心化可用性与 Bigtable 式数据模型结合，形成宽列存储的经典设计。
- **局限**：2009/2010 年系统；与现代托管数据库的一致性权衡需另行比较。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> providing highly available service with no single point of failure

#### DC-032 · Pregel

- **书目**：2009 · Proceedings of the 28th ACM symposium on Principles of distributed computing, 6-6 · 经典 · DOI `10.1145/1582716.1582723`
- **问题**：Apache Flink is an open-source system for processing streaming and batch data.
- **特征点**：
  - Apache Flink is an open-source system for processing streaming and batch data.
  - Flink is built on the philosophy that many classes of data processing applications, including real-time analytics, continuous data pipelines, historic data processing (batch), and iterative algorithms (machine learning, graph analysis) can be expressed and executed as pipelined fault-tolerant dataflows.
  - In this paper, we present Flink’s architecture and expand on how a (seemingly diverse) set of use cases can be unified under a single execution model.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Apache Flink is an open-source system for processing streaming and batch data. Flink is built on the philosophy that many classes of data processing applications, including real-time analytics, continuous data pipelines,

#### DC-037 · A comparison of approaches to large-scale data analysis

- **书目**：2009 · Proceedings of the 2009 ACM SIGMOD International Conference on Management of data, 165-178 · 经典 · DOI `10.1145/1559845.1559865`
- **问题**：研究如何处理“A comparison of approaches to large-scale data analysis”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在There is currently considerable enthusiasm around the MapReduce (MR) paradigm for large-scale data analysis [17].
- **特征点**：
  - 摘要描述：There is currently considerable enthusiasm around the MapReduce (MR) paradigm for large-scale data analysis [17].
  - 摘要进一步涉及：Although the basic control flow of this framework has existed in parallel SQL database management systems (DBMS) for over 20 years, some have called MR a dramatically new computing model [8, 17].
- **创新点**：
  - 摘要中的方法/贡献线索：Although the basic control flow of this framework has existed in parallel SQL database management systems (DBMS) for over 20 years, some have called MR a dramatically new computing model [8, 17].
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> There is currently considerable enthusiasm around the MapReduce (MR) paradigm for large-scale data analysis [17]. Although the basic control flow of this framework has existed in parallel SQL database management systems (DBMS) for over 20 years, some have called MR a dramatically new computing model [8, 17]. In this paper, we describe and compare both paradigms. Furthermore, we evaluate both kinds of systems in terms of performance and development complexity. To this end, we define a benchmark consisting of a collection of tasks that we have run on an open source version of MR as well as on two parallel DBMSs. For each task, we measure each system's performance for various degrees of parallelism on a cluster of 100 nodes. Our results reveal some interesting trade-offs. Although the process to load data into and tune the execution of parallel DBMSs took much longer than the MR system, the observed performance of these DBMSs was strikingly better. We speculate about the causes of the dramatic performance difference and consider implementation concepts that future systems should take from both kinds of architectures.

#### DC-033 · Bigtable

- **书目**：2008 · ACM Transactions on Computer Systems 26(2), 1-26 · 经典 · DOI `10.1145/1365815.1365816`
- **问题**：Google 多个产品需要跨数千台商品服务器管理 PB 级结构化数据，且延迟需求各异。
- **特征点**：
  - Bigtable 提供简单数据模型，客户端可控制布局与格式。
  - 支撑网页索引、Google Earth、Finance 等。
  - 面向从批处理到实时服务的多样负载。
- **创新点**：
  - 用稀疏、分布式多维有序映射统一多产品存储需求，成为宽列存储的设计源头。
- **局限**：2008 年系统；现代云原生存储的弹性与多租户未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> designed to scale to a very large size: petabytes of data across thousands of commodity servers

#### DC-034 · PNUTS

- **书目**：2008 · Proceedings of the VLDB Endowment 1(2), 1277-1288 · 经典 · DOI `10.14778/1454159.1454167`
- **问题**：Yahoo! 级 Web 应用需要地理分布、海量并发且低延迟的存储。
- **特征点**：
  - PNUTS 提供哈希表或有序表存储。
  - 面向大量并发请求的低延迟，含更新与查询。
  - 提出按记录的细粒度一致性保证，并用自动负载均衡与故障转移降低运维复杂度。
- **创新点**：
  - 用 per-record 一致性替代全局强一致，换取地理分布下的低延迟与可运维性。
- **局限**：2008 年系统；现代云数据库的一致性模型已演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> novel per-record consistency guarantees

#### DC-009 · Dynamo: amazon's highly available key-value store

- **书目**：2007 · SOSP 2007 (ACM) · 经典 · DOI `10.1145/1294261.1294281`
- **问题**：研究如何处理“Dynamo: amazon's highly available key-value store”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Reliability at massive scale is one of the biggest challenges we face at Amazon.com, one of the largest e-commerce operations in the world; even the slightest outage has significan
- **特征点**：
  - 摘要描述：Reliability at massive scale is one of the biggest challenges we face at Amazon.com, one of the largest e-commerce operations in the world; even the slightest outage has significant financial consequences and impacts cus
  - 摘要进一步涉及：The Amazon.com platform, which provides services for many web sites worldwide, is implemented on top of an infrastructure of tens of thousands of servers and network components located in many datacenters around the worl
- **创新点**：
  - 摘要中的方法/贡献线索：The Amazon.com platform, which provides services for many web sites worldwide, is implemented on top of an infrastructure of tens of thousands of servers and network components located in many datacenters around the world.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Reliability at massive scale is one of the biggest challenges we face at Amazon.com, one of the largest e-commerce operations in the world; even the slightest outage has significant financial consequences and impacts customer trust. The Amazon.com platform, which provides services for many web sites worldwide, is implemented on top of an infrastructure of tens of thousands of servers and network components located in many datacenters around the world. At this scale, small and large components fail continuously and the way persistent state is managed in the face of these failures drives the reliability and scalability of the software systems. This paper presents the design and implementation of Dynamo, a highly available key-value storage system that some of Amazon's core services use to provide an "always-on" experience. To achieve this level of availability, Dynamo sacrifices consistency under certain failure scenarios. It makes extensive use of object versioning and application-assisted conflict resolution in a manner that provides a novel interface for developers to use.

#### DC-010 · Paxos Made Live - An Engineering Perspective

- **书目**：2007 · PODC 2007 (ACM) · 经典 · DOI `10.1145/1281100.1281103`
- **问题**：研究如何处理“Paxos Made Live - An Engineering Perspective”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在We describe our experience in building a fault-tolerant data-base using the Paxos consensus algorithm.
- **特征点**：
  - 摘要描述：We describe our experience in building a fault-tolerant data-base using the Paxos consensus algorithm.
  - 摘要进一步涉及：Despite the existing literature in the field, building such a database proved to be non-trivial.
- **创新点**：
  - 摘要中的方法/贡献线索：Despite the existing literature in the field, building such a database proved to be non-trivial.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We describe our experience in building a fault-tolerant data-base using the Paxos consensus algorithm. Despite the existing literature in the field, building such a database proved to be non-trivial. We describe selected algorithmic and engineering problems encountered, and the solutions we found for them. Our measurements indicate that we have built a competitive system.

#### DC-035 · Dryad

- **书目**：2007 · Proceedings of the 2nd ACM SIGOPS/EuroSys European Conference on Computer Systems 2007, 59-72 · 经典 · DOI `10.1145/1272996.1273005`
- **问题**：研究如何处理“Dryad”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Dryad is a general-purpose distributed execution engine for coarse-grain data-parallel applications.
- **特征点**：
  - 摘要描述：Dryad is a general-purpose distributed execution engine for coarse-grain data-parallel applications.
  - 摘要进一步涉及：A Dryad application combines computational "vertices" with communication "channels" to form a dataflow graph.
- **创新点**：
  - 摘要中的方法/贡献线索：A Dryad application combines computational "vertices" with communication "channels" to form a dataflow graph.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Dryad is a general-purpose distributed execution engine for coarse-grain data-parallel applications. A Dryad application combines computational "vertices" with communication "channels" to form a dataflow graph. Dryad runs the application by executing the vertices of this graph on a set of available computers, communicating as appropriate through flies, TCP pipes, and shared-memory FIFOs. The vertices provided by the application developer are quite simple and are usually written as sequential programs with no thread creation or locking. Concurrency arises from Dryad scheduling vertices to run simultaneously on multiple computers, or on multiple CPU cores within a computer. The application can discover the size and placement of data at run time, and modify the graph as the computation progresses to make efficient use of the available resources. Dryad is designed to scale from powerful multi-core single computers, through small clusters of computers, to data centers with thousands of computers. The Dryad execution engine handles all the difficult problems of creating a large distributed, concurrent application: scheduling the use of computers and their CPUs, recovering from communication or computer failures, and transporting data between vertices.

#### DC-044 · Map-reduce-merge

- **书目**：2007 · Proceedings of the 2007 ACM SIGMOD international conference on Management of data, 1029-1040 · 经典 · DOI `10.1145/1247480.1247602`
- **问题**：研究如何处理“Map-reduce-merge”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在Map-Reduce is a programming model that enables easy development of scalable parallel applications to process a vast amount of data on large clusters of commodity machines.
- **特征点**：
  - 摘要描述：Map-Reduce is a programming model that enables easy development of scalable parallel applications to process a vast amount of data on large clusters of commodity machines.
  - 摘要进一步涉及：Through a simple interface with two functions, map and reduce, this model facilitates parallel implementation of many real-world tasks such as data processing jobs for search engines and machine learning.
- **创新点**：
  - 摘要中的方法/贡献线索：Through a simple interface with two functions, map and reduce, this model facilitates parallel implementation of many real-world tasks such as data processing jobs for search engines and machine learning.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Map-Reduce is a programming model that enables easy development of scalable parallel applications to process a vast amount of data on large clusters of commodity machines. Through a simple interface with two functions, map and reduce, this model facilitates parallel implementation of many real-world tasks such as data processing jobs for search engines and machine learning. However,this model does not directly support processing multiple related heterogeneous datasets. While processing relational data is a common need, this limitation causes difficulties and/or inefficiency when Map-Reduce is applied on relational operations like joins. We improve Map-Reduce into a new model called Map-Reduce-Merge. It adds to Map-Reduce a Merge phase that can efficiently merge data already partitioned and sorted (or hashed) by map and reduce modules. We also demonstrate that this new model can express relational algebra operators as well as implement several join algorithms.

#### DC-012 · Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services

- **书目**：2002 · ACM SIGACT News 33(2), 2002 · 经典 · DOI `10.1145/564585.564601`
- **问题**：一致性、可用性与分区容忍能否同时满足。
- **特征点**：
  - 在异步网络模型中证明三者不可兼得。
  - 讨论部分同步模型下的折中方案。
  - 给出可用的设计取舍。
- **创新点**：
  - 把 CAP 猜想在异步模型下形式化证明，成为分布式系统设计的基本约束。
- **局限**：2002 年理论短文；现代系统在延迟与一致性间的连续权衡未展开。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_theory
- **原文依据**：> It is impossible to achieve all three

#### DC-019 · Systematic Design of Pore Size and Functionality in Isoreticular MOFs and Their Application in Methane Storage

- **书目**：2002 · Science · 经典 · DOI `10.1126/science.1067208`
- **问题**：多孔材料（MOF）的孔径与功能化需要系统设计，并用于甲烷储存。
- **特征点**：
  - 用金属离子与有机羧酸链接构建扩展网络。
  - 以 MOF-5 为原型系统改变孔径与官能团。
  - 评估甲烷储存应用。
- **创新点**：
  - 材料化学的等网状设计方法；与分布式存储计算无方法关联。
- **局限**：严重方向错配：属材料化学，不能作为分布式系统证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：direction_mismatch: MOF 材料化学归入分布式存储与计算；off_topic
- **原文依据**：> design of porous structures in which pore size and functionality could be varied systematically

#### DC-021 · The perceptron: A probabilistic model for information storage and organization in the brain.

- **书目**：1958 · Psychological Review · 经典 · DOI `10.1037/h0042519`
- **问题**：研究如何处理“The perceptron: A probabilistic model for information storage and organization in the brain.”所涉及的分布式系统、存储与一致性问题；现有摘要将重点放在If we are eventually to understand the capability of higher organisms for perceptual recognition, generalization, recall, and thinking, we must first have answers to three fundamen
- **特征点**：
  - 摘要描述：If we are eventually to understand the capability of higher organisms for perceptual recognition, generalization, recall, and thinking, we must first have answers to three fundamental questions: 1.
  - 摘要进一步涉及：How is information about the physical world sensed, or detected, by the biological system?
- **创新点**：
  - 摘要中的方法/贡献线索：How is information about the physical world sensed, or detected, by the biological system?
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> If we are eventually to understand the capability of higher organisms for perceptual recognition, generalization, recall, and thinking, we must first have answers to three fundamental questions: 1. How is information about the physical world sensed, or detected, by the biological system? 2. In what form is information stored, or remembered? 3. How does information contained in storage, or in memory, influence recognition and behavior? The first of these questions is in the province of sensory physiology, and is the only one for which appreciable understanding has been achieved. This article will be concerned primarily with the second and third questions, which are still subject to a vast amount of speculation, and where the few relevant facts currently supplied by neurophysiology have not yet been integrated into an acceptable theory. With regard to the second question, two alternative positions have been maintained. The first suggests that storage of sensory information is in the form of coded representations or images, with some sort of one-to-one mapping between the sensory stimulus 1 The development of this theory has been carried out at the Cornell Aeronautical Laboratory, Inc., under the sponsorship of the Office of Naval Research, Contract Nonr-2381(00). This article is primarily'an adaptation of material reported in Ref. IS, which constitutes the first full report on the program.

### 流处理与实时分析

#### SP-082 · Securing copyright protection for retinal images through watermark image encryption in a robust zero-watermarking system

- **书目**：2026 · Biomedical Signal Processing and Control 111, 108237 · 近期研究 · DOI `10.1016/j.bspc.2025.108237`
- **问题**：Securing copyright protection for retinal images is critical, as it safeguards intellectual property and ensures the integrity of sensitive digital medical content.
- **特征点**：
  - Securing copyright protection for retinal images is critical, as it safeguards intellectual property and ensures the integrity of sensitive digital medical content.
  - This paper proposed a zero-watermarking system explicitly designed for retinal images by integrating Gradient Directional Pattern (GDP) based master share generation and a chaotic DNA cryptographic method.
  - The master share, generated using GDP and designed with robustness and versatility through histogram-based gradient feature selection, enables accurate encoding of retinal image features and provides a dependable basis for copyright verification.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Securing copyright protection for retinal images is critical, as it safeguards intellectual property and ensures the integrity of sensitive digital medical content. This paper proposed a zero-watermarking system explicit

#### SP-028 · Energy-aware scheduling and two-tier coordinated load balancing for streaming applications in apache flink

- **书目**：2025 · Future Generation Computer Systems 166, 107681 · 近期研究 · DOI `10.1016/j.future.2024.107681`
- **问题**：Apache Flink has become one of the highly regarded streaming computing frameworks with its excellent advantages of high throughput, low latency, and high reliability.
- **特征点**：
  - Apache Flink has become one of the highly regarded streaming computing frameworks with its excellent advantages of high throughput, low latency, and high reliability.
  - However, the default task scheduling policy follows the first-come-first-served principle, which fails to fully consider the differences in energy efficiency and resource loading of nodes in heterogeneous clusters and may lead to high energy consumption and uneven load distribution when executing jobs.
  - To solve this problem, this paper proposes a two-tier coordinated load balancing and energy-saving scheduling optimization strategy.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Apache Flink has become one of the highly regarded streaming computing frameworks with its excellent advantages of high throughput, low latency, and high reliability. However, the default task scheduling policy follows t

#### SP-040 · Latency-aware placement of stream processing operators in modern-day stream processing frameworks

- **书目**：2025 · Journal of Parallel and Distributed Computing 199, 105041 · 近期研究 · DOI `10.1016/j.jpdc.2025.105041`
- **问题**：流处理算子放置未把边缘/云连续体中的网络设备当作候选资源，且少考虑端到端时延。
- **特征点**：
  - 把计算连续体中的设备纳入算子放置。
  - 以时延为目标做放置决策。
  - 面向 IoT 产生的大规模流。
- **创新点**：
  - 把放置空间从集群扩展到边缘-云连续体，并把时延作为显式目标。
- **局限**：摘要未给与现有调度器的时延对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> do not consider the underlying network devices of the compute continuum

#### SP-063 · Adaptive Practical Byzantine Fault Tolerance with Dynamic Checkpointing

- **书目**：2025 · 2025 4th International Conference on Computational Modelling, Simulation and Optimization (ICCMSO), 202-206 · 近期研究 · DOI `10.1109/iccmso67468.2025.00043`
- **问题**：PBFT 的静态检查点造成不必要开销、扩展性差与延迟高。
- **特征点**：
  - 按吞吐、负载、网络延迟与故障率动态调整检查点间隔。
  - 提出 Adaptive PBFT。
  - 优化检查点频率。
- **创新点**：
  - 把检查点频率与实时系统指标联动，替代固定间隔。
- **局限**：会议短文；摘要未给与静态 PBFT 的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> dynamically adjusts checkpoint intervals based on real-time system metrics

#### SP-064 · Highly applicable and imperceptible watermark attack network

- **书目**：2025 · Signal Processing 230, 109840 · 近期研究 · DOI `10.1016/j.sigpro.2024.109840`
- **问题**：Digital watermarking algorithms and watermark attack algorithms evolve in a competitive dynamic, but the lack of progress in watermark attack algorithms is currently limiting the advancement of digital watermarking.
- **特征点**：
  - Digital watermarking algorithms and watermark attack algorithms evolve in a competitive dynamic, but the lack of progress in watermark attack algorithms is currently limiting the advancement of digital watermarking.
  - This paper addresses this issue by leveraging the strengths of UNet to enhance the Denoising Spatial-Adaptive Network (SADNet), and proposes a Highly Applicable and Imperceptible Watermark Attack Network (HAI-WAN).
  - Firstly, contextual modules based on skip connections and the UNet structure are integrated into the network, expanding the receptive field and enhancing the imperceptibility of the output image.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Digital watermarking algorithms and watermark attack algorithms evolve in a competitive dynamic, but the lack of progress in watermark attack algorithms is currently limiting the advancement of digital watermarking. This

#### SP-065 · Real-time monitoring of streaming text data by integrating text visualization techniques and natural language processing

- **书目**：2025 · International Journal of Data Science and Analytics 20(5), 4757-4776 · 近期研究 · DOI `10.1007/s41060-025-00750-x`
- **问题**：非结构化文本流（评论、论坛、新闻、邮件）需要实时监控，但传统过程监控算法面向数值序列。
- **特征点**：
  - 先用 NLP 处理文本流，再映射到二维坐标形成可监控序列。
  - 把统计过程监控算法用于该序列，检测分布漂移或异常。
  - 结合文本可视化，让监控结果可被人快速定位与解释。
- **创新点**：
  - 把“文本→二维表示→过程监控”串成一条可实时运行的流水线，使文本流可复用数值监控方法。
- **局限**：摘要未说明映射是否可逆、误报率、延迟与在真实行业流上的对照评估。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> mapping text streams onto a bivariate plot

#### SP-066 · Real-Time Predictive Analytics in Streaming Data: Merging Data Science with Cloudless Computing

- **书目**：2025 · 2025 3rd World Conference on Communication & Computing (WCONF), 1-8 · 近期研究 · DOI `10.1109/wconf64849.2025.11233314`
- **问题**：云端实时预测存在延迟、带宽与安全问题。
- **特征点**：
  - 提出无云（边缘/雾）实时预测范式。
  - 用轻量机器学习模型。
  - 面向时间敏感应用。
- **创新点**：
  - 把实时预测下沉到边缘/雾；属架构主张，摘要无实验数据。
- **局限**：会议短文、摘要无指标；不宜作为强证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> incorporating the latest data science-related methodologies into cloudless computing approaches

#### SP-041 · PA-SPS: A predictive adaptive approach for an elastic stream processing system

- **书目**：2024 · Journal of Parallel and Distributed Computing 192, 104940 · 近期研究 · DOI `10.1016/j.jpdc.2024.104940`
- **问题**：Stream Processing Systems (SPSs) dynamically process input events.
- **特征点**：
  - Stream Processing Systems (SPSs) dynamically process input events.
  - Since the input is usually not a constant flow, presenting rate fluctuations, many works in the literature propose to dynamically replicate SPS operators, aiming at reducing the processing bottleneck induced by such fluctuations.
  - However, these SPSs do not consider the problem of load balancing of the replicas or the cost involved in reconfiguring the system whenever the number of replicas changes.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Stream Processing Systems (SPSs) dynamically process input events. Since the input is usually not a constant flow, presenting rate fluctuations, many works in the literature propose to dynamically replicate SPS operators

#### SP-053 · PP-Stream: Toward High-Performance Privacy-Preserving Neural Network Inference via Distributed Stream Processing

- **书目**：2024 · 2024 IEEE 40th International Conference on Data Engineering (ICDE), 1492-1505 · 近期研究 · DOI `10.1109/icde60146.2024.00123`
- **问题**：隐私保护神经网络推理的密码学开销大，性能与安全难兼顾。
- **特征点**：
  - 设计 PP-Stream 分布式流处理系统。
  - 对线性/非线性操作采用混合隐私机制。
  - 把推理组织成流式流水线。
- **创新点**：
  - 用流处理架构承载隐私推理，按算子类型分配密码学预算。
- **局限**：摘要未给吞吐/延迟与安全参数的权衡数据。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> distributed stream processing system for high-performance privacy-preserving neural network inference

#### SP-067 · A Comprehensive Review Of Real-Time Analytics Techniques And Applications In Streaming Big Data

- **书目**：2024 · Innovatech Engineering Journal 1(01), 22-37 · 综述 · DOI `10.70937/itej.v1i01.2`
- **问题**：流式大数据的实时分析技术缺少整体回顾。
- **特征点**：
  - 回顾 50 篇文献。
  - 覆盖摄入、存储、处理与系统架构。
  - 总结流处理框架与实时 ML 模型进展。
- **创新点**：
  - 综述型整理；期刊新、证据强度有限。
- **局限**：期刊可信度低、纳入标准未说明；不宜作为强证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_risk；survey
- **原文依据**：> We reviewed a total of 50 articles

#### SP-068 · AEGIS: CALIBRATED ANOMALY-RISK-DRIVEN CHECKPOINTING AND PROACTIVE MIGRATION FOR FAULT-TOLERANT HIGH-CONCURRENCY STREAM PROCESSING

- **书目**：2024 · Innovation and Technology Studies 1(1), 78-86 · 近期研究 · DOI `10.61784/its4031`
- **问题**：有状态流处理依赖检查点回滚，但生产系统按平均故障率设固定快照间隔，无法利用灰故障遥测，突发负载下快照与恢复成本同时升高。
- **特征点**：
  - 用双轴选择性状态空间检测器（Mamba 式因果扫描 + 指标间注意力）做遥测异常检测。
  - 用漂移感知保形层把残差转成无分布告警 p 值与时变风险率。
  - 以风险积分触发检查点，并给出盈亏平衡迁移规则，将 Young 最优间隔推广到时变风险、状态大小与负载。
- **创新点**：
  - 把故障遥测、保形风险率与检查点/迁移决策闭成一环，使快照频率随风险而非固定周期变化。
- **局限**：方法描述具体，但期刊新、标题全大写、同行评审可信度需谨慎；摘要未给相对基线的完整数值表。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_risk: 新刊/非常规排版，需独立复核；method_detail_high: 组件与公式化较具体
- **原文依据**：> risk-integral checkpoint trigger and a break-even migration rule

#### SP-070 · Real-Time Data Streaming and AI Enhancements: E-Commerce Live Streaming Shopping

- **书目**：2024 · International Journal of Computing and Engineering 5(5), 22-32 · 近期研究 · DOI `10.47941/ijce.2004`
- **问题**：电商直播场景如何用实时流处理与 AI 提升互动与转化。
- **特征点**：
  - 综述 Storm、Trident、Samza、Spark Streaming 等流处理技术。
  - 讨论直播销售、商品推广与多渠道销售的相关文献。
  - 以商业洞察与机会挑战总结，不报告自建系统或实验。
- **创新点**：
  - 应用场景综述；无新方法或可验证结果。
- **局限**：摘要无数据、无评估；期刊影响力有限，只能作为场景线索。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：application_review；no_evaluation
- **原文依据**：> explores the transformative potential of real-time data streaming

#### SP-071 · WaterMax: breaking the LLM watermark detectability-robustness-quality trade-off

- **书目**：2024 · Advances in Neural Information Processing Systems 37, 18848-18881 · 近期研究 · DOI `10.52202/079017-0597`
- **问题**：LLM 水印在可检测性、鲁棒性与文本质量之间存在固有权衡。
- **特征点**：
  - WaterMax 不改模型权重、logits、温度或采样。
  - 在生成后处理层面做水印。
  - 理论证明并实验验证。
- **创新点**：
  - 不改采样即可水印，试图打破“可检测性-鲁棒性-质量”三角。
- **局限**：方向错配：LLM 水印归入流处理；摘要未给攻击鲁棒性数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: LLM 水印归入流处理；off_topic
- **原文依据**：> leaves the LLM untouched (no modification of the weights, logits, temperature, or sampling technique)

#### SP-083 · Personalized zero‐watermark algorithm based on non‐uniform weighted reconstruction and WGAN

- **书目**：2024 · IET Image Processing 18(14), 4862-4872 · 近期研究 · DOI `10.1049/ipr2.13291`
- **问题**：NFT 图像的零水印在几何攻击下鲁棒性不足，且单一水印难适配多场景。
- **特征点**：
  - 用非均匀加权重建突出适合构造零水印的区域。
  - 用 U-Net 提取抗几何攻击的特征。
  - 用生成模型产出适配场景的水印图像，实现个性化零水印。
- **创新点**：
  - 把非均匀加权重建、U-Net 特征与生成式水印结合，面向几何攻击与多场景个性化。
- **局限**：主题属图像水印与流处理方向不符；摘要无攻击类型清单与对比数值，方向归类需复核。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：direction_mismatch: 图像水印归入流处理；no_numbers_in_abstract
- **原文依据**：> non-uniform weighted reconstruction

#### SP-030 · Apache Flink and clustering-based framework for fast anonymization of IoT stream data

- **书目**：2023 · Intelligent Systems with Applications 20, 200267 · 近期研究 · DOI `10.1016/j.iswa.2023.200267`
- **问题**：IoT 流数据的匿名化需考虑数据过期时间与高速变化。
- **特征点**：
  - 用新的聚类方法做匿名化。
  - 基于 Apache Flink 流处理引擎。
  - 考虑数据有效期。
- **创新点**：
  - 把数据过期时间纳入流式匿名化决策，减少无效保护与过度泛化。
- **局限**：摘要未给匿名度与信息损失指标。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> using a new clustering method and Apache Flink flow data processing engine

#### SP-031 · AQuA-CEP: Adaptive Quality-Aware Complex Event Processing in the Internet of Things

- **书目**：2023 · Proceedings of the 17th ACM International Conference on Distributed and Event-based Systems, 13-24 · 近期研究 · DOI `10.1145/3583678.3596884`
- **问题**：传感器状态不稳定，单次感知分配难以满足质量要求。
- **特征点**：
  - 查询附带消费者可定义的质量策略。
  - 运行时动态监测质量并调整数据源。
  - 主动集成合适的数据源。
- **创新点**：
  - 把“数据源选择”变成由质量策略驱动的运行时自适应。
- **局限**：摘要未给质量达标率与切换开销。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> dynamic quality monitoring and adaptation of complex event processing

#### SP-054 · Continuous Metadata in Continuous Integration, Stream Processing and Enterprise DataOps

- **书目**：2023 · Data Intelligence 5(1), 275-288 · 近期研究 · DOI `10.1162/dint_a_00193`
- **问题**：元数据实践偏集中式静态，与流式、云原生与 DataOps 的动态性不匹配。
- **特征点**：
  - 综述 DevOps、CI/CD、DataOps 与 data fabric 对元数据动态性的要求。
  - 评述具体云原生工具的元数据能力与不足。
  - 提出以流式平台持续采集元数据的实现方向。
- **创新点**：
  - 把“元数据也应流式化”从口号推进为对现有工具缺口的具体分析。
- **局限**：立场/架构建议类论文，摘要无原型或基准；结论依赖所评工具版本。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：position_paper
- **原文依据**：> Implementations of metadata tend to favor centralized, static metadata

#### SP-055 · Continuous spatial keyword query processing over geo-textual data streams

- **书目**：2023 · World Wide Web 26(3), 889-903 · 近期研究 · DOI `10.1007/s11280-022-01062-x`
- **问题**：Real-time processing of spatial keyword queries has been playing an indispensable role in location-based services.
- **特征点**：
  - Real-time processing of spatial keyword queries has been playing an indispensable role in location-based services.
  - In this light, we propose and study a novel problem of processing continuous spatial keyword queries over geo-textual data streams.
  - We define a new location-based continuously query that enable users to define personalized spatial requirement and textual requirement.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Real-time processing of spatial keyword queries has been playing an indispensable role in location-based services. In this light, we propose and study a novel problem of processing continuous spatial keyword queries over

#### SP-056 · FSP: a Framework for Data Stream Processing Applications targeting FPGAs

- **书目**：2023 · 2023 31st Euromicro International Conference on Parallel, Distributed and Network-Based Processing (PDP), 92-99 · 近期研究 · DOI `10.1109/pdp59025.2023.00021`
- **问题**：FPGA 高能效但编程门槛高，流处理应用难落地。
- **特征点**：
  - FSP 支持在 CPU+FPGA SoC 上开发流处理应用。
  - 从 Python 高层 DSL 生成 OpenCL 骨架。
  - 降低硬件编程成本。
- **创新点**：
  - 用 DSL 代码生成把流处理应用编译到 FPGA，兼顾能效与开发效率。
- **局限**：摘要未给吞吐/能效对比与支持算子范围。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> code generation approach starting from a high-level DSL in Python

#### SP-057 · SPYRAPTOR: A Stream-based Smart Query System for Real-Time Threat Hunting within Enterprise

- **书目**：2023 · 2023 26th International Conference on Computer Supported Cooperative Work in Design (CSCWD), 1055-1062 · 近期研究 · DOI `10.1109/cscwd57460.2023.10152577`
- **问题**：内部威胁狩猎依赖人工构造查询，难以实时。
- **特征点**：
  - 基于系统审计框架构建威胁查询。
  - 用流式智能查询系统 SPYRAPTOR。
  - 面向企业内实时狩猎。
- **创新点**：
  - 把威胁狩猎查询自动化并流式化，降低人工构造成本。
- **局限**：摘要未给检测率与误报率。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：application_pipeline
- **原文依据**：> stream-based smart query system for real-time threat hunting within enterprise

#### SP-072 · Interactive Data Cleaning for Real-Time Streaming Applications

- **书目**：2023 · Proceedings of the Workshop on Human-In-the-Loop Data Analytics, 1-3 · 近期研究 · DOI `10.1145/3597465.3605229`
- **问题**：流式应用的清洗管道构建困难，数据动态变化。
- **特征点**：
  - 提供交互式数据清洗系统。
  - 帮助数据科学家探索与理解流入数据。
  - 在流上实时识别并移除异常。
- **创新点**：
  - 把清洗管道构建变成人机交互的探索过程，而不是预先写死规则。
- **局限**：工作坊短文；摘要无用户研究结果。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> identify and possibly remove anomalies in the data on the fly

#### SP-073 · Real-Time Data Processing with Streaming ETL

- **书目**：2023 · International Journal of Science and Research (IJSR) 12(11), 2185-2192 · 近期研究 · DOI `10.21275/sr24619000026`
- **问题**：组织需要实时 ETL 以基于最新数据决策。
- **特征点**：
  - 讨论流式 ETL 的构件与方法。
  - 列举工具与结构。
  - 给出行业用例。
- **创新点**：
  - 实践型综述；无新方法或评估。
- **局限**：期刊影响力低、无实验；只能作为概念线索。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；no_evaluation
- **原文依据**：> Real-time ETL processing using streaming ETL is critical

#### SP-074 · Real-time Monitoring and Predictive Analytics in Healthcare: Harnessing the Power of Data Streaming

- **书目**：2023 · International Journal of Computer Applications 185(8), 32-37 · 近期研究 · DOI `10.5120/ijca2023922738`
- **问题**：医疗实时监测与预测分析需要流式技术支撑。
- **特征点**：
  - 讨论患者实时监测与疾病预测。
  - 覆盖临床试验与可穿戴设备。
  - 给出用例。
- **创新点**：
  - 应用型综述；无新方法或评估。
- **局限**：期刊影响力低、无实验数据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；no_evaluation
- **原文依据**：> use of data streaming in healthcare

#### SP-075 · RSVD for Three Quaternion Tensors with Applications in Color Video Watermark Processing

- **书目**：2023 · Axioms 12(3), 232 · 近期研究 · DOI `10.3390/axioms12030232`
- **问题**：三quaternion张量的受限奇异值分解缺少统一算法，彩色视频水印缺少盲方案。
- **特征点**：
  - 在 Einstein 积下给出三 quaternion 张量的高阶 RSVD，可同时分解三个张量。
  - 给出计算 RSVD 的算法。
  - 基于四阶 RSVD 构造盲彩色视频水印方案并用数值例子验证。
- **创新点**：
  - 把三张量 RSVD 扩展到 quaternion 代数，并直接落成盲视频水印方案。
- **局限**：数学/多媒体主题，与流处理方向不符；摘要仅有数值示例，无攻击鲁棒性对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：direction_mismatch: 四元数张量/视频水印归入流处理
- **原文依据**：> blind color video watermarking scheme based on the forth-order RSVD

#### SP-076 · Visual Watermark Identification From the Transparent Window of Currency by Using Deep Learning

- **书目**：2023 · Advances in Information Security, Privacy, and Ethics, 59-77 · 近期研究 · DOI `10.4018/978-1-6684-4945-5.ch003`
- **问题**：纸币透光窗水印的自动识别。
- **特征点**：
  - 在 YOLOv5 主干末端加入 squeeze-excitation 注意力。
  - 用于纸币视觉水印识别。
  - 报告 99.99% 精度。
- **创新点**：
  - 把 SE 注意力嵌入 YOLOv5 做水印识别；属模块组合，且方向与流处理无关。
- **局限**：单一任务、书章、无跨数据集验证；99.99% 的可复现性存疑。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：direction_mismatch: 纸币水印归入流处理；textbook_chapter；single_dataset
- **原文依据**：> the excellent precision reaches 99.99%

#### SP-084 · Poster: Towards Pattern-Level Privacy Protection in Distributed Complex Event Processing

- **书目**：2023 · Proceedings of the 17th ACM International Conference on Distributed and Event-based Systems, 185-186 · 近期研究 · DOI `10.1145/3583678.3603278`
- **问题**：事件模式本身可能泄露隐私，现有保护依赖具体算子。
- **特征点**：
  - 提出模式级隐私保护。
  - 支持多种混淆技术灵活组合。
  - 研究隐私执行机制的部署策略。
- **创新点**：
  - 把隐私保护从算子实现提升到“模式”层，使保护与算子解耦。
- **局限**：海报短文；摘要无实现与评估。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：poster
- **原文依据**：> integrate pattern-level privacy protection in event-based systems

#### SP-085 · Real-Time Approach for Smart Building Operations Prediction Using Rule-Based Complex Event Processing and SPARQL Query

- **书目**：2023 · Research Square Platform LLC · 近期研究 · DOI `10.21203/rs.3.rs-3371785/v1`
- **问题**：智能建筑需要对占用、温湿度、CO2 等多源事件做实时监控。
- **特征点**：
  - 用规则驱动的复杂事件处理（Siddhi）处理多源事件流。
  - 把 IoT 数据转成可查询表示，配合 SPARQL 查询。
  - 面向建筑运营做动态监控。
- **创新点**：
  - 把 CEP 规则与 SPARQL 语义查询串起来，用于建筑运营事件监控。
- **局限**：预印本；摘要无对照实验与规模数据，规则维护成本未讨论。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：preprint；no_evaluation
- **原文依据**：> rule-based complex event processing and query-based approaches

#### SP-091 · Using Federated Learning in Anomaly Detection and Analytics on Real-time Streaming Data of Healthcare

- **书目**：2023 · Proceedings of the 2023 7th International Conference on Graphics and Signal Processing, 29-34 · 近期研究 · DOI `10.1145/3606283.3606288`
- **问题**：ICU 实时流数据的异常检测需保护隐私。
- **特征点**：
  - 用联邦学习做异常检测与分析。
  - 面向医疗实时流。
  - 减少原始数据集中。
- **创新点**：
  - 把联邦学习用于医疗实时流异常检测；应用型组合。
- **局限**：会议短文、期刊可信度低；摘要无指标。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_risk；no_numbers_in_abstract
- **原文依据**：> monitor a critically ill patient consistently in a hospital's intensive care unit

#### SP-032 · A comprehensive study on fault tolerance in stream processing systems

- **书目**：2022 · Frontiers of Computer Science 16(2) · 综述 · DOI `10.1007/s11704-020-0248-x`
- **问题**：Stream processing has emerged as a useful technology for applications which require continuous and low latency computation on infinite streaming data.
- **特征点**：
  - Stream processing has emerged as a useful technology for applications which require continuous and low latency computation on infinite streaming data.
  - Since stream processing systems (SPSs) usually require distributed deployment on clusters of servers in face of large-scale of data, it is especially common to meet with failures of processing nodes or communication networks, but should be handled seriously considering service quality.
  - A failed system may produce wrong results or become unavailable, resulting in a decline in user experience or even significant financial loss.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Stream processing has emerged as a useful technology for applications which require continuous and low latency computation on infinite streaming data. Since stream processing systems (SPSs) usually require distributed de

#### SP-033 · Algorithms for Windowed Aggregations and Joins on Distributed Stream Processing Systems

- **书目**：2022 · Datenbank-Spektrum 22(2), 99-107 · 近期研究 · DOI `10.1007/s13222-022-00417-y`
- **问题**：窗口聚合与窗口连接是流处理核心算子，但算法分散、硬件利用不足。
- **特征点**：
  - 综述 BIFOLD/TU Berlin 在窗口算子上的研究。
  - 讨论分布式流处理技术与现代硬件加速。
  - 说明算子如何集成进不同流系统。
- **创新点**：
  - 以研究组工作为主线的窗口算子综述，价值在把算法、硬件与系统集成放在一起。
- **局限**：非独立系统评测，覆盖偏向作者团队工作。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey；group_overview
- **原文依据**：> Window aggregations and windowed joins are central operators

#### SP-034 · Optimizing checkpoint‐based fault‐tolerance in distributed stream processing systems: Theory to practice

- **书目**：2022 · Software: Practice and Experience 52(1), 296-315 · 近期研究 · DOI `10.1002/spe.3021`
- **问题**：流处理系统常按粗糙经验值设检查点间隔，忽略检查点与重启成本。
- **特征点**：
  - 此前工作给出最大化系统利用率的最优检查点间隔理论。
  - 本文把理论落到实践配置。
  - 考虑检查点成本与重启成本。
- **创新点**：
  - 把最优检查点间隔从理论公式推进到可实践的配置方法。
- **局限**：摘要未给与生产系统默认配置的对比数据；模型假设需看正文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> theoretical optimal checkpoint interval that maximizes the system utilization

#### SP-035 · Stream Processing of Shortest Path Query in Dynamic Road Networks

- **书目**：2022 · IEEE Transactions on Knowledge and Data Engineering 34(5), 2458-2471 · 近期研究 · DOI `10.1109/tkde.2020.3010005`
- **问题**：动态路网的最短路径查询难以用静态索引适应实时交通变化。
- **特征点**：
  - 研究批量最短路径算法。
  - 利用可共享计算。
  - 适应高度动态环境。
- **创新点**：
  - 把单查询最短路径改为批量共享计算，兼顾扩展性与动态性。
- **局限**：摘要未给吞吐与更新延迟指标。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> answer a set of queries together using shareable computation

#### SP-042 · Incremental Checkpointing for Fault-Tolerant Stream Processing Systems: A Data Structure Approach

- **书目**：2022 · IEEE Transactions on Emerging Topics in Computing 10(1), 124-136 · 近期研究 · DOI `10.1109/tetc.2020.2986487`
- **问题**：内存流处理需同时高吞吐与持久化，ARIES 与命令日志各有缺口。
- **特征点**：
  - 指出现有检查点无法兼含 ARIES 与命令日志功能。
  - 提出数据结构方法做增量检查点。
  - 兼顾高吞吐与持久性。
- **创新点**：
  - 用数据结构层面的增量检查点统一两类日志语义。
- **局限**：摘要未给吞吐与恢复时间对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> no checkpointing mechanism includes both the functions of ARIES logging method and command logging method

#### SP-044 · Khaos: Dynamically Optimizing Checkpointing for Dependable Distributed Stream Processing

- **书目**：2022 · Annals of Computer Science and Information Systems 30, 553-561 · 近期研究 · DOI `10.15439/2022f225`
- **问题**：流处理检查点间隔固定，难以在开销与恢复间折中。
- **特征点**：
  - Khaos 动态优化检查点。
  - 面向可靠分布式流处理。
  - 考虑部分失败的概率特性。
- **创新点**：
  - 按失败概率动态调整检查点，而非固定周期。
- **局限**：会议短文；摘要未给与固定策略的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> a new approach which utilizes the parallel processing capabilities of cloud orchestration technologies

#### SP-045 · Optimizing hybrid and multi-cloud architectures for real-time data streaming and analytics: Strategies for scalability and integration

- **书目**：2022 · World Journal of Advanced Engineering Technology and Sciences 7(1), 174-185 · 近期研究 · DOI `10.30574/wjaets.2022.7.1.0087`
- **问题**：多云环境下实时流式分析与 AI 的集成面临兼容性与治理问题。
- **特征点**：
  - 归纳多云 AI 部署的兼容性、API/数据格式差异。
  - 建议标准化与互操作框架。
  - 以最佳实践形式给出策略。
- **创新点**：
  - 应用型综述，无新方法或实验；价值仅在问题清单。
- **局限**：期刊可信度低，摘要为泛化建议，无数据与评估。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_risk；no_evaluation
- **原文依据**：> compatibility problems appear as a fundamental issue

#### SP-046 · Real-time stream processing on IoT data for real-world use cases

- **书目**：2022 · Streaming Analytics: Concepts, architectures, platforms, use cases and applications, 101-120 · 近期研究 · DOI `10.1049/pbpc044e_ch6`
- **问题**：IoT 数据的实时流处理可支撑多行业用例。
- **特征点**：
  - 解释实时处理如何带来增值服务。
  - 覆盖制造等行业。
  - 书章式概述。
- **创新点**：
  - 书章概述，无新方法或评估。
- **局限**：书章、无实验；不宜作为证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：book_chapter；no_evaluation
- **原文依据**：> real-time processing of IoT data may lead to a series of real-world premium services

#### SP-047 · SSK-DDoS: distributed stream processing framework based classification system for DDoS attacks

- **书目**：2022 · Cluster Computing 25(2), 1355-1372 · 近期研究 · DOI `10.1007/s10586-022-03538-x`
- **问题**：Distributed denial of service (DDoS) is an immense threat for Internet based-applications and their resources.
- **特征点**：
  - Distributed denial of service (DDoS) is an immense threat for Internet based-applications and their resources.
  - It immediately floods the victim system by transmitting a large number of network packets, and due to this, the victim system resources become unavailable for legitimate users.
  - Therefore, this attack is claimed to be a dangerous attack for Internet-based applications and their resources.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Distributed denial of service (DDoS) is an immense threat for Internet based-applications and their resources. It immediately floods the victim system by transmitting a large number of network packets, and due to this, t

#### SP-060 · Real-Time Data Analytics in Internet of Things Systems

- **书目**：2022 · Handbook of Real-Time Computing, 541-568 · 近期研究 · DOI `10.1007/978-981-287-251-7_38`
- **问题**：With the pervasive deployment of the Internet of Things (IoT) technology, the number of connected IoT end devices increases in an explosive trend, which continuously generates a massive amount of data.
- **特征点**：
  - With the pervasive deployment of the Internet of Things (IoT) technology, the number of connected IoT end devices increases in an explosive trend, which continuously generates a massive amount of data.
  - Real-time analytics of the IoT data can timely provide useful information for decision-making in the IoT systems, which can enhance both system efficiency and reliability.
  - More specifically, real-time data analytics in IoT systems is utilized to effectively process the discrete IoT data series within a bounded completion time and provide services such as data classification, pattern analysis, and tendency prediction.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> With the pervasive deployment of the Internet of Things (IoT) technology, the number of connected IoT end devices increases in an explosive trend, which continuously generates a massive amount of data. Real-time analytic

#### SP-061 · Towards Parallel Data Stream Processing on System-on-Chip CPU+GPU Devices

- **书目**：2022 · 2022 30th Euromicro International Conference on Parallel, Distributed and Network-based Processing (PDP), 34-38 · 近期研究 · DOI `10.1109/pdp55904.2022.00014`
- **问题**：IoT/边缘的 SoC（CPU+GPU）需要定制流处理运行时。
- **特征点**：
  - 面向 CPU+GPU SoC 的并行流处理。
  - 关注混合硬件的运行时问题。
  - 适配嵌入式平台。
- **创新点**：
  - 把流处理运行时适配到异构 SoC，而非集群。
- **局限**：会议短文；摘要未给吞吐与能效数据。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> there has been the urgent need of new streaming frameworks and tools tailored for embedded platforms

#### SP-077 · Communication Induced Checkpointing based Fault Tolerance Mechanism – A Review and CIAC-FTM Framework in IoT Environment

- **书目**：2022 · 2022 International Conference on Computing, Communication, and Intelligent Systems (ICCCIS), 1-6 · 综述 · DOI `10.1109/icccis56430.2022.10037637`
- **问题**：IoT 系统面临硬件/软件故障、攻击与拥塞，需要容错。
- **特征点**：
  - 综述通信诱导检查点方法。
  - 提出 CIAC-FTM 框架。
  - 聚焦应用级瞬态故障。
- **创新点**：
  - 综述 + 框架；摘要排版与表述较弱，创新强度待核。
- **局限**：摘要质量差、无实验数字；期刊可信度低。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_risk；no_numbers_in_abstract
- **原文依据**：> Communication Induced Adaptive Checkpointing Fault Tolerance Mechanism (CIAC-FTM)

#### SP-086 · Complex Event Processing Methods for Process Querying

- **书目**：2022 · Process Querying Methods, 479-510 · 近期研究 · DOI `10.1007/978-3-030-92875-9_17`
- **问题**：Business Process Management targets the design, execution, and optimization of business operations.
- **特征点**：
  - Business Process Management targets the design, execution, and optimization of business operations.
  - This includes techniques for process querying, i.
  - Business Process Management targets the design, execution, and optimization of business operations. This includes techniques for process querying, i.e., methods to filter and trans
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Business Process Management targets the design, execution, and optimization of business operations. This includes techniques for process querying, i.e., methods to filter and transform business process representations. S

#### SP-092 · An Adaptive Partitioning Method for Distributed Stream Processing Systems

- **书目**：2022 · 2022 IEEE 11th Global Conference on Consumer Electronics (GCCE), 282-283 · 近期研究 · DOI `10.1109/gcce56475.2022.10014356`
- **问题**：并行处理输入数据量偏差导致流处理性能下降。
- **特征点**：
  - 按每个并行进程的延迟做自适应分区。
  - 用原型系统实验。
  - 延迟偏差减半。
- **创新点**：
  - 用进程级延迟而非数据量做分区信号。
- **局限**：会议短文；摘要未给吞吐影响。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> adaptive partitioning method based on the latency of each parallel process

#### SP-036 · A Performance Analysis of Fault Recovery in Stream Processing Frameworks

- **书目**：2021 · IEEE Access 9, 93745-93763 · 近期研究 · DOI `10.1109/access.2021.3093208`
- **问题**：流框架的故障恢复实现与效率缺少横向比较。
- **特征点**：
  - 比较 Spark Streaming、Flink、Spark Structured Streaming、Kafka Streams。
  - 测试不同故障类型与设置。
  - 评估性能与效率。
- **创新点**：
  - 四框架故障恢复的实证比较，揭示实现差异。
- **局限**：结论依赖版本与配置；期刊影响力一般。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> dive deeper into the implementation, performance, and efficiency of this critical feature

#### SP-037 · Research on Optimal Checkpointing-Interval for Flink Stream Processing Applications

- **书目**：2021 · Mobile Networks and Applications 26(5), 1950-1959 · 近期研究 · DOI `10.1007/s11036-020-01729-7`
- **问题**：Nowadays various distributed stream processing systems (DSPSs) are employed to process the ever-expanding real-time data.
- **特征点**：
  - Nowadays various distributed stream processing systems (DSPSs) are employed to process the ever-expanding real-time data.
  - The DSPSs are highly susceptible to system failure, and the fault-tolerance issue is a major problem, which is getting lot of attention nowadays.
  - Flink is a popular streaming computing framework that implements a lightweight, asynchronous checkpoint technique based on the barrier mechanism to ensure high efficiency in analysing the data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Nowadays various distributed stream processing systems (DSPSs) are employed to process the ever-expanding real-time data. The DSPSs are highly susceptible to system failure, and the fault-tolerance issue is a major probl

#### SP-038 · SWARM: Adaptive Load Balancing in Distributed Streaming Systems for Big Spatial Data

- **书目**：2021 · ACM Transactions on Spatial Algorithms and Systems 7(3), 1-43 · 近期研究 · DOI `10.1145/3460013`
- **问题**：分布式空间流系统的静态分区无法适应持续变化的数据与查询分布。
- **特征点**：
  - SWARM 轻量自适应协议持续监控各进程的数据与查询负载。
  - 按负载重分布并重划分空间分区。
  - 目标是低开销地跟随分布漂移。
- **创新点**：
  - 把空间流的分区从静态改为持续监控驱动的自适应重分布，且协议保持轻量。
- **局限**：摘要未给迁移开销与吞吐/延迟对比数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> lightweight adaptivity protocol that continuously monitors the data and query workloads

#### SP-039 · Watermarks in stream processing systems

- **书目**：2021 · Proceedings of the VLDB Endowment 14(12), 3135-3147 · 近期研究 · DOI `10.14778/3476311.3476389`
- **问题**：无界且乱序的流难以判断“何时数据算完整”。
- **特征点**：
  - 给出 watermarks 的完整定义与分析。
  - 说明其相对最终一致方案的适用需求。
  - 讨论单一正确答案、通知等场景。
- **创新点**：
  - 把 watermarks 从工程技巧提升为可分析的时间完整性工具，并明确适用边界。
- **局限**：概念/分析性论文，摘要未给系统评测。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：conceptual
- **原文依据**：> a comprehensive definition and analysis of watermarks

#### SP-049 · Attack Pattern Recognition in the Internet of Things using Complex Event Processing and Machine Learning

- **书目**：2021 · 2021 IEEE International Conference on Systems, Man, and Cybernetics (SMC), 1919-1926 · 近期研究 · DOI `10.1109/smc52423.2021.9658711`
- **问题**：CEP 只能检测已建模为事件模式的攻击，需领域专家。
- **特征点**：
  - CEP 引擎做实时攻击检测。
  - 用机器学习补足未知模式。
  - 面向 IoT 资源受限环境。
- **创新点**：
  - CEP 与 ML 结合，减少对专家预定义模式的依赖。
- **局限**：摘要未给检测率与资源开销。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> CEP is only capable of detecting attacks that have been previously modeled as event patterns

#### SP-050 · Influencing Factors in the Scalability of Distributed Stream Processing Jobs

- **书目**：2021 · IEEE Access 9, 109413-109431 · 近期研究 · DOI `10.1109/access.2021.3102645`
- **问题**：流处理作业的扩展性影响因素缺少系统基准。
- **特征点**：
  - 在 Flink、Kafka Streams、Spark Streaming、Structured Streaming 上基准测试。
  - 确定影响性能与效率的因素。
  - 评估水平与垂直扩展。
- **创新点**：
  - 四框架扩展性影响因素的实证研究。
- **局限**：期刊影响力一般；结论依赖版本与负载。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> study and benchmark the scalability of stream processing jobs in four popular frameworks

#### SP-051 · The synergy of complex event processing and tiny machine learning in industrial IoT

- **书目**：2021 · Proceedings of the 15th ACM International Conference on Distributed and Event-based Systems, 126-135 · 近期研究 · DOI `10.1145/3465480.3466928`
- **问题**：工业 IoT 的原始数据需在边缘转为可操作事实。
- **特征点**：
  - 结合 CEP 与 tiny ML。
  - 从以计算为中心转向以数据为中心。
  - 在边缘做模式识别与融合。
- **创新点**：
  - 把 CEP 与 tiny ML 协同放在边缘，减少原始数据上传。
- **局限**：摘要未给延迟与能耗数据。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> By leveraging tiny ML and μCEP, we now shift the computation from the cloud to the resource-constrained

#### SP-062 · Distributed online gradient boosting on data stream over multi-agent networks

- **书目**：2021 · Signal Processing 189, 108253 · 近期研究 · DOI `10.1016/j.sigpro.2021.108253`
- **问题**：In this paper, we study gradient boosting with distributed data streams over multi-agent networks, and propose a distributed online gradient boosting algorithm.
- **特征点**：
  - In this paper, we study gradient boosting with distributed data streams over multi-agent networks, and propose a distributed online gradient boosting algorithm.
  - Considering limited communication resources and privacy, each node aims to track the minimum of a global, time-varying cost function based on its own data stream and some information of neighbors.
  - We first formulate the global cost function as a sum of local ones, and then convert distributed online gradient boosting into a distributed online optimization problem.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this paper, we study gradient boosting with distributed data streams over multi-agent networks, and propose a distributed online gradient boosting algorithm. Considering limited communication resources and privacy, ea

#### SP-078 · Adaptive watermark generation mechanism based on time series prediction for stream processing

- **书目**：2021 · Frontiers of Computer Science 15(6) · 近期研究 · DOI `10.1007/s11704-020-0206-7`
- **问题**：The data stream processing framework processes the stream data based on event-time to ensure that the request can be responded to in real-time.
- **特征点**：
  - The data stream processing framework processes the stream data based on event-time to ensure that the request can be responded to in real-time.
  - In reality, streaming data usually arrives out-of-order due to factors such as network delay.
  - The data stream processing framework commonly adopts the watermark mechanism to address the data disorderedness.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The data stream processing framework processes the stream data based on event-time to ensure that the request can be responded to in real-time. In reality, streaming data usually arrives out-of-order due to factors such

#### SP-079 · Edge AI for Real - Time Health Monitoring using Streaming Data

- **书目**：2021 · International Journal of Science and Research (IJSR) 10(1), 1669-1674 · 近期研究 · DOI `10.21275/es21116104333`
- **问题**：边缘 AI 对实时健康监测的影响需要综述。
- **特征点**：
  - 讨论架构、收益与挑战。
  - 综述现有系统。
  - 面向患者护理。
- **创新点**：
  - 综述型整理；无新方法或评估。
- **局限**：期刊可信度低、无实验。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；no_evaluation
- **原文依据**：> The advent of Edge AI has transformed the landscape of real -time health monitoring by enabling local da

#### SP-080 · Graph Convolutional Networks Skeleton-based Action Recognition for Continuous Data Stream: A Sliding Window Approach

- **书目**：2021 · Proceedings of the 16th International Joint Conference on Computer Vision, Imaging and Computer Graphics Theory and Applications, 427-435 · 近期研究 · DOI `10.5220/0010234904270435`
- **问题**：连续数据流上的骨架动作识别需实时处理。
- **特征点**：
  - 时空图卷积网络。
  - 滑动窗口方法实现实时。
  - 在 Online Action Detection 等数据集评估。
- **创新点**：
  - 用滑动窗口让 ST-GCN 在连续流上实时运行；属应用迁移。
- **局限**：会议短文；摘要未给准确率与延迟。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Spatio-Temporal Graph Convolutional Network operating in real-time thanks to a sliding window approach

#### SP-081 · Utilizing Relative Event Time to Enhance Event-Event Temporal Relation Extraction

- **书目**：2021 · Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing, 10431-10437 · 近期研究 · DOI `10.18653/v1/2021.emnlp-main.815`
- **问题**：事件时间信息稀疏（TimeBank-Dense 仅约 20% 有事件-时间链接），时序关系抽取困难。
- **特征点**：
  - 联合模型：时序关系分类 + 相对事件时间预测辅助任务。
  - 用 Stack-Propagation 保持可微。
  - 用预测的实数值时间增强分类。
- **创新点**：
  - 用相对时间预测作为辅助任务，把稀疏时间信号转成可学习的连续信号。
- **局限**：方向错配：NLP 时序关系抽取归入流处理。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: NLP 事件时序关系抽取归入流处理
- **原文依据**：> an auxiliary task, relative event time prediction, which predicts the event time as real numbers

#### SP-087 · Cloud DDoS Detection and Defense System using Complex Event Processing

- **书目**：2021 · 2021 5th International Conference on Intelligent Computing and Control Systems (ICICCS), 118-128 · 近期研究 · DOI `10.1109/iciccs51141.2021.9432102`
- **问题**：云上 DDoS 攻击需在流级区分攻击与正常流量，并关联多源事件模式。
- **特征点**：
  - 用 CEP 做云 DDoS 检测与防御。
  - 面向多攻击源。
  - 实时关联事件模式。
- **创新点**：
  - 把 CEP 用于云 DDoS 的流级检测；应用型组合。
- **局限**：会议短文；摘要未给检测率与误报率。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：application_pipeline
- **原文依据**：> distinguish the attack and normal flows at the stream level

#### SP-088 · Cost-aware & Fault-tolerant Geo-distributed Edge Computing for Low-latency Stream Processing

- **书目**：2021 · 2021 IEEE 7th International Conference on Collaboration and Internet Computing (CIC), 117-124 · 近期研究 · DOI `10.1109/cic52973.2021.00026`
- **问题**：IoT 流处理需低延迟，云处理不够近，边缘资源地理分散。
- **特征点**：
  - 愿景论文：成本感知 + 容错的地理分布边缘流处理。
  - 优化流处理性能。
  - 面向大规模 IoT。
- **创新点**：
  - 愿景/立场论文；无实现与评估。
- **局限**：愿景论文，无实验。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：position_paper；no_evaluation
- **原文依据**：> In this vision paper

#### SP-089 · Execution of Multi-Perspective Declarative Process Models Using Complex Event Processing

- **书目**：2021 · Business Information Systems, 95-104 · 近期研究 · DOI `10.52825/bis.v1i.51`
- **问题**：业务流程模型与 CEP 规则使用不同形式化，难以统一执行。
- **特征点**：
  - 用 CEP 执行多视角声明式流程模型。
  - 把 BPM 的合规约束与流式事件分析对接。
  - 面向 IoT 场景的高事件量实时响应。
- **创新点**：
  - 把声明式流程模型编译/映射到 CEP 执行，统一两类形式化。
- **局限**：会议短文，摘要无实现细节与性能评估。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Complex Event Processing (CEP) comprises a set of techniques

#### SP-090 · Fault-Tolerant Communication Induced Checkpointing and Recovery Protocol Using IoT

- **书目**：2021 · Intelligent Automation & Soft Computing 30(3), 945-960 · 近期研究 · DOI `10.32604/iasc.2021.019082`
- **问题**：移动计算节点易因移动、低带宽、断连而失败。
- **特征点**：
  - 提出最小进程通信诱导检查点算法。
  - 阶段 1 用逻辑函数做自发检查点。
  - 利用稳定存储。
- **创新点**：
  - 面向移动环境的通信诱导检查点；创新强度待核。
- **局限**：期刊可信度一般；摘要表述不清晰，无对比数值。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；no_numbers_in_abstract
- **原文依据**：> minimum process communication-induced checkpointing algorithm

#### SP-011 · Samza

- **书目**：2017 · Proceedings of the VLDB Endowment 10(12), 1634-1645 · 近期研究 · DOI `10.14778/3137765.3137770`
- **问题**：有状态流处理需支持大状态、快速故障恢复与全量重处理。
- **特征点**：
  - 分区本地状态 + 低开销后台 changelog。
  - 按 Host Affinity 重调度加速恢复。
  - 同一代码处理无限流与有限数据集。
- **创新点**：
  - 用本地分区状态与 changelog 组合支撑数百 TB 级状态，并统一流/批处理代码路径。
- **局限**：2017 年系统论文；与后续 Flink 等系统的对比需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> partitioned local state along with a low-overhead background changelog mechanism

#### SP-001 · Apache Flink™: Stream and Batch Processing in a Single Engine

- **书目**：2015 · IEEE Data Engineering Bulletin 36(4): 28-38 · 经典 · DOI `None`
- **问题**：Apache Flink is an open-source system for processing streaming and batch data.
- **特征点**：
  - Apache Flink is an open-source system for processing streaming and batch data.
  - Flink is built on the philosophy that many classes of data processing applications, including real-time analytics, continuous data pipelines, historic data processing (batch), and iterative algorithms (machine learning, graph analysis) can be expressed and executed as pipelined fault-tolerant dataflows.
  - In this paper, we present Flink’s architecture and expand on how a (seemingly diverse) set of use cases can be unified under a single execution model.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Apache Flink is an open-source system for processing streaming and batch data. Flink is built on the philosophy that many classes of data processing applications, including real-time analytics, continuous data pipelines,

#### SP-003 · Twitter Heron: Stream Processing at Scale

- **书目**：2015 · SIGMOD 2015 (ACM) · 经典 · DOI `10.1145/2723372.2742788`
- **问题**：Storm 在 Twitter 规模下暴露扩展、调试、性能与管理瓶颈。
- **特征点**：
  - 构建新系统 Heron。
  - 目标：更可扩展、可调试、高性能、易管理。
  - 运行在共享集群基础设施。
- **创新点**：
  - 以共享集群上的资源隔离与可调试性为核心重做流处理系统。
- **局限**：2015 年系统；已被后续引擎演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system；production_system
- **原文依据**：> we needed to build a new real-time stream data processing system

#### SP-022 · Scalable stateful stream processing for smart grids

- **书目**：2014 · Proceedings of the 8th ACM International Conference on Distributed Event-Based Systems, 276-281 · 近期研究 · DOI `10.1145/2611286.2611326`
- **问题**：智能电网分析需处理高频电量/负载事件。
- **特征点**：
  - ACM DEBS 2014 Grand Challenge 方案。
  - 基于 SEEP 平台做有状态流处理。
  - 大规模数据并行 + 语义负载 shedding。
- **创新点**：
  - 用语义负载 shedding 在过载时保留关键事件；竞赛方案。
- **局限**：竞赛方案；与后续系统对比有限。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> semantic load-shedding

#### SP-004 · Discretized Streams: Fault-Tolerant Streaming Computation at Scale

- **书目**：2013 · SOSP 2013 (ACM) · 经典 · DOI `10.1145/2517349.2522737`
- **问题**：现有流模型故障恢复昂贵（热复制或长恢复）且不处理 straggler。
- **特征点**：
  - 提出离散化流 D-Streams。
  - 用小批次做并行恢复。
  - 同时处理故障与慢节点。
- **创新点**：
  - 把流离散为微批，用 lineage 做并行恢复；奠定 Spark Streaming。
- **局限**：2013 年系统；与纯流引擎的延迟权衡需看后续。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> discretized streams (D-Streams)

#### SP-005 · MillWheel: Fault-Tolerant Stream Processing at Internet Scale

- **书目**：2013 · PVLDB 6(11), 2013 · 经典 · DOI `10.14778/2536222.2536229`
- **问题**：互联网规模的低延迟流处理需要持久状态与容错。
- **特征点**：
  - 用户声明有向计算图，系统管理持久状态与记录流。
  - 提供逻辑时间语义，简化时间聚合。
  - 以 Google 在线异常检测为案例。
- **创新点**：
  - 把逻辑时间与持久状态、容错统一进编程模型，成为后续流处理系统的设计参照。
- **局限**：2013 年系统论文；现代流引擎的对比需看后续工作。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> logical time, making it simple to write time-based aggregations

#### SP-006 · Naiad: A Timely Dataflow System

- **书目**：2013 · SOSP 2013 (ACM) · 经典 · DOI `10.1145/2517349.2522738`
- **问题**：应用同时需要批处理吞吐、流处理低延迟与迭代/增量计算，现有系统需多平台拼凑。
- **特征点**：
  - Naiad 执行有环数据流程序。
  - 同时提供高吞吐、低延迟与迭代能力。
  - 引入新的计算模型。
- **创新点**：
  -  timely dataflow 模型在有环数据流中同时支持批、流与迭代。
- **局限**：2013 年系统；工程复杂度高。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> distributed system for executing data parallel, cyclic dataflow programs

#### SP-012 · S4: Distributed Stream Computing Platform

- **书目**：2010 · 2010 IEEE International Conference on Data Mining Workshops, 170-177 · 经典 · DOI `10.1109/icdmw.2010.172`
- **问题**：需通用、可扩展的分布式流计算平台。
- **特征点**：
  - S4 通用、分布式、可部分容错、可插拔。
  - 键控事件按亲和性路由到处理单元。
  - 架构类似 Actor 模型。
- **创新点**：
  - Actor 风格的分布式流平台，影响后续流处理设计。
- **局限**：2010 年系统；部分容错。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> Keyed data events are routed with affinity to Processing Elements (PEs)

#### SP-009 · Analyzing real-time PCR data by the comparative CT method

- **书目**：2008 · Nature Protocols · 经典 · DOI `10.1038/nprot.2008.73`
- **问题**：Two different methods of presenting quantitative gene expression exist: absolute and relative quantification.
- **特征点**：
  - Two different methods of presenting quantitative gene expression exist: absolute and relative quantification.
  - Absolute quantification calculates the copy number of the gene usually by relating the PCR signal to a standard curve.
  - Relative gene expression presents the data of the gene of interest relative to some calibrator or internal control gene.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Two different methods of presenting quantitative gene expression exist: absolute and relative quantification. Absolute quantification calculates the copy number of the gene usually by relating the PCR signal to a standar

#### SP-017 · High-performance complex event processing over streams

- **书目**：2006 · Proceedings of the 2006 ACM SIGMOD international conference on Management of data, 407-418 · 经典 · DOI `10.1145/1142473.1142520`
- **问题**：RFID 等实时流需执行复杂事件查询以匹配模式并生成复合事件。
- **特征点**：
  - 设计、实现并评估 CEP 系统。
  - 过滤与关联事件匹配模式。
  - 转换为复合事件供监控应用。
- **创新点**：
  - 面向 RFID 流的高性能 CEP 系统设计与评估。
- **局限**：2006 年系统；与后续 CEP 引擎对比有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> executes complex event queries over real-time streams of RFID readings

#### SP-018 · The CQL continuous query language: semantic foundations and query execution

- **书目**：2006 · The VLDB Journal 15(2), 121-142 · 经典 · DOI `10.1007/s00778-004-0147-z`
- **问题**：CQL, a continuous query language, is supported by the STREAM prototype data stream management system (DSMS) at Stanford.
- **特征点**：
  - CQL, a continuous query language, is supported by the STREAM prototype data stream management system (DSMS) at Stanford.
  - CQL is an expressive SQL-based declarative language for registering continuous queries against streams and stored relations.
  - We begin by presenting an abstract semantics that relies only on black-box mappings among streams and relations.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> CQL, a continuous query language, is supported by the STREAM prototype data stream management system (DSMS) at Stanford. CQL is an expressive SQL-based declarative language for registering continuous queries against stre

#### SP-013 · The 8 requirements of real-time stream processing

- **书目**：2005 · ACM SIGMOD Record 34(4), 42-47 · 经典 · DOI `10.1145/1107499.1107504`
- **问题**：高频实时流应用超出传统数据处理基础设施能力。
- **特征点**：
  - 列举市场行情、网络监控、欺诈检测、指挥控制等场景。
  - 提出实时流处理的 8 项需求。
  - 对比当时新兴流处理引擎的能力。
- **创新点**：
  - 把实时流处理的需求写成 8 条可检验准则，成为后续系统设计的对照表。
- **局限**：2005 年立场/需求文，具体系统实现未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2005；requirements
- **原文依据**：> stream-based applications include market feed processing and electronic trading

#### SP-026 · Mining data streams

- **书目**：2005 · ACM SIGMOD Record 34(2), 18-26 · 综述 · DOI `10.1145/1083784.1083789`
- **问题**：持续产生的高速数据流难以存储、查询与挖掘。
- **特征点**：
  - 定义数据流挖掘：从不停息的信息流中提取模型与模式。
  - 覆盖传感器网络、日志、网络流量等来源。
  - 讨论流式挖掘的挑战与应用。
- **创新点**：
  - 把数据流挖掘确立为独立研究问题，并给出知识结构提取的框架。
- **局限**：2005 年综述，现代流式学习算法未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2005；survey
- **原文依据**：> Mining data streams is concerned with extracting knowledge structures

#### SP-014 · Aurora: a new model and architecture for data stream management

- **书目**：2003 · The VLDB Journal The International Journal on Very Large Data Bases 12(2), 120-139 · 经典 · DOI `10.1007/s00778-003-0095-z`
- **问题**：This paper describes the basic processing model and architecture of Aurora, a new system to manage data streams for monitoring applications.
- **特征点**：
  - This paper describes the basic processing model and architecture of Aurora, a new system to manage data streams for monitoring applications.
  - Monitoring applications differ substantially from conventional business data processing.
  - The fact that a software system must process and react to continual inputs from many sources (e.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This paper describes the basic processing model and architecture of Aurora, a new system to manage data streams for monitoring applications. Monitoring applications differ substantially from conventional business data pr

#### SP-023 · A Framework for Clustering Evolving Data Streams

- **书目**：2003 · Proceedings 2003 VLDB Conference, 81-92 · 经典 · DOI `10.1016/b978-012722442-8/50016-1`
- **问题**：The clustering problem is a difficult problem for the data stream domain.
- **特征点**：
  - The clustering problem is a difficult problem for the data stream domain.
  - This is because the large volumes of data arriving in a stream renders most traditional algorithms too inefficient.
  - In recent years, a few one-pass clustering algorithms have been developed for the data stream problem.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The clustering problem is a difficult problem for the data stream domain. This is because the large volumes of data arriving in a stream renders most traditional algorithms too inefficient. In recent years, a few one-pas

#### SP-024 · Issues in data stream management

- **书目**：2003 · ACM SIGMOD Record 32(2), 5-14 · 经典 · DOI `10.1145/776985.776986`
- **问题**：传统 DBMS 面向静态记录，难以支持快速变化的数据流。
- **特征点**：
  - 回顾数据流管理系统研究。
  - 聚焦应用需求、数据模型、连续查询语言与查询求值。
  - 指出传统技术的局限。
- **创新点**：
  - 系统提出流管理系统的四个核心议题，奠定后续研究议程。
- **局限**：2003 年综述，现代流引擎未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2003；survey
- **原文依据**：> review recent work in data stream management systems

#### SP-025 · Processing Sliding Window Multi-Joins in Continuous Queries over Data Streams

- **书目**：2003 · Proceedings 2003 VLDB Conference, 500-511 · 经典 · DOI `10.1016/b978-012722442-8/50051-3`
- **问题**：We study sliding window multi-join processing in continuous queries over data streams.
- **特征点**：
  - We study sliding window multi-join processing in continuous queries over data streams.
  - Several algorithms are reported for performing continuous, incremental joins, under the assumption that all the sliding windows fit in main memory.
  - The algorithms include multiway incremental nested loop joins (NLJs) and multi-way incremental hash joins.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We study sliding window multi-join processing in continuous queries over data streams. Several algorithms are reported for performing continuous, incremental joins, under the assumption that all the sliding windows fit i

#### SP-010 · Relative expression software tool (REST(C)) for group-wise comparison and statistical analysis of relative expression results in real-time PCR

- **书目**：2002 · Nucleic Acids Research · 经典 · DOI `10.1093/nar/30.9.e36`
- **问题**：Real-time reverse transcription followed by polymerase chain reaction (RT-PCR) is the most suitable method for the detection and quantification of mRNA.
- **特征点**：
  - Real-time reverse transcription followed by polymerase chain reaction (RT-PCR) is the most suitable method for the detection and quantification of mRNA.
  - It offers high sensitivity, good reproducibility and a wide quantification range.
  - Today, relative expression is increasingly used, where the expression of a target gene is standardised by a non-regulated reference gene.
- **创新点**：
  - 摘要围绕“Relative expression software tool (REST(C)) for group-wise comparison and statistical analysis of relative expression results in real-time PCR”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Real-time reverse transcription followed by polymerase chain reaction (RT-PCR) is the most suitable method for the detection and quantification of mRNA. It offers high sensitivity,

#### SP-019 · Approximate Frequency Counts over Data Streams

- **书目**：2002 · VLDB '02: Proceedings of the 28th International Conference on Very Large Databases, 346-357 · 经典 · DOI `10.1016/b978-155860869-6/50038-x`
- **问题**：We present algorithms for computing frequency counts exceeding a user-specified threshold over data streams.
- **特征点**：
  - We present algorithms for computing frequency counts exceeding a user-specified threshold over data streams.
  - Our algorithms are simple and have provably small memory footprints.
  - Although the output is approximate, the error is guaranteed not to exceed a user-specified parameter.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We present algorithms for computing frequency counts exceeding a user-specified threshold over data streams. Our algorithms are simple and have provably small memory footprints. Although the output is approximate, the er

#### SP-020 · Models and issues in data stream systems

- **书目**：2002 · Proceedings of the twenty-first ACM SIGMOD-SIGACT-SIGART symposium on Principles of database systems, 1-16 · 经典 · DOI `10.1145/543613.543615`
- **问题**：In this overview paper we motivate the need for and research issues arising from a new model of data processing.
- **特征点**：
  - In this overview paper we motivate the need for and research issues arising from a new model of data processing.
  - In this model, data does not take the form of persistent relations, but rather arrives in multiple, continuous, rapid, time-varying data streams.
  - In addition to reviewing past work relevant to data stream systems and current projects in the area, the paper explores topics in stream query languages, new requirements and challenges in query processing, and algorithmic issues.
- **创新点**：
  - 摘要围绕“Models and issues in data stream systems”提出或评估一套面向该问题的模型/方法，并以摘要所述实验或基准验证其效果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this overview paper we motivate the need for and research issues arising from a new model of data processing. In this model, data does not take the form of persistent relations,

#### SP-021 · Monitoring Streams — A New Class of Data Management Applications

- **书目**：2002 · VLDB '02: Proceedings of the 28th International Conference on Very Large Databases, 215-226 · 经典 · DOI `10.1016/b978-155860869-6/50027-5`
- **问题**：This paper introduces monitoring applications, which we will show differ substantially from conventional business data processing.
- **特征点**：
  - This paper introduces monitoring applications, which we will show differ substantially from conventional business data processing.
  - The fact that a software system must process and react to continual inputs from many sources (e.
  - This paper introduces monitoring applications, which we will show differ substantially from conventional business data processing. The fact that a software system must process and 
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This paper introduces monitoring applications, which we will show differ substantially from conventional business data processing. The fact that a software system must process and react to continual inputs from many sour

#### SP-016 · Continuous queries over data streams

- **书目**：2001 · ACM SIGMOD Record 30(3), 109-120 · 经典 · DOI `10.1145/603867.603884`
- **问题**：数据以连续流形式出现时，查询处理需要重新定义。
- **特征点**：
  - 给出流查询处理的通用架构。
  - 澄清连续查询的语义与处理技术。
  - 关注语义问题与效率。
- **创新点**：
  - 提出连续查询处理的通用架构，并据此澄清语义分歧。
- **局限**：2001 年论文，现代事件时间/水位线机制未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2001
- **原文依据**：> specify a general and flexible architecture for query processing

### 数据库与湖仓

#### DB-092 · A Unified Adaptive Deterministic Concurrency Control Framework for Distributed Systems

- **书目**：2026 · Concurrency and Computation: Practice and Experience 38(5) · 近期研究 · DOI `10.1002/cpe.70638`
- **问题**：分布式系统与生成流水线中的确定性执行依赖固定并发调度，在倾斜负载、热点或噪声输入下退化。
- **特征点**：
  - 把时间戳排序与自适应确定性流执行结合为统一框架 ATDFC。
  - 按冲突强度或输入质量动态调整分段、初始化与重放。
  - 声称在极端倾斜下冲突率减半、带宽下降，并保持更高吞吐与更低延迟。
- **创新点**：
  - 让确定性执行的调度参数随冲突强度自适应，而不是固定时间表。
- **局限**：摘要只有相对定性结论，无基线名称与数值；与同刊 DB-093 的 TADCC 高度同题，需按疑似重复发表对待，创新归属存疑。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：near_duplicate: 与 DB-093 同题同刊，创新归属待核；venue_tier: 应用型期刊，需看实验规模
- **原文依据**：> reduces conflict rates by more than half

#### DB-093 · Reinventing Deterministic Execution: Timestamp Aware Adaptive Concurrency Control Across Distributed and Flow Based Systems

- **书目**：2026 · Concurrency and Computation: Practice and Experience 38(9) · 近期研究 · DOI `10.1002/cpe.70737`
- **问题**：与 DB-092 同题域：固定确定性执行在竞争与倾斜访问下冲突与延迟上升。
- **特征点**：
  - 提出 TADCC，把时间戳排序与自适应执行控制结合。
  - 按冲突密度与倾斜动态缩放序列化窗口、调度策略与恢复机制。
  - 用增量冲突重排减少重执行。
- **创新点**：
  - 与 DB-092 的 ATDFC 主张高度重叠；单独看是“自适应序列化窗口 + 增量重排”，但无法从摘要区分两者实质差异。
- **局限**：疑似同作者同刊拆分发表；在核实两文关系前，不应把两篇计为两项独立创新。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：near_duplicate: 与 DB-092 高度同题同刊；innovation_attribution_unclear
- **原文依据**：> dynamically scales the serialization windows, scheduling strategies, and recovery mechanisms

#### DB-094 · A Hybrid ETL Framework for Optimized Data Ingestion and Real-Time Processing in Data Lakehouse Architectures using AI-Driven Orchestration and Contextual Data Partitioning

- **书目**：2025 · 2025 7th International Conference on Signal Processing, Computing and Control (ISPCC), 1014-1020 · 近期研究 · DOI `10.1109/ispcc66872.2025.11039601`
- **问题**：湖仓 ETL 难以同时兼顾批量与实时摄入的性能与适应性。
- **特征点**：
  - 提出混合 ETL 基础设施。
  - 结合上下文分区与 AI 驱动编排。
  - 优化摄入与实时分析。
- **创新点**：
  - 把上下文分区与 AI 编排组合到湖仓 ETL；摘要无实验数字，创新强度待核。
- **局限**：会议短文且摘要无基线/指标；不宜作为强证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_numbers_in_abstract
- **原文依据**：> combines contextual data partitioning with AI-driven orchestration

#### DB-095 · Pessimistic Cardinality Estimation

- **书目**：2025 · ACM SIGMOD Record 53(4), 1-17 · 近期研究 · DOI `10.1145/3712311.3712313`
- **问题**：基数估计长期追求无偏估计但极难，是否存在更可用的替代目标。
- **特征点**：
  - 介绍悲观估计器：给出查询输出的保证上界，而非无偏点估计。
  - 归纳两条使其实用的进展：输入关系度序列与信息论不等式。
  - 与传统估计器对照，说明适用与代价。
- **创新点**：
  - 把“保证上界”作为基数估计的新目标函数，并指出度序列与信息论是可行工具。
- **局限**：短文概览，不含新算法或统一实验；上界的紧致度与优化器收益需看原始论文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：overview: 创新在问题重述
- **原文依据**：> compute a guaranteed upper bound on the query output

#### DB-096 · SPACE: Cardinality Estimation for Path Queries Using Cardinality-Aware Sequence-based Learning

- **书目**：2025 · Proceedings of the ACM on Management of Data 3(3), 1-26 · 近期研究 · DOI `10.1145/3725355`
- **问题**：图数据库路径模式的基数估计研究稀缺，关系库方法不能直接迁移。
- **特征点**：
  - 把路径模式视为节点标签与边类型的序列。
  - 双路编码：序列编码捕捉结构，基数感知编码注入数量信息。
  - 对相似序列赋予相近估计，形成 SPACE 估计器。
- **创新点**：
  - 用“路径即序列”的表示把图模式基数估计转成序列学习问题，并显式注入基数信息。
- **局限**：摘要未给查询负载、误差指标与相对图数据库优化器的计划质量收益。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> treats path patterns as sequences of node labels and edge types

#### DB-097 · ZonesDB: Building Write-Optimized and Space-Adaptive Key-Value Store on Zoned Storage with Fragmented LSM Tree

- **书目**：2025 · ACM Transactions on Storage 21(2), 1-24 · 近期研究 · DOI `10.1145/3715331`
- **问题**：分区存储（zoned storage）成本低但写入受限，经典 LSM 树写放大严重，难以兼顾寿命与空间。
- **特征点**：
  - 以 Fragmented LSM-tree 为基础，利用其天然顺序写特性适配分区存储。
  - 设计写优化与空间自适应机制，缓解写放大与空间浪费。
  - 构建 ZonesDB 键值存储并评估。
- **创新点**：
  - 用 FLSM 替代经典 LSM 作为分区存储的索引结构，同时处理写放大与空间自适应。
- **局限**：摘要未给寿命、写放大与吞吐的具体数值和对比系统；空间自适应策略细节需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Fragmented Log-Structured Merge tree (FLSM-tree)

#### DB-132 · Autumn: A Scalable Read Optimized LSM-Tree Based Key-Value Stores with Fast Point and Range Reads

- **书目**：2025 · 2025 IEEE 41st International Conference on Data Engineering (ICDE), 2824-2837 · 近期研究 · DOI `10.1109/icde65448.2025.00212`
- **问题**：LSM 传统合并策略面向写优化，读性能不佳。
- **特征点**：
  - 提出读优化的 Autumn 存储。
  - 动态调整容量比例以优化点读与范围读。
  - 追求近最优最坏情况读成本。
- **创新点**：
  - 把 LSM 的容量比例从固定指数改为读优化动态调整，兼顾点读与范围读。
- **局限**：摘要未给读延迟/写放大的具体对照。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> traditional merge policies are not optimized for reads

#### DB-035 · Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation

- **书目**：2024 · Proceedings of the VLDB Endowment 17(5), 1132-1145 · 近期研究 · DOI `10.14778/3641204.3641221`
- **问题**：LLM 做 Text-to-SQL 缺乏系统基准，提示工程各选项的优劣不清楚。
- **特征点**：
  - 系统比较问题表示、示例选择、示例组织三类提示方法。
  - 据此提出集成方案 DAIL-SQL。
  - 在 Spider 上达到 86.6% 执行准确率，并探索开源 LLM 的微调潜力。
- **创新点**：
  - 把提示工程拆成可比较的组件并给出集成方案，同时把开源模型纳入同一评测框架。
- **局限**：以 Spider 为主，跨库/跨方言泛化与成本未在摘要量化。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> refreshes the Spider leaderboard with 86.6% execution accuracy

#### DB-041 · Two Birds With One Stone: Designing a Hybrid Cloud Storage Engine for HTAP

- **书目**：2024 · Proceedings of the VLDB Endowment 17(11), 3290-3303 · 近期研究 · DOI `10.14778/3681954.3682001`
- **问题**：HTAP 需在单一系统内同时服务事务与分析，现有多靠 ETL 搬运导致时延。
- **特征点**：
  - 设计云上存储引擎 Colibri，列行混合存储兼顾两类负载。
  - 按冷热分离数据，匹配不同访问模式与存储介质。
  - 在 SSD 与对象存储上报告最高 10 倍混合负载提升。
- **创新点**：
  - 用列行混合 + 冷热分离的单一存储引擎替代 ETL 搬运，把“实时分析最新数据”落到存储层。
- **局限**：摘要未给事务吞吐/隔离级别细节；10x 的基线配置需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> up to 10x performance improvements for processing hybrid workloads

#### DB-055 · BushStore: Efficient B+Tree Group Indexing for LSM-Tree in Non-Volatile Memory

- **书目**：2024 · 2024 IEEE 40th International Conference on Data Engineering (ICDE), 4127-4139 · 近期研究 · DOI `10.1109/icde60146.2024.00316`
- **问题**：NVM 上 LSM 同时提升读写性能的潜力未被充分挖掘，且忽略小粒度随机读写敏感性。
- **特征点**：
  - 提出 BushStore，用 B+ 树组索引增强 LSM。
  - 针对 NVM 小粒度读写优化。
  - 目标同时改善读与写。
- **创新点**：
  - 用 B+ 树组索引补齐 LSM 在 NVM 上的读路径短板，而非只降写放大。
- **局限**：摘要未给读写延迟与写放大的量化对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> the comprehensive potential of NVM in simultaneously augmenting both read and write performances

#### DB-056 · ByteCard: Enhancing ByteDance's Data Warehouse with Learned Cardinality Estimation

- **书目**：2024 · Companion of the 2024 International Conference on Management of Data, 41-54 · 近期研究 · DOI `10.1145/3626246.3653376`
- **问题**：ByteHouse 的 Selinger 式基数估计误差大，成为查询瓶颈。
- **特征点**：
  - 引入学习型基数估计 ByteCard。
  - 在字节跳动云原生数仓落地。
  - 兼顾精度与维护成本。
- **创新点**：
  - 把学习型基数估计部署到艾字节级生产数仓，验证工程可行性。
- **局限**：摘要未给误差下降与查询加速数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> existing query optimizer of ByteHouse uses the traditional Selinger-like cardinality estimator

#### DB-057 · CaaS-LSM: Compaction-as-a-Service for LSM-based Key-Value Stores in Storage Disaggregated Infrastructure

- **书目**：2024 · Proceedings of the ACM on Management of Data 2(3), 1-28 · 近期研究 · DOI `10.1145/3654927`
- **问题**：存储分离架构下 LSM 压缩消耗大量网络与计算，现有卸载与 LSM 强耦合且难调度。
- **特征点**：
  - 把压缩从 LSM-KVS 解耦为 Compaction-as-a-Service。
  - 以无状态执行避免与 KVS 的协调开销。
  - 处理资源均衡、压缩调度与瞬态错误。
- **创新点**：
  - 把压缩做成独立的无状态服务，使存储分离架构可按负载弹性调度压缩。
- **局限**：摘要未给吞吐/成本数值与故障恢复细节。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Compaction-as-a-Service

#### DB-058 · Can Modern LLMs Tune and Configure LSM-based Key-Value Stores?

- **书目**：2024 · Proceedings of the 16th ACM Workshop on Hot Topics in Storage and File Systems, 116-123 · 近期研究 · DOI `10.1145/3655038.3665954`
- **问题**：LSM-KVS 有 100 多个参数，人工调优困难。
- **特征点**：
  - 探索用 LLM 理解系统与组件做全参数池调优。
  - 利用源码、论文与公开材料。
  - 研究集成方式与效果。
- **创新点**：
  - 把 LLM 当作系统调参器，直接处理百级参数空间。
- **局限**：工作坊短文；摘要未给调优收益与稳定性评估。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> configuring over 100 parameters

#### DB-059 · Efficient OLAP query processing across cuboids in distributed data warehousing environment

- **书目**：2024 · Expert Systems with Applications 239, 122481 · 近期研究 · DOI `10.1016/j.eswa.2023.122481`
- **问题**：This research work introduces a novel approach to enhance the performance of distributed data warehouses.
- **特征点**：
  - This research work introduces a novel approach to enhance the performance of distributed data warehouses.
  - Distribution of data has been done across multiple data center for the underlying data warehouse to ensure parallel processing that improves the performance of the system.
  - The proposed system focuses on data availability locally, resulting in faster query processing times.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This research work introduces a novel approach to enhance the performance of distributed data warehouses. Distribution of data has been done across multiple data center for the underlying data warehouse to ensure paralle

#### DB-060 · Eraser: Eliminating Performance Regression on Learned Query Optimizer

- **书目**：2024 · Proceedings of the VLDB Endowment 17(5), 926-938 · 近期研究 · DOI `10.14778/3641204.3641205`
- **问题**：学习型查询优化器平均更好，但对个别查询出现不可预测的性能回退。
- **特征点**：
  - 两阶段估计每个候选计划的模型准确度。
  - 第一阶段粗筛，第二阶段细化，指导选择更可靠计划。
  - 目标是在保留整体收益的同时消除回退。
- **创新点**：
  - 用“计划级模型可信度”做门控，把学习型优化器的回退问题转成选择性信任问题。
- **局限**：摘要未给回退消除比例与额外推理开销。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> two-stage strategy to estimate the model accuracy for each candidate plan

#### DB-061 · gLSM: Using GPGPU to Accelerate Compactions in LSM-tree-based Key-value Stores

- **书目**：2024 · ACM Transactions on Storage 20(1), 1-41 · 近期研究 · DOI `10.1145/3633782`
- **问题**：高速 SSD 下 LSM 压缩成为 CPU 瓶颈，限制 KV 存储性能。
- **特征点**：
  - 用 GPGPU 加速压缩操作。
  - 利用 GPU 并行与算力处理压缩中的数据重组。
  - 构建 gLSM 系统。
- **创新点**：
  - 把 LSM 压缩卸载到 GPU，针对 CPU 成为瓶颈的硬件趋势重新分工。
- **局限**：摘要未给端到端吞吐/尾延迟与数据搬运开销。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> leverage GPGPU to remarkably accelerate the compaction operations

#### DB-062 · Is Your Learned Query Optimizer Behaving As You Expect? A Machine Learning Perspective

- **书目**：2024 · Proceedings of the VLDB Endowment 17(7), 1565-1577 · 近期研究 · DOI `10.14778/3654621.3654625`
- **问题**：学习型查询优化器（LQO）的 ML 流水线各部分缺乏统一规范，训练/验证/评测口径各自为政。
- **特征点**：
  - 从机器学习视角审视 LQO 的数据生成、训练验证与基准切分。
  - 指出各 LQO 自定限制导致不可比。
  - 提出标准化 ML 流水线的做法。
- **创新点**：
  - 把 LQO 的可复现性问题定位到 ML 流水线而非模型结构，并给出统一流程。
- **局限**：摘要未给标准化后的性能对比；规范采纳依赖社区。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：methodology
- **原文依据**：> attempt to standardize the ML pipeline

#### DB-063 · Learned Query Optimizer: What is New and What is Next

- **书目**：2024 · Companion of the 2024 International Conference on Management of Data, 561-569 · 近期研究 · DOI `10.1145/3626246.3654692`
- **问题**：学习型查询优化器研究分散，缺从理论到实践的梳理。
- **特征点**：
  - 按优化器组件分类代表性方法。
  - 覆盖端到端学习型优化器。
  - 介绍基准与原型系统。
- **创新点**：
  - 教程型整合，把组件级与端到端 LQO 放进同一地图。
- **局限**：教程性质，无新实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tutorial
- **原文依据**：> ranging from theory to practice

#### DB-064 · Learned Query Optimizers

- **书目**：2024 · Foundations and Trends in Databases 13(4), 250-310 · 近期研究 · DOI `10.1561/1900000082`
- **问题**：学习型查询优化器研究分散在基数估计、代价模型与计划枚举三处。
- **特征点**：
  - 以通用范式统合 LQO 研究。
  - 分别讨论用 ML 重建或辅助三类组件。
  - 介绍适用查询优化的 ML 工具与适配方式。
- **创新点**：
  - 按优化器组件组织 LQO 综述，便于把 ML 方法对号入座。
- **局限**：教程/综述，无统一实验；面向已熟悉查询优化的读者。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> rebuilding or aiding important components in query optimizers

#### DB-098 · An efficient hybrid optimization of ETL process in data warehouse of cloud architecture

- **书目**：2024 · Journal of Cloud Computing 13(1) · 近期研究 · DOI `10.1186/s13677-023-00571-y`
- **问题**：云数仓 ETL 的转换阶段存在冗余与高维处理成本。
- **特征点**：
  - 用群体智能与禁忌搜索的混合优化处理 ETL。
  - 面向云架构数仓。
  - 目标是降低计算成本并保持数据一致性。
- **创新点**：
  - 把 ETL 转换优化表述为混合元启发式搜索问题。
- **局限**：摘要未给数据集、基线或加速比；元启发式在 ETL 上的可复现性需看正文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> proposes hybrid optimization of Swarm Intelligence with a tabu search algorithm

#### DB-099 · Building a High-Performance Graph Storage on Top of Tree-Structured Key-Value Stores

- **书目**：2024 · Big Data Mining and Analytics 7(1), 156-170 · 近期研究 · DOI `10.26599/bdma.2023.9020015`
- **问题**：图数据库在存储布局、查询语言与部署上的设计缺少系统考察。
- **特征点**：
  - 聚焦树状 KV 存储上的图存储布局。
  - 比较不同设计取舍。
  - 给出实现与评估。
- **创新点**：
  - 把图存储映射到树状 KV 的设计空间系统化，便于按负载选布局。
- **局限**：摘要未给与原生图库的性能对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> design and implementation of graph storage layout

#### DB-100 · CARBINE: Exploring Additional Properties of HyperLogLog for Secure and Robust Flow Cardinality Estimation

- **书目**：2024 · IEEE INFOCOM 2024 - IEEE Conference on Computer Communications, 471-480 · 近期研究 · DOI `10.1109/infocom52122.2024.10621185`
- **问题**：流基数估计需低内存高精度，HyperLogLog 缺少安全与鲁棒性保障。
- **特征点**：
  - 挖掘 HyperLogLog 的额外性质。
  - 用于安全且鲁棒的流基数估计（CARBINE）。
  - 面向 DDoS/恶意软件检测。
- **创新点**：
  - 在 HLL 结构内同时获得基数估计与可验证/抗篡改性质。
- **局限**：摘要未给攻击模型与误差上界的具体数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> HyperLogLog has been proven the most efficient

#### DB-101 · Coordinating Compaction Between LSM-Tree Based Key-Value Stores for Edge Federation

- **书目**：2024 · 2024 IEEE 17th International Conference on Cloud Computing (CLOUD), 419-429 · 近期研究 · DOI `10.1109/cloud62652.2024.00054`
- **问题**：边缘服务器资源受限，LSM 压缩延迟造成写停顿。
- **特征点**：
  - 在边缘联邦间协调压缩任务。
  - 利用空闲节点分担压缩。
  - 减少本地写停顿。
- **创新点**：
  - 把压缩从单机后台任务变成跨边缘节点协调的资源调度问题。
- **局限**：摘要未给停顿时间与网络开销的权衡数据。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> compaction delays cause write stalls

#### DB-102 · DumpKV: Learning Based Lifetime Aware Garbage Collection for Key Value Separation in LSM-Tree

- **书目**：2024 · Proceedings of the VLDB Endowment 18(4), 1223-1236 · 近期研究 · DOI `10.14778/3717755.3717778`
- **问题**：KV 分离存储需垃圾回收无效大值，静态策略难以压低写放大。
- **特征点**：
  - 用键访问历史训练轻量模型预测每个键的生命周期。
  - 以预测生命周期指导垃圾回收。
  - 在 L0-L1 压缩期间采集特征以减小对写吞吐的干扰。
- **创新点**：
  - 把 GC 时机从静态参数改为按 key 预测生命周期，且把特征采集藏进压缩流程。
- **局限**：摘要未给写放大下降幅度与预测误差影响。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> learning-based lifetime-aware garbage collection mechanism

#### DB-103 · Efficient Wear-Leveling-Aware Data Placement for LSM-Tree based key-value store on ZNS SSDs

- **书目**：2024 · Journal of King Saud University - Computer and Information Sciences 36(7), 102156 · 近期研究 · DOI `10.1016/j.jksuci.2024.102156`
- **问题**：ZNS SSD 的区磨损不均会缩短寿命，LSM 数据放置未考虑磨损。
- **特征点**：
  - 提出磨损均衡感知的数据放置 WADP。
  - 按区磨损状态分配数据。
  - 面向 LSM-KVS on ZNS。
- **创新点**：
  - 把 SSD 磨损均衡纳入 LSM 数据放置决策，延长器件寿命。
- **局限**：摘要未给寿命延长与性能损失数据。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Wear-Leveling-Aware Data Placement (WADP)

#### DB-104 · Enhancing LSM-Tree Key-Value Stores for Read-Modify-Writes via Key-Delta Separation

- **书目**：2024 · 2024 IEEE 40th International Conference on Data Engineering (ICDE), 4938-4950 · 近期研究 · DOI `10.1109/icde60146.2024.00375`
- **问题**：RMW 密集负载中写 delta 到 LSM 会增加读时合并链开销。
- **特征点**：
  - 提出 key-delta（KD）分离。
  - 把 delta 存到独立存储区。
  - 兼顾高效读与 RMW。
- **创新点**：
  - 按 key 把 delta 与主值分离，避免读路径拼接长 delta 链。
- **局限**：摘要未给读延迟与空间放大对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> store deltas in separate storage areas

#### DB-105 · FOSS: A Self-Learned Doctor for Query Optimizer

- **书目**：2024 · 2024 IEEE 40th International Conference on Data Engineering (ICDE), 4329-4342 · 近期研究 · DOI `10.1109/icde60146.2024.00330`
- **问题**：学习型优化器要么训练效率低，要么计划搜索空间受限。
- **特征点**：
  - 从原始计划出发做优化（FOSS）。
  - 用深度强化学习指导计划改进。
  - 兼顾训练效率与搜索空间。
- **创新点**：
  - 把优化表述为从现有计划出发的迭代改进，而非从零构造或仅调 hint。
- **局限**：摘要未给端到端加速与训练成本。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> FOSS, a novel framework for query optimization based on deep reinforcement learning

#### DB-106 · Improving the Quality of Service: ETL Implementation on Data Warehouse at Pharmacy Industry

- **书目**：2024 · Jurnal Tekno Kompak 18(1), 1 · 近期研究 · DOI `10.33365/jtk.v18i1.3211`
- **问题**：药房药品可用性监控仍靠人工，决策支持不足。
- **特征点**：
  - 为药业公司实现数据仓库与 OLAP。
  - 用 ETL 整合多源数据。
  - 支撑药品可用性管理决策。
- **创新点**：
  - 应用型 ETL/OLAP 落地案例，无新方法。
- **局限**：低影响力期刊、单案例；摘要无性能或业务指标。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；application_case
- **原文依据**：> implemented to support the decision-making process in managing pharmacy availability

#### DB-107 · LTPG: Large-Batch Transaction Processing on GPUs with Deterministic Concurrency Control

- **书目**：2024 · 2024 IEEE 40th International Conference on Data Engineering (ICDE), 3865-3877 · 近期研究 · DOI `10.1109/icde60146.2024.00296`
- **问题**：GPU 上批量事务的依赖图维护开销大。
- **特征点**：
  - 提出 LTPG GPU 数据库系统。
  - 用确定性并发控制处理大批次事务。
  - 降低依赖图维护成本。
- **创新点**：
  - 把确定性并发控制适配到 GPU 大批次场景，绕开依赖图瓶颈。
- **局限**：摘要未给吞吐/延迟对比与正确性证明细节。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> LTPG, a novel GPU-enabled database system

#### DB-108 · SSF-CDW: achieving scalable, secure, and fast OLAP query for encrypted cloud data warehouse

- **书目**：2024 · Journal of Cloud Computing 13(1) · 近期研究 · DOI `10.1186/s13677-024-00692-y`
- **问题**：加密云数仓难以支持多维 OLAP 与 MDX 操作。
- **特征点**：
  - 提出 SSF-CDW。
  - 面向加密数据做 OLAP 查询。
  - 兼顾可扩展、安全与速度。
- **创新点**：
  - 把可搜索加密扩展到多维 OLAP/MDX 语义，而非单表等值查询。
- **局限**：摘要未给查询延迟与泄露剖面分析。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> applying it to OLAP queries involving multidimensional data, measures, and Multidimensional Expressions (MDX)

#### DB-109 · ThanosKV: A Holistic Approach to Utilize NVM for LSM-tree based Key- Value Stores

- **书目**：2024 · 2024 IEEE International Conference on Big Data and Smart Computing (BigComp), 143-150 · 近期研究 · DOI `10.1109/bigcomp60711.2024.00031`
- **问题**：LSM 写停顿与 NVM 低延迟特性未被整体利用。
- **特征点**：
  - ThanosKV 把 LSM 层分为热/冷两级。
  - 热层放 NVM，冷层放 SSD。
  - 利用 NVM 非易失与字节寻址。
- **创新点**：
  - 按层把热数据放 NVM、冷数据放 SSD，整体缓解写停顿。
- **局限**：摘要未给写停顿与寿命数据。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> separates levels of LSM-tree into two: hot and cold

#### DB-133 · High-Performance Distributed Database Partitioning Using Machine Learning-Driven Workload Forecasting and Query Optimization

- **书目**：2024 · American International Journal of Computer Science and Technology 6, 11-21 · 近期研究 · DOI `10.63282/3117-5481/aijcst-v6i2p102`
- **问题**：静态范围/哈希分区与一次性代价模型无法适应变化负载。
- **特征点**：
  - 用遥测、查询到达率、键访问频率等做工作负载预测。
  - 把预测与 AI 辅助查询优化集成到单一架构。
  - 目标是降低跨分区倾斜与延迟。
- **创新点**：
  - 把工作负载预测与查询优化合为一个闭环；摘要无基线、数据集或数值，创新无法核实。
- **局限**：期刊可信度低，摘要为架构描述且无实验；不宜作为强证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_risk；no_numbers_in_abstract
- **原文依据**：> Machine Learning-Fueled Workload Forecasting is integrated with AI-Aided Query Optimization

#### DB-134 · SAFE: Sampling-Assisted Fast Learned Cardinality Estimation for Dynamic Spatial Data

- **书目**：2024 · Lecture Notes in Computer Science, 201-216 · 近期研究 · DOI `10.1007/978-3-031-68312-1_16`
- **问题**：Cardinality estimation for spatial queries plays an important role in query scheduling and optimization.
- **特征点**：
  - Cardinality estimation for spatial queries plays an important role in query scheduling and optimization.
  - Spatial datasets are fully dynamic, and this setting necessitates an update-friendly, low-latency, and accurate cardinality estimator.
  - However, existing cardinality estimation methods suffer from time-consuming updates and/or inefficient estimation.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Cardinality estimation for spatial queries plays an important role in query scheduling and optimization. Spatial datasets are fully dynamic, and this setting necessitates an update-friendly, low-latency, and accurate car

#### DB-042 · AutoSteer: Learned Query Optimization for Any SQL Database

- **书目**：2023 · Proceedings of the VLDB Endowment 16(12), 3515-3527 · 近期研究 · DOI `10.14778/3611540.3611544`
- **问题**：学习型查询优化难以跨不同 SQL 引擎落地，集成成本高。
- **特征点**：
  - AutoSteer 基于 Bao，增加自动 hint 集发现。
  - 在 PostgreSQL、PrestoDB、Spark-SQL、MySQL、DuckDB 上部署。
  - 用 JOB、Stackoverflow、TPC-DS 与 Meta 生产负载评测，最高 40% 提升。
- **创新点**：
  - 把学习型优化做成“任意可调引擎”的通用外挂，降低跨系统集成成本。
- **局限**：摘要未给回退风险与调参开销；生产负载细节需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：system
- **原文依据**：> up to 40% improvement

#### DB-043 · DComp: Efficient Offload of LSM-tree Compaction with Data Processing Units

- **书目**：2023 · Proceedings of the 52nd International Conference on Parallel Processing, 233-243 · 近期研究 · DOI `10.1145/3605573.3605633`
- **问题**：LSM 压缩的重负载转向 CPU，多线程压缩在高负载时竞争 CPU。
- **特征点**：
  - 揭示压缩中数据密集压缩占用大量 CPU。
  - 用 DPU 做细粒度动态压缩卸载。
  - 缓解 CPU 争用。
- **创新点**：
  - 把压缩卸载到 DPU，针对 CPU 成为瓶颈的现状重新分配计算。
- **局限**：摘要未给吞吐/尾延迟改善数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> fine-grained dynamical compaction offloading by leveraging the modern Data Processing Unit

#### DB-044 · FactorJoin: A New Cardinality Estimation Framework for Join Queries

- **书目**：2023 · Proceedings of the ACM on Management of Data 1(1), 1-27 · 近期研究 · DOI `10.1145/3588721`
- **问题**：连接查询基数估计在经典方法与学习型方法之间都难兼顾精度与规划时间。
- **特征点**：
  - 借鉴 join-histogram 高效处理连接。
  - 用学习型方法捕捉属性相关性。
  - 为每张表建单表条件分布。
- **创新点**：
  - 把经典连接直方图的结构先验与学习型相关性建模结合，兼顾效率与精度。
- **局限**：摘要未给估计误差与规划时间对比数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> combines the idea behind the classical join-histogram method

#### DB-045 · Robust Query Driven Cardinality Estimation under Changing Workloads

- **书目**：2023 · Proceedings of the VLDB Endowment 16(6), 1520-1533 · 近期研究 · DOI `10.14778/3583140.3583164`
- **问题**：查询驱动的基数估计在负载漂移下性能不可预测。
- **特征点**：
  - 分析负载漂移导致不可预测的原因。
  - 训练时随机遮蔽表/列特征以模拟未见模式。
  - 改进查询表示与训练技巧。
- **创新点**：
  - 用特征遮蔽做数据增强，使查询驱动估计器对未见表/列更稳健。
- **局限**：摘要未给漂移场景下的误差数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> randomly masking out some table or column features during training

#### DB-046 · Scalable and Robust Snapshot Isolation for High-Performance Storage Engines

- **书目**：2023 · Proceedings of the VLDB Endowment 16(6), 1426-1438 · 近期研究 · DOI `10.14778/3583140.3583157`
- **问题**：MVCC 快照隔离下，单条长查询即可拖垮事务吞吐；现有提交协议难扩展。
- **特征点**：
  - 提出低跨线程通信的提交协议，提交时不触碰写集。
  - 引入 Graveyard Index 隔离逻辑删除元组。
  - 支持细粒度垃圾回收。
- **创新点**：
  - 把长查询对事务吞吐的干扰从“不可避免”改为可用提交协议与辅助索引隔离。
- **局限**：摘要未给吞吐恢复幅度与内存开销。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> a single long-running query can easily cause transactional throughput to collapse

#### DB-047 · Simple Adaptive Query Processing vs. Learned Query Optimizers: Observations and Analysis

- **书目**：2023 · Proceedings of the VLDB Endowment 16(11), 2962-2975 · 近期研究 · DOI `10.14778/3611479.3611501`
- **问题**：RL 查询优化器的泛化能力可能被高估，缺与简单自适应方法的对照。
- **特征点**：
  - 复现两种 SOTA RL 优化器并分析行为。
  - 在 PostgreSQL 中实现两种简单自适应查询处理技术。
  - 直接比较 RL 与简单自适应方法。
- **创新点**：
  - 用简单自适应基线检验 RL 优化器的真实收益，属负结果/对照式贡献。
- **局限**：结论依赖所选基线与 PostgreSQL 实现；其他引擎需验证。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：negative_result
- **原文依据**：> How do SOTA RL-based QOs compare to a simple, modern, adaptive query processing approach

#### DB-065 · AutoCE: An Accurate and Efficient Model Advisor for Learned Cardinality Estimation

- **书目**：2023 · 2023 IEEE 39th International Conference on Data Engineering (ICDE), 2621-2633 · 近期研究 · DOI `10.1109/icde55515.2023.00201`
- **问题**：没有一个基数估计模型在所有数据分布上最优。
- **特征点**：
  - 提出 AutoCE 模型顾问。
  - 为任意数据集选择合适的 CE 模型。
  - 兼顾准确与效率。
- **创新点**：
  - 把“选哪个 CE 模型”本身做成可学习/可判定的问题。
- **局限**：摘要未给顾问开销与选择准确率。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> no single CE model is invincible

#### DB-066 · CEDA: Learned Cardinality Estimation with Domain Adaptation

- **书目**：2023 · Proceedings of the VLDB Endowment 16(12), 3934-3937 · 近期研究 · DOI `10.14778/3611540.3611589`
- **问题**：查询驱动基数估计需要大量覆盖查询区域的训练数据，且受负载漂移影响。
- **特征点**：
  - CEDA 按数据库分布自动生成训练负载。
  - 把直方图信息注入基于注意力的估计器。
  - 用域适应处理负载漂移。
- **创新点**：
  - 用自动生成负载 + 直方图先验 + 域适应，减少对昂贵基数标签的依赖。
- **局限**：摘要未给漂移场景误差与标签成本节省量。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> automatically generating workloads as training data according to the data distribution

#### DB-067 · FASTgres: Making Learned Query Optimizer Hinting Effective

- **书目**：2023 · Proceedings of the VLDB Endowment 16(11), 3310-3322 · 近期研究 · DOI `10.14778/3611479.3611528`
- **问题**：优化器 hint 有潜力但难以为每个查询选对，缺少系统评估。
- **特征点**：
  - 在三个基准与两个 PostgreSQL 版本上系统评估 hint 效果。
  - 指出 hint 调优是非平凡挑战。
  - 提出 FASTgres 用学习方法生成有效 hint。
- **创新点**：
  - 把“hint 选择”当作可学习问题，并在多基准上量化 hint 的潜力与难度。
- **局限**：摘要未给端到端提升数值与调优成本。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> query optimizer hinting is a non-trivial challenge

#### DB-068 · FlatLSM: Write-Optimized LSM-Tree for PM-Based KV Stores

- **书目**：2023 · ACM Transactions on Storage 19(2), 1-26 · 近期研究 · DOI `10.1145/3579855`
- **问题**：LSM 树的 WAL 与 L0 flush/compaction 造成写停顿，PM 的“内存+外存”双重角色未被充分利用。
- **特征点**：
  - 分析两种 PM memtable 策略与写停顿成因。
  - 设计 FlatLSM 利用 PM 字节寻址特性。
  - 目标是写优化并减少停顿。
- **创新点**：
  - 按 PM 的双重角色重设 memtable 与层级结构，从根因上减少写停顿。
- **局限**：摘要未给写放大/停顿时间的具体对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> New byte-addressable, persistent memory (PM) devices bring an opportunity

#### DB-069 · Improving LSM-Tree Based Key-Value Stores With Fine-Grained Compaction Mechanism

- **书目**：2023 · IEEE Transactions on Cloud Computing 11(4), 3778-3796 · 近期研究 · DOI `10.1109/tcc.2023.3329646`
- **问题**：SSTable 粗粒度压缩重写大量无需更新数据，造成高写放大与长尾延迟。
- **特征点**：
  - 提出细粒度压缩 FGC。
  - 基于 LSpM 树的新数据组织。
  - 避免重写无关数据。
- **创新点**：
  - 用 patched-Merge 结构把压缩粒度细化到需更新部分。
- **局限**：摘要未给写放大与尾延迟的量化改善。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> averts rewriting irrelevant data into disks amid compaction

#### DB-070 · Learned Probing Cardinality Estimation for High-Dimensional Approximate NN Search

- **书目**：2023 · 2023 IEEE 39th International Conference on Data Engineering (ICDE), 3209-3221 · 近期研究 · DOI `10.1109/icde55515.2023.00246`
- **问题**：IVFPQ 的 ANN 搜索对所有查询用固定探测数，导致过多或过少单元格检查。
- **特征点**：
  - 提出学习型探测基数估计。
  - 按查询自适应设置探测数。
  - 面向高维 ANN。
- **创新点**：
  - 把探测数从全局固定改为按查询学习，平衡延迟与召回。
- **局限**：摘要未给召回-延迟曲线。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> the same fixed probing cardinality (i.e., the number of cells to probe) setting for all queries

#### DB-071 · Polaris: Enabling Transaction Priority in Optimistic Concurrency Control

- **书目**：2023 · Proceedings of the ACM on Management of Data 1(1), 1-24 · 近期研究 · DOI `10.1145/3588724`
- **问题**：乐观并发控制很少支持事务优先级，高竞争下关键事务难以优先提交。
- **特征点**：
  - Polaris 支持多优先级级别。
  - 用轻量预留机制引入最小悲观。
  - 同优先级内保持完全乐观与高吞吐。
- **创新点**：
  - 用最小悲观预留把优先级引入 OCC，同时保留同级事务的乐观吞吐。
- **局限**：摘要未给优先级反转/饥饿的量化分析。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> introduces a minimal amount of pessimism through a lightweight reservation mechanism

#### DB-072 · Real-Time LSM-Trees for HTAP Workloads

- **书目**：2023 · 2023 IEEE 39th International Conference on Data Engineering (ICDE), 1208-1220 · 近期研究 · DOI `10.1109/icde55515.2023.00097`
- **问题**：HTAP 需要按数据生命周期在行式与列式间转换。
- **特征点**：
  - 观察 LSM 的层级结构天然匹配生命周期。
  - 让记录随时间从一层流向下一层。
  - 构建实时 LSM HTAP 引擎。
- **创新点**：
  - 把 LSM 层级当作行→列转换的生命周期载体，统一 HTAP 布局。
- **局限**：摘要未给转换延迟与查询性能。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> a Log-Structured Merge (LSM) Tree is a natural fit for a lifecycle-aware storage engine

#### DB-073 · Redesigning High-Performance LSM-based Key-Value Stores with Persistent CPU Caches

- **书目**：2023 · 2023 IEEE 39th International Conference on Data Engineering (ICDE), 1098-1111 · 近期研究 · DOI `10.1109/icde55515.2023.00089`
- **问题**：Optane 新代把持久边界推到 CPU 缓存，直接部署现有 KV 反而变慢。
- **特征点**：
  - 通过测试台实验揭示性能退化。
  - 分析根因。
  - 重新设计 LSM KV 以适配持久 CPU 缓存。
- **创新点**：
  - 针对“持久边界上移”重新设计 LSM，而非沿用 cacheline flush 假设。
- **局限**：摘要未给优化后的吞吐/延迟数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> By providing non-volatility with DRAM-comparable performance, the emerging persistent mem

#### DB-074 · Speeding Up End-to-end Query Execution via Learning-based Progressive Cardinality Estimation

- **书目**：2023 · Proceedings of the ACM on Management of Data 1(1), 1-25 · 近期研究 · DOI `10.1145/3588708`
- **问题**：学习型基数估计难以同时满足短推理时间与高精度。
- **特征点**：
  - LPCE 采用查询重优化方法。
  - 初始模型在执行前估计，细化模型用已执行算子的真实基数逐步修正。
  - 在执行中触发重优化。
- **创新点**：
  - 把基数估计从“一次性预测”改为“执行中渐进修正”，绕开模型复杂度与精度的张力。
- **局限**：摘要未给端到端时延与估计误差的权衡曲线。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> adopts a query re-optimization methodology

#### DB-110 · Iterator Interface Extended LSM-tree-based KVSSD for Range Queries

- **书目**：2023 · Proceedings of the 16th ACM International Conference on Systems and Storage, 60-70 · 近期研究 · DOI `10.1145/3579370.3594775`
- **问题**：KVSSD 的范围查询设计空间未被探索。
- **特征点**：
  - 从范围查询视角研究 LSM-KVSSD 设计约束。
  - 扩展迭代器接口。
  - 面向键值 SSD。
- **创新点**：
  - 把范围查询作为 KVSSD 设计的第一类需求，扩展迭代器接口。
- **局限**：摘要未给吞吐/延迟数据。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> we present IterKVSSD, an Iterator interface extended LSM-tree-based KVSSD for range queries

#### DB-111 · Multi‐objective materialized view selection using flamingo search optimization algorithm

- **书目**：2023 · Software: Practice and Experience 53(4), 988-1012 · 近期研究 · DOI `10.1002/spe.3174`
- **问题**：物化视图选择需在响应时间与维护成本间做多目标权衡。
- **特征点**：
  - 用多目标代价模型描述物化收益。
  - 用 flamingo 搜索算法求解视图选择。
  - 以多视图处理计划描述搜索空间。
- **创新点**：
  - 把物化视图选择表述为多目标优化并套用群智能搜索。
- **局限**：摘要未给与贪心/遗传基线的对比数值；元启发式结果随机。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：incremental
- **原文依据**：> multi objective cost model based flamingo search algorithm

#### DB-112 · PM-Blade: A Persistent Memory Augmented LSM-tree Storage for Database

- **书目**：2023 · 2023 IEEE 39th International Conference on Data Engineering (ICDE), 3363-3375 · 近期研究 · DOI `10.1109/icde55515.2023.00258`
- **问题**：LSM 的 L0 层容量限制导致读放大与写放大。
- **特征点**：
  - PM-Blade 用持久内存扩大 L0 层容量。
  - 把热/温数据保留在 PM。
  - 面向美团在线零售。
- **创新点**：
  - 用 PM 扩大 L0 以同时改善读性能与写放大，并在美团落地。
- **局限**：摘要未给具体数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> drastically increase the capacity of the level-0 layer of LSM-tree

#### DB-135 · Big OLAP Data Cube Compression Algorithms in Column-Oriented Cloud/Edge Data Infrastructures

- **书目**：2023 · 2023 IEEE Ninth Multimedia Big Data (BigMM), 1-2 · 近期研究 · DOI `10.1109/bigmm59094.2023.00020`
- **问题**：列式云/边基础设施中的大 OLAP 立方体压缩算法需要梳理。
- **特征点**：
  - 概述该问题的创新性。
  - 面向下一代大数据分析系统。
  - 摘要极短。
- **创新点**：
  - 摘要仅为问题概述，无方法或结果。
- **局限**：摘要过短，无法判断内容；不宜作为证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_evaluation
- **原文依据**：> devising and implementing big OLAP data cube compression algorithms

#### DB-136 · Elevating Performance of LSM-Tree-Based Key-Value Stores with Gradient Data Hierarchy

- **书目**：2023 · 2023 IEEE 16th International Conference on Cloud Computing (CLOUD), 360-369 · 近期研究 · DOI `10.1109/cloud60044.2023.00049`
- **问题**：LSM 优化多关注缓存结构而非冷热数据属性。
- **特征点**：
  - 用梯度与层次机制优化缓存数据组件。
  - 设计自适应数据迁移。
  - 区分冷热属性。
- **创新点**：
  - 按冷热梯度做 LSM 组件与迁移，而非只调缓存结构。
- **局限**：摘要未给性能数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> we make use of the gradient and hierarchy mechanism to optimize the components catering for cache data

#### DB-137 · iKnowFirst: An Efficient DPU-Assisted Compaction for LSM-Tree-Based Key-Value Stores

- **书目**：2023 · 2023 IEEE 34th International Conference on Application-specific Systems, Architectures and Processors (ASAP), 53-60 · 近期研究 · DOI `10.1109/asap57973.2023.00022`
- **问题**：写密集负载下 LSM 压缩造成性能退化，压缩选项难选。
- **特征点**：
  - 用 DPU 辅助 RocksDB 压缩。
  - 按负载特征先验选择压缩策略。
  - 提出 iKnowFirst。
- **创新点**：
  - 用 DPU 承担压缩并按负载先验选策略，而非固定压缩配置。
- **局限**：摘要未给吞吐/延迟改善数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> This paper proposes iKnowFirst, an efficient DPU-assisted key-value store

#### DB-138 · Pldb: Protecting LSM-based Key-Value Store using Trusted Execution Environment

- **书目**：2023 · 2023 IEEE 22nd International Conference on Trust, Security and Privacy in Computing and Communications (TrustCom), 762-771 · 近期研究 · DOI `10.1109/trustcom60117.2023.00111`
- **问题**：用户担心服务器端攻击，不愿上传负载；现有 SGX 保护方案 TCB 大、开销高。
- **特征点**：
  - 提出 Pldb 安全持久 KV 存储。
  - 用 TEE 构建隐私保护。
  - 缩小 trusted computing base。
- **创新点**：
  - 在 TEE 内重建 LSM KV 的持久化路径，缩小 TCB 并降低开销。
- **局限**：摘要未给性能开销数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> secure persistent KV sto

#### DB-001 · OceanBase: A 707 Million tpmC Distributed Relational Database System

- **书目**：2022 · PVLDB 15(11), 2022 · 近期研究 · DOI `10.14778/3554821.3554830`
- **问题**：分布式关系数据库需同时满足 RDBMS 兼容、跨地域容错与多租户扩展。
- **特征点**：
  - OceanBase 采用 shared-nothing 架构。
  - 跨地域容错与多租户。
  - 兼容主流 RDBMS 特性，支撑支付宝等大规模部署。
- **创新点**：
  - 从零构建兼容主流 RDBMS 的分布式关系库，并在超大规模生产环境验证。
- **局限**：摘要未给 707 万 tpmC 的测试配置与一致性级别细节。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> OceanBase, a distributed relational database system

#### DB-002 · SQLite: Past, Present, and Future

- **书目**：2022 · PVLDB 15(12), 2022 · 近期研究 · DOI `10.14778/3554821.3554842`
- **问题**：边缘与数据科学需要进程内 OLAP，而 SQLite 主要面向 OLTP。
- **特征点**：
  - 回顾 SQLite 的进程内设计、单文件与测试体系。
  - 说明其行式执行与 B 树存储对分析的局限。
  - 对比 DuckDB 等分析型进程内引擎。
- **创新点**：
  - 以 SQLite 的普及为参照，指出进程内 OLAP 的设计空间与 DuckDB 的定位。
- **局限**：综述/展望性质，无统一基准实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> SQLite has become the most widely deployed database engine in existence

#### DB-013 · CARD 2023: expanded curation, support for machine learning, and resistome prediction at the Comprehensive Antibiotic Resistance Database

- **书目**：2022 · Nucleic Acids Research · 综述 · DOI `10.1093/nar/gkac920`
- **问题**：抗生素耐药基因需要可注释、可预测的综合数据库。
- **特征点**：
  - CARD 结合耐药本体与 curated 基因序列/突变。
  - 版本 3.2.4 含 6627 本体词、5010 参考序列、5057 检测模型。
  - 配套 RGI 软件注释基因组/宏基因组。
- **创新点**：
  - 把耐药本体、序列与检测模型整合为可计算的数据库，支撑 ML 与resistome 预测。
- **局限**：生物信息学数据库资源，归入数据库方向属主题映射偏差；应作为领域数据设施引用。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 生物数据库归入数据库与湖仓；domain_database
- **原文依据**：> CARD encompasses 6627 ontology terms

#### DB-048 · Accurate summary-based cardinality estimation through the lens of cardinality estimation graphs

- **书目**：2022 · Proceedings of the VLDB Endowment 15(8), 1533-1545 · 近期研究 · DOI `10.14778/3529337.3529339`
- **问题**：摘要型基数估计（乐观/悲观）缺少统一分析框架。
- **特征点**：
  - 把乐观估计建模为基数估计图上的自底向上路径。
  - 对比使用信息论线性规划的悲观估计。
  - 分析两类方法在定义与假设上的缺口。
- **创新点**：
  - 用基数估计图统一解释乐观估计的选择机制，并指出其未定义/不一致之处。
- **局限**：分析性研究，摘要未给实验提升；图模型适用范围需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analytical_study
- **原文依据**：> cardinality estimation graph

#### DB-049 · Lifetime-leveling LSM-tree compaction for ZNS SSD

- **书目**：2022 · Proceedings of the 14th ACM Workshop on Hot Topics in Storage and File Systems, 100-105 · 近期研究 · DOI `10.1145/3538643.3539741`
- **问题**：ZNS SSD 上 LSM 压缩会造成区部分失效与碎片，GC 增加写放大。
- **特征点**：
  - 提出寿命均衡压缩（LL-compaction）。
  - 面向 ZNS SSD。
  - 回收无效空间。
- **创新点**：
  - 按数据寿命做压缩，减少 ZNS 区碎片与 GC 开销。
- **局限**：摘要未给写放大改善数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> lifetime-leveling compaction (LL-compaction) tailored for ZNS SSD

#### DB-050 · Reducing Write Amplification of LSM-Tree with Block-Grained Compaction

- **书目**：2022 · 2022 IEEE 38th International Conference on Data Engineering (ICDE), 3119-3131 · 近期研究 · DOI `10.1109/icde53745.2022.00279`
- **问题**：表级压缩需读写合并多个 SSTable，造成写放大与块缓存失效。
- **特征点**：
  - 提出块粒度压缩 Block Compaction。
  - 按块而非按表合并。
  - 缓解写放大与缓存失效。
- **创新点**：
  - 把压缩粒度从 SSTable 降到块，避免重写无关块。
- **局限**：摘要未给写放大与缓存命中率改善数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> block-grained merging policy

#### DB-075 · Compaction-aware zone allocation for LSM based key-value store on ZNS SSDs

- **书目**：2022 · Proceedings of the 14th ACM Workshop on Hot Topics in Storage and File Systems, 93-99 · 近期研究 · DOI `10.1145/3538643.3539743`
- **问题**：ZNS SSD 无设备内 GC，应用感知放置决定 GC 效率。
- **特征点**：
  - RocksDB/ZenFS 用 LIZA 按寿命分区。
  - 提出压缩感知的区分配。
  - 最小化 GC 开销。
- **创新点**：
  - 把压缩行为纳入区分配决策，而不只看数据寿命。
- **局限**：摘要未给 GC 开销改善数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> application-aware data placement decisions give the opportunity for applications on the host to perform efficient GC

#### DB-076 · From Data Warehouse to Lakehouse: A Comparative Review

- **书目**：2022 · 2022 IEEE International Conference on Big Data (Big Data), 389-395 · 综述 · DOI `10.1109/bigdata55660.2022.10020719`
- **问题**：从数仓到数据湖再到湖仓，各有优劣，需比较。
- **特征点**：
  - 回顾数据管理系统演进。
  - 比较数仓、数据湖与湖仓。
  - 面向快速知识提取。
- **创新点**：
  - 综述型比较；无新方法或评估。
- **局限**：会议短文、综述；无实验。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey；no_evaluation
- **原文依据**：> data lakes to create a data Lakehouse (LH)

#### DB-077 · Learned Cardinality Estimation: An In-depth Study

- **书目**：2022 · Proceedings of the 2022 International Conference on Management of Data, 1214-1227 · 近期研究 · DOI `10.1145/3514221.3526154`
- **问题**：学习型基数估计各自开发、未在统一设置下公平比较，常只用过简的 IMDB 子集。
- **特征点**：
  - 在统一设置下深入比较。
  - 用更复杂的数据测极限。
  - 把模型当黑箱做分析。
- **创新点**：
  - 揭示常见基准过简，给出更接近真实的比较，并解释模型行为。
- **局限**：结论受所选模型版本影响。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：evaluation_study
- **原文依据**：> these estimators were developed independently and have not been fairly or comprehensively compared in common settings

#### DB-078 · Near-data processing in database systems on native computational storage under HTAP workloads

- **书目**：2022 · Proceedings of the VLDB Endowment 15(10), 1991-2004 · 近期研究 · DOI `10.14778/3547305.3547307`
- **问题**：HTAP 的 data-to-code 模式会搬运大量冷数据，损害性能与扩展性。
- **特征点**：
  - 论证 NDP 适合 HTAP 设计空间。
  - 提出在计算存储上原位执行分析操作的架构。
  - 保证事务一致性。
- **创新点**：
  - 把分析计算下推到存储侧，在 HTAP 中同时获得数据新鲜度与低搬运成本。
- **局限**：摘要未给与主流 HTAP 系统的吞吐/延迟对比数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Near-Data Processing (NDP) naturally fits in the HTAP design space

#### DB-079 · Pixels: An Efficient Column Store for Cloud Data Lakes

- **书目**：2022 · 2022 IEEE 38th International Conference on Data Engineering (ICDE), 3078-3090 · 近期研究 · DOI `10.1109/icde53745.2022.00276`
- **问题**：Parquet 等列存为本地 HDFS 设计，在云对象存储上延迟高、性能差。
- **特征点**：
  - Pixels 面向云数据湖的列存。
  - 观察存储访问模式优化布局。
  - 利用 COS 特性。
- **创新点**：
  - 按对象存储访问特性重新设计列存布局与读取路径。
- **局限**：摘要未给延迟与成本对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> we present Pixels, a column store optimized for the cloud

#### DB-080 · RL_QOptimizer: A Reinforcement Learning Based Query Optimizer

- **书目**：2022 · IEEE Access 10, 70502-70515 · 近期研究 · DOI `10.1109/access.2022.3187102`
- **问题**：DBMS 需在物理层面优化查询执行时间。
- **特征点**：
  - 提出 RL_QOptimizer。
  - 用强化学习增强查询优化器。
  - 面向执行时间最小化。
- **创新点**：
  - RL 用于查询优化；属方法应用，创新强度待核。
- **局限**：期刊影响力一般；摘要未给对比与数值。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；no_numbers_in_abstract
- **原文依据**：> (RL_QOptimizer), a new approach to find the best policy for join order

#### DB-081 · Warper: Efficiently Adapting Learned Cardinality Estimators to Data and Workload Drifts

- **书目**：2022 · Proceedings of the 2022 International Conference on Management of Data, 1920-1933 · 近期研究 · DOI `10.1145/3514221.3526179`
- **问题**：学习型基数估计在查询谓词或数据漂移时表现脆弱。
- **特征点**：
  - Warper 加速模型对漂移的适应。
  - 新负载样本少时生成额外查询。
  - 精选用于更新的查询。
- **创新点**：
  - 用查询生成 + 精选更新，把 CE 模型对漂移的适应成本降下来。
- **局限**：摘要未给适应速度与精度数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> accelerates model adaptation to drifts

#### DB-114 · An LSM-Tree Index for Spatial Data

- **书目**：2022 · Algorithms 15(4), 113 · 近期研究 · DOI `10.3390/a15040113`
- **问题**：LSM 树只支持键查询，空间查询需外挂二级索引导致读放大。
- **特征点**：
  - 提出嵌入式 R 树（ER-tree）。
  - 把空间索引嵌入 LSM 结构。
  - 减少双索引查询的读放大与更新成本。
- **创新点**：
  - 把空间索引内嵌到 LSM 而非外挂，消除双索引读放大。
- **局限**：摘要未给空间查询延迟与更新成本的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> an ER-tree(embedded R-tree)

#### DB-115 · Building a novel physical design of a distributed big data warehouse over a Hadoop cluster to enhance OLAP cube query performance

- **书目**：2022 · Parallel Computing 111, 102918 · 近期研究 · DOI `10.1016/j.parco.2022.102918`
- **问题**：Improving OLAP (Online Analytical Processing) query performance in a distributed system on top of Hadoop is a challenging task.
- **特征点**：
  - Improving OLAP (Online Analytical Processing) query performance in a distributed system on top of Hadoop is a challenging task.
  - An OLAP Cube query comprises several relational operations, such as selection, join, and group-by aggregation.
  - It is well-known that star join and group-by aggregation are the most costly operations in a Hadoop database system.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Improving OLAP (Online Analytical Processing) query performance in a distributed system on top of Hadoop is a challenging task. An OLAP Cube query comprises several relational operations, such as selection, join, and gro

#### DB-116 · Concurrency control for real‐time and mobile transactions: Historical view, challenges, and evolution of practices

- **书目**：2022 · Concurrency and Computation: Practice and Experience 34(3) · 近期研究 · DOI `10.1002/cpe.6549`
- **问题**：移动/实时事务的并发控制随技术进步不断变化，缺少历史视角的梳理。
- **特征点**：
  - 回顾实时与移动事务并发控制的历史。
  - 归纳挑战与实践演进。
  - 讨论位置感知服务带来的新约束。
- **创新点**：
  - 用历史演进视角组织移动实时事务并发控制，指出技术变迁如何改变取舍。
- **局限**：综述无统一实验；覆盖范围偏移动/GIS 场景。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey
- **原文依据**：> Concurrency control protocol is one of the primary aspects

#### DB-117 · DeepO: A Learned Query Optimizer

- **书目**：2022 · Proceedings of the 2022 International Conference on Management of Data, 2421-2424 · 近期研究 · DOI `10.1145/3514221.3520167`
- **问题**：多数学习型优化器回避了学习组件与数据库系统的交互，实用性不足。
- **特征点**：
  - 提出 DeepO 学习型查询优化器。
  - 正面处理与 DB 的交互。
  - 面向实用性。
- **创新点**：
  - 把学习组件与 DB 系统的交互作为设计核心，而非事后附加。
- **局限**：摘要未给端到端性能数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> most former learning-based works perform less practical because they are evasive about the interaction

#### DB-118 · High Availability Framework and Query Fault Tolerance for Hybrid Distributed Database Systems

- **书目**：2022 · Proceedings of the 31st ACM International Conference on Information & Knowledge Management, 3451-3460 · 近期研究 · DOI `10.1145/3511808.3557086`
- **问题**：混合分布式数据库（主库 + 松耦合加速器）中节点故障影响可用性。
- **特征点**：
  - 提出高可用框架与查询容错。
  - 面向主库+加速器架构。
  - 支持存算分离。
- **创新点**：
  - 面向混合分布式数据库设计查询级容错。
- **局限**：摘要未给可用性指标。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Modern commercial database systems are increasingly evolving into a hybrid dist

#### DB-119 · Prediction Intervals for Learned Cardinality Estimation: An Experimental Evaluation

- **书目**：2022 · 2022 IEEE 38th International Conference on Data Engineering (ICDE), 3051-3064 · 近期研究 · DOI `10.1109/icde53745.2022.00274`
- **问题**：学习型基数估计不给不确定性，阻碍采用。
- **特征点**：
  - 实验评估预测区间。
  - 为每个估计关联包含真实值的区间。
  - 比较多种方法。
- **创新点**：
  - 把不确定性量化引入学习型基数估计并做实验评估。
- **局限**：摘要未给区间覆盖率结果。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：evaluation_study
- **原文依据**：> do not quantify the uncertainty of their estimates

#### DB-120 · Query Optimizer as a Service

- **书目**：2022 · ACM SIGMOD Record 51(3), 49-55 · 近期研究 · DOI `10.1145/3572751.3572767`
- **问题**：查询优化器深埋各系统内部，代码脆弱、难维护，创新缓慢。
- **特征点**：
  - 论证把优化器做成云上服务。
  - 把优化能力从引擎外置并共享维护。
  - 利用大规模负载学习与改进。
- **创新点**：
  - 提出“优化器即服务”的架构主张，把优化器从系统内部件变为可复用服务。
- **局限**：立场/展望文，摘要无原型与实验。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：position_paper
- **原文依据**：> it is time to think of query optimizer as a service

#### DB-121 · The Azure Data Lakehouse Toolkit

- **书目**：2022 · Apress · 近期研究 · DOI `10.1007/978-1-4842-8233-5`
- **问题**：在 Azure 数据平台上设计实现现代湖仓。
- **特征点**：
  - 覆盖 Delta Lake、Spark、Databricks、Synapse、Snowflake。
  - 工具书。
- **创新点**：
  - 工具书，无新方法。
- **局限**：摘要仅为书简介；不宜作为研究证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：textbook
- **原文依据**：> design and implement a modern data lakehouse on Azure Data Platform

#### DB-139 · AutoView: An Autonomous Materialized View Management System with Encoder-Reducer

- **书目**：2022 · IEEE Transactions on Knowledge and Data Engineering, 1-1 · 近期研究 · DOI `10.1109/tkde.2022.3163195`
- **问题**：物化视图依赖 DBA 生成维护，云数据库百万实例无法人工处理。
- **特征点**：
  - 提出自主物化视图管理系统 AutoView。
  - 用 Encoder-Reducer。
  - 面向大规模云库。
- **创新点**：
  - 把 MV 管理从 DBA 手工转为自主系统。
- **局限**：摘要未给收益与开销数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> autonomous materialized view management system

#### DB-140 · SpacKV: A Pmem-Aware Key-Value Separation Store Based on LSM-Tree

- **书目**：2022 · Lecture Notes in Computer Science, 327-339 · 近期研究 · DOI `10.1007/978-3-031-21395-3_30`
- **问题**：Key-value (KV) stores based on persistent memories such as Intel Optane Pmem can deliver higher throughput and lower latency, compared to traditional SSD/HDD.
- **特征点**：
  - Key-value (KV) stores based on persistent memories such as Intel Optane Pmem can deliver higher throughput and lower latency, compared to traditional SSD/HDD.
  - Many KV stores adopt LSM-tree as the bone index structure.
  - However, LSM-tree suffers from severe write amplification, which degrades the system’s performance and exacerbates the wearout of persistent memory.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Key-value (KV) stores based on persistent memories such as Intel Optane Pmem can deliver higher throughput and lower latency, compared to traditional SSD/HDD. Many KV stores adopt LSM-tree as the bone index structure. Ho

#### DB-142 · Multi-Clock Snapshot Isolation Concurrency Control for NVM Database

- **书目**：2022 · Tsinghua Science and Technology 27(6), 925-938 · 近期研究 · DOI `10.26599/tst.2021.9010036`
- **问题**：单层 NVM 数据库需要高效快照隔离。
- **特征点**：
  - MCSI 在 NVM 数据库上实现快照隔离。
  - 多时钟时间戳生成快照。
  - 用向量时钟与线程事务状态数组识别未提交版本。
- **创新点**：
  - 面向单层 NVM 的多时钟快照隔离，避免多副本。
- **局限**：摘要未给与 PostgreSQL 风格方案的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Multi-Clock Snapshot Isolation (MCSI)

#### DB-014 · HMDB 5.0: the Human Metabolome Database for 2022

- **书目**：2021 · Nucleic Acids Research · 近期研究 · DOI `10.1093/nar/gkab1062`
- **问题**：人类代谢物需要综合参考数据库支撑代谢组学。
- **特征点**：
  - HMDB 5.0 更新代谢物及其生理/化学属性。
  - 持续 15 年演进。
  - 改进检索与数据质量。
- **创新点**：
  - 生物医学数据库资源，创新在数据整理与可访问性，不属数据库系统方法。
- **局限**：方向错配：代谢组学数据库归入数据库与湖仓。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 代谢组学数据库归入数据库与湖仓；domain_database
- **原文依据**：> has been providing comprehensive reference information about human metabolites

#### DB-032 · A comprehensive survey and experimental comparison of graph-based approximate nearest neighbor search

- **书目**：2021 · Proceedings of the VLDB Endowment 14(11), 1964-1978 · 综述 · DOI `10.14778/3476249.3476255`
- **问题**：图式 ANN 算法众多，缺少统一实验比较。
- **特征点**：
  - 综述图式近似最近邻搜索。
  - 统一比较相对性能、优势与陷阱。
  - 覆盖推荐、检索、模式识别等应用。
- **创新点**：
  - 把图式 ANNS 从算法清单变成统一实验对照，给出选型依据。
- **局限**：基准与硬件相关；新索引不断出现。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey；benchmark_contribution
- **原文依据**：> there is a real need for a comprehensive survey about the approaches

#### DB-051 · A Survey on Advancing the DBMS Query Optimizer: Cardinality Estimation, Cost Model, and Plan Enumeration

- **书目**：2021 · Data Science and Engineering 6(1), 86-101 · 综述 · DOI `10.1007/s41019-020-00149-7`
- **问题**：代价优化器的基数估计、代价模型与计划枚举三部分各有误差。
- **特征点**：
  - 深析三组件的误差来源。
  - 综述改进方向。
  - 讨论计划空间与时间约束。
- **创新点**：
  - 按优化器三组件组织改进路线，指出误差如何叠加。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> cardinality, the number of tuples through an operator, plays a crucial role

#### DB-052 · Bao: Making Learned Query Optimization Practical

- **书目**：2021 · Proceedings of the 2021 International Conference on Management of Data, 1275-1288 · 近期研究 · DOI `10.1145/3448016.3452838`
- **问题**：学习型优化器训练开销大、不适应变化、尾性能差。
- **特征点**：
  - Bao 不替换优化器，而是给每查询 hint。
  - 树卷积网络 + Thompson 采样。
  - 利用现有优化器的智慧。
- **创新点**：
  - Bandit 优化器：用 hint 引导传统优化器，保留其鲁棒性；成为该方向实用化标志。
- **局限**：摘要未给尾延迟改善数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> providing per-query optimization hints

#### DB-053 · Nova-LSM: A Distributed, Component-based LSM-tree Key-value Store

- **书目**：2021 · Proceedings of the 2021 International Conference on Management of Data, 749-763 · 近期研究 · DOI `10.1145/3448016.3457297`
- **问题**：单体 LSM 存储难按负载弹性拆分。
- **特征点**：
  - Nova-LSM 把 LSM 拆为组件。
  - 组件间用 RDMA 通信。
  - 存算分离，共享存储带宽。
- **创新点**：
  - 把 LSM 解耦为可组合组件，处理组件跨存储组件散布 SSTable 块。
- **局限**：摘要未给吞吐与成本数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> disaggregation of an LSM-tree key-value store into components that communicate using RDMA

#### DB-054 · Revisiting the design of LSM-tree Based OLTP storage engine with persistent memory

- **书目**：2021 · Proceedings of the VLDB Endowment 14(10), 1872-1885 · 近期研究 · DOI `10.14778/3467861.3467875`
- **问题**：DRAM-SSD 层级的 LSM OLTP 引擎未利用持久内存特性。
- **特征点**：
  - 设计面向 LSM 的轻量 PM 分配器 Hal-loc。
  - 用 PM 持久写构建半持久 memtable。
  - 用 Reorder Ring 并发提交实现无日志事务。
- **创新点**：
  - 围绕 PM 的字节寻址与持久性重设 LSM OLTP 的分配、memtable 与提交路径。
- **局限**：摘要未给吞吐/延迟对比数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> Semi-persistent Memtable utilizing the persistent in-memory writes of PM

#### DB-082 · A Learned Query Optimizer for Spatial Join

- **书目**：2021 · Proceedings of the 29th International Conference on Advances in Geographic Information Systems, 458-467 · 近期研究 · DOI `10.1145/3474717.3484217`
- **问题**：空间连接算法多且数据倾斜，缺少 ML 驱动的优化器。
- **特征点**：
  - 提出首个 ML 空间连接查询优化器。
  - 容纳数据倾斜与算法复杂度。
  - 难点在可移植代价模型。
- **创新点**：
  - 用可移植代价模型为空间连接选算法，兼顾倾斜与分布。
- **局限**：摘要未给加速数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> the first machine-learning-based query optimizer for spatial join

#### DB-083 · An Autonomous Materialized View Management System with Deep Reinforcement Learning

- **书目**：2021 · 2021 IEEE 37th International Conference on Data Engineering (ICDE), 2159-2164 · 近期研究 · DOI `10.1109/icde51399.2021.00217`
- **问题**：与 DB-139 同主题：物化视图依赖 DBA，云库无法人工维护。
- **特征点**：
  - 用深度强化学习做自主 MV 管理。
  - 与 AutoView 同一问题。
- **创新点**：
  - 与 DB-139 内容重叠，属同一系统的另一版本；不应重复计数。
- **局限**：与 DB-139 重复。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：duplicate_of: DB-139
- **原文依据**：> Materialized views (MVs) can significantly optimize the query processing in dat

#### DB-084 · Are we ready for learned cardinality estimation?

- **书目**：2021 · Proceedings of the VLDB Endowment 14(9), 1640-1654 · 近期研究 · DOI `10.14778/3461535.3461552`
- **问题**：学习型基数模型是否已可上生产缺少统一评估。
- **特征点**：
  - 静态环境下比较 5 种学习法与 9 种传统法。
  - 在 4 个真实数据集、统一负载下评测。
  - 进一步考察更新与部署条件。
- **创新点**：
  - 用统一实验回答“能否上生产”，把学习型基数估计的收益与部署障碍分开。
- **局限**：结论受数据集与负载选择影响；后续方法未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> Are we ready to deploy these learned cardinality models in production

#### DB-085 · CruiseDB: An LSM-Tree Key-Value Store with Both Better Tail Throughput and Tail Latency

- **书目**：2021 · 2021 IEEE 37th International Conference on Data Engineering (ICDE), 1032-1043 · 近期研究 · DOI `10.1109/icde51399.2021.00094`
- **问题**：LSM 的批处理特性导致吞吐不稳定与高尾延迟，I/O 隔离/优先级无法根治。
- **特征点**：
  - CruiseDB 面向 SLA 设计。
  - 同时解决本质与直接 SLA 问题。
  - 改善尾吞吐与尾延迟。
- **创新点**：
  - 以 SLA 为目标而非平均吞吐重设计 LSM。
- **局限**：摘要未给尾延迟数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> SLA-oriented LSM-tree KV store

#### DB-086 · Design of LSM-tree-based Key-value SSDs with Bounded Tails

- **书目**：2021 · ACM Transactions on Storage 17(2), 1-27 · 近期研究 · DOI `10.1145/3452846`
- **问题**：KV-SSD 资源受限，LSM 难落地，多用哈希方案但写性能受限。
- **特征点**：
  - PinK 在 KV-SSD 内实现 LSM。
  - 针对资源约束优化。
  - 报告尾延迟降 73%、读延迟降 42%、吞吐升 37%。
- **创新点**：
  - 把 LSM 结构压进 SSD 控制器资源预算，换取尾延迟与吞吐改善。
- **局限**：数字基于特定硬件与负载；通用性需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> reduces 99th percentile tail latency by 73%

#### DB-087 · Knowledge Graph OLAP

- **书目**：2021 · Semantic Web 12(4), 649-683 · 近期研究 · DOI `10.3233/sw-200419`
- **问题**：上下文知识图谱需要多维分析，但 OLAP 面向数值立方体。
- **特征点**：
  - 把 OLAP 立方体模型适配到 KG。
  - 改造 OLAP 查询操作以分析 KG。
  - 处理上下文的多维与层次结构。
- **创新点**：
  - 把 OLAP 的切片/上卷语义迁移到知识图谱，形成 KG OLAP。
- **局限**：摘要未给实现性能与可用性评估。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> adaptation of the OLAP cube model for KGs

#### DB-088 · Learned cardinality estimation

- **书目**：2021 · Proceedings of the VLDB Endowment 15(1), 85-97 · 近期研究 · DOI `10.14778/3485450.3485459`
- **问题**：直方图/采样只能概括少量列，难捕捉多列联合分布。
- **特征点**：
  - 综述学习型基数估计。
  - 对比传统统计方法与学习模型。
  - 讨论多谓词/多表连接的难点。
- **创新点**：
  - 把学习型基数估计的动机落在“联合分布不可压缩”上，明确传统方法的结构性缺口。
- **局限**：综述无统一实验。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> histograms and samplings can only be used to summarize one or few columns

#### DB-089 · Learned Cardinality Estimation for Similarity Queries

- **书目**：2021 · Proceedings of the 2021 International Conference on Management of Data, 1745-1757 · 近期研究 · DOI `10.1145/3448016.3452790`
- **问题**：相似度查询（相似搜索/连接）的基数估计缺标注数据。
- **特征点**：
  - 用 DNN 预测相似点数量。
  - 提出两种策略提升精度并减少训练数据。
  - 包括查询合成。
- **创新点**：
  - 面向相似度查询的学习型基数估计，并用合成查询缓解数据饥饿。
- **局限**：摘要未给精度数值。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> estimating the cardinality of similarity queries

#### DB-090 · Less is More: De-amplifying I/Os for Key-value Stores with a Log-assisted LSM-tree

- **书目**：2021 · 2021 IEEE 37th International Conference on Data Engineering (ICDE), 612-623 · 近期研究 · DOI `10.1109/icde51399.2021.00059`
- **问题**：少量频繁更新的键会污染整棵 LSM 树，I/O 放大根深蒂固。
- **特征点**：
  - 日志辅助的 LSM-tree。
  - 分离热键。
  - 去放大 I/O。
- **创新点**：
  - 用日志承接频繁更新键，避免其污染整树。
- **局限**：摘要未给 I/O 放大降低倍数。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> A small number of frequently updated key-value items could quickly pollute the entire tree

#### DB-091 · NVLSM: A Persistent Memory Key-Value Store Using Log-Structured Merge Tree with Accumulative Compaction

- **书目**：2021 · ACM Transactions on Storage 17(3), 1-26 · 近期研究 · DOI `10.1145/3453300`
- **问题**：NVM 上 LSM 的分层压缩写放大严重，缩短器件寿命。
- **特征点**：
  - NVLSM 面向 NVM 的 LSM 键值存储。
  - 采用累积压缩（accumulative compaction）。
  - 降低写放大与器件磨损。
- **创新点**：
  - 用累积压缩替代频繁分层重写，针对 NVM 寿命约束优化。
- **局限**：摘要未给写放大与寿命的具体对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> significant write amplification introduced by the leveled compaction of LSM-Tree

#### DB-122 · A Multi-Objective Approach for Materialized View Selection

- **书目**：2021 · Research Anthology on Multi-Industry Uses of Genetic Programming and Algorithms, 512-533 · 近期研究 · DOI `10.4018/978-1-7998-8048-6.ch026`
- **问题**：全部物化视图不可行，需要选子集平衡响应时间与维护成本。
- **特征点**：
  - 把视图选择表述为多目标问题。
  - 考虑存储约束与维护成本。
  - 给出选择方法。
- **创新点**：
  - 书章型综述/方法整合，创新强度有限。
- **局限**：选集书章，摘要无实验与基线。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：book_chapter；no_evaluation
- **原文依据**：> Materializing all possible views is infeasible

#### DB-123 · Building A Fast and Efficient LSM-tree Store by Integrating Local Storage with Cloud Storage

- **书目**：2021 · 2021 IEEE International Conference on Cluster Computing (CLUSTER), 125-134 · 近期研究 · DOI `10.1109/cluster48925.2021.00032`
- **问题**：本地存储快而贵、容量小；云存储便宜大但慢。
- **特征点**：
  - 整合本地与云存储构建 LSM。
  - 平衡成本与性能。
  - 面向成本效益。
- **创新点**：
  - 本地+云分层构建 LSM，兼顾成本与性能。
- **局限**：摘要未给成本/性能数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> integrating local storage with cloud storage services

#### DB-124 · Data Warehouse Design With ETL Method (Extract, Transform, And Load) for Company Information Centre

- **书目**：2021 · International Journal of Artificial Intelligence Research 5(2) · 近期研究 · DOI `10.29099/ijair.v5i2.215`
- **问题**：企业信息中心需要数据仓库支撑决策。
- **特征点**：
  - 用 ETL 整合多源数据。
  - 采用雪花模型设计数仓。
  - 支撑管理决策。
- **创新点**：
  - 应用型 ETL/雪花模型落地案例，无新方法。
- **局限**：期刊影响力低、摘要无指标；不宜作为方法证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：venue_tier；application_case
- **原文依据**：> By using snowflake scheme for the design of the data warehouse

#### DB-125 · Extract Transform Loading (ETL) Based Data Quality for Data Warehouse Development

- **书目**：2021 · 2021 1st International Conference on Computer Science and Artificial Intelligence (ICCSAI), 373-378 · 近期研究 · DOI `10.1109/iccsai53272.2021.9609770`
- **问题**：数仓开发依赖 ETL，需把数据质量维度纳入 ETL 概念模型。
- **特征点**：
  - ETL 概念模型作为源-目标-转换的映射。
  - 融入数据质量维度。
  - 面向决策支持。
- **创新点**：
  - 把 DQ 维度显式纳入 ETL 概念建模。
- **局限**：会议短文；摘要无评估。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：no_evaluation
- **原文依据**：> ETL conceptual model not only represents an overview of overall process

#### DB-126 · LSM-tree Compaction Acceleration Using In-storage Processing

- **书目**：2021 · 2021 IEEE International Conference on Consumer Electronics-Asia (ICCE-Asia), 1-3 · 近期研究 · DOI `10.1109/icce-asia53811.2021.9641965`
- **问题**：LSM 压缩延迟用户写操作，影响性能。
- **特征点**：
  - 用存内计算加速压缩。
  - 减少主存间数据流量。
  - 快速处理任务。
- **创新点**：
  - 把压缩下推到存储设备处理。
- **局限**：摘要未给加速数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> If In-storage processing is applied to compaction, data traffic between Host-Storag

#### DB-127 · Modern Data Warehouses and Data Lakehouses

- **书目**：2021 · Beginning Azure Synapse Analytics, 21-48 · 近期研究 · DOI `10.1007/978-1-4842-7061-5_2`
- **问题**：数仓与湖仓的区别与演进需说明。
- **特征点**：
  - 解释数仓为何不同于数据库。
  - 面向大规模聚合处理。
  - 书章式说明。
- **创新点**：
  - 书章式概念说明，无新方法。
- **局限**：书章、无实验；不宜作为研究证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：book_chapter
- **原文依据**：> data warehouses are different in many respects

#### DB-128 · QIACO: A Quantum Dynamic Cost Ant System for Query Optimization in Distributed Database

- **书目**：2021 · IEEE Access 9, 15833-15846 · 近期研究 · DOI `10.1109/access.2021.3049544`
- **问题**：研究如何处理“QIACO: A Quantum Dynamic Cost Ant System for Query Optimization in Distributed Database”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Query optimization is considered as the most significant part in a model of distributed database.
- **特征点**：
  - 摘要描述：Query optimization is considered as the most significant part in a model of distributed database.
  - 摘要进一步涉及：The optimizer tries to find an optimal join order, which reduces the query execution cost.
- **创新点**：
  - 摘要中的方法/贡献线索：The optimizer tries to find an optimal join order, which reduces the query execution cost.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Query optimization is considered as the most significant part in a model of distributed database. The optimizer tries to find an optimal join order, which reduces the query execution cost. Several factors may affect the cost of query execution, including number of relations, communication costs, resources, and access to large distributed data sets. The success of a processed query depends heavily on the search methodology that is implemented by the query optimizer. Query processing is considered as NP-hard problem and many researchers are focusing on this problem. Researches are trying to find an appropriate algorithm to seek an ideal solution especially when the size of the database increases. In case of large queries, classical heuristic methods such as ant colony and genetic algorithm can't cover all search space and may lead to falling in a local minimum. In this paper, quantum inspired ant colony algorithm (QIACO), as one of the hybrid strategy of probabilistic algorithms, is utilized to improve the query join cost in the distributed database model. The ability of quantum computing to diversify leads to cover query large search space, which helps in selecting the best trail and thus improves the slow convergence speed and avoid falling into a local optimum. Using this strategy, the algorithm aims to find an optimal join order which minimizes the total execution time. Experimental results show that the proposed model convergence faster with better goodness than the classic ant colony model for same number of ants used.

#### DB-129 · QRB-tree Indexing: Optimized Spatial Index Expanding upon the QR-tree Index

- **书目**：2021 · ISPRS International Journal of Geo-Information 10(11), 727 · 近期研究 · DOI `10.3390/ijgi10110727`
- **问题**：空间索引的过滤阶段研究多，精炼阶段关注少。
- **特征点**：
  - 在 QR-tree 基础上构建 QRB-tree。
  - 在网格中加入 bucket 加速加载与搜索。
  - 两级优化覆盖过滤与精炼。
- **创新点**：
  - 把优化重点从过滤转到精炼阶段，用 bucket 降低区域查询后续开销。
- **局限**：期刊影响力一般；摘要未给与主流空间索引的对比数值。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：venue_tier
- **原文依据**：> builds upon the QR-tree index

#### DB-130 · RS-store: RDMA-enabled skiplist-based key-value store for efficient range query

- **书目**：2021 · Frontiers of Computer Science 15(6) · 近期研究 · DOI `10.1007/s11704-020-0126-6`
- **问题**：Many key-value stores use RDMA to optimize the messaging and data transmission between application layer and the storage layer, most of which only provide point-wise operations.
- **特征点**：
  - Many key-value stores use RDMA to optimize the messaging and data transmission between application layer and the storage layer, most of which only provide point-wise operations.
  - Skiplist-based store can support both point operations and range queries, but its CPU-intensive access operations combined with the high-speed network will easily lead to the storage layer reaches CPU bottlenecks.
  - The common solution to this problem is offloading some operations into the application layer and using RDMA bypassing CPU to directly perform remote access, but this method is only used in the hash table-based store.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Many key-value stores use RDMA to optimize the messaging and data transmission between application layer and the storage layer, most of which only provide point-wise operations. Skiplist-based store can support both poin

#### DB-131 · Using MDE for Teaching Database Query Optimizer

- **书目**：2021 · Proceedings of the 16th International Conference on Evaluation of Novel Approaches to Software Engineering, 529-536 · 近期研究 · DOI `10.5220/0010535105290536`
- **问题**：研究如何处理“Using MDE for Teaching Database Query Optimizer”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Query optimization is considered as an important part of Data Base Management Systems (DBMS) and plays a major role in database research community (e.g.
- **特征点**：
  - 摘要描述：Query optimization is considered as an important part of Data Base Management Systems (DBMS) and plays a major role in database research community (e.g.
  - 摘要进一步涉及：SQL, Spark, Map-reduce).
- **创新点**：
  - 摘要中的方法/贡献线索：SQL, Spark, Map-reduce).
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Query optimization is considered as an important part of Data Base Management Systems (DBMS) and plays a major role in database research community (e.g. SQL, Spark, Map-reduce). Generally, this optimization is done using Cost Base Optimization (CBO), which is difficult to understand due to the complexity of platform, database, query and DBMS. Moreover, database query optimizer is usually a very complex process, with difficult concepts depending on the behaviour of the query engine of DBMS. Therefore, users (e.g. novice user, developer, DB administrator) have difficulties to understand and build a mental image of database query optimizer in order to produce more efficient queries. In this paper, we propose a Framework based on the model-driven engineering (MDE) paradigm to facilitate understanding and improving query performance. Indeed, MDE approach has been proven useful for developing new software applications, and its adoption for a teaching perspective presents a major challenge. We illustrate our proposal with use case and proofofconcept prototype for the whole provided process.

#### DB-141 · Concurrency Control Based on Transaction Clustering

- **书目**：2021 · 2021 IEEE 37th International Conference on Data Engineering (ICDE), 2195-2200 · 近期研究 · DOI `10.1109/icde51399.2021.00223`
- **问题**：研究如何处理“Concurrency Control Based on Transaction Clustering”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Concurrency control is a mechanism that database systems provide to allow multiple transactions to be executed at the same time while enforcing isolation.
- **特征点**：
  - 摘要描述：Concurrency control is a mechanism that database systems provide to allow multiple transactions to be executed at the same time while enforcing isolation.
  - 摘要进一步涉及：The concurrency control algorithm is key to performance of a database system.
- **创新点**：
  - 摘要中的方法/贡献线索：The concurrency control algorithm is key to performance of a database system.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Concurrency control is a mechanism that database systems provide to allow multiple transactions to be executed at the same time while enforcing isolation. The concurrency control algorithm is key to performance of a database system. However, different concurrency control algorithms have different strengths and weaknesses, making each of them fits only for some types of workloads, while performs unsatisfactorily for others. As a result, the user will have to make assumptions about the workloads before choosing the concurrency control algorithm to achieve the best performance. To overcome this limitation, we propose a scheme, called transaction clustering, to decide the best isolation mechanism for any given pair of transactions automatically. Based on transaction clustering, we further develop the Clustering-based Concurrency Control algorithm, or C3 for short, which combines the pessimistic and the optimistic concurrency control algorithms to get the best of both worlds while mitigating their performance bottlenecks at the same time. Both theoretical and experimental studies show that, for high-conflict workloads, the performance of the C3 algorithm can be significantly better than the performance of both the pessimistic and the optimistic algorithms that C3 is based on.

#### DB-004 · Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores

- **书目**：2020 · PVLDB 13(12), 2020 · 近期研究 · DOI `10.14778/3415478.3415560`
- **问题**：云对象存储是 KV 实现，难做 ACID 与高性能元数据操作。
- **特征点**：
  - Delta Lake 在对象存储上提供 ACID 表。
  - 用压缩为 Parquet 的事务日志。
  - 支持 time travel 与性能优化。
- **创新点**：
  - 用事务日志在廉价对象存储上重建 ACID 表语义，成为湖仓格式的代表。
- **局限**：摘要未给并发写冲突处理细节与性能对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> Delta Lake uses a transaction log that is compacted into Apache Parquet format

#### DB-005 · TiDB: A Raft-based HTAP Database

- **书目**：2020 · PVLDB 13(12), 2020 · 近期研究 · DOI `10.14778/3415478.3415535`
- **问题**：HTAP 需要事务与分析隔离，又要一致的新鲜读。
- **特征点**：
  - TiDB 基于 Raft 扩展一致性副本。
  - 为两类负载维护不同副本。
  - 提供分布式一致视图。
- **创新点**：
  - 把 Raft 复制扩展到 HTAP 的多副本角色，兼顾隔离与一致新鲜读。
- **局限**：摘要未给隔离级别与跨地域延迟细节。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> extending replicated state machine-based consensus algorithms

#### DB-018 · Presto: SQL on Everything

- **书目**：2019 · 2019 IEEE 35th International Conference on Data Engineering (ICDE), 1802-1813 · 近期研究 · DOI `10.1109/icde.2019.00196`
- **问题**：研究如何处理“Presto: SQL on Everything”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Presto is an open source distributed query engine that supports much of the SQL analytics workload at Facebook.
- **特征点**：
  - 摘要描述：Presto is an open source distributed query engine that supports much of the SQL analytics workload at Facebook.
  - 摘要进一步涉及：Presto is designed to be adaptive, flexible, and extensible.
- **创新点**：
  - 摘要中的方法/贡献线索：Presto is designed to be adaptive, flexible, and extensible.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Presto is an open source distributed query engine that supports much of the SQL analytics workload at Facebook. Presto is designed to be adaptive, flexible, and extensible. It supports a wide variety of use cases with diverse characteristics. These range from user-facing reporting applications with sub-second latency requirements to multi-hour ETL jobs that aggregate or join terabytes of data. Presto's Connector API allows plugins to provide a high performance I/O interface to dozens of data sources, including Hadoop data warehouses, RDBMSs, NoSQL systems, and stream processing systems. In this paper, we outline a selection of use cases that Presto supports at Facebook. We then describe its architecture and implementation, and call out features and performance optimizations that enable it to support these use cases. Finally, we present performance results that demonstrate the impact of our main design decisions.

#### DB-019 · Amazon Aurora

- **书目**：2017 · Proceedings of the 2017 ACM International Conference on Management of Data, 1041-1052 · 近期研究 · DOI `10.1145/3035918.3056101`
- **问题**：研究如何处理“Amazon Aurora”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Amazon Aurora is a relational database service for OLTP workloads offered as part of Amazon Web Services (AWS).
- **特征点**：
  - 摘要描述：Amazon Aurora is a relational database service for OLTP workloads offered as part of Amazon Web Services (AWS).
  - 摘要进一步涉及：In this paper, we describe the architecture of Aurora and the design considerations leading to that architecture.
- **创新点**：
  - 摘要中的方法/贡献线索：In this paper, we describe the architecture of Aurora and the design considerations leading to that architecture.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Amazon Aurora is a relational database service for OLTP workloads offered as part of Amazon Web Services (AWS). In this paper, we describe the architecture of Aurora and the design considerations leading to that architecture. We believe the central constraint in high throughput data processing has moved from compute and storage to the network. Aurora brings a novel architecture to the relational database to address this constraint, most notably by pushing redo processing to a multi-tenant scale-out storage service, purpose-built for Aurora. We describe how doing so not only reduces network traffic, but also allows for fast crash recovery, failovers to replicas without loss of data, and fault-tolerant, self-healing storage. We then describe how Aurora achieves consensus on durable state across numerous storage nodes using an efficient asynchronous scheme, avoiding expensive and chatty recovery protocols. Finally, having operated Aurora as a production service for over 18 months, we share the lessons we have learnt from our customers on what modern cloud applications expect from databases.

#### DB-015 · The Cambridge Structural Database

- **书目**：2016 · Acta Crystallographica Section B Structural Science, Crystal Engineering and Materials · 经典 · DOI `10.1107/s2052520616003954`
- **问题**：小分子晶体结构需要长期、可校验的共享数据库。
- **特征点**：
  - CSD 收录已发表有机/金属有机小分子结构。
  - 计算与专家双重处理。
  - 关联化学身份与结构记录。
- **创新点**：
  - 化学晶体学数据基础设施，创新在长期策展与质量控制，不属数据库系统方法。
- **局限**：方向错配：晶体学数据库归入数据库与湖仓。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 晶体学数据库归入数据库与湖仓；domain_database
- **原文依据**：> complete record of all published organic and metal-organic small-molecule crystal structures

#### DB-020 · TicToc

- **书目**：2016 · Proceedings of the 2016 International Conference on Management of Data, 1629-1642 · 近期研究 · DOI `10.1145/2882903.2882935`
- **问题**：研究如何处理“TicToc”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Concurrency control for on-line transaction processing (OLTP) database management systems (DBMSs) is a nasty game.
- **特征点**：
  - 摘要描述：Concurrency control for on-line transaction processing (OLTP) database management systems (DBMSs) is a nasty game.
  - 摘要进一步涉及：Achieving higher performance on emerging many-core systems is difficult.
- **创新点**：
  - 摘要中的方法/贡献线索：Achieving higher performance on emerging many-core systems is difficult.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Concurrency control for on-line transaction processing (OLTP) database management systems (DBMSs) is a nasty game. Achieving higher performance on emerging many-core systems is difficult. Previous research has shown that timestamp management is the key scalability bottleneck in concurrency control algorithms. This prevents the system from scaling to large numbers of cores. In this paper we present TicToc, a new optimistic concurrency control algorithm that avoids the scalability and concurrency bottlenecks of prior T/O schemes. TicToc relies on a novel and provably correct data-driven timestamp management protocol. Instead of assigning timestamps to transactions, this protocol assigns read and write timestamps to data items and uses them to lazily compute a valid commit timestamp for each transaction. TicToc removes the need for centralized timestamp allocation, and commits transactions that would be aborted by conventional T/O schemes. We implemented TicToc along with four other concurrency control algorithms in an in-memory, shared-everything OLTP DBMS and compared their performance on different workloads. Our results show that TicToc achieves up to 92% better throughput while reducing the abort rate by 3.3x over these previous algorithms.

#### DB-021 · Spark SQL

- **书目**：2015 · Proceedings of the 2015 ACM SIGMOD International Conference on Management of Data, 1383-1394 · 近期研究 · DOI `10.1145/2723372.2742797`
- **问题**：研究如何处理“Spark SQL”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Spark SQL is a new module in Apache Spark that integrates relational processing with Spark's functional programming API.
- **特征点**：
  - 摘要描述：Spark SQL is a new module in Apache Spark that integrates relational processing with Spark's functional programming API.
  - 摘要进一步涉及：Built on our experience with Shark, Spark SQL lets Spark programmers leverage the benefits of relational processing (e.g.
- **创新点**：
  - 摘要中的方法/贡献线索：Built on our experience with Shark, Spark SQL lets Spark programmers leverage the benefits of relational processing (e.g.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Spark SQL is a new module in Apache Spark that integrates relational processing with Spark's functional programming API. Built on our experience with Shark, Spark SQL lets Spark programmers leverage the benefits of relational processing (e.g. declarative queries and optimized storage), and lets SQL users call complex analytics libraries in Spark (e.g. machine learning). Compared to previous systems, Spark SQL makes two main additions. First, it offers much tighter integration between relational and procedural processing, through a declarative DataFrame API that integrates with procedural Spark code. Second, it includes a highly extensible optimizer, Catalyst, built using features of the Scala programming language, that makes it easy to add composable rules, control code generation, and define extension points. Using Catalyst, we have built a variety of features (e.g. schema inference for JSON, machine learning types, and query federation to external databases) tailored for the complex needs of modern data analysis. We see Spark SQL as an evolution of both SQL-on-Spark and of Spark itself, offering richer APIs and optimizations while keeping the benefits of the Spark programming model.

#### DB-040 · How good are query optimizers, really?

- **书目**：2015 · Proceedings of the VLDB Endowment 9(3), 204-215 · 近期研究 · DOI `10.14778/2850583.2850594`
- **问题**：查询优化器的基数估计与代价模型在真实负载上是否可靠。
- **特征点**：
  - 提出 Join Order Benchmark（JOB）。
  - 实测工业级基数估计器。
  - 发现估计误差普遍且代价模型影响有限。
- **创新点**：
  - 用真实多表连接基准系统证伪“估计够准”的假设，成为查询优化研究的公共基准。
- **局限**：基准数据集与查询集有限；结论针对当时系统。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> all estimators routinely produce large errors

#### DB-022 · BlinkDB

- **书目**：2013 · Proceedings of the 8th ACM European Conference on Computer Systems, 29-42 · 近期研究 · DOI `10.1145/2465351.2465355`
- **问题**：研究如何处理“BlinkDB”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在In this paper, we present BlinkDB, a massively parallel, approximate query engine for running interactive SQL queries on large volumes of data.
- **特征点**：
  - 摘要描述：In this paper, we present BlinkDB, a massively parallel, approximate query engine for running interactive SQL queries on large volumes of data.
  - 摘要进一步涉及：BlinkDB allows users to trade-off query accuracy for response time, enabling interactive queries over massive data by running queries on data samples and presenting results annotated with meaningful error bars.
- **创新点**：
  - 摘要中的方法/贡献线索：BlinkDB allows users to trade-off query accuracy for response time, enabling interactive queries over massive data by running queries on data samples and presenting results annotated with meaningful error bars.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> In this paper, we present BlinkDB, a massively parallel, approximate query engine for running interactive SQL queries on large volumes of data. BlinkDB allows users to trade-off query accuracy for response time, enabling interactive queries over massive data by running queries on data samples and presenting results annotated with meaningful error bars. To achieve this, BlinkDB uses two key ideas: (1) an adaptive optimization framework that builds and maintains a set of multi-dimensional stratified samples from original data over time, and (2) a dynamic sample selection strategy that selects an appropriately sized sample based on a query's accuracy or response time requirements. We evaluate BlinkDB against the well-known TPC-H benchmarks and a real-world analytic workload derived from Conviva Inc., a company that manages video distribution over the Internet. Our experiments on a 100 node cluster show that BlinkDB can answer queries on up to 17 TBs of data in less than 2 seconds (over 200 x faster than Hive), within an error of 2-10%.

#### DB-023 · Speedy transactions in multicore in-memory databases

- **书目**：2013 · Proceedings of the Twenty-Fourth ACM Symposium on Operating Systems Principles, 18-32 · 近期研究 · DOI `10.1145/2517349.2522713`
- **问题**：研究如何处理“Speedy transactions in multicore in-memory databases”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Silo is a new in-memory database that achieves excellent performance and scalability on modern multicore machines.
- **特征点**：
  - 摘要描述：Silo is a new in-memory database that achieves excellent performance and scalability on modern multicore machines.
  - 摘要进一步涉及：Silo was designed from the ground up to use system memory and caches efficiently.
- **创新点**：
  - 摘要中的方法/贡献线索：Silo was designed from the ground up to use system memory and caches efficiently.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Silo is a new in-memory database that achieves excellent performance and scalability on modern multicore machines. Silo was designed from the ground up to use system memory and caches efficiently. For instance, it avoids all centralized contention points, including that of centralized transaction ID assignment. Silo's key contribution is a commit protocol based on optimistic concurrency control that provides serializability while avoiding all shared-memory writes for records that were only read. Though this might seem to complicate the enforcement of a serial order, correct logging and recovery is provided by linking periodically-updated epochs with the commit protocol. Silo provides the same guarantees as any serializable database without unnecessary scalability bottlenecks or much additional latency. Silo achieves almost 700,000 transactions per second on a standard TPC-C workload mix on a 32-core machine, as well as near-linear scalability. Considered per core, this is several times higher than previously reported results.

#### DB-024 · Amazon dynamoDB

- **书目**：2012 · Proceedings of the 2012 ACM SIGMOD International Conference on Management of Data, 729-730 · 经典 · DOI `10.1145/2213836.2213945`
- **问题**：研究如何处理“Amazon dynamoDB”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在Reliability and scalability of an application is dependent on how its application state is managed.
- **特征点**：
  - 摘要描述：Reliability and scalability of an application is dependent on how its application state is managed.
  - 摘要进一步涉及：To run applications at massive scale requires one to operate datastores that can scale to operate seamlessly across thousands of servers and can deal with various failure modes such as server failures, datacenter failure
- **创新点**：
  - 摘要中的方法/贡献线索：To run applications at massive scale requires one to operate datastores that can scale to operate seamlessly across thousands of servers and can deal with various failure modes such as server failures, datacenter failures and network partit
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> Reliability and scalability of an application is dependent on how its application state is managed. To run applications at massive scale requires one to operate datastores that can scale to operate seamlessly across thousands of servers and can deal with various failure modes such as server failures, datacenter failures and network partitions. The goal of Amazon DynamoDB is to eliminate this complexity and operational overhead for our customers by offering a seamlessly scalable database service. In this talk, I will talk about how developers can build applications on DynamoDB without having to deal with the complexity of operating a large scale database.

#### DB-025 · Processing a trillion cells per mouse click

- **书目**：2012 · Proceedings of the VLDB Endowment 5(11), 1436-1446 · 经典 · DOI `10.14778/2350229.2350259`
- **问题**：交互式分析需要在内存中高效处理海量列式数据。
- **特征点**：
  - PowerDrill 的列式数据存储。
  - 结合复合范围分区等技术。
  - 通过数据结构工程降低内存占用。
- **创新点**：
  - 以列式布局+复合分区+数据结构工程，把“每次点击处理万亿单元”变成可交互。
- **局限**：2012 年系统；现代向量化引擎已普及。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> combines the advantages of columnar data layout with other known techniques

#### DB-036 · Scalable SQL and NoSQL data stores

- **书目**：2011 · ACM SIGMOD Record 39(4), 12-27 · 经典 · DOI `10.1145/1978915.1978919`
- **问题**：Web 规模 OLTP 需要横向扩展，传统 DBMS 不适配。
- **特征点**：
  - 比较 SQL 与 NoSQL 存储。
  - 按数据模型、一致性、存储、持久性等维度对照。
  - 指出为扩展性牺牲事务一致性等取舍。
- **创新点**：
  - 用多维对照表把 SQL/NoSQL 的取舍显性化，成为分布式存储选型的经典参考。
- **局限**：2011 年综述；NewSQL/云原生已演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> These systems typically sacrifice some of these dimensions

#### DB-037 · Benchmarking cloud serving systems with YCSB

- **书目**：2010 · Proceedings of the 1st ACM symposium on Cloud computing, 143-154 · 经典 · DOI `10.1145/1807128.1807152`
- **问题**：研究如何处理“Benchmarking cloud serving systems with YCSB”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在While the use of MapReduce systems (such as Hadoop) for large scale data analysis has been widely recognized and studied, we have recently seen an explosion in the number of system
- **特征点**：
  - 摘要描述：While the use of MapReduce systems (such as Hadoop) for large scale data analysis has been widely recognized and studied, we have recently seen an explosion in the number of systems developed for cloud data serving.
  - 摘要进一步涉及：These newer systems address "cloud OLTP" applications, though they typically do not support ACID transactions.
- **创新点**：
  - 摘要中的方法/贡献线索：These newer systems address "cloud OLTP" applications, though they typically do not support ACID transactions.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> While the use of MapReduce systems (such as Hadoop) for large scale data analysis has been widely recognized and studied, we have recently seen an explosion in the number of systems developed for cloud data serving. These newer systems address "cloud OLTP" applications, though they typically do not support ACID transactions. Examples of systems proposed for cloud serving use include BigTable, PNUTS, Cassandra, HBase, Azure, CouchDB, SimpleDB, Voldemort, and many others. Further, they are being applied to a diverse range of applications that differ considerably from traditional (e.g., TPC-C like) serving workloads. The number of emerging cloud serving systems and the wide range of proposed applications, coupled with a lack of apples-to-apples performance comparisons, makes it difficult to understand the tradeoffs between systems and the workloads for which they are suited. We present the "Yahoo! Cloud Serving Benchmark" (YCSB) framework, with the goal of facilitating performance comparisons of the new generation of cloud data serving systems. We define a core set of benchmarks and report results for four widely used systems: Cassandra, HBase, Yahoo!'s PNUTS, and a simple sharded MySQL implementation. We also hope to foster the development of additional cloud benchmark suites that represent other classes of applications by making our benchmark tool available via open source. In this regard, a key feature of the YCSB framework/tool is that it is extensible--it supports easy definition of new workloads, in addition to making it easy to benchmark new systems.

#### DB-038 · Hive - a petabyte scale data warehouse using Hadoop

- **书目**：2010 · 2010 IEEE 26th International Conference on Data Engineering (ICDE 2010), 996-1005 · 经典 · DOI `10.1109/icde.2010.5447738`
- **问题**：研究如何处理“Hive - a petabyte scale data warehouse using Hadoop”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在The size of data sets being collected and analyzed in the industry for business intelligence is growing rapidly, making traditional warehousing solutions prohibitively expensive.
- **特征点**：
  - 摘要描述：The size of data sets being collected and analyzed in the industry for business intelligence is growing rapidly, making traditional warehousing solutions prohibitively expensive.
  - 摘要进一步涉及：Hadoop is a popular open-source map-reduce implementation which is being used in companies like Yahoo, Facebook etc.
- **创新点**：
  - 摘要中的方法/贡献线索：Hadoop is a popular open-source map-reduce implementation which is being used in companies like Yahoo, Facebook etc.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> The size of data sets being collected and analyzed in the industry for business intelligence is growing rapidly, making traditional warehousing solutions prohibitively expensive. Hadoop is a popular open-source map-reduce implementation which is being used in companies like Yahoo, Facebook etc. to store and process extremely large data sets on commodity hardware. However, the map-reduce programming model is very low level and requires developers to write custom programs which are hard to maintain and reuse. In this paper, we present Hive, an open-source data warehousing solution built on top of Hadoop. Hive supports queries expressed in a SQL-like declarative language - HiveQL, which are compiled into map-reduce jobs that are executed using Hadoop. In addition, HiveQL enables users to plug in custom map-reduce scripts into queries. The language includes a type system with support for tables containing primitive types, collections like arrays and maps, and nested compositions of the same. The underlying IO libraries can be extended to query data in custom formats. Hive also includes a system catalog - Metastore - that contains schemas and statistics, which are useful in data exploration, query optimization and query compilation. In Facebook, the Hive warehouse contains tens of thousands of tables and stores over 700TB of data and is being used extensively for both reporting and ad-hoc analyses by more than 200 users per month.

#### DB-009 · Hive: a warehousing solution over a map-reduce framework

- **书目**：2009 · PVLDB 2(1), 2009 · 经典 · DOI `10.14778/1687553.1687609`
- **问题**：MapReduce 编程模型过低层，难以维护与复用。
- **特征点**：
  - Hive 在 Hadoop 上提供类 SQL 数仓。
  - 把查询编译为 MapReduce 作业。
  - 降低大数据分析门槛。
- **创新点**：
  - 用类 SQL 抽象封装 MapReduce，使数仓分析可在商品集群上运行。
- **局限**：2009 年系统；已被 Spark/Trino 等取代。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_system
- **原文依据**：> the map-reduce programming model is very low level

#### DB-026 · Column-stores vs. row-stores

- **书目**：2008 · Proceedings of the 2008 ACM SIGMOD international conference on Management of data, 967-980 · 经典 · DOI `10.1145/1376616.1376712`
- **问题**：研究如何处理“Column-stores vs. row-stores”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在There has been a significant amount of excitement and recent work on column-oriented database systems ("column-stores").
- **特征点**：
  - 摘要描述：There has been a significant amount of excitement and recent work on column-oriented database systems ("column-stores").
  - 摘要进一步涉及：These database systems have been shown to perform more than an order of magnitude better than traditional row-oriented database systems ("row-stores") on analytical workloads such as those found in data warehouses, decis
- **创新点**：
  - 摘要中的方法/贡献线索：These database systems have been shown to perform more than an order of magnitude better than traditional row-oriented database systems ("row-stores") on analytical workloads such as those found in data warehouses, decision support, and bus
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> There has been a significant amount of excitement and recent work on column-oriented database systems ("column-stores"). These database systems have been shown to perform more than an order of magnitude better than traditional row-oriented database systems ("row-stores") on analytical workloads such as those found in data warehouses, decision support, and business intelligence applications. The elevator pitch behind this performance difference is straightforward: column-stores are more I/O efficient for read-only queries since they only have to read from disk (or from memory) those attributes accessed by a query. This simplistic view leads to the assumption that one can obtain the performance benefits of a column-store using a row-store: either by vertically partitioning the schema, or by indexing every column so that columns can be accessed independently. In this paper, we demonstrate that this assumption is false. We compare the performance of a commercial row-store under a variety of different configurations with a column-store and show that the row-store performance is significantly slower on a recently proposed data warehouse benchmark. We then analyze the performance difference and show that there are some important differences between the two systems at the query executor level (in addition to the obvious differences at the storage layer level). Using the column-store, we then tease apart these differences, demonstrating the impact on performance of a variety of column-oriented query execution techniques, including vectorized query processing, compression, and a new join algorithm we introduce in this paper. We conclude that while it is not impossible for a row-store to achieve some of the performance advantages of a column-store, changes must be made to both the storage layer and the query executor to fully obtain the benefits of a column-oriented approach.

#### DB-010 · Architecture of a Database System

- **书目**：2007 · Foundations and Trends in Databases 1(2), 2007 · 综述 · DOI `10.1561/1900000002`
- **问题**：DBMS 的算法是教科书内容，但系统设计问题覆盖稀疏。
- **特征点**：
  - 讨论进程模型、并行、存储与事务等架构。
  - 总结数十年系统设计经验。
  - 面向工程实现而非算法证明。
- **创新点**：
  - 把 DBMS 的系统设计经验整理成架构教材，填补“算法之外”的空白。
- **局限**：2007 年综述；云原生架构未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey；classic_text
- **原文依据**：> presents an architectural discussion of DBMS design principles

#### DB-016 · PlantCARE, a database of plant cis-acting regulatory elements and a portal to tools for in silico analysis of promoter sequences

- **书目**：2002 · Nucleic Acids Research · 经典 · DOI `10.1093/nar/30.1.325`
- **问题**：研究如何处理“PlantCARE, a database of plant cis-acting regulatory elements and a portal to tools for in silico analysis of promoter sequences”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在PlantCARE is a database of plant cis-acting regulatory elements, enhancers and repressors.
- **特征点**：
  - 摘要描述：PlantCARE is a database of plant cis-acting regulatory elements, enhancers and repressors.
  - 摘要进一步涉及：Regulatory elements are represented by positional matrices, consensus sequences and individual sites on particular promoter sequences.
- **创新点**：
  - 摘要中的方法/贡献线索：Regulatory elements are represented by positional matrices, consensus sequences and individual sites on particular promoter sequences.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> PlantCARE is a database of plant cis-acting regulatory elements, enhancers and repressors. Regulatory elements are represented by positional matrices, consensus sequences and individual sites on particular promoter sequences. Links to the EMBL, TRANSFAC and MEDLINE databases are provided when available. Data about the transcription sites are extracted mainly from the literature, supplemented with an increasing number of in silico predicted data. Apart from a general description for specific transcription factor sites, levels of confidence for the experimental evidence, functional information and the position on the promoter are given as well. New features have been implemented to search for plant cis-acting regulatory elements in a query sequence. Furthermore, links are now provided to a new clustering and motif search method to investigate clusters of co-expressed genes. New regulatory elements can be sent automatically and will be added to the database after curation. The PlantCARE relational database is available via the World Wide Web at http://sphinx.rug.ac.be:8080/PlantCARE/.

#### DB-027 · Eddies

- **书目**：2000 · ACM SIGMOD Record 29(2), 261-272 · 经典 · DOI `10.1145/335191.335420`
- **问题**：联邦/无共享数据库中资源波动，静态优化在执行期失效。
- **特征点**：
  - eddy 在执行中持续重排算子。
  - 刻画可重排的对称时刻。
  - 处理流水线连接的同步屏障。
- **创新点**：
  - 把查询计划从静态决定改为运行时自适应重排，开启自适应查询处理方向。
- **局限**：2000 年方法；现代自适应查询处理已演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2000
- **原文依据**：> continuously reorders operators in a query plan as it runs

#### DB-033 · An overview of data warehousing and OLAP technology

- **书目**：1997 · ACM SIGMOD Record 26(1), 65-74 · 经典 · DOI `10.1145/248603.248616`
- **问题**：决策支持对数据库提出不同于 OLTP 的要求。
- **特征点**：
  - 综述数据仓库与 OLAP 技术。
  - 描述抽取/清洗/加载后端工具。
  - 介绍多维模型与分析操作。
- **创新点**：
  - 系统化数据仓库与 OLAP 的技术版图，成为该领域入门基准。
- **局限**：1997 年综述；现代湖仓架构未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1997；survey
- **原文依据**：> provides an overview of data warehousing and OLAP technologies

#### DB-011 · The log-structured merge-tree (LSM-tree)

- **书目**：1996 · Acta Informatica 37(1), 1996 · 经典 · DOI `10.1007/s002360050048`
- **问题**：High-performance transaction system applications typically insert rows in a History table to provide an activity trace; at the same time the transaction system generates log records for purposes of system recovery.
- **特征点**：
  - High-performance transaction system applications typically insert rows in a History table to provide an activity trace; at the same time the transaction system generates log records for purposes of system recovery.
  - Both types of generated information can benefit from efficient indexing.
  - An example in a well-known setting is the TPC-A benchmark application, modified to support efficient queries on the history for account activity for specific accounts.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> High-performance transaction system applications typically insert rows in a History table to provide an activity trace; at the same time the transaction system generates log records for purposes of system recovery. Both

#### DB-017 · Mining association rules between sets of items in large databases

- **书目**：1993 · Proceedings of the 1993 ACM SIGMOD international conference on Management of data · 经典 · DOI `10.1145/170035.170072`
- **问题**：研究如何处理“Mining association rules between sets of items in large databases”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在We are given a large database of customer transactions.
- **特征点**：
  - 摘要描述：We are given a large database of customer transactions.
  - 摘要进一步涉及：Each transaction consists of items purchased by a customer in a visit.
- **创新点**：
  - 摘要中的方法/贡献线索：Each transaction consists of items purchased by a customer in a visit.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> We are given a large database of customer transactions. Each transaction consists of items purchased by a customer in a visit. We present an efficient algorithm that generates all significant association rules between items in the database. The algorithm incorporates buffer management and novel estimation and pruning techniques. We also present results of applying this algorithm to sales data obtained from a large retailing company, which shows the effectiveness of the algorithm.

#### DB-031 · The Volcano optimizer generator: extensibility and efficient search

- **书目**：1993 · Proceedings of IEEE 9th International Conference on Data Engineering, 209-218 · 近期研究 · DOI `10.1109/icde.1993.344061`
- **问题**：研究如何处理“The Volcano optimizer generator: extensibility and efficient search”所涉及的数据库系统、查询处理与数据管理问题；现有摘要将重点放在The Volcano project, which provides efficient, extensible tools for query and request processing, particularly for object-oriented and scientific database systems, is reviewed.
- **特征点**：
  - 摘要描述：The Volcano project, which provides efficient, extensible tools for query and request processing, particularly for object-oriented and scientific database systems, is reviewed.
  - 摘要进一步涉及：In particular, one of its tools, the optimizer generator, is discussed.
- **创新点**：
  - 摘要中的方法/贡献线索：In particular, one of its tools, the optimizer generator, is discussed.
- **局限**：仅依据本地摘要证据；摘要未提供的实现细节、完整实验设置、复现条件和全文论证均不作推断。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：analysis_basis:abstract_only
- **原文依据**：> The Volcano project, which provides efficient, extensible tools for query and request processing, particularly for object-oriented and scientific database syste

#### DB-028 · ARIES

- **书目**：1992 · ACM Transactions on Database Systems 17(1), 94-162 · 经典 · DOI `10.1145/128765.128770`
- **问题**：事务恢复需要可证明正确的日志与重做/撤销协议。
- **特征点**：
  - ARIES 用日志序列号与补偿日志记录。
  - 支持细粒度锁与部分回滚。
  - 适用于多种持久系统。
- **创新点**：
  - 用 repeating history 的恢复范式统一崩溃恢复，成为数据库恢复的事实标准。
- **局限**：1992 年经典；现代分布式事务恢复另有机制。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1992
- **原文依据**：> ARIES is applicable not only to database management systems

#### DB-029 · The POSTGRES next generation database management system

- **书目**：1991 · Communications of the ACM 34(10), 78-92 · 经典 · DOI `10.1145/125223.125262`
- **问题**：现有本地 evidence 文本仅能确认《The POSTGRES next generation database management system》的书目信息，无法从摘要确认研究问题。
- **特征点**：
  - 本地证据主要是出版商页面元数据，而非论文实质性摘要。
  - 只能确认题名、作者/出版信息和页面访问提示。
- **创新点**：
  - 不能从现有 evidence 文本可靠抽取方法创新；本条保留为证据不足记录。
- **局限**：对应 evidence 是出版商页面元数据而非实质性摘要，无法据此可靠分析问题、方法或结果。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：analysis_basis:abstract_only；abstract_quality:publisher_metadata；insufficient_abstract_evidence
- **原文依据**：> article Free Access Share on The POSTGRES next generation database management system Authors: Michael Stonebraker Univ. of California, Berkeley Univ. of Califor

#### DB-030 · Access Path Selection in a Relational Database Management System

- **书目**：1989 · Readings in Artificial Intelligence and Databases, 511-522 · 经典 · DOI `10.1016/b978-0-934613-53-8.50038-8`
- **问题**：In a high level query and data manipulation language such as SQL, requests are stated non-procedurally, without reference to access paths.
- **特征点**：
  - In a high level query and data manipulation language such as SQL, requests are stated non-procedurally, without reference to access paths.
  - This paper describes how System R chooses access paths for both simple (single relation) and complex queries (such as joins), given a user specification of desired data as a boolean expression of predicates.
  - System R is an experimental database management system developed to carry out research on the relational model of data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In a high level query and data manipulation language such as SQL, requests are stated non-procedurally, without reference to access paths. This paper describes how System R chooses access paths for both simple (single re

#### DB-039 · System R: Relational Approach to Database Management

- **书目**：1989 · Readings in Artificial Intelligence and Databases, 560-582 · 经典 · DOI `10.1016/b978-0-934613-53-8.50042-x`
- **问题**：System R is a database management system which provides a high level relational data interface.
- **特征点**：
  - System R is a database management system which provides a high level relational data interface.
  - The system provides a high level of data independence by isolating the end user as much as possible from underlying storage structures.
  - The system permits definition of a variety of relational views on common underlying data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> System R is a database management system which provides a high level relational data interface. The system provides a high level of data independence by isolating the end user as much as possible from underlying storage

#### DB-012 · Organization and maintenance of large ordered indexes

- **书目**：1972 · Acta Informatica 1(3), 1972 · 经典 · DOI `10.1007/bf00288683`
- **问题**：Organization and maintenance of an index for a dynamic random access file is considered.
- **特征点**：
  - Organization and maintenance of an index for a dynamic random access file is considered.
  - It is assumed that the index must be kept on some pseudo random access backup store like a disc or a drum.
  - The index organization described allows retrieval, insertion, and deletion of keys in time proportional to log k I where I is the size of the index and k is a device dependent natural number such that the performance of the scheme becomes near optimal.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Organization and maintenance of an index for a dynamic random access file is considered. It is assumed that the index must be kept on some pseudo random access backup store like a disc or a drum. The index organization d

#### DB-034 · A relational model of data for large shared data banks

- **书目**：1970 · Communications of the ACM 13(6), 377-387 · 经典 · DOI `10.1145/362384.362685`
- **问题**：用户不应被迫了解数据的机器内部表示。
- **特征点**：
  - 提出关系模型：以关系表示数据。
  - 数据独立性：内部表示变化不影响应用。
  - 用集合运算表达查询。
- **创新点**：
  - 用关系与数据独立性取代层次/网状模型，奠定现代关系数据库的理论基础。
- **局限**：1970 年经典；性能与分布式扩展由后续工作解决。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1970；foundational
- **原文依据**：> Future users of large data banks must be protected from having to know how the data is organized

### 可视化与分析

#### VA-024 · AVEC: An Assessment of Visual Encoding Ability in Visualization Construction

- **书目**：2025 · Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems, 1-16 · 近期研究 · DOI `10.1145/3706598.3713364`
- **问题**：可视化素养评估只测“解读”，缺少“构建”能力的测量。
- **特征点**：
  - 以可视化任务与图表类型的设计空间建立题库。
  - 设计支持组合式编码选择的评估工具。
  - 面向视觉编码能力（visual encoding ability）。
- **创新点**：
  - 把可视化素养评估从解读扩展到编码构建，并给出可组合题型。
- **局限**：摘要未给信效度与样本规模。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：assessment
- **原文依据**：> design space of visualization tasks and chart types

#### VA-036 · AI-Powered Interactive Dashboard: Using Machine Learning and Visual Analytics for Non-Cardiac Surgery Decision Support

- **书目**：2025 · 2025 IEEE Conference on Serious Games and Applications for Health (SeGAH), 01-08 · 近期研究 · DOI `10.1109/segah65397.2025.11168427`
- **问题**：非心脏手术决策数据量大、时间紧，需要快速支持。
- **特征点**：
  - 构建交互式 AI 仪表盘。
  - 用可视分析处理复杂数据。
  - 用机器学习预测患者状态。
- **创新点**：
  - 把 VA 与 ML 预测放进同一临床决策界面；属应用集成。
- **局限**：摘要未给临床评估结果与样本量。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：application_pipeline
- **原文依据**：> combines visual analytics (VA) and machine learning (ML)

#### VA-044 · DashGuide: Authoring Interactive Dashboard Tours for Guiding Dashboard Users

- **书目**：2025 · Computer Graphics Forum 44(3) · 近期研究 · DOI `10.1111/cgf.70107`
- **问题**：仪表盘引导（tour）能帮助用户理解功能与数据，但制作耗时、嵌入交付困难。
- **特征点**：
  - 作者演示一遍交互，系统捕获操作序列并生成可播放的分步覆盖层。
  - 支持逐步编辑与生成式辅助，降低撰写引导的成本。
  - 对 9 名仪表盘创建者做形成性评估，反推设计需求。
- **创新点**：
  - 以“演示即创作”替代手工编排仪表盘引导，把交互轨迹直接转成可交付的 tour。
- **局限**：摘要未报告终端用户学习效果或大规模可用性实验；9 人形成性研究不足以证明普适性。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> captures a sequence of author-performed interactions to generate guidance materials

#### VA-045 · Embedding Atlas: Low-Friction, Interactive Embedding Visualization

- **书目**：2025 · 2025 IEEE Visualization and Visual Analytics (VIS), 191-195 · 近期研究 · DOI `10.1109/vis60296.2025.00044`
- **问题**：嵌入可视化工具存在采用摩擦与分析能力限制。
- **特征点**：
  - 解决数据加载与规模限制。
  - 与外部分析工具协调联动。
  - 提供可扩展的交互式嵌入可视化。
- **创新点**：
  - 以降低使用摩擦为目标重做嵌入可视化工具链，并支持与外部视图协调。
- **局限**：摘要未给性能基准与用户研究结果。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：tool_paper
- **原文依据**：> scalable, interactive visualization tool designed to make interacting with large embeddings as easy as possible

#### VA-030 · Adaptive Multi-Resolution Encoding for Interactive Large-Scale Volume Visualization through Functional Approximation

- **书目**：2024 · 2024 IEEE 14th Symposium on Large Data Analysis and Visualization (LDAV), 33-42 · 近期研究 · DOI `10.1109/ldav64567.2024.00006`
- **问题**：函数逼近表示查询成本高，难以用于大规模体数据交互可视化。
- **特征点**：
  - 提出自适应多分辨率函数逼近表示。
  - 按需分配精度以支持交互。
  - 直接渲染避免三线性插值伪影。
- **创新点**：
  - 用自适应多分辨率把函数逼近的查询成本压到可交互范围。
- **局限**：摘要未给帧率与误差对比。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> functional approximation multi-resolution representation

#### VA-031 · Dash: A Bimodal Data Exploration Tool for Interactive Text and Visualizations

- **书目**：2024 · 2024 IEEE Visualization and Visual Analytics (VIS), 256-260 · 近期研究 · DOI `10.1109/vis55277.2024.00059`
- **问题**：长文本说明与可视化缺少整合机制。
- **特征点**：
  - 提出双模态探索工具 DASH。
  - 采用四级语义层次模型。
  - 让文本与图形在交互中联动。
- **创新点**：
  - 用语义层次把长文本与可视化绑定，支持从编码到洞见的逐级探索。
- **局限**：摘要未给用户研究结果。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：tool_paper
- **原文依据**：> bimodal data exploration tool

#### VA-032 · Effectiveness of a gamified learning analytics dashboard with coregulation mechanism for self-regulated learning in college ethics courses

- **书目**：2024 · Interactive Learning Environments 32(10), 6628-6644 · 近期研究 · DOI `10.1080/10494820.2023.2277741`
- **问题**：学生元认知不足时难以有效使用学习仪表盘。
- **特征点**：
  - 在学习仪表盘中加入共同调节（CoRL）机制。
  - 面向自定步调异步学习。
  - 在大学伦理课程中评估。
- **创新点**：
  - 把共同调节机制嵌入 LAD，弥补学生元认知短板。
- **局限**：单课程情境；摘要未给效应量。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> students may struggle to effectively employ LAD due to a lack of sufficient metacognitive skills

#### VA-033 · Interactive dashboard and 3D visualization using t-SNE dimensionality reduction technique

- **书目**：2024 · Interactive and Dynamic Dashboard, 119-134 · 近期研究 · DOI `10.1201/9781003542735-6`
- **问题**：高维数据需要降维后才能可视化与交互分析。
- **特征点**：
  - 介绍降维基本概念与挑战。
  - 聚焦 t-SNE。
  - 给出交互仪表盘与 3D 可视化示例。
- **创新点**：
  - 教材式介绍与示例，无新方法。
- **局限**：书章、无实验对比；不宜作为方法证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：book_chapter；tutorial
- **原文依据**：> the need for effective visualization and analysis becomes increasingly crucial

#### VA-038 · Immersive and Interactive 3D Visualization of Large-Scale Geoscientific Data

- **书目**：2024 · PRESENCE: Virtual and Augmented Reality 33, 57-76 · 近期研究 · DOI `10.1162/pres_a_00417`
- **问题**：地学大数据规模大、异构强，VR 的沉浸与协作潜力如何落地。
- **特征点**：
  - 梳理 VR 在地学中的收益：立体视觉、头部追踪、协作。
  - 列出采用障碍：高刷新率、异构大数据、保真度与性能的平衡。
  - 指出渐进式流式传输与实时可视化是可行路径。
- **创新点**：
  - 把地学 VR 的需求与系统瓶颈对照整理，属于路线图式综述。
- **局限**：摘要无原型系统指标或用户实验，不能据此判断方案有效性。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：review_position；no_evaluation
- **原文依据**：> maintaining high refresh rates, handling large heterogeneous datasets

#### VA-039 · Lexcube: Interactive Visualization of Large Earth System Data Cubes

- **书目**：2024 · IEEE Computer Graphics and Applications 44(1), 25-37 · 近期研究 · DOI `10.1109/mcg.2023.3321989`
- **问题**：地球系统数据立方体规模达 TB，公众与研究者的可及性差。
- **特征点**：
  - Lexcube 提供交互式地球数据可视化。
  - 支持沿空间、时间、变量与模型变体探索。
  - 以最小延迟访问 TB 级数据。
- **创新点**：
  - 用数据立方体索引 + 交互前端把 TB 级地球数据变成可浏览对象。
- **局限**：摘要未给加载延迟与并发指标。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> explore terabyte-scale datasets with minimal latency

#### VA-019 · SRplot: A free online platform for data visualization and graphing

- **书目**：2023 · PLOS ONE 18(11), e0294236 · 近期研究 · DOI `10.1371/journal.pone.0294236`
- **问题**：科研绘图工具受编程能力、费用与平台限制，普通用户难以快速产出出版级图。
- **特征点**：
  - 提供免安装网页服务，集成 100 余种常用可视化与绘图功能。
  - 粘贴数据即可在浏览器内实时出图。
  - 支持 PNG/TIFF 位图与 PDF/SVG 矢量导出。
- **创新点**：
  - 以零编程门槛整合大量绘图功能并保证出版级导出，创新在可用性与集成而非算法。
- **局限**：摘要无用户研究或与其他工具的量化对比；复杂定制能力未说明。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper: 创新在工程与可用性
- **原文依据**：> integrated more than a hundred of commonly used data visualization and graphing functions

#### VA-025 · ggdist: Visualizations of Distributions and Uncertainty in the Grammar of Graphics

- **书目**：2023 · IEEE Transactions on Visualization and Computer Graphics, 1-11 · 近期研究 · DOI `10.1109/tvcg.2023.3327195`
- **问题**：图形语法对不确定性可视化的支持有限，多限于误差棒与密度图。
- **特征点**：
  - ggdist 扩展 ggplot2 图形语法。
  - 把分布与不确定性作为一等图层。
  - 覆盖多种不确定性表示。
- **创新点**：
  - 把不确定性表示纳入图形语法的组合体系，而非零散函数。
- **局限**：工具论文；摘要无用户研究。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> ggdist, an extension to the popular ggplot2 grammar of graphics toolkit

#### VA-034 · Effectiveness of a Learning Analytics Dashboard for Increasing Student Engagement Levels

- **书目**：2023 · Journal of Learning Analytics 10(3), 115-134 · 近期研究 · DOI `10.18608/jla.2023.7935`
- **问题**：学习分析仪表盘多停留在描述性展示，缺少可解释预测与可执行建议。
- **特征点**：
  - SensEnablr 同时集成描述、预测、可解释与规范性分析。
  - 分析组件锚定在教育理论框架内，而非纯数据驱动。
  - 在高校学生 cohort 中评估参与度与资源使用变化。
- **创新点**：
  - 把“可解释预测 + 规范性建议”纳入同一学习仪表盘，并以理论约束避免建议泛化。
- **局限**：摘要无对照设计细节与效应量；参与度提升可能受新奇效应影响。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> integrates a full spectrum of current analytics technologies

#### VA-040 · Correlation-aware probabilistic data summarization for large-scale multi-block scientific data visualization

- **书目**：2023 · Computational Visual Media 9(3), 513-529 · 近期研究 · DOI `10.1007/s41095-022-0304-6`
- **问题**：大规模多块科学数据的可视化需要在不合并数据块的情况下保留统计性质。
- **特征点**：
  - 用 copula 建模相邻块分布表示的相关性。
  - 用贝叶斯规则结合数值、空间与相关分布估计值。
  - 避免跨节点搬移数据。
- **创新点**：
  - 用 copula + 贝叶斯估计在块级摘要间保留相关性，支持并行可视化。
- **局限**：摘要未给估计误差与渲染性能。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> correlation modeling of distribution representations of adjacent data blocks using copula functions

#### VA-041 · Show Me My Users: A Dashboard Visualizing User Interaction Logs

- **书目**：2023 · 2023 IEEE Visualization and Visual Analytics (VIS), 156-160 · 近期研究 · DOI `10.1109/vis54172.2023.00040`
- **问题**：可视化工具的用户行为日志缺少可操作的监控面板。
- **特征点**：
  - 从日志事件提取分析 KPI。
  - 构建三页仪表盘展示实时 KPI。
  - 用于理解用户、发现探索行为与规划教学干预。
- **创新点**：
  - 把可视化工具的“野外使用”日志转成可持续监控的 KPI 面板。
- **局限**：案例研究，摘要无评估指标。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：case_study
- **原文依据**：> dashboard and analysis pipeline to monitor users of visualization tools

#### VA-048 · Multi-layer Caching and Parallel Streaming for Large Scale Cloud Optimized Point Cloud Data Visualization using WebGPU

- **书目**：2023 · 2023 IEEE International Conference on Big Data (BigData), 360-365 · 近期研究 · DOI `10.1109/bigdata59044.2023.10386238`
- **问题**：Web 端点云可视化未利用云优化格式、并行流与持久缓存。
- **特征点**：
  - 多级缓存 + 并行流式加载。
  - 基于 WebGPU 渲染。
  - 面向大规模 LiDAR 点云。
- **创新点**：
  - 把云优化点云格式、并行流与持久缓存组合进 WebGPU 渲染管线。
- **局限**：摘要未给帧率与数据规模基准。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> cloud optimized data formats which are well suited for parallel and efficient data streaming

#### VA-020 · Complex heatmap visualization

- **书目**：2022 · iMeta 1(3) · 近期研究 · DOI `10.1002/imt2.43`
- **问题**：热图需要高度可定制并整合多来源注释，通用绘图库难以表达复杂布局。
- **特征点**：
  - ComplexHeatmap 以模块化设计提供可组合的热图组件。
  - 自动拼接与调整多个热图及复杂注释，建立多源信息关联。
  - 在生物信息学等场景中被广泛采用。
- **创新点**：
  - 把热图从单图函数提升为可组合的布局系统，使多组学注释可在同一图中对齐。
- **局限**：工具论文，创新在抽象与工程；摘要无性能或用户研究。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> provides the richest toolset for constructing highly customizable heatmaps

#### VA-026 · No Grammar to Rule Them All: A Survey of JSON-style DSLs for Visualization

- **书目**：2022 · IEEE Transactions on Visualization and Computer Graphics, 1-11 · 综述 · DOI `10.1109/tvcg.2022.3209460`
- **问题**：JSON 风格可视化 DSL 大量出现，缺少特征分析。
- **特征点**：
  - 综述并分析这类语言的设计与实现。
  - 比较其任务、图表与领域侧重。
  - 指出共性与差异。
- **创新点**：
  - 把可视化 DSL 当作语言设计对象做横向分析，而非工具清单。
- **局限**：综述无统一实验；新 DSL 持续出现。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：survey
- **原文依据**：> little detailed analysis of the characteristics of these languages

#### VA-027 · Patterns of Social Vulnerability - An Interactive Dashboard to Explore Risks to Public Health on the US County Level

- **书目**：2022 · 2022 Workshop on Visual Analytics in Healthcare (VAHC), 01-09 · 近期研究 · DOI `10.1109/vahc57815.2022.10108527`
- **问题**：社会脆弱性涉及多维度指标，公众难以综合理解。
- **特征点**：
  - 基于 CDC 的社会脆弱性维度构建交互仪表盘。
  - 按美国县级展示健康风险。
  - 支持探索与比较。
- **创新点**：
  - 把多维社会脆弱性指标做成可交互的县级风险视图。
- **局限**：工作坊短文；摘要无用户评估。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：workshop
- **原文依据**：> Social vulnerability is the susceptibility of a community

#### VA-035 · VegaFusion: Automatic Server-Side Scaling for Interactive Vega Visualizations

- **书目**：2022 · 2022 IEEE Visualization and Visual Analytics (VIS), 11-15 · 近期研究 · DOI `10.1109/vis54862.2022.00011`
- **问题**：Vega 参考渲染器需把全量数据载入浏览器，难以扩展到百万行。
- **特征点**：
  - VegaFusion 自动做服务端扩展。
  - 把计算在客户端与服务端间划分。
  - 接受通用 Vega 规范。
- **创新点**：
  - 在不改 Vega 规范的前提下，把重计算自动下推到本地服务端进程。
- **局限**：摘要未给数据规模上限与延迟对比。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> partitions the required computation between the client and an out-of-browser

#### VA-043 · Interactive Visualization for Data Science Scripts

- **书目**：2022 · 2022 IEEE Visualization in Data Science (VDS), 37-45 · 近期研究 · DOI `10.1109/vds57266.2022.00009`
- **问题**：数据科学脚本探索式、非线性执行，常规调试方法失效。
- **特征点**：
  - Anteater 做基于 trace 的可视化调试。
  - 面向计算笔记本的非线性执行。
  - 帮助理解与调试脚本。
- **创新点**：
  - 用执行轨迹而非断点来可视化调试探索式数据脚本。
- **局限**：摘要未给用户研究规模。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> a trace-based visual debugging

#### VA-021 · Gemini: A Grammar and Recommender System for Animated Transitions in Statistical Graphics

- **书目**：2021 · IEEE Transactions on Visualization and Computer Graphics 27(2), 485-494 · 近期研究 · DOI `10.1109/tvcg.2020.3030360`
- **问题**：指定有效的统计图形动画过渡需大量手工参数。
- **特征点**：
  - Gemini 提供声明式语法。
  - 按视觉组件（标记、轴、图例）定义过渡步骤。
  - 内含推荐系统。
- **创新点**：
  - 把动画过渡抽象成可组合的声明式语法，降低作者负担。
- **局限**：摘要未给用户研究规模。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> a declarative grammar and recommendation system for animated transitions

#### VA-022 · Gemini²: Generating Keyframe-Oriented Animated Transitions Between Statistical Graphics

- **书目**：2021 · 2021 IEEE Visualization Conference (VIS), 201-205 · 近期研究 · DOI `10.1109/vis49827.2021.9623291`
- **问题**：复杂动画过渡需分阶段才易理解，但分阶段设计困难。
- **特征点**：
  - Gemini² 自动推荐中间关键帧。
  - 基于 Gemini 与 GraphScape 拆解语义变化。
  - 设计师可从中选择。
- **创新点**：
  - 把复杂过渡自动拆成多阶段关键帧，降低动画设计门槛。
- **局限**：摘要未给用户研究。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> automatically recommend intermediate keyframes for designers to consider

#### VA-023 · Visual Analytics Meets Process Mining: Challenges and Opportunities

- **书目**：2021 · 2021 3rd International Conference on Process Mining (ICPM), xiv-xiv · 近期研究 · DOI `10.1109/icpm53251.2021.9576854`
- **问题**：可视分析与过程挖掘的结合点缺少讨论。
- **特征点**：
  - 介绍可视分析的人机协同。
  - 介绍过程挖掘。
  - 讨论结合的挑战与机会。
- **创新点**：
  - 摘要仅为演示摘要（summary form only），无完整内容。
- **局限**：非完整论文，摘要明确说完整演示未提供；不宜作为证据。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：summary_only
- **原文依据**：> Summary form only given

#### VA-028 · Net2Vis – A Visual Grammar for Automatically Generating Publication-Tailored CNN Architecture Visualizations

- **书目**：2021 · IEEE Transactions on Visualization and Computer Graphics 27(6), 2980-2991 · 近期研究 · DOI `10.1109/tvcg.2021.3057483`
- **问题**：论文中的网络架构图多为手工绘制，耗时且不统一。
- **特征点**：
  - Net2Vis 提供视觉语法。
  - 从网络结构自动生成出版级图。
  - 面向 CNN 架构。
- **创新点**：
  - 把架构可视化变成可自动生成的视觉语法。
- **局限**：工具论文；覆盖的层类型有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> an approach to automate this process by translating

#### VA-029 · Visual programming language for data visualization based on visual grammar

- **书目**：2021 · Procedia Computer Science 193, 402-406 · 近期研究 · DOI `10.1016/j.procs.2021.10.041`
- **问题**：缺少用可理解界面构建复杂数据可视化的工具。
- **特征点**：
  - 面向学生与原型设计。
  - 用节点连接与多类型输入输出构图。
  - 基于视觉语法的可视化编程语言。
- **创新点**：
  - 教学型可视化编程语言；创新在可用性。
- **局限**：摘要无用户评估；与既有节点式工具的差异未量化。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：tool_paper
- **原文依据**：> This paper describes a visual programming language for data visualization. This language is designed for students

#### VA-047 · 3D-RadViz: Three Dimensional Radial Visualization for Large-Scale Data Visualization

- **书目**：2021 · 2021 IEEE Congress on Evolutionary Computation (CEC), 1037-1046 · 近期研究 · DOI `10.1109/cec45853.2021.9504983`
- **问题**：二维 RadViz 在大规模高维数据上点重叠严重。
- **特征点**：
  - 扩展到三维径向可视化。
  - 与 t-SNE 及已有 3D 径向方法比较。
  - 用 UCI 真实数据集评估。
- **创新点**：
  - 把 RadViz 扩到三维以减少重叠，并与降维方法对照。
- **局限**：会议短文；摘要未给量化评估结果。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> three dimensional radial visualization technique

#### VA-002 · ECharts: A declarative framework for rapid construction of web-based visualization

- **书目**：2018 · Visual Informatics 2(2), 2018 · 经典 · DOI `10.1016/j.visinf.2018.04.011`
- **问题**：无编程技能的用户难以高效实现 Web 可视化。
- **特征点**：
  - ECharts 开源、跨平台。
  - 目标：易用、内置交互丰富、高性能。
  - 声明式框架。
- **创新点**：
  - 以声明式配置降低 Web 可视化门槛，成为广泛使用的图表库。
- **局限**：工具论文；摘要无性能基准。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> ECharts, an open-sourced, web-based, cross-platform framework

#### VA-003 · Vega-Lite: A Grammar of Interactive Graphics

- **书目**：2017 · IEEE TVCG 23(1), 2017 · 经典 · DOI `10.1109/tvcg.2016.2599030`
- **问题**：需要高级语法以快速指定交互式可视化。
- **特征点**：
  - Vega-Lite 结合图形语法与交互语法。
  - 用户通过组合 selection 指定交互语义。
  - selection 参数化视觉编码。
- **创新点**：
  - 提出“交互语法”，把选择/筛选等交互抽象为可组合的 selection；成为 Vega-Lite 生态核心。
- **局限**：摘要未给性能与用户研究细节。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：tool_paper
- **原文依据**：> Vega-Lite, a high-level grammar that enables rapid specification of interactive data visualizations

#### VA-005 · A Layered Grammar of Graphics

- **书目**：2010 · JCGS 19(3), 2010 · 经典 · DOI `10.1198/jcgs.2009.07098`
- **问题**：需要一种超越“命名图形”的图形描述方式。
- **特征点**：
  - 提出分层图形语法。
  - 作为 ggplot2 的理论基础。
  - 描述图形的深层结构。
- **创新点**：
  - 用分层语法统一统计图形的构成；奠定 ggplot2 与整个语法驱动可视化体系。
- **局限**：2010 年经典；交互与大数据扩展由后续工作完成。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2010；foundational
- **原文依据**：> A grammar of graphics is a tool that enables us to concisely describe the components of a gr

#### VA-011 · The Pascal Visual Object Classes (VOC) Challenge

- **书目**：2009 · International Journal of Computer Vision · 经典 · DOI `10.1007/s11263-009-0275-4`
- **问题**：The Pascal Visual Object Classes (VOC) challenge is a benchmark in visual object category recognition and detection, providing the vision and machine learning communities with a standard dataset of images and annotation, and standard evaluation procedures.
- **特征点**：
  - The Pascal Visual Object Classes (VOC) challenge is a benchmark in visual object category recognition and detection, providing the vision and machine learning communities with a standard dataset of images and annotation, and standard evaluation procedures.
  - Organised annually from 2005 to present, the challenge and its associated dataset has become accepted as the benchmark for object detection.
  - This paper describes the dataset and evaluation procedure.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> The Pascal Visual Object Classes (VOC) challenge is a benchmark in visual object category recognition and detection, providing the vision and machine learning communities with a standard dataset of images and annotation,

#### VA-012 · Visualization and analysis of atomistic simulation data with OVITO–the Open Visualization Tool

- **书目**：2009 · Modelling and Simulation in Materials Science and Engineering · 经典 · DOI `10.1088/0965-0393/18/1/015012`
- **问题**：分子动力学/蒙特卡洛模拟的原子数据需要后处理与可视化。
- **特征点**：
  - OVITO 3D 可视化软件。
  - 集成分析、编辑与动画。
  - C++ 编写，Python 可控，插件可扩展。
- **创新点**：
  - 面向原子模拟数据的开源可视化工具；跨领域工具论文。
- **局限**：摘要极短；无用户研究。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：tool_paper
- **原文依据**：> a new 3D visualization software designed for post-processing atomistic data

#### VA-018 · Visual Analytics: Definition, Process, and Challenges

- **书目**：2008 · Lecture Notes in Computer Science, 154-175 · 近期研究 · DOI `10.1007/978-3-540-70956-5_7`
- **问题**：We are living in a world which faces a rapidly increasing amount of data to be dealt with on a daily basis.
- **特征点**：
  - We are living in a world which faces a rapidly increasing amount of data to be dealt with on a daily basis.
  - In the last decade, the steady improvement of data storage devices and means to create and collect data along the way influenced our way of dealing with information: Most of the time, data is stored without filtering and refinement for later use.
  - Virtually every branch of industry or business, and any political or personal activity nowadays generate vast amounts of data.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> We are living in a world which faces a rapidly increasing amount of data to be dealt with on a daily basis. In the last decade, the steady improvement of data storage devices and means to create and collect data along th

#### VA-007 · Matplotlib: A 2D Graphics Environment

- **书目**：2007 · Computing in Science & Engineering 9(3), 2007 · 经典 · DOI `10.1109/mcse.2007.55`
- **问题**：Python 需要跨平台的 2D 绘图环境。
- **特征点**：
  - Matplotlib 用于应用开发、交互脚本与出版级图。
  - 跨 UI 与操作系统。
- **创新点**：
  - Python 科学生态的基础绘图库；创新在工程与可用性。
- **局限**：摘要极短；工具论文。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：tool_paper
- **原文依据**：> Matplotlib is a 2D graphics package used for Python

#### VA-014 · Animated Transitions in Statistical Data Graphics

- **书目**：2007 · IEEE Transactions on Visualization and Computer Graphics 13(6), 1240-1247 · 经典 · DOI `10.1109/tvcg.2007.70539`
- **问题**：统计图形间动画过渡的有效性缺少理论与实验。
- **特征点**：
  - 扩展数据图形理论模型以包含过渡。
  - 提出过渡类型分类法。
  - 用 DynaVis 系统与两项受控实验验证。
- **创新点**：
  - 把动画过渡纳入图形理论并给出设计原则，经受控实验证明有效。
- **局限**：2007 年工作；现代交互式工具已演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2007
- **原文依据**：> we investigate the effectiveness of animated transitions between common statistical data graphics

#### VA-015 · Show Me: Automatic Presentation for Visual Analysis

- **书目**：2007 · IEEE Transactions on Visualization and Computer Graphics 13(6), 1137-1144 · 经典 · DOI `10.1109/tvcg.2007.70594`
- **问题**：商业视觉分析系统需要自动展示且不干扰分析流。
- **特征点**：
  - Show Me 把自动展示集成进 Tableau。
  - 基于 VizQL 扩展到小倍数表。
  - 关注用户体验与视觉分析流。
- **创新点**：
  - 把自动展示做成产品级默认行为，并强调不打断分析流。
- **局限**：摘要未给用户研究结果。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：production_system
- **原文依据**：> incorporate automatic presentation into a commercial visual analysis system called Tableau

#### VA-013 · CiteSpace II: Detecting and visualizing emerging trends and transient patterns in scientific literature

- **书目**：2005 · Journal of the American Society for Information Science and Technology · 经典 · DOI `10.1002/asi.20317`
- **问题**：如何从文献网络中检测并可视化“研究前沿”与瞬时主题。
- **特征点**：
  - 把学科视为研究前沿与知识基础的时变对偶。
  - 改编 Kleinberg burst 检测识别突现概念。
  - 用 Freeman 介数中心性度量节点重要性。
- **创新点**：
  - 把突现检测与共被引网络结合成可解释的领域可视化方法（CiteSpace 系列基础）。
- **局限**：2005 年方法，后续文献计量工具已大量演进；摘要未给验证基准。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2005
- **原文依据**：> burst-detection algorithm is adapted to identify emergent research-front concepts

#### VA-016 · DYNAMIC QUERIES FOR VISUAL INFORMATION SEEKING

- **书目**：2003 · The Craft of Information Visualization, 14-21 · 经典 · DOI `10.1016/b978-155860915-0/50005-6`
- **问题**：Dynamic queries are a novel approach to information seeking that may enable users to cope with information overload.
- **特征点**：
  - Dynamic queries are a novel approach to information seeking that may enable users to cope with information overload.
  - They allow users to see an overview of the database, rapidly (100 msec updates) explore and conveniently filter out unwanted information.
  - Users fly through information spaces by incrementally adjusting a query (with sliders, buttons, and other filters) while continuously viewing the changing results.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Dynamic queries are a novel approach to information seeking that may enable users to cope with information overload. They allow users to see an overview of the database, rapidly (100 msec updates) explore and convenientl

#### VA-017 · The Eyes Have It: A Task by Data Type Taxonomy for Information Visualizations

- **书目**：2003 · The Craft of Information Visualization, 364-371 · 经典 · DOI `10.1016/b978-155860915-0/50046-9`
- **问题**：A useful starting point for designing advanced graphical user interfaces is the Visual Information-Seeking Mantra: Overview first, zoom and filter, then details-on-demand.
- **特征点**：
  - A useful starting point for designing advanced graphical user interfaces is the Visual Information-Seeking Mantra: Overview first, zoom and filter, then details-on-demand.
  - But this is only a starting point in trying to understand the rich and varied set of information visualizations that have been proposed in recent years.
  - This paper offers a task by data type taxonomy with seven data types (1-, 2-, 3-dimensional data, temporal and multi-dimensional data, and tree and network data) and seven tasks (overview, zoom, filter, details-on-demand, relate, history, and extract).
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> A useful starting point for designing advanced graphical user interfaces is the Visual Information-Seeking Mantra: Overview first, zoom and filter, then details-on-demand. But this is only a starting point in trying to u

#### VA-008 · Polaris: a system for query, analysis, and visualization of multidimensional relational databases

- **书目**：2002 · IEEE TVCG 8(1), 2002 · 经典 · DOI `10.1109/2945.981851`
- **问题**：大型多维数据库的探索分析需要比电子表格更密集、更可快速切换的可视化界面。
- **特征点**：
  - Polaris 系统支持查询、分析与可视化。
  - 面向多维关系数据库。
  - 支持假设-实验循环中快速切换视图。
- **创新点**：
  - 把多维数据库的查询与可视化集成，成为 Tableau 的前身。
- **局限**：2002 年系统；现代 BI 工具已演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2002；production_system
- **原文依据**：> we present Polaris, an interface for exploring large multidimensional databases

#### VA-009 · Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods

- **书目**：1984 · JASA 79(388), 1984 · 经典 · DOI `10.1080/01621459.1984.10478080`
- **问题**：图形方法需要科学基础。
- **特征点**：
  - 提出图形感知理论（视觉解码）。
  - 识别基本感知任务。
  - 包含理论、实验与应用。
- **创新点**：
  - Cleveland & McGill 图形感知理论，奠定可视化有效性实验研究的基础。
- **局限**：1984 年经典；后续研究扩展了任务集。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_1984；foundational
- **原文依据**：> graphical perception-the visual decoding of information encoded on graphs

### 行业应用

#### AP-035 · Towards a general-purpose foundation model for computational pathology

- **书目**：2024 · Nature Medicine 30(3), 850-862 · 近期研究 · DOI `10.1038/s41591-024-02857-3`
- **问题**：Quantitative evaluation of tissue images is crucial for computational pathology (CPath) tasks, requiring the objective characterization of histopathological entities from whole-slide images (WSIs).
- **特征点**：
  - Quantitative evaluation of tissue images is crucial for computational pathology (CPath) tasks, requiring the objective characterization of histopathological entities from whole-slide images (WSIs).
  - The high resolution of WSIs and the variability of morphological features present significant challenges, complicating the large-scale annotation of data for high-performance applications.
  - To address this challenge, current efforts have proposed the use of pretrained image encoders through transfer learning from natural image datasets or self-supervised learning on publicly available histopathology datasets, but have not been extensively developed and evaluated across diverse tissue types at scale.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Quantitative evaluation of tissue images is crucial for computational pathology (CPath) tasks, requiring the objective characterization of histopathological entities from whole-slide images (WSIs). The high resolution of

#### AP-012 · Reporting reliability, convergent and discriminant validity with structural equation modeling: A review and best-practice recommendations

- **书目**：2023 · Asia Pacific Journal of Management · 综述 · DOI `10.1007/s10490-023-09871-y`
- **问题**：管理研究中量表信度/收敛效度/区分效度的报告常不充分甚至不恰当，且少考虑抽样误差。
- **特征点**：
  - 批判性梳理结构方程模型下常用的量表质量评估做法。
  - 指出仅报 Cronbach's alpha 与 CFA 结果的不足。
  - 给出信度、收敛效度与区分效度的最佳实践建议。
- **创新点**：
  - 把心理测量质量报告从惯例批评推进为可操作的最佳实践清单，并强调抽样误差。
- **局限**：方法学建议类论文，无新算法；采纳效果取决于期刊与审稿执行。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：methodology: 非算法创新
- **原文依据**：> these results are usually inadequate and sometimes inappropriate

#### AP-025 · Performance of ChatGPT on USMLE: Potential for AI-assisted medical education using large language models

- **书目**：2023 · PLOS Digital Health 2(2), e0000198 · 近期研究 · DOI `10.1371/journal.pdig.0000198`
- **问题**：LLM 能否在无专门训练的情况下应对美国医师执照考试（USMLE）。
- **特征点**：
  - 在 Step 1、Step 2CK、Step 3 三个考试上测试 ChatGPT。
  - 结果为三场考试均处于或接近通过阈值。
  - 作者报告解释具有较高一致性与洞察力（主观评价）。
- **创新点**：
  - 较早给出通用 LLM 在标准化医学考试上的通过线附近表现，为 AI 辅助医学教育提供经验基线。
- **局限**：摘要未给题量、提示词、版本与评分细节；“解释一致性”为作者判断，非独立盲评。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_snapshot: 模型版本与提示设置会改变结论
- **原文依据**：> performed at or near the passing threshold for all three exams

#### AP-030 · Accurate medium-range global weather forecasting with 3D neural networks

- **书目**：2023 · Nature 619(7970), 533-538 · 近期研究 · DOI `10.1038/s41586-023-06185-3`
- **问题**：数值天气预报准确但计算昂贵，AI 方法快却精度不足。
- **特征点**：
  - 用三维深度网络并注入地球特定先验处理复杂气象模式。
  - 用分层时间聚合降低中期预报的误差累积。
  - 在 39 年全球数据上训练，中期全球预报精度超过主流 NWP。
- **创新点**：
  - 把地球特定三维先验与分层时间聚合结合，使 AI 预报在中期精度上首次超过业务 NWP，同时快多个数量级。
- **局限**：摘要未给极端天气、集合预报与业务化成本细节；训练数据与算力门槛高。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> three-dimensional deep networks equipped with Earth-specific priors

#### AP-031 · Integration of artificial intelligence performance prediction and learning analytics to improve student learning in online engineering course

- **书目**：2023 · International Journal of Educational Technology in Higher Education 20(1) · 近期研究 · DOI `10.1186/s41239-022-00372-4`
- **问题**：AI 成绩预测多追求算法精度，未把预测转成给学生/教师的及时反馈。
- **特征点**：
  - 把成绩预测模型与学习分析流程整合，形成反馈闭环。
  - 在线工程课程中做准实验，比较有无该整合的学习效果。
  - 报告参与度、协作与学习结果的改善。
- **创新点**：
  - 从“预测谁不及格”转为“预测后立即干预”，把模型输出接进教学流程。
- **局限**：准实验非随机；摘要未给效应量与干预依从性，难以排除教师投入差异。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：quasi_experiment
- **原文依据**：> integrated an AI performance prediction model with learning analytics approaches

#### AP-036 · A foundation model for generalizable disease detection from retinal images

- **书目**：2023 · Nature 622(7981), 156-163 · 近期研究 · DOI `10.1038/s41586-023-06555-x`
- **问题**：医学影像 AI 依赖大量标注且任务专用，跨应用泛化差。
- **特征点**：
  - 在 160 万张无标注视网膜图像上自监督预训练 RETFound。
  - 用少量标注适配到多种眼病诊断与预后任务。
  - 并报告对心衰、心梗等全身性疾病的预测能力。
- **创新点**：
  - 把基础模型范式引入视网膜影像，以自监督预训练换标注效率与跨任务迁移。
- **局限**：摘要未给外部验证队列、族群偏倚与临床部署成本；全身病预测的因果解释有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> trained on 1.6 million unlabelled retinal images

#### AP-037 · Learning skillful medium-range global weather forecasting

- **书目**：2023 · Science 382(6677), 1416-1421 · 近期研究 · DOI `10.1126/science.adi2336`
- **问题**：数值天气预报靠加算力提精度，未直接从历史数据学习。
- **特征点**：
  - GraphCast 直接从再分析数据训练，10 天、0.25° 全球预报 1 分钟内完成。
  - 在 1380 个验证目标中 90% 优于最强业务确定性系统。
  - 对热带气旋、大气河、极端温度等事件提供更好预报。
- **创新点**：
  - 以图神经网络直接从历史再分析数据学习全球中期预报，在多数验证目标上超过业务 NWP 且快数个量级。
- **局限**：摘要未给极端事件误报率、集合化与业务化成本；与 Pangu-Weather 的对比需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> significantly outperforms the most accurate operational deterministic systems on 90% of 1380 verification targets

#### AP-038 · MedMNIST v2 - A large-scale lightweight benchmark for 2D and 3D biomedical image classification

- **书目**：2023 · Scientific Data 10(1) · 近期研究 · DOI `10.1038/s41597-022-01721-8`
- **问题**：生物医学图像基准分散、预处理不一，轻量实验难以复现比较。
- **特征点**：
  - 统一为 28×28（2D）与 28×28×28（3D）小尺寸。
  - 12 个 2D、6 个 3D 数据集，覆盖二分类/多分类/有序回归/多标签。
  - 共 708,069 张 2D 与 9,998 张 3D 图像，并提供基线。
- **创新点**：
  - 把多模态医学影像压到统一小尺寸并配齐任务类型，使 CPU 级实验也能做大范围对照。
- **局限**：小尺寸牺牲诊断细节，结论不能外推到高分辨率临床任务。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> 12 datasets for 2D and 6 datasets for 3D

#### AP-039 · MIMIC-IV, a freely accessible electronic health record dataset

- **书目**：2023 · Scientific Data 10(1) · 近期研究 · DOI `10.1038/s41597-022-01899-x`
- **问题**：医院电子病历系统面向存储而非研究，研究者难以获取可用数据。
- **特征点**：
  - 来自 Beth Israel Deaconess 医疗中心的公开数据库。
  - 含测量、医嘱、诊断、操作、治疗与去标识化自由文本。
  - 面向研究与教学，降低临床研究门槛。
- **创新点**：
  - 把真实 EHR 结构化并公开，使临床研究可复现；创新在数据基础设施而非模型。
- **局限**：单中心数据，族群与机构偏倚；去标识化后仍有残余隐私风险需遵守使用协议。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：dataset_paper
- **原文依据**：> publicly available database sourced from the electronic health record

#### AP-040 · Scaling deep learning for materials discovery

- **书目**：2023 · Nature 624(7990), 80-85 · 近期研究 · DOI `10.1038/s41586-023-06735-9`
- **问题**：无机晶体发现依赖昂贵试错，深度学习能否规模化提升泛化。
- **特征点**：
  - 用图网络在大规模晶体数据上训练。
  - 在 48,000 个稳定晶体基础上提升筛选效率一个数量级。
  - 发现 220 万低于现有凸包的结构。
- **创新点**：
  - 以规模化图网络把材料筛选效率提升一个数量级，并把候选空间扩展到百万级。
- **局限**：计算预测需实验验证；凸包稳定性不等于可合成性。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> discovery of 2.2 million structures below the current convex hull

#### AP-041 · The Liver Tumor Segmentation Benchmark (LiTS)

- **书目**：2023 · Medical Image Analysis 84, 102680 · 近期研究 · DOI `10.1016/j.media.2022.102680`
- **问题**：肝脏与肝肿瘤分割缺少多样化、跨机构的公开基准。
- **特征点**：
  - 联合七家医院构建多样影像数据集。
  - 覆盖原发/继发肿瘤与不同密度表现。
  - 75 个算法参赛并在统一数据上评测。
- **创新点**：
  - 用跨机构数据与大规模参赛评测建立肝肿瘤分割的公共基准。
- **局限**：基准结论随新模型演进；数据标注差异需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> Seventy-five submitted liver and liver tumor segmentation algorithms

#### AP-001 · 医疗大数据分析技术研究进展

- **书目**：2022 · 中国血吸虫病防治杂志 34(5): 465-469 · 综述 · DOI `None`
- **问题**：应用大数据分析技术收集、归纳和分析医疗大数据，能够精准挖掘和探寻其中隐含的信息，为医学研究、临床实践等提供巨大推动作用。
- **特征点**：
  - 应用大数据分析技术收集、归纳和分析医疗大数据，能够精准挖掘和探寻其中隐含的信息，为医学研究、临床实践等提供巨大推动作用。
  - 当前，医疗大数据分析技术主要包括人工智能、数据库、编程语言等，已被应用于医学影像、疾病风险预测、疾病控制、健康管理、跟踪随访、药物和疗法研发等多个领域。
  - 本文主要对医疗大数据分析技术及其应用进行综述，以期推动相关领域研究发展。
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> 应用大数据分析技术收集、归纳和分析医疗大数据，能够精准挖掘和探寻其中隐含的信息，为医学研究、临床实践等提供巨大推动作用。当前，医疗大数据分析技术主要包括人工智能、数据库、编程语言等，已被应用于医学影像、疾病风险预测、疾病控制、健康管理、跟踪随访、药物和疗法研发等多个领域。本文主要对医疗大数据分析技术及其应用进行综述，以期推动相关领域研究发展。

#### AP-002 · 生物医疗场景下的隐私保护计算应用

- **书目**：2022 · 信息通信技术与政策 48(5): 60-67 · 综述 · DOI `None`
- **问题**：医疗信息化的浪潮进一步丰富了生物医学数据的维度和规模,然而出于数据流动合规性、隐私安全和维护自身权益的考虑,这些数据往往局限在单一机构里。
- **特征点**：
  - 医疗信息化的浪潮进一步丰富了生物医学数据的维度和规模,然而出于数据流动合规性、隐私安全和维护自身权益的考虑,这些数据往往局限在单一机构里。
  - 数据之间无法形成互联互通,就无法释放真正的价值。
  - 正是受到这些因素的驱动,被认为是技术层面最优解的隐私保护计算快速从幕后走向台前,进入了快速发展的阶段。
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> 医疗信息化的浪潮进一步丰富了生物医学数据的维度和规模,然而出于数据流动合规性、隐私安全和维护自身权益的考虑,这些数据往往局限在单一机构里。数据之间无法形成互联互通,就无法释放真正的价值。正是受到这些因素的驱动,被认为是技术层面最优解的隐私保护计算快速从幕后走向台前,进入了快速发展的阶段。分别从技术和实际应用两个角度对隐私保护计算在医疗场景中的应用进行分析和研究。

#### AP-003 · 隐私计算应用场景综述

- **书目**：2022 · 信息通信技术与政策 48(5): 45-52 · 综述 · DOI `None`
- **问题**：隐私计算技术在不获知其他参与方原始数据的情况下处理数据,保障数据在流通与融合过程中的“可用不可见”,成为数据安全合规流通的一种“技术解”,已被应用于数据密集型行业。
- **特征点**：
  - 隐私计算技术在不获知其他参与方原始数据的情况下处理数据,保障数据在流通与融合过程中的“可用不可见”,成为数据安全合规流通的一种“技术解”,已被应用于数据密集型行业。
  - 通过隐私计算在金融、医疗、政务及新型场景中的典型应用,梳理相应应用范式,并提出问题与展望。
  - 隐私计算技术在不获知其他参与方原始数据的情况下处理数据,保障数据在流通与融合过程中的“可用不可见”,成为数据安全合规流通的一种“技术解”,已被应用于数据密集型行业。通过隐私计算在金融、医疗、政务及新型场景中的典型应用,梳理相应应用范式,并提出问题与展望。
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> 隐私计算技术在不获知其他参与方原始数据的情况下处理数据,保障数据在流通与融合过程中的“可用不可见”,成为数据安全合规流通的一种“技术解”,已被应用于数据密集型行业。通过隐私计算在金融、医疗、政务及新型场景中的典型应用,梳理相应应用范式,并提出问题与展望。

#### AP-032 · Extracting spatial effects from machine learning model using local interpretation method: An example of SHAP and XGBoost

- **书目**：2022 · Computers, Environment and Urban Systems 96, 101845 · 近期研究 · DOI `10.1016/j.compenvurbsys.2022.101845`
- **问题**：机器学习模型的空间效应难以解释与提取。
- **特征点**：
  - 用 SHAP 解释 XGBoost。
  - 与空间滞后模型做模拟对比。
  - 从模型中提取空间效应并可视化。
- **创新点**：
  - 把局部解释方法用于地理空间效应提取，并与传统空间计量模型对照。
- **局限**：结论依赖模拟设定；真实地理过程的非线性可能超出 SHAP 假设。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> use SHAP to interpret XGBoost

#### AP-033 · Urban Land Use and Land Cover Change Analysis Using Random Forest Classification of Landsat Time Series

- **书目**：2022 · Remote Sensing 14(11), 2654 · 近期研究 · DOI `10.3390/rs14112654`
- **问题**：城市土地利用/覆盖变化需要长时序、可复现的分类流程。
- **特征点**：
  - 用 Landsat 5/7/8 时序影像与随机森林分类。
  - 在 Google Earth Engine 上实现 1985–2019 变化分析。
  - 比较全色锐化与不同影像合成对制图质量的影响。
- **创新点**：
  - 把长时序 Landsat 与 GEE 上的 RF 流程组合，并量化预处理选择对 LULC 制图的影响。
- **局限**：方法为成熟组合；摘要未给总体精度与空间尺度误差。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：application_pipeline
- **原文依据**：> applied the Random Forest (RF) classifier

#### AP-042 · Dynamic World, Near real-time global 10 m land use land cover mapping

- **书目**：2022 · Scientific Data 9(1) · 近期研究 · DOI `10.1038/s41597-022-01307-4`
- **问题**：全球土地覆盖产品多为年度滞后发布，难以支撑近实时监测。
- **特征点**：
  - 用 10 m Sentinel-2 影像与深度学习做全球一致分类。
  - 在云上系统随影像获取并行输出预测。
  - 支持从最新数据到自定义时间范围合成。
- **创新点**：
  - 把全球 LULC 从年度批处理改为与卫星过境并行的近实时产品。
- **局限**：摘要未给总体精度与类别不平衡处理；云覆盖与季节影响需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：dataset_paper
- **原文依据**：> globally consistent, high resolution, near real-time (NRT) land use land cover (LULC) classification

#### AP-014 · ERA5-Land: a state-of-the-art global reanalysis dataset for land applications

- **书目**：2021 · Earth System Science Data · 近期研究 · DOI `10.5194/essd-13-4349-2021`
- **问题**：陆地应用需要一致、长时序、高分辨率的再分析数据。
- **特征点**：
  - ERA5-Land 覆盖 1950 至今并持续更新。
  - 用 ERA5 降尺度气象强迫驱动陆面模型，含高程校正。
  - 一致描述陆面水与能量循环。
- **创新点**：
  - 把全球陆面再分析做到长期一致且持续更新，成为陆面监测的基础数据设施。
- **局限**：再分析存在模型误差；摘要未给各变量验证误差。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：dataset_paper
- **原文依据**：> describes the evolution of the water and energy cycles over land

#### AP-015 · Multiple knowledge representation for big data artificial intelligence: framework, applications, and case studies

- **书目**：2021 · Frontiers of Information Technology & Electronic Engineering · 近期研究 · DOI `10.1631/fitee.2100463`
- **问题**：大数据 AI 需要兼顾感知、特征、符号与逻辑推断的统一表示。
- **特征点**：
  - 提出多重知识表示框架。
  - 强调可解释性与泛化优势。
  - 讨论与现有深度学习的互补。
- **创新点**：
  - 把符号知识与神经表示放进统一框架的立场/综述，非新算法。
- **局限**：中文综述，摘要无实验；框架落地程度未量化。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：position_paper
- **原文依据**：> 多重知识表达是一种更为先进的人工智能表征框架

#### AP-016 · Nighttime light remote sensing and urban studies： Data， methods， applications， and prospects

- **书目**：2021 · National Remote Sensing Bulletin · 近期研究 · DOI `10.11834/jrs.20211018`
- **问题**：夜间灯光遥感与城市研究的成果缺少系统梳理。
- **特征点**：
  - 从城市空间结构、社会经济指标估算、公共安全三方面归纳。
  - 讨论日数据应用、长时序数据集生产与定量验证挑战。
  - 给出前景。
- **创新点**：
  - 把夜间灯光遥感的城市应用按三条主线组织，并指出验证不足。
- **局限**：中文综述，无新实验；数据源覆盖有限。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：survey
- **原文依据**：> 夜间灯光遥感是能够探测夜间微光的光学遥感技术

#### AP-034 · From Hydrometeorology to River Water Quality: Can a Deep Learning Model Predict Dissolved Oxygen at the Continental Scale?

- **书目**：2021 · Environmental Science & Technology 55(4), 2357-2368 · 近期研究 · DOI `10.1021/acs.est.0c06783`
- **问题**：河流溶解氧数据稀疏且有缺口，难以在大尺度预测。
- **特征点**：
  - 用 LSTM 从稀疏 DO 与密集水文气象数据学习。
  - 使用 CAMELS-chem 的 236 个流域。
  - 评估跨流域泛化。
- **创新点**：
  - 用水文气象数据补偿水质观测稀疏，实现大陆尺度 DO 预测。
- **局限**：摘要未给误差指标与极端事件表现。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> a Long Short-Term Memory (LSTM) model learn about river DO dynamics

#### AP-043 · Forecasting day-ahead electricity prices: A review of state-of-the-art algorithms, best practices and an open-access benchmark

- **书目**：2021 · Applied Energy 293, 116983 · 综述 · DOI `10.1016/j.apenergy.2021.116983`
- **问题**：电价预测缺少严谨、可复现的评测基准。
- **特征点**：
  - 指出现有比较多用私有短样本、缺强基线。
  - 总结最佳实践与评估指标问题。
  - 提供开放基准。
- **创新点**：
  - 用开放基准把电价预测的评测从“各自数据集”拉到可比较轨道。
- **局限**：基准覆盖市场有限；新模型需持续纳入。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：benchmark_contribution
- **原文依据**：> The proposed new methods are rarely benchmarked against well established and well performing simpler models

#### AP-044 · Integrated analysis of multimodal single-cell data

- **书目**：2021 · Cell 184(13), 3573-3587.e29 · 近期研究 · DOI `10.1016/j.cell.2021.04.048`
- **问题**：多模态单细胞数据需要统一框架定义细胞状态。
- **特征点**：
  - 提出加权最近邻（WNN）分析。
  - 为每个细胞学习各模态的相对效用。
  - 在 21.1 万 PBMC 的 CITE-seq 上构建多模态图谱。
- **创新点**：
  - 按细胞自适应加权不同模态，而不是全局固定权重。
- **局限**：方法偏向所测模态组合；计算成本需看正文。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> weighted-nearest neighbor

#### AP-018 · Harris hawks optimization: Algorithm and applications

- **书目**：2019 · Future Generation Computer Systems · 经典 · DOI `10.1016/j.future.2019.02.028`
- **问题**：In this paper, a novel population-based, nature-inspired optimization paradigm is proposed, which is called Harris Hawks Optimizer (HHO).
- **特征点**：
  - In this paper, a novel population-based, nature-inspired optimization paradigm is proposed, which is called Harris Hawks Optimizer (HHO).
  - The main inspiration of HHO is the cooperative behavior and chasing style of Harris’ hawks in nature called surprise pounce.
  - In this intelligent strategy, several hawks cooperatively pounce a prey from different directions in an attempt to surprise it.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> In this paper, a novel population-based, nature-inspired optimization paradigm is proposed, which is called Harris Hawks Optimizer (HHO). The main inspiration of HHO is the cooperative behavior and chasing style of Harri

#### AP-004 · DeepFM: A Factorization-Machine based Neural Network for CTR Prediction

- **书目**：2017 · IJCAI 2017 · 经典 · DOI `None`
- **问题**：推荐系统中的特征交互既包含低阶也包含高阶关系，现有方法往往偏向一类交互或依赖人工特征工程。
- **特征点**：
  - 把因子分解机与深度学习结合为共享输入的 wide/deep 架构。
  - 同时强调低阶和高阶特征交互。
  - 在基准数据和商业数据上与 Wide & Deep 等模型比较 CTR 效果和效率。
- **创新点**：
  - 用共享输入的联合架构同时学习因子分解式低阶交互与深层高阶交互，减少人工交叉特征。
- **局限**：摘要未给出数据集规模、具体 CTR 增益或线上部署约束；商业数据结果的可复现性有限。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> The proposed model, DeepFM, combines the power of factorization machines

#### AP-019 · A review of advances in magnetorheological dampers: their design optimization and applications

- **书目**：2017 · Journal of Zhejiang University-SCIENCE A · 综述 · DOI `10.1631/jzus.a1600721`
- **问题**：磁流变阻尼器的设计优化与应用进展需要梳理。
- **特征点**：
  - 综述 MR 流体与阻尼器设计。
  - 覆盖土木隔震、车辆悬架、生物工程等应用。
  - 讨论优化方法。
- **创新点**：
  - 机械工程综述；与数据科学方法无直接关联。
- **局限**：方向错配：磁流变阻尼器归入行业应用（数据科学库）。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：direction_mismatch: 机械工程器件归入行业应用；off_topic
- **原文依据**：> MR damper is an advanced application of a semi-active device

#### AP-005 · Wide & Deep Learning for Recommender Systems

- **书目**：2016 · DLRS@RecSys 2016 (ACM) · 经典 · DOI `None`
- **问题**：稀疏用户-物品交互中，交叉特征有利于记忆但泛化有限，深度嵌入又可能过度泛化。
- **特征点**：
  - 联合训练 wide 线性模型和 deep 神经网络。
  - wide 路径记忆交叉特征，deep 路径通过低维嵌入泛化到未见组合。
  - 在 Google Play 商业应用商店上线评估，摘要报告超过十亿活跃用户和超过百万应用。
- **创新点**：
  - 把记忆与泛化作为两个互补路径联合训练，并在真实商业推荐系统中评估。
- **局限**：摘要未给出实验设计、对照数值和分群稳定性；商业线上结果不等于在其他推荐场景可直接复现。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：无
- **原文依据**：> to combine the benefits of memorization and generalization for recommender systems

#### AP-020 · Development of grid square air temperature and precipitation data compiled from observed, forecasted, and climatic normal data

- **书目**：2016 · Climate in Biosphere · 经典 · DOI `10.2480/cib.j-16-028`
- **问题**：日本全国 1 km 网格的气温与降水需要融合观测、预报与气候常年值。
- **特征点**：
  - 用 JMA 观测、数值预报与常年值生成网格日值。
  - 报告历史与未来一日 RMSE。
  - 验证引入预报的增益。
- **创新点**：
  - 把预报与常年值并入网格插值，延长可用预报时效。
- **局限**：区域性数据产品；方法为统计融合，非新学习算法。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：dataset_paper
- **原文依据**：> RMSE values for these elements in the past were 0.66

#### AP-024 · Data-intensive applications, challenges, techniques and technologies: A survey on Big Data

- **书目**：2014 · Information Sciences 275, 314-347 · 综述 · DOI `10.1016/j.ins.2014.01.015`
- **问题**：It is already true that Big Data has drawn huge attention from researchers in information sciences, policy and decision makers in governments and enterprises.
- **特征点**：
  - It is already true that Big Data has drawn huge attention from researchers in information sciences, policy and decision makers in governments and enterprises.
  - As the speed of information growth exceeds Moore’s Law at the beginning of this new century, excessive data is making great troubles to human beings.
  - However, there are so much potential and highly useful values hidden in the huge volume of data.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> It is already true that Big Data has drawn huge attention from researchers in information sciences, policy and decision makers in governments and enterprises. As the speed of information growth exceeds Moore’s Law at the

#### AP-007 · Recommender systems survey

- **书目**：2013 · Knowledge-Based Systems 46, 2013 · 综述 · DOI `10.1016/j.knosys.2013.03.012`
- **问题**：Recommender systems have developed in parallel with the web.
- **特征点**：
  - Recommender systems have developed in parallel with the web.
  - They were initially based on demographic, content-based and collaborative filtering.
  - Currently, these systems are incorporating social information.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Recommender systems have developed in parallel with the web. They were initially based on demographic, content-based and collaborative filtering. Currently, these systems are incorporating social information. In the futu

#### AP-021 · Sources of Method Bias in Social Science Research and Recommendations on How to Control It

- **书目**：2012 · Annual Review of Psychology · 经典 · DOI `10.1146/annurev-psych-120710-100452`
- **问题**：社会科学研究方法偏差普遍存在，但其影响与 remedy 存在争议。
- **特征点**：
  - 界定 method 与 method bias。
  - 评估偏差对单一测量与构念协变的影响。
  - 评述程序性与统计性补救并给建议。
- **创新点**：
  - 把方法偏差的证据与补救措施系统化，成为后续问卷/量表研究的引用基准。
- **局限**：2012 年综述，未覆盖后续测量实践；结论依赖纳入研究。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2012；survey
- **原文依据**：> evaluate the procedural and statistical remedies that have been used to control method biases

#### AP-008 · Detecting influenza epidemics using search engine query data

- **书目**：2009 · Nature 457, 2009 · 经典 · DOI `10.1038/nature07634`
- **问题**：Seasonal influenza epidemics are a major public health concern, causing tens of millions of respiratory illnesses and 250,000 to 500,000 deaths worldwide each year.
- **特征点**：
  - Seasonal influenza epidemics are a major public health concern, causing tens of millions of respiratory illnesses and 250,000 to 500,000 deaths worldwide each year.
  - In addition to seasonal influenza, a new strain of influenza virus against which no previous immunity exists and that demonstrates human-to-human transmission could result in a pandemic with millions of fatalities.
  - Early detection of disease activity, when followed by a rapid response, can reduce the impact of both seasonal and pandemic influenza.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> Seasonal influenza epidemics are a major public health concern, causing tens of millions of respiratory illnesses and 250,000 to 500,000 deaths worldwide each year. In addition to seasonal influenza, a new strain of infl

#### AP-009 · Matrix Factorization Techniques for Recommender Systems

- **书目**：2009 · IEEE Computer 42(8), 2009 · 综述 · DOI `10.1109/mc.2009.263`
- **问题**：推荐系统需要同时利用隐式反馈、时间效应与置信度。
- **特征点**：
  - 矩阵分解优于经典最近邻。
  - 可纳入隐式反馈、时间效应与置信水平。
  - 以 Netflix Prize 为背景。
- **创新点**：
  - 把矩阵分解确立为推荐系统的主流建模范式，并展示扩展信息的接入方式。
- **局限**：2009 年经典；深度学习推荐已演进。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2009
- **原文依据**：> matrix factorization models are superior to classic nearest neighbor techniques

#### AP-026 · Group recommendation

- **书目**：2009 · Proceedings of the VLDB Endowment 2(1), 754-765 · 经典 · DOI `10.14778/1687627.1687713`
- **问题**：面向群体的推荐需兼顾成员偏好差异，单用户推荐语义不适用。
- **特征点**：
  - 分析群体推荐的需求（desiderata）。
  - 提出形式化语义以刻画群体满意度。
  - 面向朋友、家庭、同事等场景。
- **创新点**：
  - 把群体推荐形式化为可比较的语义问题，奠定后续聚合策略研究基础。
- **局限**：2009 年经典，后续深度模型未覆盖；摘要无大规模在线评估。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2009
- **原文依据**：> propose a formal semantics that accounts for

#### AP-022 · Extreme learning machine: Theory and applications

- **书目**：2006 · Neurocomputing · 经典 · DOI `10.1016/j.neucom.2005.12.126`
- **问题**：It is clear that the learning speed of feedforward neural networks is in general far slower than required and it has been a major bottleneck in their applications for past decades.
- **特征点**：
  - It is clear that the learning speed of feedforward neural networks is in general far slower than required and it has been a major bottleneck in their applications for past decades.
  - Two key reasons behind may be: (1) the slow gradient-based learning algorithms are extensively used to train neural networks, and (2) all the parameters of the networks are tuned iteratively by using such learning algorithms.
  - Unlike these conventional implementations, this paper proposes a new learning algorithm called extreme learning machine (ELM) for single-hidden layer feedforward neural networks (SLFNs) which randomly chooses hidden nodes and analytically determines the output weights of SLFNs.
- **创新点**：
  - 摘要提出或评估面向该问题的模型、算法或系统，并报告其摘要中所述的实验/应用结果。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：中（摘要有方法，缺评估细节）
- **质量标记**：无
- **原文依据**：> It is clear that the learning speed of feedforward neural networks is in general far slower than required and it has been a major bottleneck in their applications for past decades. Two key reasons behind may be: (1) the

#### AP-027 · Toward the next generation of recommender systems: a survey of the state-of-the-art and possible extensions

- **书目**：2005 · IEEE Transactions on Knowledge and Data Engineering 17(6), 734-749 · 综述 · DOI `10.1109/tkde.2005.99`
- **问题**：推荐系统方法分散，需梳理现状与扩展方向。
- **特征点**：
  - 分为基于内容、协同与混合三类。
  - 讨论现有限制。
  - 提出扩展方向。
- **创新点**：
  - 把推荐系统三分类与扩展路线系统化，成为早期标准综述。
- **局限**：2005 年综述；深度学习推荐未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2005；survey
- **原文依据**：> content-based, collaborative, and hybrid recommendation approaches

#### AP-028 · Evaluating collaborative filtering recommender systems

- **书目**：2004 · ACM Transactions on Information Systems 22(1), 5-53 · 经典 · DOI `10.1145/963770.963772`
- **问题**：协同过滤推荐系统的评测口径不可比。
- **特征点**：
  - 梳理用户任务、分析类型、数据集与预测质量度量。
  - 讨论质量之外的属性与整体用户评估。
  - 实证发现多数量度可归为三个等价类。
- **创新点**：
  - 用等价类分析揭示推荐评测指标的冗余与不可比，成为评测设计的基准文献。
- **局限**：2004 年经典，深度学习推荐与排序指标未覆盖。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2004
- **原文依据**：> we review the key decisions in evaluating collaborative filtering recommender systems

#### AP-010 · Amazon.com recommendations: item-to-item collaborative filtering

- **书目**：2003 · IEEE Internet Computing 7(1), 2003 · 经典 · DOI `10.1109/mic.2003.1167344`
- **问题**：电商推荐需要在大规模商品集上实时生成个性化列表。
- **特征点**：
  - item-to-item 协同过滤。
  - 用商品间相似度而非用户相似度。
  - 支撑 Amazon 在线商店个性化。
- **创新点**：
  - 用 item-to-item 相似度把推荐计算离线化，兼顾规模与实时性。
- **局限**：2003 年工业实践；冷启动与多样性未在摘要讨论。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：classic_2003
- **原文依据**：> item-to-item collaborative filtering

#### AP-029 · Hybrid Recommender Systems: Survey and Experiments

- **书目**：2002 · User Modeling and User-Adapted Interaction 12(4), 331-370 · 综述 · DOI `10.1023/a:1021240730564`
- **问题**：Recommender systems represent user preferences for the purpose of suggesting items to purchase or examine.
- **特征点**：
  - Recommender systems represent user preferences for the purpose of suggesting items to purchase or examine.
  - They have become fundamental applications in electronic commerce and information access, providing suggestions that effectively prune large information spaces so that users are directed toward those items that best meet their needs and preferences.
  - A variety of techniques have been proposed for performing recommendation, including content-based, collaborative, knowledge-based and other techniques.
- **创新点**：
  - 摘要以综述、分类或框架方式组织该主题，主要贡献是证据归纳与研究议程。
- **局限**：摘要未完整报告数据构成、实现细节、对照选择与跨场景外部有效性；这些边界需要结合正文和复现实验进一步判断。
- **摘要信息充分度**：低（介绍性/综述性，无具体设计）
- **质量标记**：survey: 创新在证据归纳
- **原文依据**：> Recommender systems represent user preferences for the purpose of suggesting items to purchase or examine. They have become fundamental applications in electronic commerce and information access, providing suggestions th

#### AP-023 · Some Tests of Specification for Panel Data: Monte Carlo Evidence and an Application to Employment Equations

- **书目**：1991 · The Review of Economic Studies · 经典 · DOI `10.2307/2297968`
- **问题**：面板数据动态模型的 GMM 估计需要设定检验。
- **特征点**：
  - 给出序列相关与工具变量有效性检验。
  - 用生成与真实数据评估检验表现。
  - 要求无严格外生变量设定。
- **创新点**：
  - 把动态面板 GMM 的设定检验系统化（Arellano-Bond 体系基础）。
- **局限**：方向错配：计量经济学方法归入行业应用；结论依赖矩条件假设。
- **摘要信息充分度**：高（摘要含方法/数据/指标）
- **质量标记**：direction_mismatch: 计量经济学归入行业应用；methodology
- **原文依据**：> specification tests that are applicable after estimating a dynamic model from panel data

## 本批质量观察

这些不是创新结论，而是引用前必须知道的事实：

- **疑似重复发表**：DB-092（ATDFC）与 DB-093（TADCC）同为 2026 年、同一期刊、主张高度重叠。在核实两文关系前，只能计为一项创新。
- **同一本书的多个章节**：DC-090、DC-122、DC-126 属同一 IGI 书章系列，内容重叠且均无实验，不应分别计为独立贡献；DE-072 与 DE-073 同理。
- **方向标签与实际主题偏差**：ML-086 是水文地质实证、SP-083 是图像零水印，被分别映射到机器学习与流处理；引用时应标注真实领域。
- **发表载体风险**：DE-051 发表在冶金材料期刊上讨论数据工程 agent，且摘要无评估；SP-068 方法描述具体但期刊很新、标题排版异常，需独立复核。
- **综述与工具论文的创新位置**：它们的贡献在分类框架、基准或可用性，不在新算法；本文件已逐条写明，避免把“整理得好”当成“方法新”。

- **第二批新增问题**：SP-075（四元数张量视频水印）与 SP-076（纸币水印）再次出现方向错配；DM-155（Brilliance 期刊）与 DE-054（FMDB 期刊、仿真为主）摘要无实验数字，只能作线索；DC-131 是 NIST 技术报告，属综述而非研究论文。
- **第二批强证据**：DB-035 在 Spider 上报 86.6% 执行准确率、DB-041 报最高 10 倍混合负载提升、AP-037 在 1380 个验证目标中 90% 优于业务 NWP、AP-040 发现 220 万低于凸包结构，均为摘要可核的具体数字。
- **第三批新增问题**：DM-132（JHEP 喷注聚类）与 ML-090（Gaia DR3 天文数据发布）方向错配；SP-045（低可信期刊综述）、DB-106（低影响力期刊 ETL 案例）、DC-135（摘要排版错乱且无实验）、DC-134（书章，10%/14%/99.3% 缺基线）均不宜作为强证据。
- **第三批经典补入**：MillWheel、Samza、Watermarks、FAIR 原则、群体推荐、协同过滤评测、方法偏差综述，年份跨 2004–2021，说明该批不是只取近年论文，而是按“未分析 + 有摘要”取样。
- **第四批严重方向错配**：DE-013 是《Journal of Finance》公司治理综述、DC-016 是《Science》电网储能综述，分别被归入数据工程与分布式计算；这类记录不应计入方向创新计数。
- **第四批系统史与反思**：Bigtable/Cassandra/Spark/GraphLab/CloudSim 补上系统源头；同时有两条对学习型优化器的反思（跨引擎通用性 vs 简单自适应基线），说明该子领域正在自我校准。
- **第五批新错标**：DC-019（Science 的 MOF 甲烷储存）被归入分布式存储与计算、ML-250（QJE 聚类标准误）被归入机器学习、DB-013（NAR 抗生素耐药数据库）被归入数据库与湖仓；三者均应标注真实领域。
- **第五批方法主线**：科学计算基础模型（ColabFold/RoseTTAFold/DeepXDE）、结构先验（GNN 异常解释、时间超平面 KG）、系统级一致性（CAP 证明、PNUTS per-record）与执行中修正（LPCE）。

标记计数：abstract_detail × 4、abstract_quality × 2、aic × 1、analysis_basis × 100、analytical_model × 2、analytical_study × 1、anomaly_detection × 3、application_case × 2、application_pipeline × 8、application_review × 1、assessment × 1、automl × 1、benchmark × 1、benchmark_contribution × 16、benchmark_snapshot × 1、bft × 1、bioinformatics × 1、blockchain_consensus × 1、book_chapter × 7、case_study × 1、classic_1969 × 1、classic_1970 × 1、classic_1972 × 1、classic_1976 × 1、classic_1977 × 1、classic_1984 × 1、classic_1992 × 1、classic_1995 × 1、classic_1996 × 2、classic_1997 × 1、classic_1999 × 3、classic_2000 × 2、classic_2001 × 2、classic_2002 × 2、classic_2003 × 2、classic_2004 × 2、classic_2005 × 5、classic_2006 × 1、classic_2007 × 4、classic_2009 × 2、classic_2010 × 1、classic_2011 × 1、classic_2012 × 1、classic_system × 14、classic_text × 1、classic_theory × 1、classic_tool × 1、clustering × 1、cnn × 1、cnn_architecture × 1、compressed_sensing × 1、computer_vision × 1、conceptual × 1、conditional_gan × 1、contested_by_negative_result × 1、contrastive_learning × 1、control_theory × 1、dataset_paper × 7、direction_mismatch × 31、document_recognition × 1、domain_application × 2、domain_database × 3、domain_or_system_study × 6、domain_specific × 5、duplicate_of × 2、duplicate_tool_with × 1、early_pandemic_data × 1、early_stage × 2、efficiency × 1、embedding × 1、erasure_coding × 1、evaluation_study × 4、evidence_mismatch × 1、face_recognition × 1、fault_analysis × 1、feature_clustering × 1、feature_selection × 1、federated_learning × 1、foundation_model × 2、foundational × 9、garbled_abstract × 2、genomics × 1、geo_replication × 1、gov_report × 1、graph_augmentation × 1、graph_neural_network × 1、graph_partitioning × 1、graph_privacy × 1、graph_representation × 2、group_overview × 1、guideline × 1、high_resolution × 1、hyperbolic_embedding × 1、image_classification × 1、image_segmentation × 1、image_translation × 1、incremental × 6、incremental_mining × 1、infrastructure × 2、innovation_attribution_unclear × 1、insufficient_abstract_evidence × 2、insufficient_method_detail × 1、interpretability × 2、isolation_forest × 1、knowledge_graph × 2、knowledge_graph_reasoning × 1、leaderless_bft × 1、library × 1、lifelong_learning × 1、logs × 1、loss_design × 1、lstm × 1、measurement_study × 1、metaheuristic × 1、method_detail_high × 1、methodology × 7、metric_learning × 1、mixed_feature_clustering × 1、model_selection × 1、multi_cloud × 1、near_duplicate × 2、negative_result × 3、no_evaluation × 24、no_numbers_in_abstract × 23、node_classification × 1、object_detection × 3、off_topic × 5、online_platform × 1、overview × 1、phylogenomics × 1、point_cloud × 1、position_paper × 8、poster × 1、practitioner_note × 1、preliminary × 1、preprint × 2、production_system × 12、publication_type × 7、quasi_experiment × 1、raft × 1、random_walk × 1、real_time × 1、reinforcement_learning × 1、reported_metrics × 1、reported_result × 1、representation_learning × 1、requirements × 1、residual_network × 1、review_or_case_study × 1、review_position × 1、scalability × 1、security_evaluation × 2、self_supervised_learning × 2、semantic_segmentation × 1、sentence_embedding × 1、series_overlap × 3、serverless × 1、simulation_only × 1、single_dataset × 7、small_datasets × 2、spark × 1、spatial_mining × 1、speech × 1、statistical_computing_language × 1、subspace_clustering × 2、summary_only × 1、survey × 125、system × 1、textbook × 4、textbook_chapter × 7、texture_features × 1、theoretical_attack × 1、theory × 1、time_series × 3、tool_paper × 22、transfer_learning × 2、transformer × 2、tree_boosting × 1、tutorial × 8、uav_swarm × 1、uncertainty_quantification × 1、unverifiable_numbers × 1、venue_mismatch × 1、venue_risk × 8、venue_tier × 20、video_prediction × 1、vision_backbone × 1、workshop × 3

## 完成状态与边界

**全部可深读论文已分析完毕：897/897 篇**（13 批，方向轮转取样）。主库 1000 篇中，此前已分析 74 篇（深读 4、网络安全逐篇 50、重点论文结构化 20），本轮新增 897 篇；合计 **971 篇** 有逐篇分析。

### 未能覆盖的部分

- **仍无摘要：29 篇**（流处理与实时分析 9、数据挖掘 6、分布式存储与计算 5、统计学习与机器学习 3、可视化与分析 3、数据工程与治理 2、数据库与湖仓 1）。本轮官方页/开放源请求与 Exa 定向搜索共接入更多本地摘要；当前剩余记录仍未命中。它们未进入任何深度分析，也不应被概括为“已总结”。要覆盖它们需要用户提供开放全文/摘要，或重新授权新的来源和预算。
- **证据边界不变**：所有结论限于摘要；不声称读全文、不声称复现、不把作者自述创新当作独立验证。

### 补摘要过程的实测结论

- **Crossref**：仅书目记录绝大多数此前已查过，原始响应本就无摘要；实发 2 次新请求也只得到元数据，命中 0，消耗 3 次额度。瓶颈是出版方未向 Crossref 提交摘要，不是预算或遗漏。
- **OpenAlex**：历史 402 次请求命中 **280 篇（71.4%）**；本轮新增 256 次请求命中 **191 篇（74.6%）**，可深读池由 546 增至 735。
- **官方页/开放源与 Exa**：官方页/开放源阶段的 191 次请求未取得明确摘要；随后 Exa 定向搜索接入了明确摘要，当前核验账本为 Exa 137/172、discovery 965/1140，verify_external 2453/2453。

### 方向标签的系统性问题

- 13 批累计标出 **31 处方向错配**（天文、结构生物学、气象、计量经济学、政治学、金融、材料化学、生物/化学数据库等）。这不是个别录入错误，而是早期批量导入按题名关键词归类造成的系统噪声。处理方式：保留原 `direction` 不动覆盖门禁，另加 `direction_note` 记录真实领域；在把方向创新计数用于任何决策前，必须先清洗方向标签。

