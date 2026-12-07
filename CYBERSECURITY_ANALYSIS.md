# 网络安全专题逐篇研读、技能矩阵与创新方向

> 范围：专题 JSON 当前 254 条全部纳入，按书目发表年份从新到旧排序；年份缺失项置于最后。此报告不是 254 篇全文精读。

## 结论先读

- 专题覆盖 7 个分类：入侵检测/恶意软件 76、密码学/安全协议 76、网络/系统安全 55、隐私 19、区块链/可信系统 13、安全机器学习 9、身份/访问控制 6。分类仅按当前专题标签统计，不代表质量或课程难度。
- 本地逐篇证据并不均匀：主库书目/短注依据：31 篇；主库标注摘要依据：11 篇；主库标注全文依据（本次未复读原文）：8 篇；Crossref 原始记录含摘要：22 篇；仅 DOI/书目元数据：182 篇。本地等级分布 L1 250、L2 4，但项目未定义等级含义；全专题无全文文本字段。
- 254 条中 120 条 `note_zh` 为通用模板。证据拆分：22 条 Crossref 原始记录含摘要，11 条主库记录注明摘要依据，8 条主库记录注明全文依据但本次未重读原文，213 条只有 DOI/书目信息；三条主库摘要短注（DM-045/046/047）仍是模板，不能声称已知其摘要内容。
- 年份最大值按现有数据为 2024，最早字段为 1890（NS-044，历史隐私法学背景；不纳入现代工程技能路线），其后最早技术书目为 1976；没有 2025/2026 年出版年的论文。此处“最新”指专题现有书目中最新出版年份，不代表截至 2026-11-26 的最新研究综述。
- 范围审计发现明显错分：NS-003 是管理学论文；网络与系统安全组中 43 篇主库交叉项是通用 AI/数据科学/系统方法，另包括 DM-038 的 5G 架构综述等边界记录。报告保留全部 254 条以审计，但明确不把它们作为网络安全能力证据。

## 证据等级与逐篇阅读纪律

| 标记 | 本地可核实材料 | 本报告可作出的判断 |
|---|---|---|
| A | 本地 Crossref 原始记录中含摘要 | 用摘要作有限概括；未读全文，不验证实验或证明细节 |
| B | 主库记录注明“摘要”依据 | 仅将既有摘要依据当阅读线索；此报告不复读全文 |
| C | 主库记录注明“全文”依据 | 仅说明主库记录标注全文依据；本次专题分析未重新审读全文 |
| D | 只有 DOI/题名/作者/出版信息 | 只列题名引导的问题和待核查项，不能断言贡献、方法或效果 |

每条“学习重点”如果是 A/B/C 证据，会说明摘要/主库来源；若为 D，会明确标成题名推断。对比关系按相近题名/研究主题和出版时间给出阅读顺序，不等于对实验优劣的实证排名。创新点是由文献缺口形成的研究建议，不表示该论文作者没有做过。

## 全专题的比较主线

| 研究脉络 | 可比较的问题 | 研读时必须核对 |
|---|---|---|
| 密码学构造与协议 | 安全定义/对手能力、信任假设、功能和效率如何演进 | 证明模型、归约假设、参数、密钥生命周期、实现攻击面 |
| 隐私保护 | 匿名化到差分隐私/密码隐私计算的保护目标差异 | 邻接关系、ε/δ、组合、辅助信息、效用任务、隐私攻击 |
| 网络/系统安全 | 从经典威胁模型到网络、云、IoT/CPS部署 | 资产/信任边界、攻击面、故障模型、告警/恢复代价 |
| IDS/恶意软件 | 规则/统计检测到数据集驱动、行为分析和自适应防御 | 样本来源、标签、时间/家族切分、基线、误报成本与漂移 |
| 安全机器学习 | 对抗样本、投毒、推断/提取及协作训练风险 | 攻击者知识/预算、攻击成功率、鲁棒效用、自适应攻击 |
| 区块链/合约 | 从账本/共识机制到合约漏洞、形式化和生态风险 | 链上状态、调用组合、真实可利用性、误报、gas/经济激励 |
| 身份/访问 | 密码认证、策略访问控制到生物特征验证 | FAR/FRR、模板保护、授权策略、撤销、人口/设备条件 |

## 论文脉络对照（限本地摘要/题录所能支持的范围）

- **密码学与协议**：题录显示从公钥/签名基础（NS-001/002），到口令认证和协议逻辑（NS-031/073/117），再到形式化安全游戏（NS-072/194）、身份/属性加密（NS-012/015/123）和同态加密（NS-006/128/131/142/143）。其中部分节点有本地摘要，其他是题名顺序；不要将其当作经过引文网络确认的历史谱系。可证技能重点是定义对手、核对安全性质与假设，而非仅实现库调用。
- **入侵检测与恶意软件**：题录线索从 Denning IDS（NS-075），经早期 IDS/机器学习检测与数据集（NS-056/086/092），延伸到在线/IoT 异常检测（NS-097/098）和 malware/ransomware/phishing 多支。摘要证据只覆盖少数勒索、恶意软件和钓鱼作品；“在线”不等于概念漂移自适应，随机切分准确率也不足以证明真实泛化。
- **安全 ML**：题名脉络从对抗样本/蒸馏/鲁棒性评价和物理攻击（NS-018/026/039/045/064），到联邦学习综述（ML-026/027）。联邦学习的隐私邻接不自动构成安全保证；检查梯度泄露、投毒、聚合器假设及自适应攻击。
- **隐私与区块链**：题名脉络从匿名发布（NS-004/047）到差分隐私（NS-033/034/148）、模型隐私/成员推断（NS-005/014/063/065），以及区块链/IoT安全背景（NS-010/024）至 Ethereum 合约攻击、语义和自动分析（NS-107–115）。多数条目没有本地摘要，故此处是主题地图而非结论比较。
- **网络/系统组的反例**：该组 55 条中，43 条是主库继承的通用 ML/数据科学/系统基础记录（具体 ID 见范围审计）；这说明专题标签不能直接当成一条有效的网络安全课程序列。

## 网络安全必备技能（由当前证据支持的核心栈）

### 基础层
1. **网络与操作系统**：TCP/IP、DNS、HTTP/TLS、进程/内存/文件系统、权限与日志；用 `NS-031` 的认证通信威胁、`NS-075` 的 IDS 题名线索练习画数据流/信任边界。具体课程先修是学习路径建议，不是论文直接测量的能力。
2. **编程与实验**：Python 用于分析/自动化，C/C++/脚本用于系统与漏洞理解；Linux、Git、容器/虚拟机、抓包、日志解析和可复现实验环境。数据集与 fuzzing 线索包括 `NS-086`、`NS-097`、`NS-098`、`NS-090`，其中只有能访问原文/数据时才能落实实验。
3. **数学与统计**：概率、统计检验、线性代数、优化、复杂度与离散数学；`NS-001`、`NS-119`、`NS-033` 支持分别学习公钥/椭圆曲线/差分隐私概念；理解不平衡数据、阈值和置信区间。

### 方向层
- **密码学/协议**：模运算、哈希/MAC/签名/密钥交换、PKI、形式化安全定义与归约；`NS-072`/`NS-194`/`NS-123` 提供安全游戏/方案线索，`NS-031`/`NS-073`/`NS-117` 提供认证协议线索。需读证明与实现细节；不要把“调用加密库”当成密码设计。
- **系统/网络防御**：安全配置、访问控制、漏洞生命周期、补丁/隔离、网络流量和终端遥测；用 `NS-029` 学 RBAC 概念，用 `NS-114`/`NS-111` 检查智能合约工具评测时要注意证据限制。
- **检测/恶意软件**：静态/动态分析、沙箱、特征工程、异常检测、样本与标签审计；`NS-075`、`NS-086`、`NS-097`、`NS-098` 标出 IDS/数据集/在线/IoT 主题，`NS-162` 的摘要涉及动态恶意软件分析。建立时间外/跨环境测试和误报成本模型。
- **隐私/安全 ML**：DP 与组合（`NS-033`、`NS-148`）、成员推断/加密协作/攻击与防御（`NS-063`、`NS-014`、`NS-018`、`NS-064`）、联邦主题（`ML-027`，仅隐私安全相邻背景）；分别测隐私、效用、通信和攻击成功率。
- **区块链/形式化**：状态机与交易语义、合约分析、静态/符号执行、模型检查/定理证明、经济激励；可先比较 Ethereum 安全综述/工具/语义节点 `NS-113`、`NS-111`、`NS-110`、`NS-108`，读原文确认方法。

### 研究实践层
- 阅读论文时抽取：问题→威胁模型→假设→方法→数据/基线→指标→结果→限制；对没有摘要的记录，先取得论文再做技术结论。
- 评估时先设强基线和消融，避免数据泄漏；报告时间/环境/种子/参数，安全研究另报告攻击者预算、误报、部署成本和复现包。
- 伦理与合法性：只在授权靶场/隔离数据上做分析；避免触碰真实账号、生产系统、恶意样本投放和个人信息。

## 未来创新方向（可检验而非口号）

1. **跨时间、跨组织的入侵检测泛化**（题录线索：Denning `NS-075`、UNSW-NB15 `NS-086`、Kitsune `NS-097`、N-BaIoT `NS-098`）：对照随机切分与时间外/网络外切分；基线选传统规则、树模型和深度检测方法；报告 PR-AUC、FPR@固定召回、检测延迟、漂移后退化和告警量。当前文档没有证据说明这些作品已解决漂移。
2. **数据集可追溯与标签质量**（候选对照 `NS-009`、`NS-086`、`NS-169`）：对 IDS/恶意软件数据建立采集、去重、时间戳、标签来源和污染审计；比较修复前后指标与跨数据集迁移，发布安全的特征统计/审计脚本而非敏感原始流量。
3. **可解释且成本敏感的钓鱼/恶意软件防御**（题录/摘要线索 `NS-079`、`NS-180`、`NS-162`）：比较词法、结构、行为、图/时序特征；以攻击成功率、误报成本、覆盖率、推理时延及用户可理解性共同评价。
4. **自适应攻击下的安全 ML**（相邻案例 `NS-018`、`NS-026`、`NS-039`、`NS-045`、`NS-064`；并比较成员推断 `NS-063`）：统一威胁模型和攻击预算，比较防御前后隐私/鲁棒效用，不只报告干净准确率。
5. **可组合的隐私保护协作检测**（隐私/协作线索 `NS-014`、`NS-021`、`NS-033`、`ML-027`）：联邦/安全聚合/差分隐私结合恶意客户端模型；测隐私预算—检测质量—通信/掉线恢复的联合前沿，并验证成员推断及投毒风险。`ML-027` 是泛联邦学习背景，不作为安全保证证据。
6. **智能合约与基础设施的组合风险**（Ethereum 线索 `NS-107`–`NS-115`）：以可复核交易轨迹评估跨合约/跨协议状态组合；对照静态、符号执行、形式语义工具；指标包括真实漏洞命中率、误报、审计时间、修复后回归和 gas/经济损失估计。
7. **形式化协议保证与实现侧信道的桥接**（协议/实现线索 `NS-031`、`NS-067`、`NS-068`、`NS-072`、`NS-073`、`NS-194`）：覆盖密钥轮换、降级、错误处理、侧信道与配置漂移；报告模型覆盖率、反例、实现测试覆盖和端到端开销。

## 全集逐篇分析（年份降序）

以下每条都对应一个唯一专题 ID。学习重点用于指导读原文；证据 D 时明确只是题名引导问题。技能是阅读/复现实验建议，不等同于论文保证能教会该技能。

### 2024

#### `NS-184` · A comprehensive survey on cyber deception techniques to improve honeypot performance

- **发表信息**：2024；Javadpour, Amir；Ja'fari, Forough；Taleb, Tarik；Shojafar, Mohammad；Benzaïd, Chafika；Computers & Security 140, 103792。[DOI](https://doi.org/10.1016/j.cose.2024.103792)；[来源页](https://doi.org/10.1016/j.cose.2024.103792)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；欺骗防御；阅读比较簇：蜜罐与欺骗防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对诱饵真实性、部署位置、采集偏差和对手是否识别诱饵；区分观察到的攻击流量与真实攻击总体。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-169`《IoTPOT: A Novel Honeypot for Revealing Current IoT Threats》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络部署、攻击行为分析、实验设计、隐私与法律合规。创新问题：比较动态欺骗策略的侦测率、攻击者停留时间、误导成本与生产系统副作用，并公开可复核的观测偏差（研究建议，需先核对原文与前沿工作）。

### 2022

#### `ML-012` · A Survey of Convolutional Neural Networks: Analysis, Applications, and Prospects

- **发表信息**：2022；Li, Zewen；Liu, Fan；Yang, Wenjie；Peng, Shouheng；Zhou, Jun；IEEE Transactions on Neural Networks and Learning Systems 33(12)，2022。[DOI](https://doi.org/10.1109/tnnls.2021.3084827)；[来源页](https://doi.org/10.1109/tnnls.2021.3084827)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `AP-013`《A Survey on Knowledge Graphs: Representation, Acquisition, and Applicati》（2022）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `AP-013` · A Survey on Knowledge Graphs: Representation, Acquisition, and Applications

- **发表信息**：2022；Ji Shaoxiong；Pan Shirui；Cambria Erik；Marttinen Pekka；Yu Philip S.；IEEE Transactions on Neural Networks and Learning Systems。[DOI](https://doi.org/10.1109/tnnls.2021.3070843)；[来源页](https://doi.org/10.1109/tnnls.2021.3070843)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `ML-012`《A Survey of Convolutional Neural Networks: Analysis, Applications, and P》（2022）；较早同簇参照 `DM-025`《A practical approach to flow field reconstruction with sparse or incompl》（2022）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-106` · A Survey on Ransomware: Evolution, Taxonomy, and Defense Solutions

- **发表信息**：2022；Oz, Harun；Aris, Ahmet；Levi, Albert；Uluagac, A. Selcuk；ACM Computing Surveys 54(11s), 1-37。[DOI](https://doi.org/10.1145/3514229)；[来源页](https://doi.org/10.1145/3514229)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：综述 PC、移动端及 IoT/CPS 勒索软件的演化、家族和防御，覆盖其所纳入的研究范围。 可据本地摘要学习，但未读全文。
- **比较位置**：较早同簇参照 `NS-183`《Ransomware Mitigation in the Modern Era: A Comprehensive Review, Researc》（2022）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `DM-025` · A practical approach to flow field reconstruction with sparse or incomplete data through physics informed neural network

- **发表信息**：2022；Xu Shengfeng；Sun Zhenxu；Huang Renfang；Guo Dilong；Yang Guowei；Ju Shengjun；Acta Mechanica Sinica。[DOI](https://doi.org/10.1007/s10409-022-22302-x)；[来源页](https://doi.org/10.1007/s10409-022-22302-x)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `AP-013`《A Survey on Knowledge Graphs: Representation, Acquisition, and Applicati》（2022）；较早同簇参照 `ML-074`《E(3)-equivariant graph neural networks for data-efficient and accurate i》（2022）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `ML-074` · E(3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials

- **发表信息**：2022；Batzner, Simon；Musaelian, Albert；Sun, Lixin；Geiger, Mario；Mailoa, Jonathan P.；等（共 9 位）；Nature Communications 13(1)，2022。[DOI](https://doi.org/10.1038/s41467-022-29939-5)；[来源页](https://doi.org/10.1038/s41467-022-29939-5)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库摘要短注显示：研究 E(3)-等变图网络对分子/材料性质预测的数据效率；这是科学 ML 方法，不构成网络安全证据。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DM-025`《A practical approach to flow field reconstruction with sparse or incompl》（2022）；较早同簇参照 `ML-075`《Scientific Machine Learning Through Physics–Informed Neural Networks: Wh》（2022）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-183` · Ransomware Mitigation in the Modern Era: A Comprehensive Review, Research Challenges, and Future Directions

- **发表信息**：2022；McIntosh, Timothy；Kayes, A. S. M.；Chen, Yi-Ping Phoebe；Ng, Alex；Watters, Paul；ACM Computing Surveys 54(9), 1-36。[DOI](https://doi.org/10.1145/3479393)；[来源页](https://doi.org/10.1145/3479393)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：回顾勒索软件缓解研究的不足，提出统一评价指标，在一组研究上应用并讨论后续方向。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-106`《A Survey on Ransomware: Evolution, Taxonomy, and Defense Solutions》（2022）；较早同簇参照 `NS-181`《Ransomware: Recent advances, analysis, challenges and future research di》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `ML-075` · Scientific Machine Learning Through Physics–Informed Neural Networks: Where we are and What’s Next

- **发表信息**：2022；Cuomo, Salvatore；Di Cola, Vincenzo Schiano；Giampaolo, Fabio；Rozza, Gianluigi；Raissi, Maziar；Piccialli, Francesco；Journal of Scientific Computing 92(3)，2022。[DOI](https://doi.org/10.1007/s10915-022-01939-z)；[来源页](https://doi.org/10.1007/s10915-022-01939-z)
- **专题归类/类型（题名启发式）**：安全机器学习；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库摘要短注显示：综述 PINN 构造、训练、误差来源及正/逆问题；主题是科学计算，不构成网络安全证据。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `ML-074`《E(3)-equivariant graph neural networks for data-efficient and accurate i》（2022）；较早同簇参照 `DM-026`《U2Fusion: A Unified Unsupervised Image Fusion Network》（2022）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：PINN 科学计算综述，现有摘要聚焦 PDE/数值方法，不构成网络安全证据。

#### `NS-115` · SoK: Decentralized Finance (DeFi)

- **发表信息**：2022；Werner, Sam；Perez, Daniel；Gudgeon, Lewis；Klages-Mundt, Ariah；Harz, Dominik；Knottenbelt, William；Proceedings of the 4th ACM Conference on Advances in Financial Technologies, 30-46。[DOI](https://doi.org/10.1145/3558535.3559780)；[来源页](https://doi.org/10.1145/3558535.3559780)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-182`《Who Are the Phishers? Phishing Scam Detection on Ethereum via Network Em》（2022）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `DM-026` · U2Fusion: A Unified Unsupervised Image Fusion Network

- **发表信息**：2022；Xu Han；Ma Jiayi；Jiang Junjun；Guo Xiaojie；Ling Haibin；IEEE Transactions on Pattern Analysis and Machine Intelligence。[DOI](https://doi.org/10.1109/tpami.2020.3012548)；[来源页](https://doi.org/10.1109/tpami.2020.3012548)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `ML-075`《Scientific Machine Learning Through Physics–Informed Neural Networks: Wh》（2022）；较早同簇参照 `ML-022`《1D convolutional neural networks and applications: A survey》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-182` · Who Are the Phishers? Phishing Scam Detection on Ethereum via Network Embedding

- **发表信息**：2022；Wu, Jiajing；Yuan, Qi；Lin, Dan；You, Wei；Chen, Weili；等（共 7 位）；IEEE Transactions on Systems, Man, and Cybernetics: Systems 52(2), 1156-1166。[DOI](https://doi.org/10.1109/tsmc.2020.3016821)；[来源页](https://doi.org/10.1109/tsmc.2020.3016821)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-115`《SoK: Decentralized Finance (DeFi)》（2022）；较早同簇参照 `NS-113`《A Survey on Ethereum Systems Security》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

### 2021

#### `ML-022` · 1D convolutional neural networks and applications: A survey

- **发表信息**：2021；Kiranyaz, Serkan；Avci, Onur；Abdeljaber, Osama；Ince, Turker；Gabbouj, Moncef；Inman, Daniel J.；Mechanical Systems and Signal Processing 151，2021。[DOI](https://doi.org/10.1016/j.ymssp.2020.107398)；[来源页](https://doi.org/10.1016/j.ymssp.2020.107398)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-026`《U2Fusion: A Unified Unsupervised Image Fusion Network》（2022）；较早同簇参照 `DM-003`《A Comprehensive Survey on Graph Neural Networks》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `DM-003` · A Comprehensive Survey on Graph Neural Networks

- **发表信息**：2021；Wu, Zonghan；Pan, Shirui；Chen, Fengwen；Long, Guodong；Zhang, Chengqi；Yu, Philip S.；IEEE TNNLS 32(1), 2021。[DOI](https://doi.org/10.1109/tnnls.2020.2978386)；[来源页](https://doi.org/10.1109/tnnls.2020.2978386)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库全文依据短注：GNN 综述梳理谱域/空域方法、模型和任务；本次未读原文，且属于通用图学习背景。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `ML-022`《1D convolutional neural networks and applications: A survey》（2021）；较早同簇参照 `DM-027`《Decentralized multi-agent reinforcement learning with networked agents: 》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-113` · A Survey on Ethereum Systems Security

- **发表信息**：2021；Chen, Huashan；Pendleton, Marcus；Njilla, Laurent；Xu, Shouhuai；ACM Computing Surveys 53(3), 1-43。[DOI](https://doi.org/10.1145/3391195)；[来源页](https://doi.org/10.1145/3391195)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：对以太坊系统安全中的漏洞、攻击、防御、原因和后果作系统化整理。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-182`《Who Are the Phishers? Phishing Scam Detection on Ethereum via Network Em》（2022）；较早同簇参照 `NS-114`《ContractWard: Automated Vulnerability Detection Models for Ethereum Smar》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `ML-026` · A survey on federated learning

- **发表信息**：2021；Zhang, Chen；Xie, Yu；Bai, Hang；Yu, Bin；Li, Weihong；Gao, Yuan；Knowledge-Based Systems 216，2021。[DOI](https://doi.org/10.1016/j.knosys.2021.106775)；[来源页](https://doi.org/10.1016/j.knosys.2021.106775)
- **专题归类/类型（题名启发式）**：安全机器学习；联邦/协作学习；阅读比较簇：联邦学习与协作安全。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：分别分析梯度/更新泄露、投毒、客户端异质性、聚合器信任和通信成本；“数据不出域”不自动等于隐私安全。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `ML-027`《Advances and Open Problems in Federated Learning》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：在客户端掉线、恶意参与者与成员推断并存时比较安全聚合/鲁棒聚合与隐私预算—精度—通信三方权衡（研究建议，需先核对原文与前沿工作）。
- **范围警示**：相邻领域：联邦学习不自动等于安全学习；核对是否实际处理投毒、推断、鲁棒聚合或安全聚合。

#### `ML-027` · Advances and Open Problems in Federated Learning

- **发表信息**：2021；Kairouz, Peter；McMahan, H. Brendan；Foundations and Trends® in Machine Learning 14(1-2)，2021。[DOI](https://doi.org/10.1561/2200000083)；[来源页](https://doi.org/10.1561/2200000083)
- **专题归类/类型（题名启发式）**：安全机器学习；联邦/协作学习；阅读比较簇：联邦学习与协作安全。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库摘要短注显示：联邦学习综述涉及系统/统计、隐私安全威胁、公平性与激励；只有威胁模型和防护机制部分可作安全邻接背景。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `ML-026`《A survey on federated learning》（2021）；较早同簇参照 `NS-063`《Comprehensive Privacy Analysis of Deep Learning: Passive and Active Whit》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：在客户端掉线、恶意参与者与成员推断并存时比较安全聚合/鲁棒聚合与隐私预算—精度—通信三方权衡（研究建议，需先核对原文与前沿工作）。
- **范围警示**：相邻领域：联邦学习不自动等于安全学习；核对是否实际处理投毒、推断、鲁棒聚合或安全聚合。

#### `NS-114` · ContractWard: Automated Vulnerability Detection Models for Ethereum Smart Contracts

- **发表信息**：2021；Wang, Wei；Song, Jingjing；Xu, Guangquan；Li, Yidong；Wang, Hao；Su, Chunhua；IEEE Transactions on Network Science and Engineering 8(2), 1133-1144。[DOI](https://doi.org/10.1109/tnse.2020.2968505)；[来源页](https://doi.org/10.1109/tnse.2020.2968505)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-113`《A Survey on Ethereum Systems Security》（2021）；较早同簇参照 `NS-180`《Phishing Scams Detection in Ethereum Transaction Network》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `DM-027` · Decentralized multi-agent reinforcement learning with networked agents: recent advances

- **发表信息**：2021；Zhang Kaiqing；Yang Zhuoran；Başar Tamer；Frontiers of Information Technology & Electronic Engineering。[DOI](https://doi.org/10.1631/fitee.1900661)；[来源页](https://doi.org/10.1631/fitee.1900661)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-003`《A Comprehensive Survey on Graph Neural Networks》（2021）；较早同簇参照 `ML-081`《Understanding and Mitigating Gradient Flow Pathologies in Physics-Inform》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `DM-004` · Deep Learning for Anomaly Detection

- **发表信息**：2021；Pang, Guansong；Shen, Chunhua；Cao, Longbing；Hengel, Anton Van Den；ACM Computing Surveys 54(2)，2021。[DOI](https://doi.org/10.1145/3439950)；[来源页](https://doi.org/10.1145/3439950)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库摘要短注讨论深度异常检测方法、数据集、评价协议及偏差/可复现性；它是通用方法背景，不能代表安全场景实证。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较早同簇参照 `NS-030`《Deep Learning Approach for Intelligent Intrusion Detection System》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。
- **范围警示**：方法背景：通用异常检测，并非网络安全专属论文；只能作为检测方法对照，除非原文实验具体针对攻击流量。

#### `NS-180` · Phishing Scams Detection in Ethereum Transaction Network

- **发表信息**：2021；Chen, Liang；Peng, Jiaying；Liu, Yang；Li, Jintang；Xie, Fenfang；Zheng, Zibin；ACM Transactions on Internet Technology 21(1), 1-16。[DOI](https://doi.org/10.1145/3398071)；[来源页](https://doi.org/10.1145/3398071)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：把以太坊账户/交易建图，以 GCN 与自编码器进行节点分类识别钓鱼账户；摘要提到真实数据比较，但没有足够本地细节复核指标。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-114`《ContractWard: Automated Vulnerability Detection Models for Ethereum Smar》（2021）；较早同簇参照 `NS-111`《Empirical review of automated analysis tools on 47,587 Ethereum smart co》（2020）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `NS-181` · Ransomware: Recent advances, analysis, challenges and future research directions

- **发表信息**：2021；Beaman, Craig；Barkworth, Ashley；Akande, Toluwalope David；Hakak, Saqib；Khan, Muhammad Khurram；Computers & Security 111, 102490。[DOI](https://doi.org/10.1016/j.cose.2021.102490)；[来源页](https://doi.org/10.1016/j.cose.2021.102490)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-183`《Ransomware Mitigation in the Modern Era: A Comprehensive Review, Researc》（2022）；较早同簇参照 `NS-179`《The Ransomware-as-a-Service economy within the darknet》（2020）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-105` · The Art, Science, and Engineering of Fuzzing: A Survey

- **发表信息**：2021；Manes, Valentin J.M.；Han, HyungSeok；Han, Choongwoo；Cha, Sang Kil；Egele, Manuel；等（共 7 位）；IEEE Transactions on Software Engineering 47(11), 2312-2331。[DOI](https://doi.org/10.1109/tse.2019.2946563)；[来源页](https://doi.org/10.1109/tse.2019.2946563)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；软件安全测试；阅读比较簇：漏洞发现、模糊测试与程序分析。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：追踪输入生成、覆盖反馈、路径探索、崩溃去重与漏洞确认；比较覆盖率、独特缺陷、资源消耗和可复现性。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-101`《Angora: Efficient Fuzzing by Principled Search》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：C/C++/系统编程、编译器/二进制、覆盖率导向 fuzzing、崩溃分析。创新问题：把 LLM/智能生成与 coverage-guided fuzzing 结合时，重点比较新漏洞率、去重质量、预算公平与安全沙箱（研究建议，需先核对原文与前沿工作）。

#### `ML-081` · Understanding and Mitigating Gradient Flow Pathologies in Physics-Informed Neural Networks

- **发表信息**：2021；Wang, Sifan；Teng, Yujun；Perdikaris, Paris；SIAM Journal on Scientific Computing 43(5)，2021。[DOI](https://doi.org/10.1137/20m1318043)；[来源页](https://doi.org/10.1137/20m1318043)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库摘要短注讨论 PINN 梯度流失衡及其调整策略；这是数值训练问题，不是安全学习研究。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DM-027`《Decentralized multi-agent reinforcement learning with networked agents: 》（2021）；较早同簇参照 `AP-017`《Graph neural networks: A review of methods and applications》（2020）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

### 2020

#### `NS-178` · A Comprehensive Review on Malware Detection Approaches

- **发表信息**：2020；Aslan, Omer；Samet, Refik；IEEE Access 8, 6249-6271。[DOI](https://doi.org/10.1109/access.2019.2963724)；[来源页](https://doi.org/10.1109/access.2019.2963724)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-103`《Towards the development of realistic botnet dataset in the Internet of T》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

#### `NS-112` · A survey on the security of blockchain systems

- **发表信息**：2020；Li, Xiaoqi；Jiang, Peng；Chen, Ting；Luo, Xiapu；Wen, Qiaoyan；Future Generation Computer Systems 107, 841-853。[DOI](https://doi.org/10.1016/j.future.2017.08.020)；[来源页](https://doi.org/10.1016/j.future.2017.08.020)
- **专题归类/类型（题名启发式）**：区块链与可信系统；综述/分类；阅读比较簇：区块链/可信系统综述。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：提取系统层、共识/合约/应用层威胁，攻击假设及分析工具；区分架构综述与安全综述。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-013`《Blockchain challenges and opportunities: a survey》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：分布式系统、合约状态、攻击分类、工具评估。创新问题：面向跨合约/跨协议组合风险建可复核基准，并测量误报与实际可利用性（研究建议，需先核对原文与前沿工作）。

#### `NS-111` · Empirical review of automated analysis tools on 47,587 Ethereum smart contracts

- **发表信息**：2020；Durieux, Thomas；Ferreira, João F.；Abreu, Rui；Cruz, Pedro；Proceedings of the ACM/IEEE 42nd International Conference on Software Engineering, 530-541。[DOI](https://doi.org/10.1145/3377811.3380364)；[来源页](https://doi.org/10.1145/3377811.3380364)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-180`《Phishing Scams Detection in Ethereum Transaction Network》（2021）；较早同簇参照 `NS-109`《Detecting Ponzi Schemes on Ethereum》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `NS-021` · Federated Learning With Differential Privacy: Algorithms and Performance Analysis

- **发表信息**：2020；Wei Kang；Li Jun；Ding Ming；Ma Chuan；Yang Howard H.；等（共 9 位）；IEEE Transactions on Information Forensics and Security。[DOI](https://doi.org/10.1109/tifs.2020.2988575)；[来源页](https://doi.org/10.1109/tifs.2020.2988575)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-014`《Practical Secure Aggregation for Privacy-Preserving Machine Learning》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

#### `AP-017` · Graph neural networks: A review of methods and applications

- **发表信息**：2020；Zhou Jie；Cui Ganqu；Hu Shengding；Zhang Zhengyan；Yang Cheng；等（共 9 位）；AI Open。[DOI](https://doi.org/10.1016/j.aiopen.2021.01.001)；[来源页](https://doi.org/10.1016/j.aiopen.2021.01.001)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `ML-081`《Understanding and Mitigating Gradient Flow Pathologies in Physics-Inform》（2021）；较早同簇参照 `DM-028`《Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-143` · TFHE: Fast Fully Homomorphic Encryption Over the Torus

- **发表信息**：2020；Chillotti, Ilaria；Gama, Nicolas；Georgieva, Mariya；Izabachène, Malika；Journal of Cryptology 33(1), 34-91。[DOI](https://doi.org/10.1007/s00145-019-09319-x)；[来源页](https://doi.org/10.1007/s00145-019-09319-x)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-142`《A Survey on Homomorphic Encryption Schemes》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-179` · The Ransomware-as-a-Service economy within the darknet

- **发表信息**：2020；Meland, Per Håkon；Bayoumy, Yara Fareed Fahmy；Sindre, Guttorm；Computers & Security 92, 101762。[DOI](https://doi.org/10.1016/j.cose.2020.101762)；[来源页](https://doi.org/10.1016/j.cose.2020.101762)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-181`《Ransomware: Recent advances, analysis, challenges and future research di》（2021）；较早同簇参照 `NS-104`《Ransomware payments in the Bitcoin ecosystem》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

### 2019

#### `NS-142` · A Survey on Homomorphic Encryption Schemes

- **发表信息**：2019；Acar, Abbas；Aksu, Hidayet；Uluagac, A. Selcuk；Conti, Mauro；ACM Computing Surveys 51(4), 1-35。[DOI](https://doi.org/10.1145/3214303)；[来源页](https://doi.org/10.1145/3214303)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：综述部分/可搜索/全同态加密的方案族、实现、实用性瓶颈与研究方向。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-143`《TFHE: Fast Fully Homomorphic Encryption Over the Torus》（2020）；较早同簇参照 `NS-141`《Privacy-Preserving Deep Learning via Additively Homomorphic Encryption》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-177` · Asm2Vec: Boosting Static Representation Robustness for Binary Clone Search against Code Obfuscation and Compiler Optimization

- **发表信息**：2019；Ding, Steven H. H.；Fung, Benjamin C. M.；Charland, Philippe；2019 IEEE Symposium on Security and Privacy (SP), 472-489。[DOI](https://doi.org/10.1109/sp.2019.00003)；[来源页](https://doi.org/10.1109/sp.2019.00003)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；安全机器学习；阅读比较簇：对抗机器学习与模型安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：明确攻击者知识/预算、目标和访问权限；区分白盒/黑盒、训练时/推理时攻击，使用鲁棒性而非干净测试准确率单一评价。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-065`《Membership Inference Attacks Against Machine Learning Models》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：机器学习基础、攻防威胁模型、鲁棒优化、数据溯源、红队评测。创新问题：采用自适应攻击、跨模型迁移和真实部署约束的统一基准，报告攻击成功率、鲁棒效用、计算预算与防御可绕过性（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `NS-063` · Comprehensive Privacy Analysis of Deep Learning: Passive and Active White-box Inference Attacks against Centralized and Federated Learning

- **发表信息**：2019；Nasr Milad；Shokri Reza；Houmansadr Amir；2019 IEEE Symposium on Security and Privacy (SP)。[DOI](https://doi.org/10.1109/sp.2019.00065)；[来源页](https://doi.org/10.1109/sp.2019.00065)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；联邦/协作学习；阅读比较簇：联邦学习与协作安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：分别分析梯度/更新泄露、投毒、客户端异质性、聚合器信任和通信成本；“数据不出域”不自动等于隐私安全。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `ML-027`《Advances and Open Problems in Federated Learning》（2021）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：分布式优化、隐私攻击、鲁棒聚合、DP/安全聚合。创新问题：在客户端掉线、恶意参与者与成员推断并存时比较安全聚合/鲁棒聚合与隐私预算—精度—通信三方权衡（研究建议，需先核对原文与前沿工作）。

#### `NS-030` · Deep Learning Approach for Intelligent Intrusion Detection System

- **发表信息**：2019；Vinayakumar R.；Alazab Mamoun；Soman K. P.；Poornachandran Prabaharan；Al-Nemrat Ameer；Venkatraman Sitalakshmi；IEEE Access。[DOI](https://doi.org/10.1109/access.2019.2895334)；[来源页](https://doi.org/10.1109/access.2019.2895334)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-004`《Deep Learning for Anomaly Detection》（2021）；较早同簇参照 `NS-102`《Survey of intrusion detection systems: techniques, datasets and challeng》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-174` · Machine learning for email spam filtering: review, approaches and open research problems

- **发表信息**：2019；Dada, Emmanuel Gbenga；Bassi, Joseph Stephen；Chiroma, Haruna；Abdulhamid, Shafi'i Muhammad；Adetunmbi, Adebayo Olusola；Ajibuwa, Opeyemi Emmanuel；Heliyon 5(6), e01802。[DOI](https://doi.org/10.1016/j.heliyon.2019.e01802)；[来源页](https://doi.org/10.1016/j.heliyon.2019.e01802)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；综述/分类；阅读比较簇：检测/恶意软件综述。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：提取威胁对象、数据来源、特征/模型家族、评测指标和开放限制；与对应数据集/检测论文对照。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-176`《Survey of Attack Projection, Prediction, and Forecasting in Cyber Securi》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：系统性文献分析、数据集审计、检测指标比较。创新问题：用时间外/跨环境数据重测综述中常见方法，检查数据集偏差和概念漂移（研究建议，需先核对原文与前沿工作）。

#### `NS-104` · Ransomware payments in the Bitcoin ecosystem

- **发表信息**：2019；Paquet-Clouston, Masarah；Haslhofer, Bernhard；Dupont, Benoît；Journal of Cybersecurity 5(1)。[DOI](https://doi.org/10.1093/cybsec/tyz003)；[来源页](https://doi.org/10.1093/cybsec/tyz003)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-179`《The Ransomware-as-a-Service economy within the darknet》（2020）；较早同簇参照 `NS-175`《The rise of crypto-ransomware in a changing cybercrime landscape: Taxono》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `DM-028` · Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks

- **发表信息**：2019；Reimers Nils；Gurevych Iryna；Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing (EMNLP-IJCNLP)。[DOI](https://doi.org/10.18653/v1/d19-1410)；[来源页](https://doi.org/10.18653/v1/d19-1410)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `AP-017`《Graph neural networks: A review of methods and applications》（2020）；较早同簇参照 `DM-029`《Squeeze-and-Excitation Networks》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-176` · Survey of Attack Projection, Prediction, and Forecasting in Cyber Security

- **发表信息**：2019；Husak, Martin；Komarkova, Jana；Bou-Harb, Elias；Celeda, Pavel；IEEE Communications Surveys & Tutorials 21(1), 640-660。[DOI](https://doi.org/10.1109/comst.2018.2871866)；[来源页](https://doi.org/10.1109/comst.2018.2871866)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；综述/分类；阅读比较簇：检测/恶意软件综述。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：提取威胁对象、数据来源、特征/模型家族、评测指标和开放限制；与对应数据集/检测论文对照。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-174`《Machine learning for email spam filtering: review, approaches and open r》（2019）；较早同簇参照 `NS-168`《A Survey of Man In The Middle Attacks》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：系统性文献分析、数据集审计、检测指标比较。创新问题：用时间外/跨环境数据重测综述中常见方法，检查数据集偏差和概念漂移（研究建议，需先核对原文与前沿工作）。

#### `NS-102` · Survey of intrusion detection systems: techniques, datasets and challenges

- **发表信息**：2019；Khraisat, Ansam；Gondal, Iqbal；Vamplew, Peter；Kamruzzaman, Joarder；Cybersecurity 2(1)。[DOI](https://doi.org/10.1186/s42400-019-0038-7)；[来源页](https://doi.org/10.1186/s42400-019-0038-7)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-030`《Deep Learning Approach for Intelligent Intrusion Detection System》（2019）；较早同簇参照 `NS-096`《A Deep Learning Approach to Network Intrusion Detection》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-175` · The rise of crypto-ransomware in a changing cybercrime landscape: Taxonomising countermeasures

- **发表信息**：2019；Y. Connolly, Lena；Wall, David S.；Computers & Security 87, 101568。[DOI](https://doi.org/10.1016/j.cose.2019.101568)；[来源页](https://doi.org/10.1016/j.cose.2019.101568)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-104`《Ransomware payments in the Bitcoin ecosystem》（2019）；较早同簇参照 `NS-172`《On the economic significance of ransomware campaigns: A Bitcoin transact》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-103` · Towards the development of realistic botnet dataset in the Internet of Things for network forensic analytics: Bot-IoT dataset

- **发表信息**：2019；Koroniotis, Nickolaos；Moustafa, Nour；Sitnikova, Elena；Turnbull, Benjamin；Future Generation Computer Systems 100, 779-796。[DOI](https://doi.org/10.1016/j.future.2019.05.041)；[来源页](https://doi.org/10.1016/j.future.2019.05.041)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-178`《A Comprehensive Review on Malware Detection Approaches》（2020）；较早同簇参照 `NS-098`《N-BaIoT—Network-Based Detection of IoT Botnet Attacks Using Deep Autoenc》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

### 2018

#### `NS-096` · A Deep Learning Approach to Network Intrusion Detection

- **发表信息**：2018；Shone, Nathan；Ngoc, Tran Nguyen；Phai, Vu Dinh；Shi, Qi；IEEE Transactions on Emerging Topics in Computational Intelligence 2(1), 41-50。[DOI](https://doi.org/10.1109/tetci.2017.2772792)；[来源页](https://doi.org/10.1109/tetci.2017.2772792)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-102`《Survey of intrusion detection systems: techniques, datasets and challeng》（2019）；较早同簇参照 `NS-097`《Kitsune: An Ensemble of Autoencoders for Online Network Intrusion Detect》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-039` · Adversarial Examples in the Physical World

- **发表信息**：2018；Kurakin Alexey；Goodfellow Ian J.；Bengio Samy；Artificial Intelligence Safety and Security。[DOI](https://doi.org/10.1201/9781351251389-8)；[来源页](https://doi.org/10.1201/9781351251389-8)
- **专题归类/类型（题名启发式）**：安全机器学习；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-045`《Boosting Adversarial Attacks with Momentum》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-101` · Angora: Efficient Fuzzing by Principled Search

- **发表信息**：2018；Chen, Peng；Chen, Hao；2018 IEEE Symposium on Security and Privacy (SP), 711-725。[DOI](https://doi.org/10.1109/sp.2018.00046)；[来源页](https://doi.org/10.1109/sp.2018.00046)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；软件安全测试；阅读比较簇：漏洞发现、模糊测试与程序分析。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：追踪输入生成、覆盖反馈、路径探索、崩溃去重与漏洞确认；比较覆盖率、独特缺陷、资源消耗和可复现性。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-105`《The Art, Science, and Engineering of Fuzzing: A Survey》（2021）；较早同簇参照 `NS-095`《Directed Greybox Fuzzing》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：C/C++/系统编程、编译器/二进制、覆盖率导向 fuzzing、崩溃分析。创新问题：把 LLM/智能生成与 coverage-guided fuzzing 结合时，重点比较新漏洞率、去重质量、预算公平与安全沙箱（研究建议，需先核对原文与前沿工作）。

#### `NS-013` · Blockchain challenges and opportunities: a survey

- **发表信息**：2018；Zheng Zibin；Xie Shaoan；Dai Hong Ning；Chen Xiangping；Wang Huaimin；International Journal of Web and Grid Services。[DOI](https://doi.org/10.1504/ijwgs.2018.095647)；[来源页](https://doi.org/10.1504/ijwgs.2018.095647)
- **专题归类/类型（题名启发式）**：区块链与可信系统；综述/分类；阅读比较簇：区块链/可信系统综述。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：提取系统层、共识/合约/应用层威胁，攻击假设及分析工具；区分架构综述与安全综述。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-112`《A survey on the security of blockchain systems》（2020）；较早同簇参照 `NS-024`《IoT security: Review, blockchain solutions, and open challenges》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：分布式系统、合约状态、攻击分类、工具评估。创新问题：面向跨合约/跨协议组合风险建可复核基准，并测量误报与实际可利用性（研究建议，需先核对原文与前沿工作）。

#### `NS-045` · Boosting Adversarial Attacks with Momentum

- **发表信息**：2018；Dong Yinpeng；Liao Fangzhou；Pang Tianyu；Su Hang；Zhu Jun；等（共 7 位）；2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition。[DOI](https://doi.org/10.1109/cvpr.2018.00957)；[来源页](https://doi.org/10.1109/cvpr.2018.00957)
- **专题归类/类型（题名启发式）**：安全机器学习；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-039`《Adversarial Examples in the Physical World》（2018）；较早同簇参照 `NS-026`《Distillation as a Defense to Adversarial Perturbations Against Deep Neur》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-109` · Detecting Ponzi Schemes on Ethereum

- **发表信息**：2018；Chen, Weili；Zheng, Zibin；Cui, Jiahui；Ngai, Edith；Zheng, Peilin；Zhou, Yuren；Proceedings of the 2018 World Wide Web Conference on World Wide Web - WWW '18, 1409-1418。[DOI](https://doi.org/10.1145/3178876.3186046)；[来源页](https://doi.org/10.1145/3178876.3186046)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-111`《Empirical review of automated analysis tools on 47,587 Ethereum smart co》（2020）；较早同簇参照 `NS-110`《KEVM: A Complete Formal Semantics of the Ethereum Virtual Machine》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `NS-024` · IoT security: Review, blockchain solutions, and open challenges

- **发表信息**：2018；Khan Minhaj Ahmad；Salah Khaled；Future Generation Computer Systems。[DOI](https://doi.org/10.1016/j.future.2017.11.022)；[来源页](https://doi.org/10.1016/j.future.2017.11.022)
- **专题归类/类型（题名启发式）**：区块链与可信系统；综述/分类；阅读比较簇：区块链/可信系统综述。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：提取系统层、共识/合约/应用层威胁，攻击假设及分析工具；区分架构综述与安全综述。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-013`《Blockchain challenges and opportunities: a survey》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：分布式系统、合约状态、攻击分类、工具评估。创新问题：面向跨合约/跨协议组合风险建可复核基准，并测量误报与实际可利用性（研究建议，需先核对原文与前沿工作）。

#### `NS-110` · KEVM: A Complete Formal Semantics of the Ethereum Virtual Machine

- **发表信息**：2018；Hildenbrandt, Everett；Saxena, Manasvi；Rodrigues, Nishant；Zhu, Xiaoran；Daian, Philip；等（共 11 位）；2018 IEEE 31st Computer Security Foundations Symposium (CSF), 204-217。[DOI](https://doi.org/10.1109/csf.2018.00022)；[来源页](https://doi.org/10.1109/csf.2018.00022)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-109`《Detecting Ponzi Schemes on Ethereum》（2018）；较早同簇参照 `NS-107`《A Survey of Attacks on Ethereum Smart Contracts (SoK)》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `NS-097` · Kitsune: An Ensemble of Autoencoders for Online Network Intrusion Detection

- **发表信息**：2018；Mirsky, Yisroel；Doitshman, Tomer；Elovici, Yuval；Shabtai, Asaf；Proceedings 2018 Network and Distributed System Security Symposium。[DOI](https://doi.org/10.14722/ndss.2018.23204)；[来源页](https://doi.org/10.14722/ndss.2018.23204)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-096`《A Deep Learning Approach to Network Intrusion Detection》（2018）；较早同簇参照 `NS-009`《Toward Generating a New Intrusion Detection Dataset and Intrusion Traffi》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-098` · N-BaIoT—Network-Based Detection of IoT Botnet Attacks Using Deep Autoencoders

- **发表信息**：2018；Meidan, Yair；Bohadana, Michael；Mathov, Yael；Mirsky, Yisroel；Shabtai, Asaf；等（共 7 位）；IEEE Pervasive Computing 17(3), 12-22。[DOI](https://doi.org/10.1109/mprv.2018.03367731)；[来源页](https://doi.org/10.1109/mprv.2018.03367731)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-103`《Towards the development of realistic botnet dataset in the Internet of T》（2019）；较早同簇参照 `NS-085`《An empirical comparison of botnet detection methods》（2014）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

#### `NS-172` · On the economic significance of ransomware campaigns: A Bitcoin transactions perspective

- **发表信息**：2018；Conti, Mauro；Gangwal, Ankit；Ruj, Sushmita；Computers & Security 79, 162-189。[DOI](https://doi.org/10.1016/j.cose.2018.08.008)；[来源页](https://doi.org/10.1016/j.cose.2018.08.008)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-175`《The rise of crypto-ransomware in a changing cybercrime landscape: Taxono》（2019）；较早同簇参照 `NS-171`《R-Locker: Thwarting ransomware action through a honeyfile-based approach》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-108` · Osiris

- **发表信息**：2018；Torres, Christof Ferreira；Schütte, Julian；State, Radu；Proceedings of the 34th Annual Computer Security Applications Conference, 664-676。[DOI](https://doi.org/10.1145/3274694.3274737)；[来源页](https://doi.org/10.1145/3274694.3274737)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/可信系统；阅读比较簇：可信系统/区块链。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先画参与者、状态、信任假设和资产，再找系统安全性质与攻击收益/成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：本专题未找到题名足够接近的同簇相邻作品；可与同领域综述/基准论文对照，但需读全文后再评价。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：分布式系统、状态机、威胁建模。创新问题：对组合攻击、升级和经济激励作可复核压力测试（研究建议，需先核对原文与前沿工作）。

#### `NS-141` · Privacy-Preserving Deep Learning via Additively Homomorphic Encryption

- **发表信息**：2018；Phong, Le Trieu；Aono, Yoshinori；Hayashi, Takuya；Wang, Lihua；Moriai, Shiho；IEEE Transactions on Information Forensics and Security 13(5), 1333-1345。[DOI](https://doi.org/10.1109/tifs.2017.2787987)；[来源页](https://doi.org/10.1109/tifs.2017.2787987)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-142`《A Survey on Homomorphic Encryption Schemes》（2019）；较早同簇参照 `NS-023`《Homomorphic Encryption for Arithmetic of Approximate Numbers》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-171` · R-Locker: Thwarting ransomware action through a honeyfile-based approach

- **发表信息**：2018；Gómez-Hernández, J.A.；Álvarez-González, L.；García-Teodoro, P.；Computers & Security 73, 389-398。[DOI](https://doi.org/10.1016/j.cose.2017.11.019)；[来源页](https://doi.org/10.1016/j.cose.2017.11.019)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-172`《On the economic significance of ransomware campaigns: A Bitcoin transact》（2018）；较早同簇参照 `NS-100`《Ransomware threat success factors, taxonomy, and countermeasures: A surv》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-100` · Ransomware threat success factors, taxonomy, and countermeasures: A survey and research directions

- **发表信息**：2018；Al-rimy, Bander Ali Saleh；Maarof, Mohd Aizaini；Shaid, Syed Zainudeen Mohd；Computers & Security 74, 144-166。[DOI](https://doi.org/10.1016/j.cose.2018.01.001)；[来源页](https://doi.org/10.1016/j.cose.2018.01.001)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-171`《R-Locker: Thwarting ransomware action through a honeyfile-based approach》（2018）；较早同簇参照 `NS-099`《Tracking Ransomware End-to-end》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `DM-029` · Squeeze-and-Excitation Networks

- **发表信息**：2018；Hu Jie；Shen Li；Sun Gang；2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition。[DOI](https://doi.org/10.1109/cvpr.2018.00745)；[来源页](https://doi.org/10.1109/cvpr.2018.00745)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-028`《Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks》（2019）；较早同簇参照 `DM-030`《Densely Connected Convolutional Networks》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-009` · Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization

- **发表信息**：2018；Sharafaldin Iman；Habibi Lashkari Arash；Ghorbani Ali A.；Proceedings of the 4th International Conference on Information Systems Security and Privacy。[DOI](https://doi.org/10.5220/0006639801080116)；[来源页](https://doi.org/10.5220/0006639801080116)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-097`《Kitsune: An Ensemble of Autoencoders for Online Network Intrusion Detect》（2018）；较早同簇参照 `NS-092`《A Deep Learning Approach for Intrusion Detection Using Recurrent Neural 》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-099` · Tracking Ransomware End-to-end

- **发表信息**：2018；Huang, Danny Yuxing；Aliapoulios, Maxwell Matthaios；Li, Vector Guo；Invernizzi, Luca；Bursztein, Elie；等（共 10 位）；2018 IEEE Symposium on Security and Privacy (SP), 618-631。[DOI](https://doi.org/10.1109/sp.2018.00047)；[来源页](https://doi.org/10.1109/sp.2018.00047)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-100`《Ransomware threat success factors, taxonomy, and countermeasures: A surv》（2018）；较早同簇参照 `NS-173`《Uncovering the Face of Android Ransomware: Characterization and Real-Tim》（2018）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-173` · Uncovering the Face of Android Ransomware: Characterization and Real-Time Detection

- **发表信息**：2018；Chen, Jing；Wang, Chiheng；Zhao, Ziming；Chen, Kai；Du, Ruiying；Ahn, Gail-Joon；IEEE Transactions on Information Forensics and Security 13(5), 1286-1300。[DOI](https://doi.org/10.1109/tifs.2017.2787905)；[来源页](https://doi.org/10.1109/tifs.2017.2787905)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-099`《Tracking Ransomware End-to-end》（2018）；较早同簇参照 `NS-093`《Redemption: Real-Time Protection Against Ransomware at End-Hosts》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

### 2017

#### `NS-092` · A Deep Learning Approach for Intrusion Detection Using Recurrent Neural Networks

- **发表信息**：2017；Yin, Chuanlong；Zhu, Yuefei；Fei, Jinlong；He, Xinzheng；IEEE Access 5, 21954-21961。[DOI](https://doi.org/10.1109/access.2017.2762418)；[来源页](https://doi.org/10.1109/access.2017.2762418)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-009`《Toward Generating a New Intrusion Detection Dataset and Intrusion Traffi》（2018）；较早同簇参照 `NS-017`《A Survey of Data Mining and Machine Learning Methods for Cyber Security 》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-107` · A Survey of Attacks on Ethereum Smart Contracts (SoK)

- **发表信息**：2017；Atzei, Nicola；Bartoletti, Massimo；Cimoli, Tiziana；Lecture Notes in Computer Science, 164-186。[DOI](https://doi.org/10.1007/978-3-662-54455-6_8)；[来源页](https://doi.org/10.1007/978-3-662-54455-6_8)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-110`《KEVM: A Complete Formal Semantics of the Ethereum Virtual Machine》（2018）；较早同簇参照 `NS-010`《Blockchains and Smart Contracts for the Internet of Things》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `NS-020` · A Survey on Internet of Things: Architecture, Enabling Technologies, Security and Privacy, and Applications

- **发表信息**：2017；Lin Jie；Yu Wei；Zhang Nan；Yang Xinyu；Zhang Hanlin；Zhao Wei；IEEE Internet of Things Journal。[DOI](https://doi.org/10.1109/jiot.2017.2683200)；[来源页](https://doi.org/10.1109/jiot.2017.2683200)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；综述/分类；阅读比较簇：隐私保护综述。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较隐私定义、对手辅助信息、发布机制/计算原语与数据效用；区分法律/行为概念和技术保护。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：本专题未找到题名足够接近的同簇相邻作品；可与同领域综述/基准论文对照，但需读全文后再评价。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：隐私模型、DP/密码原语、风险效用分析。创新问题：评估多次发布、辅助信息和模型推断下的组合隐私风险（研究建议，需先核对原文与前沿工作）。

#### `NS-016` · An Overview of Blockchain Technology: Architecture, Consensus, and Future Trends

- **发表信息**：2017；Zheng Zibin；Xie Shaoan；Dai Hongning；Chen Xiangping；Wang Huaimin；2017 IEEE International Congress on Big Data (BigData Congress)。[DOI](https://doi.org/10.1109/bigdatacongress.2017.85)；[来源页](https://doi.org/10.1109/bigdatacongress.2017.85)
- **专题归类/类型（题名启发式）**：区块链与可信系统；系统/网络安全；阅读比较簇：网络、系统与基础设施安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出资产、信任边界、故障/攻击模型和协议/系统假设；把安全性质与可用性、延迟、扩展性及故障恢复共同考察。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-208`《Attack Detection and Identification in Cyber-Physical Systems》（2013）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：TCP/IP、Linux/分布式系统、密码配置、威胁建模、日志与测量。创新问题：针对云原生、IoT/CPS 与软件供应链做端到端攻击面组合测试，评估安全控制在故障、升级和异构部署下的可验证性（研究建议，需先核对原文与前沿工作）。

#### `NS-066` · DeepLog

- **发表信息**：2017；Du Min；Li Feifei；Zheng Guineng；Srikumar Vivek；Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security。[DOI](https://doi.org/10.1145/3133956.3134015)；[来源页](https://doi.org/10.1145/3133956.3134015)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；检测分析；阅读比较簇：检测/恶意软件。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：定位检测对象、信号来源、标签方式和评测切分；审查基线是否足以支撑结论。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-170`《PayBreak》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全数据分析、特征/行为分析、评测设计。创新问题：用时间外或跨环境数据验证泛化，并记录误报代价（研究建议，需先核对原文与前沿工作）。

#### `DM-030` · Densely Connected Convolutional Networks

- **发表信息**：2017；Huang Gao；Liu Zhuang；Van Der Maaten Laurens；Weinberger Kilian Q.；2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)。[DOI](https://doi.org/10.1109/cvpr.2017.243)；[来源页](https://doi.org/10.1109/cvpr.2017.243)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-029`《Squeeze-and-Excitation Networks》（2018）；较早同簇参照 `ML-042`《Feature Pyramid Networks for Object Detection》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-095` · Directed Greybox Fuzzing

- **发表信息**：2017；Böhme, Marcel；Pham, Van-Thuan；Nguyen, Manh-Dung；Roychoudhury, Abhik；Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security, 2329-2344。[DOI](https://doi.org/10.1145/3133956.3134020)；[来源页](https://doi.org/10.1145/3133956.3134020)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；软件安全测试；阅读比较簇：漏洞发现、模糊测试与程序分析。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：追踪输入生成、覆盖反馈、路径探索、崩溃去重与漏洞确认；比较覆盖率、独特缺陷、资源消耗和可复现性。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-101`《Angora: Efficient Fuzzing by Principled Search》（2018）；较早同簇参照 `NS-091`《Coverage-based Greybox Fuzzing as Markov Chain》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：C/C++/系统编程、编译器/二进制、覆盖率导向 fuzzing、崩溃分析。创新问题：把 LLM/智能生成与 coverage-guided fuzzing 结合时，重点比较新漏洞率、去重质量、预算公平与安全沙箱（研究建议，需先核对原文与前沿工作）。

#### `ML-042` · Feature Pyramid Networks for Object Detection

- **发表信息**：2017；Lin, Tsung-Yi；Dollar, Piotr；Girshick, Ross；He, Kaiming；Hariharan, Bharath；Belongie, Serge；2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)，2017。[DOI](https://doi.org/10.1109/cvpr.2017.106)；[来源页](https://doi.org/10.1109/cvpr.2017.106)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-030`《Densely Connected Convolutional Networks》（2017）；较早同簇参照 `VA-010`《Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Loca》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `VA-010` · Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization

- **发表信息**：2017；Selvaraju Ramprasaath R.；Cogswell Michael；Das Abhishek；Vedantam Ramakrishna；Parikh Devi；Batra Dhruv；2017 IEEE International Conference on Computer Vision (ICCV)。[DOI](https://doi.org/10.1109/iccv.2017.74)；[来源页](https://doi.org/10.1109/iccv.2017.74)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `ML-042`《Feature Pyramid Networks for Object Detection》（2017）；较早同簇参照 `DM-032`《Pyramid Scene Parsing Network》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-023` · Homomorphic Encryption for Arithmetic of Approximate Numbers

- **发表信息**：2017；Cheon Jung Hee；Kim Andrey；Kim Miran；Song Yongsoo；Lecture Notes in Computer Science Advances in Cryptology – ASIACRYPT 2017。[DOI](https://doi.org/10.1007/978-3-319-70694-8_15)；[来源页](https://doi.org/10.1007/978-3-319-70694-8_15)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-141`《Privacy-Preserving Deep Learning via Additively Homomorphic Encryption》（2018）；较早同簇参照 `NS-205`《FHEW: Bootstrapping Homomorphic Encryption in Less Than a Second》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-065` · Membership Inference Attacks Against Machine Learning Models

- **发表信息**：2017；Shokri Reza；Stronati Marco；Song Congzheng；Shmatikov Vitaly；2017 IEEE Symposium on Security and Privacy (SP)。[DOI](https://doi.org/10.1109/sp.2017.41)；[来源页](https://doi.org/10.1109/sp.2017.41)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；安全机器学习；阅读比较簇：对抗机器学习与模型安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：明确攻击者知识/预算、目标和访问权限；区分白盒/黑盒、训练时/推理时攻击，使用鲁棒性而非干净测试准确率单一评价。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-177`《Asm2Vec: Boosting Static Representation Robustness for Binary Clone Sear》（2019）；较早同簇参照 `NS-064`《Towards Evaluating the Robustness of Neural Networks》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：机器学习基础、攻防威胁模型、鲁棒优化、数据溯源、红队评测。创新问题：采用自适应攻击、跨模型迁移和真实部署约束的统一基准，报告攻击成功率、鲁棒效用、计算预算与防御可绕过性（研究建议，需先核对原文与前沿工作）。

#### `NS-170` · PayBreak

- **发表信息**：2017；Kolodenker, Eugene；Koch, William；Stringhini, Gianluca；Egele, Manuel；Proceedings of the 2017 ACM on Asia Conference on Computer and Communications Security, 599-611。[DOI](https://doi.org/10.1145/3052973.3053035)；[来源页](https://doi.org/10.1145/3052973.3053035)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；检测分析；阅读比较簇：检测/恶意软件。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：定位检测对象、信号来源、标签方式和评测切分；审查基线是否足以支撑结论。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-066`《DeepLog》（2017）；较早同簇参照 `NS-164`《Measuring the Cost of Cybercrime》（2013）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全数据分析、特征/行为分析、评测设计。创新问题：用时间外或跨环境数据验证泛化，并记录误报代价（研究建议，需先核对原文与前沿工作）。

#### `NS-094` · Phishing environments, techniques, and countermeasures: A survey

- **发表信息**：2017；Aleroud, Ahmed；Zhou, Lina；Computers & Security 68, 160-196。[DOI](https://doi.org/10.1016/j.cose.2017.04.006)；[来源页](https://doi.org/10.1016/j.cose.2017.04.006)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-167`《Why phishing still works: User strategies for combating phishing attacks》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-014` · Practical Secure Aggregation for Privacy-Preserving Machine Learning

- **发表信息**：2017；Bonawitz Keith；Ivanov Vladimir；Kreuter Ben；Marcedone Antonio；McMahan H. Brendan；等（共 9 位）；Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security。[DOI](https://doi.org/10.1145/3133956.3133982)；[来源页](https://doi.org/10.1145/3133956.3133982)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-021`《Federated Learning With Differential Privacy: Algorithms and Performance》（2020）；较早同簇参照 `NS-058`《SecureML: A System for Scalable Privacy-Preserving Machine Learning》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

#### `DM-032` · Pyramid Scene Parsing Network

- **发表信息**：2017；Zhao Hengshuang；Shi Jianping；Qi Xiaojuan；Wang Xiaogang；Jia Jiaya；2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)。[DOI](https://doi.org/10.1109/cvpr.2017.660)；[来源页](https://doi.org/10.1109/cvpr.2017.660)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `VA-010`《Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Loca》（2017）；较早同簇参照 `SP-008`《Real-Time Single Image and Video Super-Resolution Using an Efficient Sub》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-093` · Redemption: Real-Time Protection Against Ransomware at End-Hosts

- **发表信息**：2017；Kharraz, Amin；Kirda, Engin；Lecture Notes in Computer Science, 98-119。[DOI](https://doi.org/10.1007/978-3-319-66332-6_5)；[来源页](https://doi.org/10.1007/978-3-319-66332-6_5)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-173`《Uncovering the Face of Android Ransomware: Characterization and Real-Tim》（2018）；较早同簇参照 `NS-089`《CryptoLock (and Drop It): Stopping Ransomware Attacks on User Data》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-058` · SecureML: A System for Scalable Privacy-Preserving Machine Learning

- **发表信息**：2017；Mohassel Payman；Zhang Yupeng；2017 IEEE Symposium on Security and Privacy (SP)。[DOI](https://doi.org/10.1109/sp.2017.12)；[来源页](https://doi.org/10.1109/sp.2017.12)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-014`《Practical Secure Aggregation for Privacy-Preserving Machine Learning》（2017）；较早同簇参照 `NS-005`《Deep Learning with Differential Privacy》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

#### `NS-064` · Towards Evaluating the Robustness of Neural Networks

- **发表信息**：2017；Carlini Nicholas；Wagner David；2017 IEEE Symposium on Security and Privacy (SP)。[DOI](https://doi.org/10.1109/sp.2017.49)；[来源页](https://doi.org/10.1109/sp.2017.49)
- **专题归类/类型（题名启发式）**：安全机器学习；安全机器学习；阅读比较簇：对抗机器学习与模型安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：明确攻击者知识/预算、目标和访问权限；区分白盒/黑盒、训练时/推理时攻击，使用鲁棒性而非干净测试准确率单一评价。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-065`《Membership Inference Attacks Against Machine Learning Models》（2017）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：机器学习基础、攻防威胁模型、鲁棒优化、数据溯源、红队评测。创新问题：采用自适应攻击、跨模型迁移和真实部署约束的统一基准，报告攻击成功率、鲁棒效用、计算预算与防御可绕过性（研究建议，需先核对原文与前沿工作）。

### 2016

#### `NS-017` · A Survey of Data Mining and Machine Learning Methods for Cyber Security Intrusion Detection

- **发表信息**：2016；Buczak Anna L.；Guven Erhan；IEEE Communications Surveys & Tutorials。[DOI](https://doi.org/10.1109/comst.2015.2494502)；[来源页](https://doi.org/10.1109/comst.2015.2494502)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-092`《A Deep Learning Approach for Intrusion Detection Using Recurrent Neural 》（2017）；较早同簇参照 `NS-086`《UNSW-NB15: a comprehensive data set for network intrusion detection syst》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-168` · A Survey of Man In The Middle Attacks

- **发表信息**：2016；Conti, Mauro；Dragoni, Nicola；Lesyk, Viktor；IEEE Communications Surveys & Tutorials 18(3), 2027-2051。[DOI](https://doi.org/10.1109/comst.2016.2548426)；[来源页](https://doi.org/10.1109/comst.2016.2548426)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；综述/分类；阅读比较簇：检测/恶意软件综述。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：提取威胁对象、数据来源、特征/模型家族、评测指标和开放限制；与对应数据集/检测论文对照。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-176`《Survey of Attack Projection, Prediction, and Forecasting in Cyber Securi》（2019）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：系统性文献分析、数据集审计、检测指标比较。创新问题：用时间外/跨环境数据重测综述中常见方法，检查数据集偏差和概念漂移（研究建议，需先核对原文与前沿工作）。

#### `NS-010` · Blockchains and Smart Contracts for the Internet of Things

- **发表信息**：2016；Christidis Konstantinos；Devetsikiotis Michael；IEEE Access。[DOI](https://doi.org/10.1109/access.2016.2566339)；[来源页](https://doi.org/10.1109/access.2016.2566339)
- **专题归类/类型（题名启发式）**：区块链与可信系统；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-107`《A Survey of Attacks on Ethereum Smart Contracts (SoK)》（2017）；较早同簇参照 `NS-055`《Hawk: The Blockchain Model of Cryptography and Privacy-Preserving Smart 》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `NS-091` · Coverage-based Greybox Fuzzing as Markov Chain

- **发表信息**：2016；Böhme, Marcel；Pham, Van-Thuan；Roychoudhury, Abhik；Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security, 1032-1043。[DOI](https://doi.org/10.1145/2976749.2978428)；[来源页](https://doi.org/10.1145/2976749.2978428)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；软件安全测试；阅读比较簇：漏洞发现、模糊测试与程序分析。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：追踪输入生成、覆盖反馈、路径探索、崩溃去重与漏洞确认；比较覆盖率、独特缺陷、资源消耗和可复现性。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-095`《Directed Greybox Fuzzing》（2017）；较早同簇参照 `NS-090`《Driller: Augmenting Fuzzing Through Selective Symbolic Execution》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：C/C++/系统编程、编译器/二进制、覆盖率导向 fuzzing、崩溃分析。创新问题：把 LLM/智能生成与 coverage-guided fuzzing 结合时，重点比较新漏洞率、去重质量、预算公平与安全沙箱（研究建议，需先核对原文与前沿工作）。

#### `NS-089` · CryptoLock (and Drop It): Stopping Ransomware Attacks on User Data

- **发表信息**：2016；Scaife, Nolen；Carter, Henry；Traynor, Patrick；Butler, Kevin R. B.；2016 IEEE 36th International Conference on Distributed Computing Systems (ICDCS), 303-312。[DOI](https://doi.org/10.1109/icdcs.2016.46)；[来源页](https://doi.org/10.1109/icdcs.2016.46)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-093`《Redemption: Real-Time Protection Against Ransomware at End-Hosts》（2017）；较早同簇参照 `NS-087`《Cutting the Gordian Knot: A Look Under the Hood of Ransomware Attacks》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-005` · Deep Learning with Differential Privacy

- **发表信息**：2016；Abadi Martin；Chu Andy；Goodfellow Ian；McMahan H. Brendan；Mironov Ilya；等（共 7 位）；Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security。[DOI](https://doi.org/10.1145/2976749.2978318)；[来源页](https://doi.org/10.1145/2976749.2978318)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-058`《SecureML: A System for Scalable Privacy-Preserving Machine Learning》（2017）；较早同簇参照 `NS-060`《Privacy-Preserving Deep Learning》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

#### `NS-026` · Distillation as a Defense to Adversarial Perturbations Against Deep Neural Networks

- **发表信息**：2016；Papernot Nicolas；McDaniel Patrick；Wu Xi；Jha Somesh；Swami Ananthram；2016 IEEE Symposium on Security and Privacy (SP)。[DOI](https://doi.org/10.1109/sp.2016.41)；[来源页](https://doi.org/10.1109/sp.2016.41)
- **专题归类/类型（题名启发式）**：安全机器学习；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-045`《Boosting Adversarial Attacks with Momentum》（2018）；较早同簇参照 `NS-018`《The Limitations of Deep Learning in Adversarial Settings》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-090` · Driller: Augmenting Fuzzing Through Selective Symbolic Execution

- **发表信息**：2016；Stephens, Nick；Grosen, John；Salls, Christopher；Dutcher, Andrew；Wang, Ruoyu；等（共 9 位）；Proceedings 2016 Network and Distributed System Security Symposium。[DOI](https://doi.org/10.14722/ndss.2016.23368)；[来源页](https://doi.org/10.14722/ndss.2016.23368)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；软件安全测试；阅读比较簇：漏洞发现、模糊测试与程序分析。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：追踪输入生成、覆盖反馈、路径探索、崩溃去重与漏洞确认；比较覆盖率、独特缺陷、资源消耗和可复现性。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-091`《Coverage-based Greybox Fuzzing as Markov Chain》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：C/C++/系统编程、编译器/二进制、覆盖率导向 fuzzing、崩溃分析。创新问题：把 LLM/智能生成与 coverage-guided fuzzing 结合时，重点比较新漏洞率、去重质量、预算公平与安全沙箱（研究建议，需先核对原文与前沿工作）。

#### `NS-055` · Hawk: The Blockchain Model of Cryptography and Privacy-Preserving Smart Contracts

- **发表信息**：2016；Kosba Ahmed；Miller Andrew；Shi Elaine；Wen Zikai；Papamanthou Charalampos；2016 IEEE Symposium on Security and Privacy (SP)。[DOI](https://doi.org/10.1109/sp.2016.55)；[来源页](https://doi.org/10.1109/sp.2016.55)
- **专题归类/类型（题名启发式）**：密码学与安全协议；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-010`《Blockchains and Smart Contracts for the Internet of Things》（2016）；较早同簇参照 `NS-132`《Functional Encryption: Definitions and Challenges》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `NS-169` · IoTPOT: A Novel Honeypot for Revealing Current IoT Threats

- **发表信息**：2016；Pa, Yin Minn Pa；Suzuki, Shogo；Yoshioka, Katsunari；Matsumoto, Tsutomu；Kasama, Takahiro；Rossow, Christian；Journal of Information Processing 24(3), 522-533。[DOI](https://doi.org/10.2197/ipsjjip.24.522)；[来源页](https://doi.org/10.2197/ipsjjip.24.522)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；欺骗防御；阅读比较簇：蜜罐与欺骗防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对诱饵真实性、部署位置、采集偏差和对手是否识别诱饵；区分观察到的攻击流量与真实攻击总体。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-184`《A comprehensive survey on cyber deception techniques to improve honeypot》（2024）；较早同簇参照 `NS-161`《Statistical analysis of honeypot data and building of Kyoto 2006+ datase》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络部署、攻击行为分析、实验设计、隐私与法律合规。创新问题：比较动态欺骗策略的侦测率、攻击者停留时间、误导成本与生产系统副作用，并公开可复核的观测偏差（研究建议，需先核对原文与前沿工作）。

#### `SP-008` · Real-Time Single Image and Video Super-Resolution Using an Efficient Sub-Pixel Convolutional Neural Network

- **发表信息**：2016；Shi Wenzhe；Caballero Jose；Huszar Ferenc；Totz Johannes；Aitken Andrew P.；等（共 8 位）；2016 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)。[DOI](https://doi.org/10.1109/cvpr.2016.207)；[来源页](https://doi.org/10.1109/cvpr.2016.207)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-032`《Pyramid Scene Parsing Network》（2017）；较早同簇参照 `DM-034`《Review: Mathematical expressions for estimating equivalent permeability 》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `DM-034` · Review: Mathematical expressions for estimating equivalent permeability of rock fracture networks

- **发表信息**：2016；Liu Richeng；Li Bo；Jiang Yujing；Huang Na；Hydrogeology Journal。[DOI](https://doi.org/10.1007/s10040-016-1441-8)；[来源页](https://doi.org/10.1007/s10040-016-1441-8)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `SP-008`《Real-Time Single Image and Video Super-Resolution Using an Efficient Sub》（2016）；较早同簇参照 `DM-009`《node2vec: Scalable Feature Learning for Networks》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-018` · The Limitations of Deep Learning in Adversarial Settings

- **发表信息**：2016；Papernot Nicolas；McDaniel Patrick；Jha Somesh；Fredrikson Matt；Celik Z. Berkay；Swami Ananthram；2016 IEEE European Symposium on Security and Privacy (EuroS&P)。[DOI](https://doi.org/10.1109/eurosp.2016.36)；[来源页](https://doi.org/10.1109/eurosp.2016.36)
- **专题归类/类型（题名启发式）**：安全机器学习；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-026`《Distillation as a Defense to Adversarial Perturbations Against Deep Neur》（2016）；较早同簇参照 `NS-203`《Reversible Data Hiding in Encrypted Images by Reserving Room Before Encr》（2013）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `DM-009` · node2vec: Scalable Feature Learning for Networks

- **发表信息**：2016；Grover, Aditya；Leskovec, Jure；KDD 2016 (ACM)。[DOI](https://doi.org/10.1145/2939672.2939754)；[来源页](https://doi.org/10.1145/2939672.2939754)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库全文依据短注：node2vec 以偏置随机游走学习网络节点表示，兼顾同质邻近和结构等价；本次未读原文，不能据此称为安全方法。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DM-034`《Review: Mathematical expressions for estimating equivalent permeability 》（2016）；较早同簇参照 `DM-035`《Deep learning in neural networks: An overview》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

### 2015

#### `NS-087` · Cutting the Gordian Knot: A Look Under the Hood of Ransomware Attacks

- **发表信息**：2015；Kharraz, Amin；Robertson, William；Balzarotti, Davide；Bilge, Leyla；Kirda, Engin；Lecture Notes in Computer Science, 3-24。[DOI](https://doi.org/10.1007/978-3-319-20550-2_1)；[来源页](https://doi.org/10.1007/978-3-319-20550-2_1)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-089`《CryptoLock (and Drop It): Stopping Ransomware Attacks on User Data》（2016）；较早同簇参照 `NS-088`《HelDroid: Dissecting and Detecting Mobile Ransomware》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-028` · Decentralizing Privacy: Using Blockchain to Protect Personal Data

- **发表信息**：2015；Zyskind Guy；Nathan Oz；Pentland Alex 'Sandy'；2015 IEEE Security and Privacy Workshops。[DOI](https://doi.org/10.1109/spw.2015.27)；[来源页](https://doi.org/10.1109/spw.2015.27)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私；阅读比较簇：隐私与安全分析。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对隐私威胁、对手辅助信息、保护目标和效用损失；区分形式保证与经验性保护。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-027`《Security, privacy and trust in Internet of Things: The road ahead》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：隐私模型、概率/统计、效用评估。创新问题：在组合发布及真实辅助信息下测风险—效用权衡（研究建议，需先核对原文与前沿工作）。

#### `DM-035` · Deep learning in neural networks: An overview

- **发表信息**：2015；Schmidhuber Jürgen；Neural Networks。[DOI](https://doi.org/10.1016/j.neunet.2014.09.003)；[来源页](https://doi.org/10.1016/j.neunet.2014.09.003)
- **专题归类/类型（题名启发式）**：安全机器学习；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-009`《node2vec: Scalable Feature Learning for Networks》（2016）；较早同簇参照 `DM-037`《Fully convolutional networks for semantic segmentation》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：通用深度学习概览，不是网络安全专门研究。

#### `NS-205` · FHEW: Bootstrapping Homomorphic Encryption in Less Than a Second

- **发表信息**：2015；Ducas, Léo；Micciancio, Daniele；Lecture Notes in Computer Science, 617-640。[DOI](https://doi.org/10.1007/978-3-662-46800-5_24)；[来源页](https://doi.org/10.1007/978-3-662-46800-5_24)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-023`《Homomorphic Encryption for Arithmetic of Approximate Numbers》（2017）；较早同簇参照 `NS-139`《Homomorphic Encryption from Learning with Errors: Conceptually-Simpler, 》（2013）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `DM-037` · Fully convolutional networks for semantic segmentation

- **发表信息**：2015；Long Jonathan；Shelhamer Evan；Darrell Trevor；2015 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)。[DOI](https://doi.org/10.1109/cvpr.2015.7298965)；[来源页](https://doi.org/10.1109/cvpr.2015.7298965)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-035`《Deep learning in neural networks: An overview》（2015）；较早同簇参照 `DM-039`《Convolutional Neural Networks for Sentence Classification》（2014）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-088` · HelDroid: Dissecting and Detecting Mobile Ransomware

- **发表信息**：2015；Andronio, Nicoló；Zanero, Stefano；Maggi, Federico；Lecture Notes in Computer Science, 382-404。[DOI](https://doi.org/10.1007/978-3-319-26362-5_18)；[来源页](https://doi.org/10.1007/978-3-319-26362-5_18)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-087`《Cutting the Gordian Knot: A Look Under the Hood of Ransomware Attacks》（2015）；较早同簇参照 `NS-157`《Comparative analysis of various ransomware virii》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `DM-038` · Key techniques for 5G wireless communications: network architecture, physical layer, and MAC layer perspectives

- **发表信息**：2015；Ma Zheng；Zhang ZhengQuan；Ding ZhiGuo；Fan PingZhi；Li HengChao；Science China Information Sciences。[DOI](https://doi.org/10.1007/s11432-015-5293-y)；[来源页](https://doi.org/10.1007/s11432-015-5293-y)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：密码构造与协议。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：从安全定义、对手模型、正确性和假设入手，先找出该构造解决的问题以及它与同类构造的差别。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-067`《Differential Power Analysis》（1999）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：在统一安全定义下对照证明假设、参数与实现成本（研究建议，需先核对原文与前沿工作）。
- **范围警示**：领域邻接但非安全：5G 网络架构/物理层/MAC 综述，题名未表明安全问题。

#### `NS-022` · Model Inversion Attacks that Exploit Confidence Information and Basic Countermeasures

- **发表信息**：2015；Fredrikson Matt；Jha Somesh；Ristenpart Thomas；Proceedings of the 22nd ACM SIGSAC Conference on Computer and Communications Security。[DOI](https://doi.org/10.1145/2810103.2813677)；[来源页](https://doi.org/10.1145/2810103.2813677)
- **专题归类/类型（题名启发式）**：网络与系统安全；待确认；阅读比较簇：网络与系统安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：从题名与书目确认研究对象、问题边界和可验证主张；只有取得摘要或全文后才能断言具体方法/结果。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-062`《Experimental Security Analysis of a Modern Automobile》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：文献辨读、威胁建模、证据核验。创新问题：先补足原文/摘要，再将研究主张转成可复现实验或形式化问题（研究建议，需先核对原文与前沿工作）。

#### `NS-060` · Privacy-Preserving Deep Learning

- **发表信息**：2015；Shokri Reza；Shmatikov Vitaly；Proceedings of the 22nd ACM SIGSAC Conference on Computer and Communications Security。[DOI](https://doi.org/10.1145/2810103.2813687)；[来源页](https://doi.org/10.1145/2810103.2813687)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-005`《Deep Learning with Differential Privacy》（2016）；较早同簇参照 `NS-033`《The Algorithmic Foundations of Differential Privacy》（2014）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

#### `NS-027` · Security, privacy and trust in Internet of Things: The road ahead

- **发表信息**：2015；Sicari S.；Rizzardi A.；Grieco L.A.；Coen-Porisini A.；Computer Networks。[DOI](https://doi.org/10.1016/j.comnet.2014.11.008)；[来源页](https://doi.org/10.1016/j.comnet.2014.11.008)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私；阅读比较簇：隐私与安全分析。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对隐私威胁、对手辅助信息、保护目标和效用损失；区分形式保证与经验性保护。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-028`《Decentralizing Privacy: Using Blockchain to Protect Personal Data》（2015）；较早同簇参照 `NS-149`《Wherefore art thou r3579x?》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：隐私模型、概率/统计、效用评估。创新问题：在组合发布及真实辅助信息下测风险—效用权衡（研究建议，需先核对原文与前沿工作）。

#### `NS-086` · UNSW-NB15: a comprehensive data set for network intrusion detection systems (UNSW-NB15 network data set)

- **发表信息**：2015；Moustafa, Nour；Slay, Jill；2015 Military Communications and Information Systems Conference (MilCIS), 1-6。[DOI](https://doi.org/10.1109/milcis.2015.7348942)；[来源页](https://doi.org/10.1109/milcis.2015.7348942)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-017`《A Survey of Data Mining and Machine Learning Methods for Cyber Security 》（2016）；较早同簇参照 `NS-083`《Intrusion detection system: A comprehensive review》（2013）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-167` · Why phishing still works: User strategies for combating phishing attacks

- **发表信息**：2015；Alsharnouby, Mohamed；Alaca, Furkan；Chiasson, Sonia；International Journal of Human-Computer Studies 82, 69-82。[DOI](https://doi.org/10.1016/j.ijhcs.2015.05.005)；[来源页](https://doi.org/10.1016/j.ijhcs.2015.05.005)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-094`《Phishing environments, techniques, and countermeasures: A survey》（2017）；较早同簇参照 `NS-166`《Going Spear Phishing: Exploring Embedded Training and Awareness》（2014）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

### 2014

#### `NS-085` · An empirical comparison of botnet detection methods

- **发表信息**：2014；García, S.；Grill, M.；Stiborek, J.；Zunino, A.；Computers & Security 45, 100-123。[DOI](https://doi.org/10.1016/j.cose.2014.05.011)；[来源页](https://doi.org/10.1016/j.cose.2014.05.011)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-098`《N-BaIoT—Network-Based Detection of IoT Botnet Attacks Using Deep Autoenc》（2018）；较早同簇参照 `NS-162`《A survey on automated dynamic malware-analysis techniques and tools》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

#### `DM-039` · Convolutional Neural Networks for Sentence Classification

- **发表信息**：2014；Kim Yoon；Proceedings of the 2014 Conference on Empirical Methods in Natural Language Processing (EMNLP)。[DOI](https://doi.org/10.3115/v1/d14-1181)；[来源页](https://doi.org/10.3115/v1/d14-1181)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-037`《Fully convolutional networks for semantic segmentation》（2015）；较早同簇参照 `DB-007`《F1: A Distributed SQL Database That Scales》（2013）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-166` · Going Spear Phishing: Exploring Embedded Training and Awareness

- **发表信息**：2014；Caputo, Deanna D.；Pfleeger, Shari Lawrence；Freeman, Jesse D.；Johnson, M. Eric；IEEE Security & Privacy 12(1), 28-38。[DOI](https://doi.org/10.1109/msp.2013.106)；[来源页](https://doi.org/10.1109/msp.2013.106)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-167`《Why phishing still works: User strategies for combating phishing attacks》（2015）；较早同簇参照 `NS-165`《PhishStorm: Detecting Phishing With Streaming Analytics》（2014）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-204` · How to use indistinguishability obfuscation

- **发表信息**：2014；Sahai, Amit；Waters, Brent；Proceedings of the forty-sixth annual ACM symposium on Theory of computing, 475-484。[DOI](https://doi.org/10.1145/2591796.2591825)；[来源页](https://doi.org/10.1145/2591796.2591825)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-135`《Minimizing Additive Distortion in Steganography Using Syndrome-Trellis C》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `NS-165` · PhishStorm: Detecting Phishing With Streaming Analytics

- **发表信息**：2014；Marchal, Samuel；Francois, Jerome；State, Radu；Engel, Thomas；IEEE Transactions on Network and Service Management 11(4), 458-471。[DOI](https://doi.org/10.1109/tnsm.2014.2377295)；[来源页](https://doi.org/10.1109/tnsm.2014.2377295)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-166`《Going Spear Phishing: Exploring Embedded Training and Awareness》（2014）；较早同簇参照 `NS-084`《Phishing Detection: A Literature Survey》（2013）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-033` · The Algorithmic Foundations of Differential Privacy

- **发表信息**：2014；Dwork Cynthia；Roth Aaron；Foundations and Trends® in Theoretical Computer Science。[DOI](https://doi.org/10.1561/0400000042)；[来源页](https://doi.org/10.1561/0400000042)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：系统整理差分隐私的定义、技术、应用、限制和计算问题。 可据本地摘要学习，但未读全文。 该条专题短注为通用模板，不作为内容证据。
- **比较位置**：较新同簇参照 `NS-060`《Privacy-Preserving Deep Learning》（2015）；较早同簇参照 `NS-147`《Differential Privacy: A Survey of Results》（2008）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

### 2013

#### `NS-208` · Attack Detection and Identification in Cyber-Physical Systems

- **发表信息**：2013；Pasqualetti, Fabio；Dorfler, Florian；Bullo, Francesco；IEEE Transactions on Automatic Control 58(11), 2715-2729。[DOI](https://doi.org/10.1109/tac.2013.2266831)；[来源页](https://doi.org/10.1109/tac.2013.2266831)
- **专题归类/类型（题名启发式）**：网络与系统安全；系统/网络安全；阅读比较簇：网络、系统与基础设施安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出资产、信任边界、故障/攻击模型和协议/系统假设；把安全性质与可用性、延迟、扩展性及故障恢复共同考察。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-016`《An Overview of Blockchain Technology: Architecture, Consensus, and Futur》（2017）；较早同簇参照 `NS-019`《Cyber Physical Systems: Design Challenges》（2008）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：TCP/IP、Linux/分布式系统、密码配置、威胁建模、日志与测量。创新问题：针对云原生、IoT/CPS 与软件供应链做端到端攻击面组合测试，评估安全控制在故障、升级和异构部署下的可验证性（研究建议，需先核对原文与前沿工作）。

#### `NS-140` · Candidate Indistinguishability Obfuscation and Functional Encryption for all Circuits

- **发表信息**：2013；Garg, Sanjam；Gentry, Craig；Halevi, Shai；Raykova, Mariana；Sahai, Amit；Waters, Brent；2013 IEEE 54th Annual Symposium on Foundations of Computer Science, 40-49。[DOI](https://doi.org/10.1109/focs.2013.13)；[来源页](https://doi.org/10.1109/focs.2013.13)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-130`《Ciphertext-Policy Attribute-Based Encryption: An Expressive, Efficient, 》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `DB-007` · F1: A Distributed SQL Database That Scales

- **发表信息**：2013；Shute, Jeff；Vingralek, Radek；Samwel, Bart；Handy, Ben；Whipkey, Chad；等（共 10 位）；PVLDB 6(11), 2013。[DOI](https://doi.org/10.14778/2536222.2536232)；[来源页](https://doi.org/10.14778/2536222.2536232)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库全文依据短注：F1 是基于 Spanner 的分布式 SQL 系统，强调全局一致性、高可用与混合事务/分析；本次未复读全文，安全相关性需具体原文支撑。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DM-039`《Convolutional Neural Networks for Sentence Classification》（2014）；较早同簇参照 `DM-040`《Speech recognition with deep recurrent neural networks》（2013）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-139` · Homomorphic Encryption from Learning with Errors: Conceptually-Simpler, Asymptotically-Faster, Attribute-Based

- **发表信息**：2013；Gentry, Craig；Sahai, Amit；Waters, Brent；Lecture Notes in Computer Science, 75-92。[DOI](https://doi.org/10.1007/978-3-642-40041-4_5)；[来源页](https://doi.org/10.1007/978-3-642-40041-4_5)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-205`《FHEW: Bootstrapping Homomorphic Encryption in Less Than a Second》（2015）；较早同簇参照 `NS-136`《(Leveled) fully homomorphic encryption without bootstrapping》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-083` · Intrusion detection system: A comprehensive review

- **发表信息**：2013；Liao, Hung-Jen；Richard Lin, Chun-Hung；Lin, Ying-Chih；Tung, Kuang-Yuan；Journal of Network and Computer Applications 36(1), 16-24。[DOI](https://doi.org/10.1016/j.jnca.2012.09.004)；[来源页](https://doi.org/10.1016/j.jnca.2012.09.004)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-086`《UNSW-NB15: a comprehensive data set for network intrusion detection syst》（2015）；较早同簇参照 `NS-049`《Outside the Closed World: On Using Machine Learning for Network Intrusio》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-164` · Measuring the Cost of Cybercrime

- **发表信息**：2013；Anderson, Ross；Barton, Chris；Böhme, Rainer；Clayton, Richard；van Eeten, Michel J. G.；等（共 8 位）；The Economics of Information Security and Privacy, 265-300。[DOI](https://doi.org/10.1007/978-3-642-39498-0_12)；[来源页](https://doi.org/10.1007/978-3-642-39498-0_12)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；检测分析；阅读比较簇：检测/恶意软件。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：定位检测对象、信号来源、标签方式和评测切分；审查基线是否足以支撑结论。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-170`《PayBreak》（2017）；较早同簇参照 `NS-160`《Crowdroid》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全数据分析、特征/行为分析、评测设计。创新问题：用时间外或跨环境数据验证泛化，并记录误报代价（研究建议，需先核对原文与前沿工作）。

#### `NS-084` · Phishing Detection: A Literature Survey

- **发表信息**：2013；Khonji, Mahmoud；Iraqi, Youssef；Jones, Andrew；IEEE Communications Surveys & Tutorials 15(4), 2091-2121。[DOI](https://doi.org/10.1109/surv.2013.032213.00009)；[来源页](https://doi.org/10.1109/surv.2013.032213.00009)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-165`《PhishStorm: Detecting Phishing With Streaming Analytics》（2014）；较早同簇参照 `NS-163`《The state of phishing attacks》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-203` · Reversible Data Hiding in Encrypted Images by Reserving Room Before Encryption

- **发表信息**：2013；Ma, Kede；Zhang, Weiming；Zhao, Xianfeng；Yu, Nenghai；Li, Fenghua；IEEE Transactions on Information Forensics and Security 8(3), 553-562。[DOI](https://doi.org/10.1109/tifs.2013.2248725)；[来源页](https://doi.org/10.1109/tifs.2013.2248725)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-018`《The Limitations of Deep Learning in Adversarial Settings》（2016）；较早同簇参照 `NS-032`《The security of practical quantum key distribution》（2009）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `DM-040` · Speech recognition with deep recurrent neural networks

- **发表信息**：2013；Graves Alex；Mohamed Abdel-rahman；Hinton Geoffrey；2013 IEEE International Conference on Acoustics, Speech and Signal Processing。[DOI](https://doi.org/10.1109/icassp.2013.6638947)；[来源页](https://doi.org/10.1109/icassp.2013.6638947)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DB-007`《F1: A Distributed SQL Database That Scales》（2013）；较早同簇参照 `DM-041`《Deep Neural Networks for Acoustic Modeling in Speech Recognition: The Sh》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-146` · Touchalytics: On the Applicability of Touchscreen Input as a Behavioral Biometric for Continuous Authentication

- **发表信息**：2013；Frank, Mario；Biedert, Ralf；Ma, Eugene；Martinovic, Ivan；Song, Dawn；IEEE Transactions on Information Forensics and Security 8(1), 136-148。[DOI](https://doi.org/10.1109/tifs.2012.2225048)；[来源页](https://doi.org/10.1109/tifs.2012.2225048)
- **专题归类/类型（题名启发式）**：身份与访问控制；协议/认证；阅读比较簇：认证与安全协议。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出参与方、消息顺序、状态与信任边界；分别检查认证、机密性、重放/中间人防护和失败路径。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-053`《SPINS: Security Protocols for Sensor Networks》（2002）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：协议状态机、威胁建模、密码学原语、形式化验证。创新问题：将协议证明与实现层重放、降级、密钥轮换测试连起来，评估部署配置变化对安全假设的影响（研究建议，需先核对原文与前沿工作）。

### 2012

#### `NS-136` · (Leveled) fully homomorphic encryption without bootstrapping

- **发表信息**：2012；Brakerski, Zvika；Gentry, Craig；Vaikuntanathan, Vinod；Proceedings of the 3rd Innovations in Theoretical Computer Science Conference, 309-325。[DOI](https://doi.org/10.1145/2090236.2090262)；[来源页](https://doi.org/10.1145/2090236.2090262)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-139`《Homomorphic Encryption from Learning with Errors: Conceptually-Simpler, 》（2013）；较早同簇参照 `NS-138`《Dynamic searchable symmetric encryption》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-162` · A survey on automated dynamic malware-analysis techniques and tools

- **发表信息**：2012；Egele, Manuel；Scholte, Theodoor；Kirda, Engin；Kruegel, Christopher；ACM Computing Surveys 44(2), 1-42。[DOI](https://doi.org/10.1145/2089125.2089126)；[来源页](https://doi.org/10.1145/2089125.2089126)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：综述动态恶意软件分析，用于行为评估及未知样本初筛后交由分析人员复核。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-085`《An empirical comparison of botnet detection methods》（2014）；较早同簇参照 `NS-061`《Dissecting Android Malware: Characterization and Evolution》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

#### `DM-041` · Deep Neural Networks for Acoustic Modeling in Speech Recognition: The Shared Views of Four Research Groups

- **发表信息**：2012；Hinton Geoffrey；Deng Li；Yu Dong；Dahl George；Mohamed Abdel-rahman；等（共 11 位）；IEEE Signal Processing Magazine。[DOI](https://doi.org/10.1109/msp.2012.2205597)；[来源页](https://doi.org/10.1109/msp.2012.2205597)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-040`《Speech recognition with deep recurrent neural networks》（2013）；较早同簇参照 `ML-055`《Distributed Optimization and Statistical Learning via the Alternating Di》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-061` · Dissecting Android Malware: Characterization and Evolution

- **发表信息**：2012；Zhou Yajin；Jiang Xuxian；2012 IEEE Symposium on Security and Privacy。[DOI](https://doi.org/10.1109/sp.2012.16)；[来源页](https://doi.org/10.1109/sp.2012.16)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-162`《A survey on automated dynamic malware-analysis techniques and tools》（2012）；较早同簇参照 `NS-159`《Malware images》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

#### `NS-138` · Dynamic searchable symmetric encryption

- **发表信息**：2012；Kamara, Seny；Papamanthou, Charalampos；Roeder, Tom；Proceedings of the 2012 ACM conference on Computer and communications security, 965-976。[DOI](https://doi.org/10.1145/2382196.2382298)；[来源页](https://doi.org/10.1145/2382196.2382298)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-136`《(Leveled) fully homomorphic encryption without bootstrapping》（2012）；较早同簇参照 `NS-201`《Fully Homomorphic Encryption without Modulus Switching from Classical Ga》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-201` · Fully Homomorphic Encryption without Modulus Switching from Classical GapSVP

- **发表信息**：2012；Brakerski, Zvika；Lecture Notes in Computer Science, 868-886。[DOI](https://doi.org/10.1007/978-3-642-32009-5_50)；[来源页](https://doi.org/10.1007/978-3-642-32009-5_50)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-138`《Dynamic searchable symmetric encryption》（2012）；较早同簇参照 `NS-137`《Multiparty Computation from Somewhat Homomorphic Encryption》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-137` · Multiparty Computation from Somewhat Homomorphic Encryption

- **发表信息**：2012；Damgård, Ivan；Pastro, Valerio；Smart, Nigel；Zakarias, Sarah；Lecture Notes in Computer Science, 643-662。[DOI](https://doi.org/10.1007/978-3-642-32009-5_38)；[来源页](https://doi.org/10.1007/978-3-642-32009-5_38)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-201`《Fully Homomorphic Encryption without Modulus Switching from Classical Ga》（2012）；较早同簇参照 `NS-202`《On-the-fly multiparty computation on the cloud via multikey fully homomo》（2012）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-202` · On-the-fly multiparty computation on the cloud via multikey fully homomorphic encryption

- **发表信息**：2012；López-Alt, Adriana；Tromer, Eran；Vaikuntanathan, Vinod；Proceedings of the forty-fourth annual ACM symposium on Theory of computing, 1219-1234。[DOI](https://doi.org/10.1145/2213977.2214086)；[来源页](https://doi.org/10.1145/2213977.2214086)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-137`《Multiparty Computation from Somewhat Homomorphic Encryption》（2012）；较早同簇参照 `NS-134`《Can homomorphic encryption be practical?》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-163` · The state of phishing attacks

- **发表信息**：2012；Hong, Jason；Communications of the ACM 55(1), 74-81。[DOI](https://doi.org/10.1145/2063176.2063197)；[来源页](https://doi.org/10.1145/2063176.2063197)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要信息很薄：可确认其讨论钓鱼对计算机系统用户的瞄准对象；具体方法或结果无法从本地摘要断言。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-084`《Phishing Detection: A Literature Survey》（2013）；较早同簇参照 `NS-082`《PhishNet: Predictive Blacklisting to Detect Phishing Attacks》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

### 2011

#### `NS-050` · A survey on security issues in service delivery models of cloud computing

- **发表信息**：2011；Subashini S.；Kavitha V.；Journal of Network and Computer Applications。[DOI](https://doi.org/10.1016/j.jnca.2010.07.006)；[来源页](https://doi.org/10.1016/j.jnca.2010.07.006)
- **专题归类/类型（题名启发式）**：网络与系统安全；综述/分类；阅读比较簇：系统/网络安全综述。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：提取系统边界、威胁模型、攻击面、缓解措施和部署假设；核对覆盖的是协议、主机、网络还是应用层。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：本专题未找到题名足够接近的同簇相邻作品；可与同领域综述/基准论文对照，但需读全文后再评价。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：威胁建模、系统架构阅读、攻防分类。创新问题：对照现代云/容器/供应链实际部署，检验旧威胁分类在组合攻击下的适用性（研究建议，需先核对原文与前沿工作）。

#### `NS-134` · Can homomorphic encryption be practical?

- **发表信息**：2011；Naehrig, Michael；Lauter, Kristin；Vaikuntanathan, Vinod；Proceedings of the 3rd ACM workshop on Cloud computing security workshop, 113-124。[DOI](https://doi.org/10.1145/2046660.2046682)；[来源页](https://doi.org/10.1145/2046660.2046682)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-202`《On-the-fly multiparty computation on the cloud via multikey fully homomo》（2012）；较早同簇参照 `NS-131`《Efficient Fully Homomorphic Encryption from (Standard) LWE》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-130` · Ciphertext-Policy Attribute-Based Encryption: An Expressive, Efficient, and Provably Secure Realization

- **发表信息**：2011；Waters, Brent；Lecture Notes in Computer Science, 53-70。[DOI](https://doi.org/10.1007/978-3-642-19379-8_4)；[来源页](https://doi.org/10.1007/978-3-642-19379-8_4)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-140`《Candidate Indistinguishability Obfuscation and Functional Encryption for》（2013）；较早同簇参照 `NS-133`《Decentralizing Attribute-Based Encryption》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

#### `NS-160` · Crowdroid

- **发表信息**：2011；Burguera, Iker；Zurutuza, Urko；Nadjm-Tehrani, Simin；Proceedings of the 1st ACM workshop on Security and privacy in smartphones and mobile devices, 15-26。[DOI](https://doi.org/10.1145/2046614.2046619)；[来源页](https://doi.org/10.1145/2046614.2046619)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；检测分析；阅读比较簇：检测/恶意软件。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：定位检测对象、信号来源、标签方式和评测切分；审查基线是否足以支撑结论。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-164`《Measuring the Cost of Cybercrime》（2013）；较早同簇参照 `NS-150`《Support vector machines for spam categorization》（1999）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全数据分析、特征/行为分析、评测设计。创新问题：用时间外或跨环境数据验证泛化，并记录误报代价（研究建议，需先核对原文与前沿工作）。

#### `NS-133` · Decentralizing Attribute-Based Encryption

- **发表信息**：2011；Lewko, Allison；Waters, Brent；Lecture Notes in Computer Science, 568-588。[DOI](https://doi.org/10.1007/978-3-642-20465-4_31)；[来源页](https://doi.org/10.1007/978-3-642-20465-4_31)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-130`《Ciphertext-Policy Attribute-Based Encryption: An Expressive, Efficient, 》（2011）；较早同簇参照 `NS-199`《Fully Secure Functional Encryption: Attribute-Based Encryption and (Hier》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

#### `ML-055` · Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers

- **发表信息**：2011；Boyd, Stephen；Parikh, Neal；Chu, Eric；Peleato, Borja；Eckstein, Jonathan；Foundations and Trends® in Machine Learning 3(1)，2011。[DOI](https://doi.org/10.1561/2200000016)；[来源页](https://doi.org/10.1561/2200000016)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库摘要短注覆盖 ADMM 的形式、收敛性质及分布式优化应用；属于数学/优化背景而非网络安全贡献。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DM-041`《Deep Neural Networks for Acoustic Modeling in Speech Recognition: The Sh》（2012）；较早同簇参照 `ML-057`《Stochastic Network Optimization with Application to Communication and Qu》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-131` · Efficient Fully Homomorphic Encryption from (Standard) LWE

- **发表信息**：2011；Brakerski, Zvika；Vaikuntanathan, Vinod；2011 IEEE 52nd Annual Symposium on Foundations of Computer Science, 97-106。[DOI](https://doi.org/10.1109/focs.2011.12)；[来源页](https://doi.org/10.1109/focs.2011.12)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-134`《Can homomorphic encryption be practical?》（2011）；较早同簇参照 `NS-200`《Fully Homomorphic Encryption from Ring-LWE and Security for Key Dependen》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-200` · Fully Homomorphic Encryption from Ring-LWE and Security for Key Dependent Messages

- **发表信息**：2011；Brakerski, Zvika；Vaikuntanathan, Vinod；Lecture Notes in Computer Science, 505-524。[DOI](https://doi.org/10.1007/978-3-642-22792-9_29)；[来源页](https://doi.org/10.1007/978-3-642-22792-9_29)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-131`《Efficient Fully Homomorphic Encryption from (Standard) LWE》（2011）；较早同簇参照 `NS-128`《Fully Homomorphic Encryption over the Integers》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-132` · Functional Encryption: Definitions and Challenges

- **发表信息**：2011；Boneh, Dan；Sahai, Amit；Waters, Brent；Lecture Notes in Computer Science, 253-273。[DOI](https://doi.org/10.1007/978-3-642-19571-6_16)；[来源页](https://doi.org/10.1007/978-3-642-19571-6_16)
- **专题归类/类型（题名启发式）**：密码学与安全协议；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-055`《Hawk: The Blockchain Model of Cryptography and Privacy-Preserving Smart 》（2016）；较早同簇参照 `NS-153`《On the definition and classification of cybercrime》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `NS-159` · Malware images

- **发表信息**：2011；Nataraj, L.；Karthikeyan, S.；Jacob, G.；Manjunath, B. S.；Proceedings of the 8th International Symposium on Visualization for Cyber Security, 1-7。[DOI](https://doi.org/10.1145/2016904.2016908)；[来源页](https://doi.org/10.1145/2016904.2016908)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-061`《Dissecting Android Malware: Characterization and Evolution》（2012）；较早同簇参照 `NS-158`《Malware Obfuscation Techniques: A Brief Survey》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

#### `NS-135` · Minimizing Additive Distortion in Steganography Using Syndrome-Trellis Codes

- **发表信息**：2011；Filler, T.；Judas, J.；Fridrich, J.；IEEE Transactions on Information Forensics and Security 6(3), 920-935。[DOI](https://doi.org/10.1109/tifs.2011.2134094)；[来源页](https://doi.org/10.1109/tifs.2011.2134094)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-204`《How to use indistinguishability obfuscation》（2014）；较早同簇参照 `NS-129`《Digital image steganography: Survey and analysis of current methods》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `NS-161` · Statistical analysis of honeypot data and building of Kyoto 2006+ dataset for NIDS evaluation

- **发表信息**：2011；Song, Jungsuk；Takakura, Hiroki；Okabe, Yasuo；Eto, Masashi；Inoue, Daisuke；Nakao, Koji；Proceedings of the First Workshop on Building Analysis Datasets and Gathering Experience Returns for Security, 29-36。[DOI](https://doi.org/10.1145/1978672.1978676)；[来源页](https://doi.org/10.1145/1978672.1978676)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；欺骗防御；阅读比较簇：蜜罐与欺骗防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对诱饵真实性、部署位置、采集偏差和对手是否识别诱饵；区分观察到的攻击流量与真实攻击总体。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-169`《IoTPOT: A Novel Honeypot for Revealing Current IoT Threats》（2016）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络部署、攻击行为分析、实验设计、隐私与法律合规。创新问题：比较动态欺骗策略的侦测率、攻击者停留时间、误导成本与生产系统副作用，并公开可复核的观测偏差（研究建议，需先核对原文与前沿工作）。

### 2010

#### `NS-157` · Comparative analysis of various ransomware virii

- **发表信息**：2010；Gazet, Alexandre；Journal in Computer Virology 6(1), 77-90。[DOI](https://doi.org/10.1007/s11416-008-0092-2)；[来源页](https://doi.org/10.1007/s11416-008-0092-2)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件/勒索；阅读比较簇：勒索软件与防御。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：梳理行为阶段、文件/系统信号、检测时点、恢复路径和误报代价；比较静态、动态、蜜罐与网络遥测证据。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-088`《HelDroid: Dissecting and Detecting Mobile Ransomware》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：恶意软件沙箱、文件/进程遥测、检测评测、事件响应。创新问题：从单样本检测转向跨家族、早期预警与安全恢复；在隔离环境评估对抗规避及业务中断成本（研究建议，需先核对原文与前沿工作）。

#### `NS-129` · Digital image steganography: Survey and analysis of current methods

- **发表信息**：2010；Cheddad, Abbas；Condell, Joan；Curran, Kevin；Mc Kevitt, Paul；Signal Processing 90(3), 727-752。[DOI](https://doi.org/10.1016/j.sigpro.2009.08.010)；[来源页](https://doi.org/10.1016/j.sigpro.2009.08.010)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-135`《Minimizing Additive Distortion in Steganography Using Syndrome-Trellis C》（2011）；较早同簇参照 `NS-198`《Expansion Embedding Techniques for Reversible Watermarking》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `NS-062` · Experimental Security Analysis of a Modern Automobile

- **发表信息**：2010；Koscher Karl；Czeskis Alexei；Roesner Franziska；Patel Shwetak；Kohno Tadayoshi；等（共 11 位）；2010 IEEE Symposium on Security and Privacy。[DOI](https://doi.org/10.1109/sp.2010.34)；[来源页](https://doi.org/10.1109/sp.2010.34)
- **专题归类/类型（题名启发式）**：网络与系统安全；待确认；阅读比较簇：网络与系统安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：从题名与书目确认研究对象、问题边界和可验证主张；只有取得摘要或全文后才能断言具体方法/结果。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-022`《Model Inversion Attacks that Exploit Confidence Information and Basic Co》（2015）；较早同簇参照 `NS-054`《Wireless Information-Theoretic Security》（2008）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：文献辨读、威胁建模、证据核验。创新问题：先补足原文/摘要，再将研究主张转成可复现实验或形式化问题（研究建议，需先核对原文与前沿工作）。

#### `NS-128` · Fully Homomorphic Encryption over the Integers

- **发表信息**：2010；van Dijk, Marten；Gentry, Craig；Halevi, Shai；Vaikuntanathan, Vinod；Lecture Notes in Computer Science, 24-43。[DOI](https://doi.org/10.1007/978-3-642-13190-5_2)；[来源页](https://doi.org/10.1007/978-3-642-13190-5_2)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-200`《Fully Homomorphic Encryption from Ring-LWE and Security for Key Dependen》（2011）；较早同簇参照 `NS-006`《Fully homomorphic encryption using ideal lattices》（2009）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-199` · Fully Secure Functional Encryption: Attribute-Based Encryption and (Hierarchical) Inner Product Encryption

- **发表信息**：2010；Lewko, Allison；Okamoto, Tatsuaki；Sahai, Amit；Takashima, Katsuyuki；Waters, Brent；Lecture Notes in Computer Science, 62-91。[DOI](https://doi.org/10.1007/978-3-642-13190-5_4)；[来源页](https://doi.org/10.1007/978-3-642-13190-5_4)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-133`《Decentralizing Attribute-Based Encryption》（2011）；较早同簇参照 `NS-012`《Ciphertext-Policy Attribute-Based Encryption》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

#### `NS-158` · Malware Obfuscation Techniques: A Brief Survey

- **发表信息**：2010；You, Ilsun；Yim, Kangbin；2010 International Conference on Broadband, Wireless Computing, Communication and Applications, 297-300。[DOI](https://doi.org/10.1109/bwcca.2010.85)；[来源页](https://doi.org/10.1109/bwcca.2010.85)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-159`《Malware images》（2011）；较早同簇参照 `NS-081`《Your botnet is my botnet》（2009）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `NS-049` · Outside the Closed World: On Using Machine Learning for Network Intrusion Detection

- **发表信息**：2010；Sommer Robin；Paxson Vern；2010 IEEE Symposium on Security and Privacy。[DOI](https://doi.org/10.1109/sp.2010.25)；[来源页](https://doi.org/10.1109/sp.2010.25)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-083`《Intrusion detection system: A comprehensive review》（2013）；较早同簇参照 `DM-016`《Anomaly detection》（2009）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-082` · PhishNet: Predictive Blacklisting to Detect Phishing Attacks

- **发表信息**：2010；Prakash, Pawan；Kumar, Manish；Kompella, Ramana Rao；Gupta, Minaxi；2010 Proceedings IEEE INFOCOM, 1-5。[DOI](https://doi.org/10.1109/infcom.2010.5462216)；[来源页](https://doi.org/10.1109/infcom.2010.5462216)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-163`《The state of phishing attacks》（2012）；较早同簇参照 `NS-156`《A framework for detection and measurement of phishing attacks》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `ML-057` · Stochastic Network Optimization with Application to Communication and Queueing Systems

- **发表信息**：2010；Neely, Michael J.；Synthesis Lectures on Learning, Networks, and Algorithms（Springer International Publishing），2010。[DOI](https://doi.org/10.1007/978-3-031-79995-2)；[来源页](https://doi.org/10.1007/978-3-031-79995-2)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `ML-055`《Distributed Optimization and Statistical Learning via the Alternating Di》（2011）；较早同簇参照 `DC-006`《The Hadoop Distributed File System》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `DC-006` · The Hadoop Distributed File System

- **发表信息**：2010；Shvachko, Konstantin；Kuang, Hairong；Radia, Sanjay；Chansler, Robert；IEEE MSST 2010。[DOI](https://doi.org/10.1109/msst.2010.5496972)；[来源页](https://doi.org/10.1109/msst.2010.5496972)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库全文依据短注：HDFS 论文讨论分布式文件系统架构、复制布局和生产环境演进；本次未复读全文，系统本身不等于安全研究。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `ML-057`《Stochastic Network Optimization with Application to Communication and Qu》（2010）；较早同簇参照 `DM-017`《Fast unfolding of communities in large networks》（2008）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

### 2009

#### `DM-016` · Anomaly detection

- **发表信息**：2009；Chandola, Varun；Banerjee, Arindam；Kumar, Vipin；ACM Computing Surveys 41(3)，2009。[DOI](https://doi.org/10.1145/1541880.1541882)；[来源页](https://doi.org/10.1145/1541880.1541882)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库摘要短注综述异常检测问题设定、统计/分类/聚类/近邻方法及评价挑战；可作检测方法背景，安全适用性需另证。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `NS-049`《Outside the Closed World: On Using Machine Learning for Network Intrusio》（2010）；较早同簇参照 `NS-056`《Anomaly-based network intrusion detection: Techniques, systems and chall》（2009）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。
- **范围警示**：方法背景：通用异常检测，并非网络安全专属论文；只能作为检测方法对照，除非原文实验具体针对攻击流量。

#### `NS-056` · Anomaly-based network intrusion detection: Techniques, systems and challenges

- **发表信息**：2009；García-Teodoro P.；Díaz-Verdejo J.；Maciá-Fernández G.；Vázquez E.；Computers & Security。[DOI](https://doi.org/10.1016/j.cose.2008.08.003)；[来源页](https://doi.org/10.1016/j.cose.2008.08.003)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-016`《Anomaly detection》（2009）；较早同簇参照 `NS-075`《An Intrusion-Detection Model》（1987）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-006` · Fully homomorphic encryption using ideal lattices

- **发表信息**：2009；Gentry Craig；Proceedings of the forty-first annual ACM symposium on Theory of computing。[DOI](https://doi.org/10.1145/1536414.1536440)；[来源页](https://doi.org/10.1145/1536414.1536440)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-128`《Fully Homomorphic Encryption over the Integers》（2010）；较早同簇参照 `NS-015`《Attribute-based encryption for fine-grained access control of encrypted 》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-032` · The security of practical quantum key distribution

- **发表信息**：2009；Gisin, Nicolas；Reviews of Modern Physics。[DOI](https://doi.org/10.1103/revmodphys.81.1301)；[来源页](https://doi.org/10.1103/revmodphys.81.1301)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-203`《Reversible Data Hiding in Encrypted Images by Reserving Room Before Encr》（2013）；较早同簇参照 `NS-041`《Trapdoors for hard lattices and new cryptographic constructions》（2008）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-081` · Your botnet is my botnet

- **发表信息**：2009；Stone-Gross, Brett；Cova, Marco；Cavallaro, Lorenzo；Gilbert, Bob；Szydlowski, Martin；等（共 8 位）；Proceedings of the 16th ACM conference on Computer and communications security, 635-647。[DOI](https://doi.org/10.1145/1653662.1653738)；[来源页](https://doi.org/10.1145/1653662.1653738)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-158`《Malware Obfuscation Techniques: A Brief Survey》（2010）；较早同簇参照 `NS-154`《Limits of Static Analysis for Malware Detection》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

### 2008

#### `NS-145` · Biometric Template Security

- **发表信息**：2008；Jain, Anil K；Nandakumar, Karthik；Nagar, Abhishek；EURASIP Journal on Advances in Signal Processing 2008(1), 579416。[DOI](https://doi.org/10.1155/2008/579416)；[来源页](https://doi.org/10.1155/2008/579416)
- **专题归类/类型（题名启发式）**：身份与访问控制；身份识别；阅读比较簇：生物特征与身份。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：关注模板保护、呈现攻击、错误接受/拒绝率和人口/设备条件差异；区分识别准确率与身份安全。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较早同簇参照 `NS-144`《Iris recognition: an emerging biometric technology》（1997）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率评测、FAR/FRR、模板保护、反欺骗测试。创新问题：在跨设备/跨人群与攻击者自适应条件下比较安全—可用性、公平性和撤销能力（研究建议，需先核对原文与前沿工作）。

#### `NS-019` · Cyber Physical Systems: Design Challenges

- **发表信息**：2008；Lee Edward A.；2008 11th IEEE International Symposium on Object and Component-Oriented Real-Time Distributed Computing (ISORC)。[DOI](https://doi.org/10.1109/isorc.2008.25)；[来源页](https://doi.org/10.1109/isorc.2008.25)
- **专题归类/类型（题名启发式）**：网络与系统安全；系统/网络安全；阅读比较簇：网络、系统与基础设施安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出资产、信任边界、故障/攻击模型和协议/系统假设；把安全性质与可用性、延迟、扩展性及故障恢复共同考察。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-208`《Attack Detection and Identification in Cyber-Physical Systems》（2013）；较早同簇参照 `NS-207`《Basic concepts and taxonomy of dependable and secure computing》（2004）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：TCP/IP、Linux/分布式系统、密码配置、威胁建模、日志与测量。创新问题：针对云原生、IoT/CPS 与软件供应链做端到端攻击面组合测试，评估安全控制在故障、升级和异构部署下的可验证性（研究建议，需先核对原文与前沿工作）。

#### `NS-147` · Differential Privacy: A Survey of Results

- **发表信息**：2008；Dwork, Cynthia；Lecture Notes in Computer Science, 1-19。[DOI](https://doi.org/10.1007/978-3-540-79228-4_1)；[来源页](https://doi.org/10.1007/978-3-540-79228-4_1)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-033`《The Algorithmic Foundations of Differential Privacy》（2014）；较早同簇参照 `NS-148`《Calibrating Noise to Sensitivity in Private Data Analysis》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

#### `DM-017` · Fast unfolding of communities in large networks

- **发表信息**：2008；Blondel, Vincent D；Guillaume, Jean-Loup；Lambiotte, Renaud；Lefebvre, Etienne；J. Stat. Mech. P10008, 2008。[DOI](https://doi.org/10.1088/1742-5468/2008/10/p10008)；[来源页](https://doi.org/10.1088/1742-5468/2008/10/p10008)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库全文依据短注：Louvain 采用模块度优化的贪心层次社区发现思路；本次未读原文，属于一般网络科学背景。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DC-006`《The Hadoop Distributed File System》（2010）；较早同簇参照 `DM-045`《Dissociable Intrinsic Connectivity Networks for Salience Processing and 》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-059` · Robust De-anonymization of Large Sparse Datasets

- **发表信息**：2008；Narayanan Arvind；Shmatikov Vitaly；2008 IEEE Symposium on Security and Privacy (sp 2008)。[DOI](https://doi.org/10.1109/sp.2008.33)；[来源页](https://doi.org/10.1109/sp.2008.33)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；数据隐私；阅读比较簇：匿名化与再识别。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：识别准标识符、攻击者辅助信息和隐私定义；检查匿名化对下游效用及组合发布风险的影响。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较早同簇参照 `NS-047`《t-Closeness: Privacy Beyond k-Anonymity and l-Diversity》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数据建模、链接攻击、效用度量、隐私风险评估。创新问题：使用现实辅助信息和多源纵向数据重测再识别风险，比较形式保证与经验攻击的差距（研究建议，需先核对原文与前沿工作）。

#### `NS-041` · Trapdoors for hard lattices and new cryptographic constructions

- **发表信息**：2008；Gentry Craig；Peikert Chris；Vaikuntanathan Vinod；Proceedings of the fortieth annual ACM symposium on Theory of computing。[DOI](https://doi.org/10.1145/1374376.1374407)；[来源页](https://doi.org/10.1145/1374376.1374407)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-032`《The security of practical quantum key distribution》（2009）；较早同簇参照 `NS-040`《SOME BASIC CRYPTOGRAPHIC REQUIREMENTS FOR CHAOS-BASED CRYPTOSYSTEMS》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-054` · Wireless Information-Theoretic Security

- **发表信息**：2008；Bloch Matthieu；Barros JoÃo；Rodrigues Miguel R. D.；McLaughlin Steven W.；IEEE Transactions on Information Theory。[DOI](https://doi.org/10.1109/tit.2008.921908)；[来源页](https://doi.org/10.1109/tit.2008.921908)
- **专题归类/类型（题名启发式）**：网络与系统安全；待确认；阅读比较簇：网络与系统安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：从题名与书目确认研究对象、问题边界和可验证主张；只有取得摘要或全文后才能断言具体方法/结果。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-062`《Experimental Security Analysis of a Modern Automobile》（2010）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：文献辨读、威胁建模、证据核验。创新问题：先补足原文/摘要，再将研究主张转成可复现实验或形式化问题（研究建议，需先核对原文与前沿工作）。

### 2007

#### `NS-156` · A framework for detection and measurement of phishing attacks

- **发表信息**：2007；Garera, Sujata；Provos, Niels；Chew, Monica；Rubin, Aviel D.；Proceedings of the 2007 ACM workshop on Recurring malcode, 1-8。[DOI](https://doi.org/10.1145/1314389.1314391)；[来源页](https://doi.org/10.1145/1314389.1314391)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-082`《PhishNet: Predictive Blacklisting to Detect Phishing Attacks》（2010）；较早同簇参照 `NS-155`《Anti-Phishing Phil》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-155` · Anti-Phishing Phil

- **发表信息**：2007；Sheng, Steve；Magnien, Bryant；Kumaraguru, Ponnurangam；Acquisti, Alessandro；Cranor, Lorrie Faith；等（共 7 位）；Proceedings of the 3rd symposium on Usable privacy and security, 88-99。[DOI](https://doi.org/10.1145/1280680.1280692)；[来源页](https://doi.org/10.1145/1280680.1280692)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-156`《A framework for detection and measurement of phishing attacks》（2007）；较早同簇参照 `NS-080`《Learning to detect phishing emails》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-012` · Ciphertext-Policy Attribute-Based Encryption

- **发表信息**：2007；Bethencourt John；Sahai Amit；Waters Brent；2007 IEEE Symposium on Security and Privacy (SP '07)。[DOI](https://doi.org/10.1109/sp.2007.11)；[来源页](https://doi.org/10.1109/sp.2007.11)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-199`《Fully Secure Functional Encryption: Attribute-Based Encryption and (Hier》（2010）；较早同簇参照 `NS-127`《Improved proxy re-encryption schemes with applications to secure distrib》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

#### `DM-045` · Dissociable Intrinsic Connectivity Networks for Salience Processing and Executive Control

- **发表信息**：2007；Seeley William W.；Menon Vinod；Schatzberg Alan F.；Keller Jennifer；Glover Gary H.；等（共 8 位）；The Journal of Neuroscience。[DOI](https://doi.org/10.1523/jneurosci.5587-06.2007)；[来源页](https://doi.org/10.1523/jneurosci.5587-06.2007)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：本地 Crossref 原始记录含摘要，但本报告不复述摘要原文；按“范围待核/交叉方法”核对该文的问题、假设、方法和评测，摘要不能替代全文。 该条专题短注为通用模板，不作为内容证据。
- **比较位置**：较新同簇参照 `DM-017`《Fast unfolding of communities in large networks》（2008）；较早同簇参照 `DM-046`《Empirical study of Chinese city airline network》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `DM-046` · Empirical study of Chinese city airline network

- **发表信息**：2007；Liu Hong-Kun；Zhou Tao；；Acta Physica Sinica。[DOI](https://doi.org/10.7498/aps.56.106)；[来源页](https://doi.org/10.7498/aps.56.106)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：本地 Crossref 原始记录含摘要，但本报告不复述摘要原文；按“范围待核/交叉方法”核对该文的问题、假设、方法和评测，摘要不能替代全文。 该条专题短注为通用模板，不作为内容证据。
- **比较位置**：较新同簇参照 `DM-045`《Dissociable Intrinsic Connectivity Networks for Salience Processing and 》（2007）；较早同簇参照 `NS-074`《Provable data possession at untrusted stores》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-198` · Expansion Embedding Techniques for Reversible Watermarking

- **发表信息**：2007；Thodi, Diljith M.；Rodriguez, Jeffrey J.；IEEE Transactions on Image Processing 16(3), 721-730。[DOI](https://doi.org/10.1109/tip.2006.891046)；[来源页](https://doi.org/10.1109/tip.2006.891046)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-129`《Digital image steganography: Survey and analysis of current methods》（2010）；较早同簇参照 `NS-195`《Obfuscation of executable code to improve resistance to static disassemb》（2003）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `NS-080` · Learning to detect phishing emails

- **发表信息**：2007；Fette, Ian；Sadeh, Norman；Tomasic, Anthony；Proceedings of the 16th international conference on World Wide Web, 649-656。[DOI](https://doi.org/10.1145/1242572.1242660)；[来源页](https://doi.org/10.1145/1242572.1242660)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-155`《Anti-Phishing Phil》（2007）；较早同簇参照 `NS-079`《Social phishing》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-154` · Limits of Static Analysis for Malware Detection

- **发表信息**：2007；Moser, Andreas；Kruegel, Christopher；Kirda, Engin；Twenty-Third Annual Computer Security Applications Conference (ACSAC 2007), 421-430。[DOI](https://doi.org/10.1109/acsac.2007.21)；[来源页](https://doi.org/10.1109/acsac.2007.21)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-081`《Your botnet is my botnet》（2009）；较早同簇参照 `NS-076`《A multifaceted approach to understanding the botnet phenomenon》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

#### `NS-074` · Provable data possession at untrusted stores

- **发表信息**：2007；Ateniese Giuseppe；Burns Randal；Curtmola Reza；Herring Joseph；Kissner Lea；等（共 7 位）；Proceedings of the 14th ACM conference on Computer and communications security。[DOI](https://doi.org/10.1145/1315245.1315318)；[来源页](https://doi.org/10.1145/1315245.1315318)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `DM-046`《Empirical study of Chinese city airline network》（2007）；较早同簇参照 `DM-047`《Reducing the Dimensionality of Data with Neural Networks》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：仅可证明一般算法/系统阅读能力；暂不计入网络安全技能证据。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。

#### `NS-079` · Social phishing

- **发表信息**：2007；Jagatic, Tom N.；Johnson, Nathaniel A.；Jakobsson, Markus；Menczer, Filippo；Communications of the ACM 50(10), 94-100。[DOI](https://doi.org/10.1145/1290958.1290968)；[来源页](https://doi.org/10.1145/1290958.1290968)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要信息很薄：可确认其研究友好邮件与用户线上披露行为的关系；样本、因果设计及效应需读全文确认。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-080`《Learning to detect phishing emails》（2007）；较早同簇参照 `NS-152`《Decision strategies and susceptibility to phishing》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-149` · Wherefore art thou r3579x?

- **发表信息**：2007；Backstrom, Lars；Dwork, Cynthia；Kleinberg, Jon；Proceedings of the 16th international conference on World Wide Web, 181-190。[DOI](https://doi.org/10.1145/1242572.1242598)；[来源页](https://doi.org/10.1145/1242572.1242598)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私；阅读比较簇：隐私与安全分析。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对隐私威胁、对手辅助信息、保护目标和效用损失；区分形式保证与经验性保护。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-027`《Security, privacy and trust in Internet of Things: The road ahead》（2015）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：隐私模型、概率/统计、效用评估。创新问题：在组合发布及真实辅助信息下测风险—效用权衡（研究建议，需先核对原文与前沿工作）。

#### `NS-047` · t-Closeness: Privacy Beyond k-Anonymity and l-Diversity

- **发表信息**：2007；Li Ninghui；Li Tiancheng；Venkatasubramanian Suresh；2007 IEEE 23rd International Conference on Data Engineering。[DOI](https://doi.org/10.1109/icde.2007.367856)；[来源页](https://doi.org/10.1109/icde.2007.367856)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；数据隐私；阅读比较簇：匿名化与再识别。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：识别准标识符、攻击者辅助信息和隐私定义；检查匿名化对下游效用及组合发布风险的影响。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-059`《Robust De-anonymization of Large Sparse Datasets》（2008）；较早同簇参照 `NS-004`《k-ANONYMITY: A MODEL FOR PROTECTING PRIVACY》（2002）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数据建模、链接攻击、效用度量、隐私风险评估。创新问题：使用现实辅助信息和多源纵向数据重测再识别风险，比较形式保证与经验攻击的差距（研究建议，需先核对原文与前沿工作）。

### 2006

#### `NS-076` · A multifaceted approach to understanding the botnet phenomenon

- **发表信息**：2006；Abu Rajab, Moheeb；Zarfoss, Jay；Monrose, Fabian；Terzis, Andreas；Proceedings of the 6th ACM SIGCOMM conference on Internet measurement, 41-52。[DOI](https://doi.org/10.1145/1177080.1177086)；[来源页](https://doi.org/10.1145/1177080.1177086)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；恶意软件；阅读比较簇：恶意软件与僵尸网络。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对样本来源、标签、时间切分、家族划分与动态/静态特征；特别检查近重复样本和数据泄漏。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-154`《Limits of Static Analysis for Malware Detection》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全编程、静态/动态分析、流量与系统行为、时间切分评测。创新问题：以时间外、家族外和平台外评测替代随机划分；研究规避攻击、恶意软件变种和可解释响应（研究建议，需先核对原文与前沿工作）。

#### `NS-015` · Attribute-based encryption for fine-grained access control of encrypted data

- **发表信息**：2006；Goyal Vipul；Pandey Omkant；Sahai Amit；Waters Brent；Proceedings of the 13th ACM conference on Computer and communications security。[DOI](https://doi.org/10.1145/1180405.1180418)；[来源页](https://doi.org/10.1145/1180405.1180418)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-006`《Fully homomorphic encryption using ideal lattices》（2009）；较早同簇参照 `NS-126`《Searchable symmetric encryption》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-148` · Calibrating Noise to Sensitivity in Private Data Analysis

- **发表信息**：2006；Dwork, Cynthia；McSherry, Frank；Nissim, Kobbi；Smith, Adam；Lecture Notes in Computer Science, 265-284。[DOI](https://doi.org/10.1007/11681878_14)；[来源页](https://doi.org/10.1007/11681878_14)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-147`《Differential Privacy: A Survey of Results》（2008）；较早同簇参照 `NS-034`《Differential Privacy》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

#### `NS-152` · Decision strategies and susceptibility to phishing

- **发表信息**：2006；Downs, Julie S.；Holbrook, Mandy B.；Cranor, Lorrie Faith；Proceedings of the second symposium on Usable privacy and security - SOUPS '06, 79。[DOI](https://doi.org/10.1145/1143120.1143131)；[来源页](https://doi.org/10.1145/1143120.1143131)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-079`《Social phishing》（2007）；较早同簇参照 `NS-078`《Detecting Phishing Web Pages with Visual Similarity Assessment Based on 》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-078` · Detecting Phishing Web Pages with Visual Similarity Assessment Based on Earth Mover's Distance (EMD)

- **发表信息**：2006；Fu, Anthony Y.；Wenyin, Liu；Deng, Xiaotie；IEEE Transactions on Dependable and Secure Computing 3(4), 301-311。[DOI](https://doi.org/10.1109/tdsc.2006.50)；[来源页](https://doi.org/10.1109/tdsc.2006.50)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-152`《Decision strategies and susceptibility to phishing》（2006）；较早同簇参照 `NS-151`《Do security toolbars actually prevent phishing attacks?》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-034` · Differential Privacy

- **发表信息**：2006；Dwork Cynthia；Lecture Notes in Computer Science Automata, Languages and Programming。[DOI](https://doi.org/10.1007/11787006_1)；[来源页](https://doi.org/10.1007/11787006_1)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私计算；阅读比较簇：差分隐私与隐私计算。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：先核对邻接关系、ε/δ、机制、组合及隐私预算；再比较数据效用、查询/训练任务和攻击者知识。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-148`《Calibrating Noise to Sensitivity in Private Data Analysis》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率、DP 定义与组合、优化、隐私预算管理。创新问题：面向连续发布/联邦协作评估隐私会计、成员推断风险与任务效用的联合前沿，并显式报告威胁模型（研究建议，需先核对原文与前沿工作）。

#### `NS-151` · Do security toolbars actually prevent phishing attacks?

- **发表信息**：2006；Wu, Min；Miller, Robert C.；Garfinkel, Simson L.；Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, 601-610。[DOI](https://doi.org/10.1145/1124772.1124863)；[来源页](https://doi.org/10.1145/1124772.1124863)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-078`《Detecting Phishing Web Pages with Visual Similarity Assessment Based on 》（2006）；较早同簇参照 `NS-077`《Why phishing works》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

#### `NS-127` · Improved proxy re-encryption schemes with applications to secure distributed storage

- **发表信息**：2006；Ateniese, Giuseppe；Fu, Kevin；Green, Matthew；Hohenberger, Susan；ACM Transactions on Information and System Security 9(1), 1-30。[DOI](https://doi.org/10.1145/1127345.1127346)；[来源页](https://doi.org/10.1145/1127345.1127346)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：提出更强安全定义下的代理重加密方案，并用于加密文件访问控制；摘要报告原型测量，但本报告未复核其基准。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-012`《Ciphertext-Policy Attribute-Based Encryption》（2007）；较早同簇参照 `NS-125`《Efficient Identity-Based Encryption Without Random Oracles》（2005）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

#### `NS-153` · On the definition and classification of cybercrime

- **发表信息**：2006；Gordon, Sarah；Ford, Richard；Journal in Computer Virology 2(1), 13-20。[DOI](https://doi.org/10.1007/s11416-006-0015-z)；[来源页](https://doi.org/10.1007/s11416-006-0015-z)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；区块链/合约；阅读比较簇：区块链与智能合约安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：还原合约状态/交易调用及攻击条件；比较静态分析、符号执行、形式语义和工具基准，报告误报/漏报与链上成本。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-132`《Functional Encryption: Definitions and Challenges》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：Solidity/EVM、状态机、程序分析、形式化验证、经济激励。创新问题：面向跨合约组合与 DeFi 可组合风险建立时间敏感基准，测量真实可利用性、修复成本及 gas/经济影响（研究建议，需先核对原文与前沿工作）。

#### `DM-047` · Reducing the Dimensionality of Data with Neural Networks

- **发表信息**：2006；Hinton G. E.；Salakhutdinov R. R.；Science。[DOI](https://doi.org/10.1126/science.1127647)；[来源页](https://doi.org/10.1126/science.1127647)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：本地 Crossref 原始记录含摘要，但本报告不复述摘要原文；按“范围待核/交叉方法”核对该文的问题、假设、方法和评测，摘要不能替代全文。 该条专题短注为通用模板，不作为内容证据。
- **比较位置**：较新同簇参照 `NS-074`《Provable data possession at untrusted stores》（2007）；较早同簇参照 `DC-018`《HEALPix: A Framework for High‐Resolution Discretization and Fast Analysi》（2005）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-040` · SOME BASIC CRYPTOGRAPHIC REQUIREMENTS FOR CHAOS-BASED CRYPTOSYSTEMS

- **发表信息**：2006；ALVAREZ GONZALO；LI SHUJUN；International Journal of Bifurcation and Chaos。[DOI](https://doi.org/10.1142/s0218127406015970)；[来源页](https://doi.org/10.1142/s0218127406015970)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：讨论混沌密码方案的实现、密钥管理与安全分析指南；应特别区分设计复杂与可证明安全。 可据本地摘要学习，但未读全文。 该条专题短注为通用模板，不作为内容证据。
- **比较位置**：较新同簇参照 `NS-041`《Trapdoors for hard lattices and new cryptographic constructions》（2008）；较早同簇参照 `NS-042`《Public Key Encryption with Keyword Search》（2004）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-126` · Searchable symmetric encryption

- **发表信息**：2006；Curtmola, Reza；Garay, Juan；Kamara, Seny；Ostrovsky, Rafail；Proceedings of the 13th ACM conference on Computer and communications security, 79-88。[DOI](https://doi.org/10.1145/1180405.1180417)；[来源页](https://doi.org/10.1145/1180405.1180417)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-015`《Attribute-based encryption for fine-grained access control of encrypted 》（2006）；较早同簇参照 `NS-124`《Order preserving encryption for numeric data》（2004）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-077` · Why phishing works

- **发表信息**：2006；Dhamija, Rachna；Tygar, J. D.；Hearst, Marti；Proceedings of the SIGCHI Conference on Human Factors in Computing Systems, 581-590。[DOI](https://doi.org/10.1145/1124772.1124861)；[来源页](https://doi.org/10.1145/1124772.1124861)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；钓鱼/用户；阅读比较簇：钓鱼与社会工程。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：比较攻击渠道、诱骗线索、用户群体、干预设计与检测信号；区分实验室可用性实验和真实攻击生态。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-151`《Do security toolbars actually prevent phishing attacks?》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：邮件/URL/网页分析、用户研究、分类评测、伦理。创新问题：评估多模态钓鱼与生成式内容下检测的跨域泛化，并将误报成本、可访问性和用户负担一起衡量（研究建议，需先核对原文与前沿工作）。

### 2005

#### `NS-125` · Efficient Identity-Based Encryption Without Random Oracles

- **发表信息**：2005；Waters, Brent；Lecture Notes in Computer Science, 114-127。[DOI](https://doi.org/10.1007/11426639_7)；[来源页](https://doi.org/10.1007/11426639_7)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-127`《Improved proxy re-encryption schemes with applications to secure distrib》（2006）；较早同簇参照 `NS-036`《Fuzzy Identity-Based Encryption》（2005）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

#### `NS-036` · Fuzzy Identity-Based Encryption

- **发表信息**：2005；Sahai Amit；Waters Brent；Lecture Notes in Computer Science Advances in Cryptology – EUROCRYPT 2005。[DOI](https://doi.org/10.1007/11426639_27)；[来源页](https://doi.org/10.1007/11426639_27)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-125`《Efficient Identity-Based Encryption Without Random Oracles》（2005）；较早同簇参照 `NS-197`《Hierarchical Identity Based Encryption with Constant Size Ciphertext》（2005）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

#### `DC-018` · HEALPix: A Framework for High‐Resolution Discretization and Fast Analysis of Data Distributed on the Sphere

- **发表信息**：2005；Gorski K. M.；Hivon E.；Banday A. J.；Wandelt B. D.；Hansen F. K.；等（共 7 位）；The Astrophysical Journal。[DOI](https://doi.org/10.1086/427976)；[来源页](https://doi.org/10.1086/427976)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-047`《Reducing the Dimensionality of Data with Neural Networks》（2006）；较早同簇参照 `DM-020`《Finding and evaluating community structure in networks》（2004）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-197` · Hierarchical Identity Based Encryption with Constant Size Ciphertext

- **发表信息**：2005；Boneh, Dan；Boyen, Xavier；Goh, Eu-Jin；Lecture Notes in Computer Science, 440-456。[DOI](https://doi.org/10.1007/11426639_26)；[来源页](https://doi.org/10.1007/11426639_26)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-036`《Fuzzy Identity-Based Encryption》（2005）；较早同簇参照 `NS-196`《Efficient Selective-ID Secure Identity-Based Encryption Without Random O》（2004）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

### 2004

#### `NS-207` · Basic concepts and taxonomy of dependable and secure computing

- **发表信息**：2004；Avizienis, A.；Laprie, J.-C.；Randell, B.；Landwehr, C.；IEEE Transactions on Dependable and Secure Computing 1(1), 11-33。[DOI](https://doi.org/10.1109/tdsc.2004.2)；[来源页](https://doi.org/10.1109/tdsc.2004.2)
- **专题归类/类型（题名启发式）**：网络与系统安全；系统/网络安全；阅读比较簇：网络、系统与基础设施安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出资产、信任边界、故障/攻击模型和协议/系统假设；把安全性质与可用性、延迟、扩展性及故障恢复共同考察。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-019`《Cyber Physical Systems: Design Challenges》（2008）；较早同簇参照 `NS-206`《The Sybil Attack》（2002）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：TCP/IP、Linux/分布式系统、密码配置、威胁建模、日志与测量。创新问题：针对云原生、IoT/CPS 与软件供应链做端到端攻击面组合测试，评估安全控制在故障、升级和异构部署下的可验证性（研究建议，需先核对原文与前沿工作）。

#### `NS-196` · Efficient Selective-ID Secure Identity-Based Encryption Without Random Oracles

- **发表信息**：2004；Boneh, Dan；Boyen, Xavier；Lecture Notes in Computer Science, 223-238。[DOI](https://doi.org/10.1007/978-3-540-24676-3_14)；[来源页](https://doi.org/10.1007/978-3-540-24676-3_14)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-197`《Hierarchical Identity Based Encryption with Constant Size Ciphertext》（2005）；较早同簇参照 `NS-123`《Identity-Based Encryption from the Weil Pairing》（2003）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。

#### `DM-020` · Finding and evaluating community structure in networks

- **发表信息**：2004；Newman, M. E. J.；Girvan, M.；Physical Review E 69, 2004。[DOI](https://doi.org/10.1103/physreve.69.026113)；[来源页](https://doi.org/10.1103/physreve.69.026113)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库全文依据短注：涉及模块度评价与边介数社区发现；本次未读原文，不能由专题标签推断安全应用。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DC-018`《HEALPix: A Framework for High‐Resolution Discretization and Fast Analysi》（2005）；较早同簇参照 `NS-003`《Exploitation, Exploration, and Process Management: The Productivity Dile》（2003）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-124` · Order preserving encryption for numeric data

- **发表信息**：2004；Agrawal, Rakesh；Kiernan, Jerry；Srikant, Ramakrishnan；Xu, Yirong；Proceedings of the 2004 ACM SIGMOD international conference on Management of data, 563-574。[DOI](https://doi.org/10.1145/1007568.1007632)；[来源页](https://doi.org/10.1145/1007568.1007632)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：可搜索/同态加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：核对密文可支持的操作、泄漏面、密码学假设、密钥管理和计算开销；对照功能性、泄漏和效率三者的取舍。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-126`《Searchable symmetric encryption》（2006）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：现代密码学、复杂度、加密数据工作负载分析、实现评测。创新问题：在相同安全定义下比较泄漏轮廓、吞吐/延迟与真实查询负载，寻找更细粒度的可控泄漏或硬件友好实现（研究建议，需先核对原文与前沿工作）。

#### `NS-042` · Public Key Encryption with Keyword Search

- **发表信息**：2004；Boneh Dan；Di Crescenzo Giovanni；Ostrovsky Rafail；Persiano Giuseppe；Lecture Notes in Computer Science Advances in Cryptology - EUROCRYPT 2004。[DOI](https://doi.org/10.1007/978-3-540-24676-3_30)；[来源页](https://doi.org/10.1007/978-3-540-24676-3_30)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-040`《SOME BASIC CRYPTOGRAPHIC REQUIREMENTS FOR CHAOS-BASED CRYPTOSYSTEMS》（2006）；较早同簇参照 `NS-194`《Design and Analysis of Practical Public-Key Encryption Schemes Secure ag》（2003）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 2003

#### `NS-194` · Design and Analysis of Practical Public-Key Encryption Schemes Secure against Adaptive Chosen Ciphertext Attack

- **发表信息**：2003；Cramer, Ronald；Shoup, Victor；SIAM Journal on Computing 33(1), 167-226。[DOI](https://doi.org/10.1137/s0097539702403773)；[来源页](https://doi.org/10.1137/s0097539702403773)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：提出若干实用公钥加密方案及变体，并在标准假设下给出自适应选择密文安全证明。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-042`《Public Key Encryption with Keyword Search》（2004）；较早同簇参照 `NS-051`《The Elliptic Curve Digital Signature Algorithm (ECDSA)》（2001）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-003` · Exploitation, Exploration, and Process Management: The Productivity Dilemma Revisited

- **发表信息**：2003；Benner Mary J.；Tushman Michael L.；The Academy of Management Review。[DOI](https://doi.org/10.2307/30040711)；[来源页](https://doi.org/10.2307/30040711)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-020`《Finding and evaluating community structure in networks》（2004）；较早同簇参照 `DM-048`《Maximizing the spread of influence through a social network》（2003）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：仅可证明一般算法/系统阅读能力；暂不计入网络安全技能证据。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：范围警示：管理学组织学习/生产力论文，题名与期刊不支持网络安全归类；不作为安全技能证据。

#### `NS-123` · Identity-Based Encryption from the Weil Pairing

- **发表信息**：2003；Boneh, Dan；Franklin, Matthew；SIAM Journal on Computing 32(3), 586-615。[DOI](https://doi.org/10.1137/s0097539701398521)；[来源页](https://doi.org/10.1137/s0097539701398521)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：给出基于 Weil pairing 的身份基加密构造，并在随机预言机模型下说明选择密文安全条件。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-196`《Efficient Selective-ID Secure Identity-Based Encryption Without Random O》（2004）；较早同簇参照 `NS-011`《Identity-Based Encryption from the Weil Pairing》（2001）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。
- **范围警示**：元数据复核提示：题名相同但 DOI/年份不同，可能是会议/期刊版本或同题不同记录；阅读前应核对版本关系，不把它们当两项独立创新。

#### `DM-048` · Maximizing the spread of influence through a social network

- **发表信息**：2003；Kempe David；Kleinberg Jon；Tardos Éva；Proceedings of the ninth ACM SIGKDD international conference on Knowledge discovery and data mining。[DOI](https://doi.org/10.1145/956750.956769)；[来源页](https://doi.org/10.1145/956750.956769)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-003`《Exploitation, Exploration, and Process Management: The Productivity Dile》（2003）；较早同簇参照 `DM-049`《Statistical mechanics of complex networks》（2002）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-195` · Obfuscation of executable code to improve resistance to static disassembly

- **发表信息**：2003；Linn, Cullen；Debray, Saumya；Proceedings of the 10th ACM conference on Computer and communications security, 290-299。[DOI](https://doi.org/10.1145/948109.948149)；[来源页](https://doi.org/10.1145/948109.948149)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-198`《Expansion Embedding Techniques for Reversible Watermarking》（2007）；较早同簇参照 `NS-193`《Watermarking, tamper-proofing, and obfuscation - tools for software prot》（2002）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

### 2002

#### `NS-053` · SPINS: Security Protocols for Sensor Networks

- **发表信息**：2002；Perrig Adrian；Szewczyk Robert；Tygar J.D.；Wen Victor；Culler David E.；Wireless Networks。[DOI](https://doi.org/10.1023/a:1016598314198)；[来源页](https://doi.org/10.1023/a:1016598314198)
- **专题归类/类型（题名启发式）**：网络与系统安全；协议/认证；阅读比较簇：认证与安全协议。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出参与方、消息顺序、状态与信任边界；分别检查认证、机密性、重放/中间人防护和失败路径。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-146`《Touchalytics: On the Applicability of Touchscreen Input as a Behavioral 》（2013）；较早同簇参照 `NS-120`《Random oracles are practical》（1993）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：协议状态机、威胁建模、密码学原语、形式化验证。创新问题：将协议证明与实现层重放、降级、密钥轮换测试连起来，评估部署配置变化对安全假设的影响（研究建议，需先核对原文与前沿工作）。

#### `DM-049` · Statistical mechanics of complex networks

- **发表信息**：2002；Albert Réka；Barabási Albert-László；Reviews of Modern Physics。[DOI](https://doi.org/10.1103/revmodphys.74.47)；[来源页](https://doi.org/10.1103/revmodphys.74.47)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-048`《Maximizing the spread of influence through a social network》（2003）；较早同簇参照 `DM-050`《Wireless sensor networks: a survey》（2002）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-206` · The Sybil Attack

- **发表信息**：2002；Douceur, John R.；Lecture Notes in Computer Science, 251-260。[DOI](https://doi.org/10.1007/3-540-45748-8_24)；[来源页](https://doi.org/10.1007/3-540-45748-8_24)
- **专题归类/类型（题名启发式）**：网络与系统安全；系统/网络安全；阅读比较簇：网络、系统与基础设施安全。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出资产、信任边界、故障/攻击模型和协议/系统假设；把安全性质与可用性、延迟、扩展性及故障恢复共同考察。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-207`《Basic concepts and taxonomy of dependable and secure computing》（2004）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：TCP/IP、Linux/分布式系统、密码配置、威胁建模、日志与测量。创新问题：针对云原生、IoT/CPS 与软件供应链做端到端攻击面组合测试，评估安全控制在故障、升级和异构部署下的可验证性（研究建议，需先核对原文与前沿工作）。

#### `NS-193` · Watermarking, tamper-proofing, and obfuscation - tools for software protection

- **发表信息**：2002；Collberg, C.S.；Thomborson, C.；IEEE Transactions on Software Engineering 28(8), 735-746。[DOI](https://doi.org/10.1109/tse.2002.1027797)；[来源页](https://doi.org/10.1109/tse.2002.1027797)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-195`《Obfuscation of executable code to improve resistance to static disassemb》（2003）；较早同簇参照 `NS-192`《Quantization index modulation: a class of provably good methods for digi》（2001）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `DM-050` · Wireless sensor networks: a survey

- **发表信息**：2002；Akyildiz I.F.；Su W.；Sankarasubramaniam Y.；Cayirci E.；Computer Networks。[DOI](https://doi.org/10.1016/s1389-1286(01)00302-4)；[来源页](https://doi.org/10.1016/s1389-1286(01)00302-4)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-049`《Statistical mechanics of complex networks》（2002）；较早同簇参照 `DC-020`《Performance analysis of the IEEE 802.11 distributed coordination functio》（2000）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-004` · k-ANONYMITY: A MODEL FOR PROTECTING PRIVACY

- **发表信息**：2002；SWEENEY LATANYA；International Journal of Uncertainty, Fuzziness and Knowledge-Based Systems。[DOI](https://doi.org/10.1142/s0218488502001648)；[来源页](https://doi.org/10.1142/s0218488502001648)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；数据隐私；阅读比较簇：匿名化与再识别。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：以 k-anonymity 限制发布个体数据后的再识别，并讨论相关攻击与配套政策。 可据本地摘要学习，但未读全文。 该条专题短注为通用模板，不作为内容证据。
- **比较位置**：较新同簇参照 `NS-047`《t-Closeness: Privacy Beyond k-Anonymity and l-Diversity》（2007）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数据建模、链接攻击、效用度量、隐私风险评估。创新问题：使用现实辅助信息和多源纵向数据重测再识别风险，比较形式保证与经验攻击的差距（研究建议，需先核对原文与前沿工作）。

### 2001

#### `NS-011` · Identity-Based Encryption from the Weil Pairing

- **发表信息**：2001；Boneh Dan；Franklin Matt；Lecture Notes in Computer Science Advances in Cryptology — CRYPTO 2001。[DOI](https://doi.org/10.1007/3-540-44647-8_13)；[来源页](https://doi.org/10.1007/3-540-44647-8_13)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-123`《Identity-Based Encryption from the Weil Pairing》（2003）；较早同簇参照 `NS-186`《Broadcast Encryption》（年份未标注）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。
- **范围警示**：元数据复核提示：题名相同但 DOI/年份不同，可能是会议/期刊版本或同题不同记录；阅读前应核对版本关系，不把它们当两项独立创新。

#### `NS-029` · Proposed NIST standard for role-based access control

- **发表信息**：2001；Ferraiolo David F.；Sandhu Ravi；Gavrila Serban；Kuhn D. Richard；Chandramouli Ramaswamy；ACM Transactions on Information and System Security。[DOI](https://doi.org/10.1145/501978.501980)；[来源页](https://doi.org/10.1145/501978.501980)
- **专题归类/类型（题名启发式）**：身份与访问控制；访问控制；阅读比较簇：身份、授权与访问控制。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：提出 RBAC 标准框架，整合参考模型以及管理/系统功能需求。 可据本地摘要学习，但未读全文。 该条专题短注为通用模板，不作为内容证据。
- **比较位置**：本专题未找到题名足够接近的同簇相邻作品；可与同领域综述/基准论文对照，但需读全文后再评价。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：RBAC/ABAC、权限图、策略测试、身份生命周期。创新问题：对动态属性、跨组织授权和策略可解释性开展一致性测试，并测量策略错误导致的实际风险（研究建议，需先核对原文与前沿工作）。

#### `NS-192` · Quantization index modulation: a class of provably good methods for digital watermarking and information embedding

- **发表信息**：2001；Chen, B.；Wornell, G.W.；IEEE Transactions on Information Theory 47(4), 1423-1443。[DOI](https://doi.org/10.1109/18.923725)；[来源页](https://doi.org/10.1109/18.923725)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-193`《Watermarking, tamper-proofing, and obfuscation - tools for software prot》（2002）；较早同簇参照 `NS-191`《Multimedia watermarking techniques》（1999）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `NS-051` · The Elliptic Curve Digital Signature Algorithm (ECDSA)

- **发表信息**：2001；Johnson Don；Menezes Alfred；Vanstone Scott；International Journal of Information Security。[DOI](https://doi.org/10.1007/s102070100002)；[来源页](https://doi.org/10.1007/s102070100002)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-194`《Design and Analysis of Practical Public-Key Encryption Schemes Secure ag》（2003）；较早同簇参照 `NS-025`《Universally composable security: a new paradigm for cryptographic protoc》（2001）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-025` · Universally composable security: a new paradigm for cryptographic protocols

- **发表信息**：2001；Canetti R.；Proceedings 42nd IEEE Symposium on Foundations of Computer Science。[DOI](https://doi.org/10.1109/sfcs.2001.959888)；[来源页](https://doi.org/10.1109/sfcs.2001.959888)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-051`《The Elliptic Curve Digital Signature Algorithm (ECDSA)》（2001）；较早同簇参照 `NS-052`《Security Arguments for Digital Signatures and Blind Signatures》（2000）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 2000

#### `DC-020` · Performance analysis of the IEEE 802.11 distributed coordination function

- **发表信息**：2000；Bianchi G.；IEEE Journal on Selected Areas in Communications。[DOI](https://doi.org/10.1109/49.840210)；[来源页](https://doi.org/10.1109/49.840210)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-050`《Wireless sensor networks: a survey》（2002）；较早同簇参照 `DM-053`《Bidirectional recurrent neural networks》（1997）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-052` · Security Arguments for Digital Signatures and Blind Signatures

- **发表信息**：2000；Pointcheval David；Stern Jacques；Journal of Cryptology。[DOI](https://doi.org/10.1007/s001450010003)；[来源页](https://doi.org/10.1007/s001450010003)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-025`《Universally composable security: a new paradigm for cryptographic protoc》（2001）；较早同簇参照 `NS-070`《Simple Proof of Security of the BB84 Quantum Key Distribution Protocol》（2000）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-070` · Simple Proof of Security of the BB84 Quantum Key Distribution Protocol

- **发表信息**：2000；Shor Peter W.；Preskill John；Physical Review Letters。[DOI](https://doi.org/10.1103/physrevlett.85.441)；[来源页](https://doi.org/10.1103/physrevlett.85.441)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-052`《Security Arguments for Digital Signatures and Blind Signatures》（2000）；较早同簇参照 `NS-116`《Public-Key Cryptosystems Based on Composite Degree Residuosity Classes》（1999）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1999

#### `NS-067` · Differential Power Analysis

- **发表信息**：1999；Kocher Paul；Jaffe Joshua；Jun Benjamin；Lecture Notes in Computer Science Advances in Cryptology — CRYPTO’ 99。[DOI](https://doi.org/10.1007/3-540-48405-1_25)；[来源页](https://doi.org/10.1007/3-540-48405-1_25)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：密码构造与协议。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：从安全定义、对手模型、正确性和假设入手，先找出该构造解决的问题以及它与同类构造的差别。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DM-038`《Key techniques for 5G wireless communications: network architecture, phy》（2015）；较早同簇参照 `NS-118`《How to share a secret》（1979）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：密码学基本概念、威胁模型、效率分析。创新问题：在统一安全定义下对照证明假设、参数与实现成本（研究建议，需先核对原文与前沿工作）。

#### `NS-191` · Multimedia watermarking techniques

- **发表信息**：1999；Hartung, F.；Kutter, M.；Proceedings of the IEEE 87(7), 1079-1107。[DOI](https://doi.org/10.1109/5.771066)；[来源页](https://doi.org/10.1109/5.771066)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-192`《Quantization index modulation: a class of provably good methods for digi》（2001）；较早同簇参照 `NS-190`《Secure spread spectrum watermarking for multimedia》（1997）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `NS-116` · Public-Key Cryptosystems Based on Composite Degree Residuosity Classes

- **发表信息**：1999；Paillier, Pascal；Lecture Notes in Computer Science, 223-238。[DOI](https://doi.org/10.1007/3-540-48910-x_16)；[来源页](https://doi.org/10.1007/3-540-48910-x_16)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-070`《Simple Proof of Security of the BB84 Quantum Key Distribution Protocol》（2000）；较早同簇参照 `NS-122`《Secure Integration of Asymmetric and Symmetric Encryption Schemes》（1999）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-122` · Secure Integration of Asymmetric and Symmetric Encryption Schemes

- **发表信息**：1999；Fujisaki, Eiichiro；Okamoto, Tatsuaki；Lecture Notes in Computer Science, 537-554。[DOI](https://doi.org/10.1007/3-540-48405-1_34)；[来源页](https://doi.org/10.1007/3-540-48405-1_34)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-116`《Public-Key Cryptosystems Based on Composite Degree Residuosity Classes》（1999）；较早同簇参照 `NS-121`《Digital signcryption or how to achieve cost(signature & encryption) ≪ co》（1997）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-150` · Support vector machines for spam categorization

- **发表信息**：1999；Drucker, H.；Donghui Wu；Vapnik, V.N.；IEEE Transactions on Neural Networks 10(5), 1048-1054。[DOI](https://doi.org/10.1109/72.788645)；[来源页](https://doi.org/10.1109/72.788645)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；检测分析；阅读比较簇：检测/恶意软件。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：定位检测对象、信号来源、标签方式和评测切分；审查基线是否足以支撑结论。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-160`《Crowdroid》（2011）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：安全数据分析、特征/行为分析、评测设计。创新问题：用时间外或跨环境数据验证泛化，并记录误报代价（研究建议，需先核对原文与前沿工作）。

### 1997

#### `DM-053` · Bidirectional recurrent neural networks

- **发表信息**：1997；Schuster M.；Paliwal K.K.；IEEE Transactions on Signal Processing。[DOI](https://doi.org/10.1109/78.650093)；[来源页](https://doi.org/10.1109/78.650093)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `DC-020`《Performance analysis of the IEEE 802.11 distributed coordination functio》（2000）；较早同簇参照 `ML-066`《Support-vector networks》（1995）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-121` · Digital signcryption or how to achieve cost(signature & encryption) ≪ cost(signature) + cost(encryption)

- **发表信息**：1997；Zheng, Yuliang；Lecture Notes in Computer Science, 165-179。[DOI](https://doi.org/10.1007/bfb0052234)；[来源页](https://doi.org/10.1007/bfb0052234)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-122`《Secure Integration of Asymmetric and Symmetric Encryption Schemes》（1999）；较早同簇参照 `NS-068`《Timing Attacks on Implementations of Diffie-Hellman, RSA, DSS, and Other》（1996）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-144` · Iris recognition: an emerging biometric technology

- **发表信息**：1997；Wildes, R.P.；Proceedings of the IEEE 85(9), 1348-1363。[DOI](https://doi.org/10.1109/5.628669)；[来源页](https://doi.org/10.1109/5.628669)
- **专题归类/类型（题名启发式）**：身份与访问控制；身份识别；阅读比较簇：生物特征与身份。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：关注模板保护、呈现攻击、错误接受/拒绝率和人口/设备条件差异；区分识别准确率与身份安全。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-145`《Biometric Template Security》（2008）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：概率评测、FAR/FRR、模板保护、反欺骗测试。创新问题：在跨设备/跨人群与攻击者自适应条件下比较安全—可用性、公平性和撤销能力（研究建议，需先核对原文与前沿工作）。

#### `NS-190` · Secure spread spectrum watermarking for multimedia

- **发表信息**：1997；Cox, I.J.；Kilian, J.；Leighton, F.T.；Shamoon, T.；IEEE Transactions on Image Processing 6(12), 1673-1687。[DOI](https://doi.org/10.1109/83.650120)；[来源页](https://doi.org/10.1109/83.650120)
- **专题归类/类型（题名启发式）**：密码学与安全协议；信息隐藏/方法边界；阅读比较簇：信息隐藏/混淆与边界案例。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：区分保密、隐蔽通信、版权水印与软件保护目标；核查密码学安全定义、可检测性、攻击模型及方法是否经过现代密码分析。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-191`《Multimedia watermarking techniques》（1999）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：信号处理、密码分析、对抗评测、算法安全论证。创新问题：对经典图像加密/水印方案采用现代选择明文、统计与学习型攻击基准；若无标准安全证明，应避免称为可靠密码（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

### 1996

#### `NS-068` · Timing Attacks on Implementations of Diffie-Hellman, RSA, DSS, and Other Systems

- **发表信息**：1996；Kocher Paul C.；Lecture Notes in Computer Science Advances in Cryptology — CRYPTO ’96。[DOI](https://doi.org/10.1007/3-540-68697-5_9)；[来源页](https://doi.org/10.1007/3-540-68697-5_9)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-121`《Digital signcryption or how to achieve cost(signature & encryption) ≪ co》（1997）；较早同簇参照 `NS-037`《Optical image encryption based on input plane and Fourier plane random e》（1995）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1995

#### `NS-037` · Optical image encryption based on input plane and Fourier plane random encoding

- **发表信息**：1995；Refregier Philippe；Javidi Bahram；Optics Letters。[DOI](https://doi.org/10.1364/ol.20.000767)；[来源页](https://doi.org/10.1364/ol.20.000767)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-068`《Timing Attacks on Implementations of Diffie-Hellman, RSA, DSS, and Other》（1996）；较早同簇参照 `NS-071`《Quantum cryptography using any two nonorthogonal states》（1992）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。
- **范围警示**：边界案例：信息隐藏/混沌图像加密/软件混淆与核心密码协议不同；需审读现代威胁模型和密码分析，不能默认等同现代密码安全。

#### `ML-066` · Support-vector networks

- **发表信息**：1995；Cortes, Corinna；Vapnik, Vladimir；Machine Learning 20(3), 1995。[DOI](https://doi.org/10.1007/bf00994018)；[来源页](https://doi.org/10.1007/bf00994018)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库全文依据短注：SVM 以最大间隔与核函数构成分类器；本次未取得/复读全文，也不应将一般分类理论当作安全研究。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DM-053`《Bidirectional recurrent neural networks》（1997）；较早同簇参照 `ML-083`《ANFIS: adaptive-network-based fuzzy inference system》（1993）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

### 1993

#### `ML-083` · ANFIS: adaptive-network-based fuzzy inference system

- **发表信息**：1993；Jang, J.-S.R.；IEEE Transactions on Systems, Man, and Cybernetics 23(3)，1993。[DOI](https://doi.org/10.1109/21.256541)；[来源页](https://doi.org/10.1109/21.256541)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `ML-066`《Support-vector networks》（1995）；较早同簇参照 `DM-055`《Identification and control of dynamical systems using neural networks》（1990）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-120` · Random oracles are practical

- **发表信息**：1993；Bellare, Mihir；Rogaway, Phillip；Proceedings of the 1st ACM conference on Computer and communications security - CCS '93, 62-73。[DOI](https://doi.org/10.1145/168588.168596)；[来源页](https://doi.org/10.1145/168588.168596)
- **专题归类/类型（题名启发式）**：密码学与安全协议；协议/认证；阅读比较簇：认证与安全协议。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出参与方、消息顺序、状态与信任边界；分别检查认证、机密性、重放/中间人防护和失败路径。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-053`《SPINS: Security Protocols for Sensor Networks》（2002）；较早同簇参照 `NS-189`《Secret key agreement by public discussion from common information》（1993）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：协议状态机、威胁建模、密码学原语、形式化验证。创新问题：将协议证明与实现层重放、降级、密钥轮换测试连起来，评估部署配置变化对安全假设的影响（研究建议，需先核对原文与前沿工作）。

#### `NS-189` · Secret key agreement by public discussion from common information

- **发表信息**：1993；Maurer, U.M.；IEEE Transactions on Information Theory 39(3), 733-742。[DOI](https://doi.org/10.1109/18.256484)；[来源页](https://doi.org/10.1109/18.256484)
- **专题归类/类型（题名启发式）**：密码学与安全协议；协议/认证；阅读比较簇：认证与安全协议。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出参与方、消息顺序、状态与信任边界；分别检查认证、机密性、重放/中间人防护和失败路径。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-120`《Random oracles are practical》（1993）；较早同簇参照 `NS-073`《A logic of authentication》（1990）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：协议状态机、威胁建模、密码学原语、形式化验证。创新问题：将协议证明与实现层重放、降级、密钥轮换测试连起来，评估部署配置变化对安全假设的影响（研究建议，需先核对原文与前沿工作）。

### 1992

#### `NS-071` · Quantum cryptography using any two nonorthogonal states

- **发表信息**：1992；Bennett Charles H.；Physical Review Letters。[DOI](https://doi.org/10.1103/physrevlett.68.3121)；[来源页](https://doi.org/10.1103/physrevlett.68.3121)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-037`《Optical image encryption based on input plane and Fourier plane random e》（1995）；较早同簇参照 `NS-069`《Quantum cryptography based on Bell’s theorem》（1991）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1991

#### `NS-069` · Quantum cryptography based on Bell’s theorem

- **发表信息**：1991；Ekert Artur K.；Physical Review Letters。[DOI](https://doi.org/10.1103/physrevlett.67.661)；[来源页](https://doi.org/10.1103/physrevlett.67.661)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-071`《Quantum cryptography using any two nonorthogonal states》（1992）；较早同簇参照 `NS-188`《A Digital Signature Based on a Conventional Encryption Function》（1988）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1990

#### `NS-073` · A logic of authentication

- **发表信息**：1990；Burrows Michael；Abadi Martin；Needham Roger；ACM Transactions on Computer Systems。[DOI](https://doi.org/10.1145/77648.77649)；[来源页](https://doi.org/10.1145/77648.77649)
- **专题归类/类型（题名启发式）**：身份与访问控制；协议/认证；阅读比较簇：认证与安全协议。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：用参与方“信念”逻辑分析认证协议，并对已发表协议指出潜在细节错误及改进方向。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-189`《Secret key agreement by public discussion from common information》（1993）；较早同簇参照 `NS-043`《Protocols for secure computations》（1982）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：协议状态机、威胁建模、密码学原语、形式化验证。创新问题：将协议证明与实现层重放、降级、密钥轮换测试连起来，评估部署配置变化对安全假设的影响（研究建议，需先核对原文与前沿工作）。

#### `DM-055` · Identification and control of dynamical systems using neural networks

- **发表信息**：1990；Narendra K.S.；Parthasarathy K.；IEEE Transactions on Neural Networks。[DOI](https://doi.org/10.1109/72.80202)；[来源页](https://doi.org/10.1109/72.80202)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：仅主库书目/短注；原文未在本次分析中复读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：题名是通用 AI、网络、数据或系统方法；先从原文确认是否存在明确安全任务、威胁模型和安全评测。专题分类本身不能证明安全应用。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `ML-083`《ANFIS: adaptive-network-based fuzzy inference system》（1993）；较早同簇参照 `ML-068`《Neural networks and physical systems with emergent collective computatio》（1982）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

### 1988

#### `NS-188` · A Digital Signature Based on a Conventional Encryption Function

- **发表信息**：1988；Merkle, Ralph C.；Lecture Notes in Computer Science, 369-378。[DOI](https://doi.org/10.1007/3-540-48184-2_32)；[来源页](https://doi.org/10.1007/3-540-48184-2_32)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-069`《Quantum cryptography based on Bell’s theorem》（1991）；较早同簇参照 `NS-072`《A Digital Signature Scheme Secure Against Adaptive Chosen-Message Attack》（1988）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `NS-072` · A Digital Signature Scheme Secure Against Adaptive Chosen-Message Attacks

- **发表信息**：1988；Goldwasser Shafi；Micali Silvio；Rivest Ronald L.；SIAM Journal on Computing。[DOI](https://doi.org/10.1137/0217017)；[来源页](https://doi.org/10.1137/0217017)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：提出基于因数分解的签名安全方案，目标涉及自适应选择消息安全；需核对具体模型和假设。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-188`《A Digital Signature Based on a Conventional Encryption Function》（1988）；较早同簇参照 `NS-119`《Elliptic curve cryptosystems》（1987）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1987

#### `NS-075` · An Intrusion-Detection Model

- **发表信息**：1987；Denning, D.E.；IEEE Transactions on Software Engineering SE-13(2), 222-232。[DOI](https://doi.org/10.1109/tse.1987.232894)；[来源页](https://doi.org/10.1109/tse.1987.232894)
- **专题归类/类型（题名启发式）**：入侵检测与恶意软件；入侵检测；阅读比较簇：入侵检测与数据集。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照数据集采集环境、标签生成、攻击覆盖、类别不平衡及训练测试切分；比较特征、基线和误报率，勿将旧基准准确率外推到真实网络。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-056`《Anomaly-based network intrusion detection: Techniques, systems and chall》（2009）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：网络协议/流量分析、特征工程、分类/异常检测、数据治理。创新问题：做跨数据集、跨时间、跨组织泛化评测并审计重复/污染；把检测收益与告警成本、延迟和攻击者适应纳入评价（研究建议，需先核对原文与前沿工作）。

#### `NS-119` · Elliptic curve cryptosystems

- **发表信息**：1987；Koblitz, Neal；Mathematics of Computation 48(177), 203-209。[DOI](https://doi.org/10.1090/s0025-5718-1987-0866109-5)；[来源页](https://doi.org/10.1090/s0025-5718-1987-0866109-5)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：研究椭圆曲线群中有限域公钥系统的类比及离散对数困难性，阅读时需核对曲线条件。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-072`《A Digital Signature Scheme Secure Against Adaptive Chosen-Message Attack》（1988）；较早同簇参照 `NS-007`《A public key cryptosystem and a signature scheme based on discrete logar》（1985）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1985

#### `NS-007` · A public key cryptosystem and a signature scheme based on discrete logarithms

- **发表信息**：1985；Elgamal T.；IEEE Transactions on Information Theory。[DOI](https://doi.org/10.1109/tit.1985.1057074)；[来源页](https://doi.org/10.1109/tit.1985.1057074)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-119`《Elliptic curve cryptosystems》（1987）；较早同簇参照 `NS-038`《Probabilistic encryption》（1984）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1984

#### `NS-038` · Probabilistic encryption

- **发表信息**：1984；Goldwasser Shafi；Micali Silvio；Journal of Computer and System Sciences。[DOI](https://doi.org/10.1016/0022-0000(84)90070-9)；[来源页](https://doi.org/10.1016/0022-0000(84)90070-9)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-007`《A public key cryptosystem and a signature scheme based on discrete logar》（1985）；较早同簇参照 `NS-008`《On the security of public key protocols》（1983）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1983

#### `NS-008` · On the security of public key protocols

- **发表信息**：1983；Dolev D.；Yao A.；IEEE Transactions on Information Theory。[DOI](https://doi.org/10.1109/tit.1983.1056650)；[来源页](https://doi.org/10.1109/tit.1983.1056650)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-038`《Probabilistic encryption》（1984）；较早同簇参照 `NS-001`《A method for obtaining digital signatures and public-key cryptosystems》（1978）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1982

#### `ML-068` · Neural networks and physical systems with emergent collective computational abilities.

- **发表信息**：1982；Hopfield, J J；Proceedings of the National Academy of Sciences 79(8)，1982。[DOI](https://doi.org/10.1073/pnas.79.8.2554)；[来源页](https://doi.org/10.1073/pnas.79.8.2554)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库摘要依据（本分析未复读原文）。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库摘要短注介绍对称能量型神经网络及集体计算/联想记忆性质；不能据此归为网络安全论文。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `DM-055`《Identification and control of dynamical systems using neural networks》（1990）；较早同簇参照 `DC-013`《Time, clocks, and the ordering of events in a distributed system》（1978）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-043` · Protocols for secure computations

- **发表信息**：1982；Yao Andrew C.；23rd Annual Symposium on Foundations of Computer Science (sfcs 1982)。[DOI](https://doi.org/10.1109/sfcs.1982.38)；[来源页](https://doi.org/10.1109/sfcs.1982.38)
- **专题归类/类型（题名启发式）**：网络与系统安全；协议/认证；阅读比较簇：认证与安全协议。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：画出参与方、消息顺序、状态与信任边界；分别检查认证、机密性、重放/中间人防护和失败路径。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-073`《A logic of authentication》（1990）；较早同簇参照 `NS-031`《Password authentication with insecure communication》（1981）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：协议状态机、威胁建模、密码学原语、形式化验证。创新问题：将协议证明与实现层重放、降级、密钥轮换测试连起来，评估部署配置变化对安全假设的影响（研究建议，需先核对原文与前沿工作）。

### 1981

#### `NS-031` · Password authentication with insecure communication

- **发表信息**：1981；Lamport, Leslie；Communications of the ACM。[DOI](https://doi.org/10.1145/358790.358797)；[来源页](https://doi.org/10.1145/358790.358797)
- **专题归类/类型（题名启发式）**：身份与访问控制；协议/认证；阅读比较簇：认证与安全协议。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：设计在系统数据泄露及通信被读取、篡改或窃听情况下仍需分析的口令认证方案，安全性假设依赖单向函数。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-043`《Protocols for secure computations》（1982）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：协议状态机、威胁建模、密码学原语、形式化验证。创新问题：将协议证明与实现层重放、降级、密钥轮换测试连起来，评估部署配置变化对安全假设的影响（研究建议，需先核对原文与前沿工作）。

### 1979

#### `NS-118` · How to share a secret

- **发表信息**：1979；Shamir, Adi；Communications of the ACM 22(11), 612-613。[DOI](https://doi.org/10.1145/359168.359176)；[来源页](https://doi.org/10.1145/359168.359176)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：密码构造与协议。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：门限秘密共享中任意 k 份可重构秘密、少于 k 份不泄露信息，连接到容错密钥管理。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-067`《Differential Power Analysis》（1999）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：密码学基本概念、威胁模型、效率分析。创新问题：在统一安全定义下对照证明假设、参数与实现成本（研究建议，需先核对原文与前沿工作）。

### 1978

#### `NS-001` · A method for obtaining digital signatures and public-key cryptosystems

- **发表信息**：1978；Rivest R. L.；Shamir A.；Adleman L.；Communications of the ACM。[DOI](https://doi.org/10.1145/359340.359342)；[来源页](https://doi.org/10.1145/359340.359342)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：介绍公钥密码体制，并讨论公开验证的数字签名思路；阅读时注意其安全依赖与现代安全定义之间的差别。 可据本地摘要学习，但未读全文。 该条专题短注为通用模板，不作为内容证据。
- **比较位置**：较新同簇参照 `NS-008`《On the security of public key protocols》（1983）；较早同簇参照 `NS-117`《Using encryption for authentication in large networks of computers》（1978）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

#### `DC-013` · Time, clocks, and the ordering of events in a distributed system

- **发表信息**：1978；Lamport, Leslie；Communications of the ACM 21(7), 1978。[DOI](https://doi.org/10.1145/359545.359563)；[来源页](https://doi.org/10.1145/359545.359563)
- **专题归类/类型（题名启发式）**：网络与系统安全；范围待核；阅读比较簇：范围待核/交叉方法。
- **证据**：主库记录注明全文依据；本次未重新取得或审读全文，只能将主库短注作阅读线索。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：主库全文依据短注：Lamport 的 happens-before 偏序与逻辑时钟用于分布式事件排序；本次未复读全文，属分布式系统基础。 这是主库已有短注/摘要依据，不是本次全文复核。 该短注为通用模板，不作内容证据。
- **比较位置**：较新同簇参照 `ML-068`《Neural networks and physical systems with emergent collective computatio》（1982）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：不计入安全技能证据：先确认该文是否有实际安全任务或威胁模型。创新问题：若原文没有明确安全问题，应从安全课程证据中剔除；若有，记录安全任务、威胁模型和独立评测（研究建议，需先核对原文与前沿工作）。
- **范围警示**：主库交叉记录的题名指向通用 AI/数据科学/系统方法，当前书目不足以证明有安全任务；不计入安全技能证据，需从原文核查安全应用。

#### `NS-117` · Using encryption for authentication in large networks of computers

- **发表信息**：1978；Needham, Roger M.；Schroeder, Michael D.；Communications of the ACM 21(12), 993-999。[DOI](https://doi.org/10.1145/359657.359659)；[来源页](https://doi.org/10.1145/359657.359659)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：本地 Crossref 含摘要；全文未读。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：摘要支持：讨论基于加密的认证通信协议，涉及连接、邮件、签名及文档完整性用途。 可据本地摘要学习，但未读全文。
- **比较位置**：较新同簇参照 `NS-001`《A method for obtaining digital signatures and public-key cryptosystems》（1978）；较早同簇参照 `NS-002`《New directions in cryptography》（1976）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1976

#### `NS-002` · New directions in cryptography

- **发表信息**：1976；Diffie W.；Hellman M.；IEEE Transactions on Information Theory。[DOI](https://doi.org/10.1109/tit.1976.1055638)；[来源页](https://doi.org/10.1109/tit.1976.1055638)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：公钥密码与数字签名。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：逐项核对正确性、安全定义、对手能力、计算困难假设及参数；比较功能相同而安全证明/效率不同的构造。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：较新同簇参照 `NS-117`《Using encryption for authentication in large networks of computers》（1978）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：数论/代数、概率、归约证明、密钥/证书管理。创新问题：把理论安全与侧信道、错误处理、密钥生命周期的实现安全结合，在明确威胁模型下做形式化与实测对照（研究建议，需先核对原文与前沿工作）。

### 1890

#### `NS-044` · The Right to Privacy

- **发表信息**：1890；Warren Samuel D.；Brandeis Louis D.；Harvard Law Review。[DOI](https://doi.org/10.2307/1321160)；[来源页](https://doi.org/10.2307/1321160)
- **专题归类/类型（题名启发式）**：隐私保护与安全数据分析；隐私背景/边界；阅读比较簇：隐私社会/法律背景。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：此类论文可提供隐私概念、用户/治理背景，不等同于密码机制或系统安全证据；阅读时区分规范论证、行为研究与技术保证。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。 当前短注是通用模板。
- **比较位置**：本专题未找到题名足够接近的同簇相邻作品；可与同领域综述/基准论文对照，但需读全文后再评价。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：隐私治理、研究设计辨读、概念边界。创新问题：把治理或用户行为发现转化为可测的技术需求，但需独立验证技术控制与实际隐私风险（研究建议，需先核对原文与前沿工作）。
- **范围警示**：历史/法学背景：1890 年隐私权论述；可作观念史背景，不作现代安全工程方法证据。

### 年份未标注

#### `NS-186` · Broadcast Encryption

- **发表信息**：未标年份；Fiat, Amos；Naor, Moni；Lecture Notes in Computer Science, 480-491。[DOI](https://doi.org/10.1007/3-540-48329-2_40)；[来源页](https://doi.org/10.1007/3-540-48329-2_40)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-011`《Identity-Based Encryption from the Weil Pairing》（2001）；较早同簇参照 `NS-185`《Multi-authority Attribute Based Encryption》（年份未标注）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。
- **范围警示**：出版年份缺失：本地 Crossref issued 字段也未给年份，故置于年份未标注末尾；不据创建/索引时间猜测出版年。

#### `NS-185` · Multi-authority Attribute Based Encryption

- **发表信息**：未标年份；Chase, Melissa；Lecture Notes in Computer Science, 515-534。[DOI](https://doi.org/10.1007/978-3-540-70936-7_28)；[来源页](https://doi.org/10.1007/978-3-540-70936-7_28)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-186`《Broadcast Encryption》（年份未标注）；较早同簇参照 `NS-187`《Predicate Encryption Supporting Disjunctions, Polynomial Equations, and 》（年份未标注）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。
- **范围警示**：出版年份缺失：本地 Crossref issued 字段也未给年份，故置于年份未标注末尾；不据创建/索引时间猜测出版年。

#### `NS-187` · Predicate Encryption Supporting Disjunctions, Polynomial Equations, and Inner Products

- **发表信息**：未标年份；Katz, Jonathan；Sahai, Amit；Waters, Brent；Lecture Notes in Computer Science, 146-162。[DOI](https://doi.org/10.1007/978-3-540-78967-3_9)；[来源页](https://doi.org/10.1007/978-3-540-78967-3_9)
- **专题归类/类型（题名启发式）**：密码学与安全协议；密码构造；阅读比较簇：属性/身份/函数加密。
- **证据**：仅 DOI/书目元数据；以下为题名引导问题，不是论文结论。 `research_role` 仅为项目标签，不是论文内容证明。
- **关键学习点**：题名/书目引导问题（非论文结论）：对照访问策略、密文/密钥结构、撤销与授权表达能力；重点追踪安全模型及证明所依赖的假设。 需对照原文核实。当前本地没有摘要/全文；不要仅依据专题 `note_zh` 推断方法或效果。
- **比较位置**：较新同簇参照 `NS-185`《Multi-authority Attribute Based Encryption》（年份未标注）。比较依据是同簇题名与出版时间，不是未经复核的效果排名。
- **技能与创新切口**：离散数学、双线性映射/格基础、访问策略建模、证明阅读。创新问题：在动态用户撤销、策略更新和多管理域下比较密钥更新成本、策略隐私与可证明安全（研究建议，需先核对原文与前沿工作）。
- **范围警示**：出版年份缺失：本地 Crossref issued 字段也未给年份，故置于年份未标注末尾；不据创建/索引时间猜测出版年。

## 范围与数据质量警示

- 专题状态为 verified-partial。当前分类来自人工整理的 security_domain，不是经同行评审确认的安全学科分类；本报告保留全部 254 条以便审计，但不把范围可疑记录纳入核心技能结论。
- 已知边界/范围项：NS-003 为管理学组织学习论文；NS-044 是 1890 年隐私权法学背景；DM-038 的 5G 综述题名未显示安全内容。信息隐藏、混沌图像加密、水印、隐写、代码混淆等作品（例如 NS-037、NS-040、NS-129、NS-135、NS-190–193、NS-195、NS-198、NS-203）可能属于相邻安全主题，但不能仅凭 encryption/security 词样认定其满足现代密码学安全标准。
- 通用主库交叉记录警示（标题/书目未显示安全任务）：`AP-013`、`AP-017`、`DB-007`、`DC-006`、`DC-013`、`DC-018`、`DC-020`、`DM-003`、`DM-009`、`DM-017`、`DM-020`、`DM-025`、`DM-026`、`DM-027`、`DM-028`、`DM-029`、`DM-030`、`DM-032`、`DM-034`、`DM-037`、`DM-039`、`DM-040`、`DM-041`、`DM-045`、`DM-046`、`DM-047`、`DM-048`、`DM-049`、`DM-050`、`DM-053`、`DM-055`、`ML-012`、`ML-022`、`ML-042`、`ML-055`、`ML-057`、`ML-066`、`ML-068`、`ML-074`、`ML-075`、`ML-081`、`ML-083`、`SP-008`、`VA-010`。这些仍列在 254 条目录中用于审计，但不作为网络安全技能或创新证据，除非原文证实安全应用。
- 相邻主题：ML-026/ML-027 是广义联邦学习综述；联邦/隐私数据分布不自动代表安全学习。DM-004/DM-016 是通用异常检测背景，不能代表安全数据集效果。
- 同题异 DOI 复核点：NS-011 与 NS-123 题名相同、出版年份/出版载体不同，可能是会议与期刊版本，也可能是重复元数据；需看原文版本关系，不把它们当作两个独立的新创新。
- 三条记录（NS-185–NS-187）出版年份为空，本地 Crossref issued 也无年；排序置末尾，不用索引/创建时间替代出版年。
- 本地 `evidence_level` 仅有 L1/L2（L1 250、L2 4），项目未定义等级含义；不能将等级解释为同行评审强弱。
- 本报告的技能矩阵是文献阅读/研究训练建议；没有对求职市场作岗位统计，也不构成个人资质认证清单。

## 本地来源与复现

全集来源：`data/cybersecurity-papers.json`；证据索引：`.research/cybersecurity_manifest.json`、`.research/raw/crossref_doi_*.json`；主库交叉记录：`data/papers.json`。本报告不将 `.research/raw/` 打入 ZIP。生成逻辑：`scripts/build_cybersecurity_analysis.py`。
