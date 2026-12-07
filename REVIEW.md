# 验收记录（REVIEW）

更新日期：2026-11-27。**当前交付：主库 1000 篇 / 重点 22 / 8 个方向全部达标；覆盖门槛为每方向近年论文 ≥50% 且 ≥15 篇。** 以下 304、571 等数量均为各阶段历史快照；最终交付和当前验证见本文件末尾“扩容至 1000 篇与八方向达标验收”。旧 +300/660 目标已退役。浏览器环境为 ZCode IAB；真实鼠标点击事件在该后端会超时，验收结合 DOM 状态、fill/selectOption、命令行与静态检查；未完成的浏览器步骤不标 PASS。

## 阶段检查点

- V1 原通过文件快照：`.research/checkpoints/V1/`（页面、样式/脚本、data、当时 pdfs）。
- V1.1/V2 集成前保存数据及页面基线；项目无 Git，因此用 `.research/rollback_drill/` 的隔离副本演练恢复，不删除或改写项目外文件。
- 最终 ZIP 白名单为 13 个文件；Python `zipfile.testzip()` 完整性 OK；解压至 `.research/zip_check_final/` 后检查 index/css/js、三个 JSON、TOPIC_COMPARISON.md、PDF 相对路径、304 篇/4 张深读/3 方法/99 CSV/BibTeX 全 PASS；确认错配医疗 PDF 不在 ZIP。

## V1 增量复核与修复

| 检查/修复 | 结果 |
| --- | --- |
| V1 收录数量、方向、语言、精选 | PASS：304 篇、8 方向、英文 89/中文 10、精选 22、0 DOI 重复 |
| CSV/BibTeX 由主数据重建 | PASS：`scripts/export_data.py` 输出 99；ID/行数自动检查通过 |
| AP-006 医疗 PDF 对照 | **缺陷确认并修复**：`10.1186/2047-2501-2-3` 的书目与旧 PDF 内容不符；本地 PDF 实际为 “Metta, a metasearch engine for biomedical literature retrieval”。错误 PDF 移至 `.research/dl_hold/mislabeled_metta_not_healthcare_review.pdf`；AP-006 恢复正确 DOI、作者与 HISS 2:3 期次，改为摘要依据，撤销本地全文与许可说法。 |
| V1 可再分发 PDF | seaborn/JOSS 1 篇；其他深读全文不随包。 |
| 调用账本 | 实际发现 49/48（超 1），核验/下载 160/160；3 次增量 Exa 查询在送出标志前执行，返回后补记，偏差已在 SEARCH_REPORT.md/调用账本披露；停止所有外部请求。 |

## V1.1 深读卡

4 篇：DB-003 Lakehouse、SP-007 Kafka、DC-007 ZooKeeper、VA-001 seaborn。每卡有研究问题、方法流程、数据/任务、基线、指标/实验设置、作者报告结果、页码/图表证据、局限、术语、最小复现方案、代码/数据/许可/硬件状态，并区分论文结果、拟复现和本地实测。

- Lakehouse：CIDR 全文 8 页；PDF 第 5 页 Figure 3 与 Performance Results 段，记录 scale factor 30,000、TPC-DS 99 查询、匿名 DW1-DW4、960 vCPU、SSD warm-cache 与 cold-cache 脚注。
- Kafka：Microsoft Research 官方 PDF 7 页；第 5 页 Producer Test/Figure 4，第 6 页 Consumer Test/Figure 5。注明无 producer ack、消费者数据适合内存、单 broker 测试与功能不等价限制。旧缓存文件为 HTML 错误响应，已隔离。
- ZooKeeper：USENIX 全文 14 页；第 10 页 Figure 5/Table 1，第 11 页 Figures 6-8，第 12 页 Tables 2-3。
- seaborn：JOSS 全文 4 页；许可/版本 PDF 第 1 页，数据示例与 Figure 1 在第 2 页。明确论文没有受控性能 benchmark。
- 全文实际存于 `.research/dl_hold/` 供本地深读，不随包再分发；seaborn CC BY 4.0 PDF 是唯一随包全文。

数据验收命令与结果：`data/deep-reads.json` 可解析，4 条记录的 `paper_id` 均属于主库；页码定位字段存在；没有本地运行大型实验。**PASS（内容结构及主库回链）**。

## V2 专题

- 三主题：岗位文本/技能提取、人才与岗位多特征匹配、推荐排序评估。
- 方法矩阵：关键词/词项、向量相似度、多特征融合；排序指标与分类指标分开，限定相同候选池/标签/切分/定义才可比数值。
- 引用 ID：DM-005、AP-005、AP-007、AP-011、DE-003、DE-010；自动检查均存在于主库。
- 提供 3 个本科候选题、合成数据设计与起步建议。真实招聘数据及标签许可未核验，未声称招聘模型真实效果。

数据验收：`data/career-topic.json` 可解析；每个方法行含支持论文、数据/标签、基线、适用指标、实现成本、局限；选题 3 条且字段齐全；**PASS（结构/引用/比较口径）**。

## 页面与导出检查

已完成静态检查：三 JSON 解析、4 张深读/专题引用 ID、99 行 CSV、99 条 BibTeX、1 个包内 PDF、JS 语法、AP-006 正确 DOI/摘要依据均 PASS。浏览器在桌面 1280×800 与移动 390×844 实测：

- 首页统计 99；papers/deep/topic 三 JSON 均加载，无错误提示。
- 4 张深读卡全部渲染、全部展开成功；逐卡存在 PDF 页码、回主库记录 ID，无 `[object Object]`。
- Lakehouse 卡展示 PDF 第 5 页 Figure 3、最小复现方案及代码/数据/许可缺项。
- 专题显示 3 行方法矩阵和 3 个候选题。点击 DE-010 引用后，搜索框填入论文题名，主库返回 1 篇且题名正确。
- 移动端 documentElement.scrollWidth=375、viewport=390，无页面级横向溢出；深读卡和选题卡单列。专题宽表在内部容器横向滚动，为预期行为。
- AP-006 精选推荐语明确仅依据书目/摘要，全文未收录。

终端实测：`node --check js/app.js` PASS；`build_data.py` 304 篇/22 精选/0 重复；`export_data.py` 99；断言验证 CSV/BibTeX=99、deep=4、topic refs 全有效、pdfs=1、AP-006 DOI=10.1186/2047-2501-2-3，PASS。HTTP index、3 JSON、TOPIC_COMPARISON.md、seaborn PDF 均 200。

## 数学方向补充（2026-11-23）

- 新增 `data/math-supplement.json` 与主页数学区；六类工具视角覆盖统计/概率、优化、数值方法、图论、信息论缺口和交叉模型。
- 38 次组内引用按稳定 ID 去重为 32 篇已核验主库论文；所有 ID 均存在。专题重复引用跨数学工具和 AI/数据挖掘领域，页面明确不增加主库数。
- 数学候选原有 9 条缓存中，3 条（时序 Transformer、表格深度学习、联邦学习）与 AI 缓存按 DOI/规范化题名去重后移除；其余 6 条独有线索待核验。
- 数学候选缓存 6 条均显示“待核验”，已按 DOI/规范化题名与 AI 候选去重；不包含主库已入库 DOI，不生成链接，不进入 304 篇统计/CSV/BibTeX。
- 数学专题内存在重复分类，正确口径是 38 次组内引用、32 篇唯一主库记录；候选 6 条；README/页面说明不得将交叉专题引用相加解释为新论文数。
- 浏览器：本地页加载统计 99；数学组 6、分组引用 38（唯一 ID 32）、候选缓存 6，信息论空组明确显示“0 篇已核验”与覆盖说明；主库 ID 链接由共享 renderer 按主库标题筛选（本轮 DOM 可见且主库 IDs 已全量断言）。移动视口未出现横向溢出。核心路由与三专题 JSON HTTP 200；JS 语法 PASS。
- 容错：数学数据 fetch 有独立 catch 并只渲染 math 区错误，代码路径与 AI 区相同；本轮未通过删改项目文件模拟 404，以免破坏实际静态根目录。主库及其它专题逻辑不依赖数学 JSON。





- **真实回滚：未发生。** V1 PDF 错配通过隔离错误文件并纠正书目/依据修复，非退回旧版本；原错误 PDF、旧缓存与调用日志保留在 `.research/`。
- **隔离恢复演练：PASS。** 将已通过文件复制到 `.research/rollback_drill/source/`，再恢复至 `restored/` 副本，仅对副本做检查。实际命令包括复制 `index/css/js/data/docs` 后执行 Python 断言。结果：`PASS isolated restore drill: 99 V1 papers, 4 deep reads, topic links, app routes, CSV/BibTeX counts`。项目正式文件未被覆盖，演练目录不进入 ZIP。

## 修复轮次与缺口

- 第 1 轮：纠正医疗 PDF 内容错配，隔离文件、修复 AP-006 DOI/卷期/摘要依据与推荐语；复验通过。
- 第 2 轮：修正深读 JSON 对象显示 `[object Object]`，改为键值文本；摘要依据改为“仅摘要”；4 卡展开复验通过。
- 外部预算 49/48（3 条 Exa 查询事后补记，偏差详见 SEARCH_REPORT.md），核验 160/160；后续无联网请求。真实招聘数据/标签、招聘场景实证、相关模型 artifact 版本许可仍未核验；V2 明确使用合成数据且不能外推现实效果。

## AI 页面集成（2026-11-23）

- 新增 `data/ai-supplement.json` 与主页 `#ai-supplement` 区。主库已核验论文按 5 个主题分组，以稳定 ID 动态读取 `data/papers.json`；新增 DM-001、DE-002、ML-063、DM-009/010/011 等此前补充报告漏列的已核验相关条目。
- 缓存候选总数标 49，页面显示 9 个代表候选；每条有“待核验”徽标，DOI 仅作为缓存原值纯文本，无链接、无主库 ID，绝不进入 304 篇主库统计/筛选/CSV/BibTeX。
- AI JSON 单独可选加载，错误仅在 AI 区显示不可用，不影响主库、深读或职业专题加载。
- 静态断言：28 个已核验 ID 唯一且全部属于主库；9 个候选均无 ID/URL 字段；主库仍 99/22，PASS。
- 浏览器实测：AI 区渲染 5 组/28 已核验/9 待核验；候选均有徽标且无链接；总数仍 99。点击 ML-066 回链后主库筛选为 “Support-vector networks”，结果 1 篇。390px 移动视口无页面级横向溢出；AI 卡片列表已调整为单列。HTTP `data/ai-supplement.json` 200，`node --check js/app.js` PASS。
- 预算未变化：没有新增联网调用；待核验候选保持待核验状态。
- 页面层级/二阶影响：5 个已核验主题默认折叠，只显示主题与数量；候选列表也默认折叠，但风险警告和总量说明常显。这样减少 28 条 AI 卡片对原论文库主流程的挤占，代价是完整浏览需额外展开。
- 数据/用户行为影响：AI 条目不复制主库书目字段、不进入论文数/筛选器/CSV/BibTeX；回链按主库标题筛选并清空其它筛选，避免链接命中后被当前条件隐藏。候选使用纯文本缓存 DOI，不创建外链，降低误把未核实元数据当可信来源的风险。
- 当前视口读数：390px 下页面无横向溢出，AI 列表已单列；待核验候选卡为虚线边框并带状态徽标。
- IAB 点击限制：本次尝试展开主题时真实 locator 点击超时，DOM 快照随后也有一次无载荷；因此“本次已确认点击展开”不标 PASS。此前 AI 回链点击 ML-066 的程序化页面事件测试成功，静态组计数与链接 join 均通过；仍建议普通浏览器人工确认折叠控件点击体验。
- 可选加载降级：AI JSON 的 fetch/catch 独立于核心 `Promise.all`，代码检查确认附加数据失败只显示 AI 区错误提示，不会走全站 `fail`。


## AI 页面修复与最终包检查

- AI 区最初的窄屏卡片保持两列导致文本拥挤；第 1 轮修复在 640px 以下设为单列，复验无横向溢出。
- 最终 ZIP 白名单为 15 项；ZIP 完整性、AI JSON 路由、主库/AI 数据 ID 关系、相对资源路径与候选未进入主库断言均 PASS。SHA-256 记录在 `.research/state.json` 与 `dist` ZIP 对应状态。



## 200 篇扩容验收（2026-11-23）

- **结果**：99 → **304 篇**（+72），重点仍 22 篇，8 方向；距 500 差 196。按指令标为**部分完成**：发现预算 212/220 已耗尽，不再发起新发现检索，也未用未核验缓存补数。
- **证据链**：82 个 DOI 逐条 Crossref 核验（全部 `status=ok`、题名匹配、元数据完整），原始响应 82 个文件存于 `.research/raw/expansion_crossref_*.json`；72 条入库记录逐条回指证据文件（缺失 0）。10 条核验成功但未入库，原因见 SEARCH_REPORT 第 3 节。首轮误排的 12 篇方法论文（PINN/DeepONet 系列、E(3)-GNN、HRNet、SimSiam、UNETR、自动驾驶 DRL、ANFIS、Haralick 纹理、MASS）复核后补入。
- **稳定 ID**：扩容使早期按“方向+年份+题名”重排的方案暴露缺陷；本轮改为**追加式注册表** `.research/id_registry.json`。既有 171 条 ID 固定，新增为 ML-073…ML-083、DM-024，后续扩容不再变动既有 ID。专题、深读、职业专题的稳定 ID 引用已全部复核有效。
- **数据检查（PASS）**：171 条 JSON/CSV/BibTeX 一致；171 个唯一 ID；146 个唯一 DOI 且格式合法；0 重复；8 方向；精选 22（在 15–25 内）；核心字段（题名/作者/年份/场所/中文解读/核验日期）无缺；仅 1 个许可 PDF；`data/*.json` 全部可解析；AI 14 组 89 引用、数学 6 组 58 引用（去重 51）、深读 4 卡、职业专题 6 引用的 ID 均存在。
- **本轮修复**：删除 `js/app.js` 中重复的 4 个渲染函数声明（后定义覆盖前定义，删除死代码）；`AP-005` 题名 `&amp;` 实体解码；旧 `verified_via` 原始标签 `crossref` 归一为中文说明；`TODAY` 更新为 2026-11-23。
- **浏览器复测（本地 1280×800 + 390 宽 iframe 渲染）**：首页统计 171/22/8/2；AI 区 14 组、待核验 AI 缓存估算 10 条，页面展示 1 条代表项且带徽标；数学区 6 组（统计 14、优化 9、数值 9、图论 11、信息论 1、交叉 14）；深读 4 卡；搜索 “YOLO” 得 3 篇且题名匹配；方向=数据挖掘 得 24 篇；空状态提示正常；点击 AI 组内 ML-052 回链后搜索框填入题名、主库返回 1 篇。390 宽下 `scrollWidth=375 < innerWidth=390`，AI 卡片单列，无页面级横向溢出。真实鼠标点击在该 IAB 后端仍不稳定，交互验证使用 fill/selectOption 与页面内合成 click，并已注明。
- **隔离恢复演练（PASS）**：将当前站点与数据复制到 `.research/rollback_drill/restored_171/`，断言 304 篇、14/6 专题组、4 深读、CSV/BibTeX 171、引用 ID 全部有效；项目正式文件未被覆盖，演练目录不进入 ZIP。
- **预算**：发现 212/220（用尽）、核验/下载 427/1200（余 78）、Exa 32/24（超 8，历史记账差异，全部计入、无重发）。无新增付费服务、无绕过访问控制。


## 最终扩容包复验（2026-11-24）

- ZIP 白名单 16 项：入口、CSS/JS、论文 JSON/CSV/BibTeX、4 张深读数据、职业/AI/数学专题数据、许可允许的 seaborn PDF 与 5 份说明文档；不含 `.research/`、`.git/`、原始搜索响应、缓存或旧归档。
- `zipfile.testzip()` PASS；解压到 `.research/zip_check_expansion_171/` 后复核 304 篇、CSV 171 行数据、BibTeX 171 项、AI/数学/深读/职业引用全有效、PDF magic/header 正确；通过。
- 最终包：`dist/data-science-paper-library.zip`，白名单 16 entries；最终文件大小与 SHA-256 记录于项目外包的 `.research/state.json`。
- **目标状态仍为部分完成**：171/200，差 29 篇；不是 200 篇达标版本。


## 打开仍显示旧数量的缓存问题（2026-11-23）

用户报告浏览器打开页面仍显示 99。排查确认服务器直接读取 `data/papers.json` 已为 171，但浏览器先前缓存了同 URL 的旧 JSON。已在 `js/app.js` 为论文、深读、职业专题、AI 与数学本地 JSON 请求统一设置 `cache: "no-store"`，并在 `index.html` 更新日期及目标状态提示。IAB 使用新查询参数重新打开后实测：首页 **171**、结果数“共 304 篇”、AI 分组 14，修复通过。


## 数学建模与 500 篇扩容阶段（2026-11-24）

- 数学建模独立专题 `data/math-modeling-papers.json`：86 篇唯一已核验记录，51 篇主库重叠、35 篇专题独有；达到 80 篇最低目标，未达到 200 篇上限，部分完成。专题有 6 个方法分组，使用独立 `MM` 语义数据对象，主库重叠项回链主库稳定 ID。
- 主库由 171 增至 **304 篇**，新增 133 条，2 条按 DOI/题名作者去重排除；CSV/BibTeX 由主库重建，稳定 ID 继续由 `.research/id_registry.json` 追加分配，未重排既有 171 条。
- 本轮发现累计 212/220、核验/下载 427/1200；Exa 历史 32/24，未新增 Exa。发现失败、429、TLS 失败和重复终态均保留在账本。
- 新增 `#math-modeling` 首页重点窗口：独立于 `#math-supplement` 数学工具交叉视图，位于重点论文之后、普通论文库之前；数据请求使用 `cache: "no-store"`，专题失败不影响主库。
- 当前主库距离 500 尚差 196，数学建模专题距离 200 上限尚差 114；两项均如实标注为部分完成，不用未核验缓存凑数。


## 历史：最终研究轮次验收（2026-11-24，已打包，见后续章节）

- 主库：`data/papers.json` 304 篇，8 方向，重点 22；CSV/BibTeX 304；稳定 ID 追加式注册表保持既有 ID。
- 数学建模独立专题：`data/math-modeling-papers.json` 86 篇唯一已核验记录；主库重叠 51、专题独有 35；目标范围 80–200，达到最低目标，未达 200 上限。
- 预算：发现 212/220，核验/下载 427/1200，Exa 32/24（历史超额，未新增 Exa）。
- 网页：独立 `#math-modeling` 窗口位于重点论文后、论文库前；专题独立加载、主库回链与专题独有 DOI 入口分开；`node --check js/app.js` PASS。
- 当前主库目标 500，实际 304，差 196；数学建模目标上限 200，实际 86，差 114；均按指令标为部分完成，不用未核验候选补数。


## 历史：数学建模/500 扩容最终包（2026-11-24）

- ZIP 白名单 17 项，新增 `data/math-modeling-papers.json`；不含 `.research/`、原始响应、缓存、旧 ZIP 或 `.git/`。
- 解压复验通过：主库 304、CSV/BibTeX 304、数学建模专题 86、数学专题与深读/AI/职业主库引用有效、专题独有记录有 DOI/证据路径。
- IAB 验收：首页主库显示 304；数学建模窗口显示 6 组、86 张专题卡；主库重叠论文回链搜索 1 条；空状态正常。移动 iframe 中数学建模卡片存在 86 张；职业专题宽表保留内部横向滚动，不视为页面级溢出。
- 最终 ZIP：17 entries，375,484 bytes；SHA-256 `446bb6f9cc014a7380258b8f7f05084d464a40a48331f0467bf0a6d218a56b02`。
- 目标状态：主库 304/500，差 196；数学建模 86/80–200，达到最低目标但差最高目标 114；均为部分完成。


## 二阶/三阶影响修复轮次（2026-11-24）

- **口径修复**：当前状态字段统一为发现 212/220、核验 427/1200；主库 304；数学建模 86（重叠 51、独有 35）。历史 72/320 只保留在历史轮次说明。
- **身份修复**：新增 `.research/canonical_identity_index.json`，339 个跨库 canonical identity；同一 DOI 不重复映射多个主库 ID，MM ID 只用于专题独有记录。
- **可复现修复**：新增 `scripts/build_math_modeling.py` 和 `scripts/validate_topic.py`；数学建模 manifest、证据等级、模型角色、问题域、来源证据字段已校验。
- **用户行为修复**：数学建模卡片显示“主库重叠”或“专题独有·未纳入主库”，摘要显示集合关系；分组展开时才生成 86 张卡，减少初始 DOM 压力。
- **移动端修复**：宽表限定在内部 `.table-wrap` 滚动，专题和主库卡片使用 `min-width:0`/`overflow-wrap:anywhere`；职业专题宽表的内部滚动保留为预期行为。
- **最终包**：17 entries，375,959 bytes；SHA-256 `d20b35b1909e0f8b524c09419e0bd621baff9dc173dc79303dea9cb724e147d4`；解压、JSON、CSV/BibTeX、跨库引用和专题证据字段复验通过。


## 前端视觉优化验收（2026-11-24）

- 保持原生 HTML/CSS/JS、本地 JSON、数据口径和 stable ID 不变；优化了学术阅读层级、Hero 数据账本、导航密度、搜索控件、卡片边界和数学建模专题视觉层级。
- 数学建模窗口摘要显示 86/51/35，卡片标注主库重叠或专题独有，分组懒渲染；主库搜索和空状态保持有效。
- IAB 页面验收：主库 304，数学建模摘要 86；展开分组生成 86 卡；桌面 UI 正常；390px iframe 页面无页面级横向溢出，职业宽表保留内部滚动。
- `node --check js/app.js`、`scripts/validate_topic.py`、主库 CSV/BibTeX 304 校验通过。
- 最终 ZIP：17 entries，377,517 bytes；SHA-256 `66e5e2eb47becc87ae0db4ea2174acb94c7caa06e06a348c3c50cd4c0ba1ed07`。


## Hero 粒子网络效果验收（2026-11-24）

- 新增原生 Canvas `#hero-particles`，不依赖外部库或 CDN；表现为低对比度的论文/模型网络节点与连线。
- 运行策略：桌面约 48 点、移动约 22 点；限制连线距离、DPR 上限、页面隐藏时暂停；`prefers-reduced-motion` 时隐藏动画层；Canvas 失败时保留原有 Hero 背景。
- CSS：粒子层 `pointer-events:none`，内容层保持在 Canvas 上方；不改变 Hero 高度，不阻塞导航、搜索或键盘焦点。
- 浏览器：桌面 Canvas 初始化正常（1265×429），主库 304；390px iframe 无页面级横向溢出，Hero Canvas 初始化正常，数学建模分组可加载。
- `node --check js/app.js`、专题校验、ZIP 解压复验通过。
- 最终 ZIP：17 entries，379,088 bytes；SHA-256 `4ef5086c4fc2ca0fa1ef38cf24e1ce5fec30f286ac147146e9285fedcc36f250`。


## 论文库嵌套浏览验收（2026-11-24）

- 论文库不再在初始页面一次性展示 304 张卡片；按年份生成原生 `details` 分组，默认只打开最新年份，展开后才生成该年份卡片。
- 新增排序：最新→最旧、最旧→最新、题名 A–Z、被引高→低；排序只改变当前视图，不改变 JSON/CSV/BibTeX 顺序。
- 浏览器实测：初始年份组 53 个、默认打开最新年份、初始卡片仅 3 张；切换最旧排序后年份从 1958 开始；主库结果数仍 304；搜索/空状态和数学建模回链不改变数据口径。
- 移动端保持单列、无页面级横向溢出；职业专题宽表保留内部滚动。
- 最终 ZIP：17 entries，380,487 bytes；SHA-256 `24bc9ee207345ac22e3d5ab8e3d50145eeea68c5b092eacb09f92ff7873bbb9c`。


## 历史：网络安全专题验收（2026-11-24，已打包，见后续章节）

- 网络安全独立专题当前 **80 篇唯一已核验记录**：主库重叠 50、专题独有 30；达到至少 80 篇目标，尚未扩至 200 篇。
- 覆盖密码学与安全协议、网络与系统安全、入侵检测与恶意软件、隐私保护、安全机器学习、区块链与可信系统、身份与访问控制等 7 个分组。
- 发现累计 249/300，核验/下载 499/1600；Exa 历史 32/24，未新增 Exa；失败 TLS 请求已计入且未重发终态调用。
- `data/cybersecurity-papers.json` 主库重叠回链和 NS 专题独有 ID 已分离；下一步随最终包验证 canonical identity 和页面窗口。


## 网络安全专题最终验收（2026-11-25）

- 网络安全独立专题：80 篇唯一已核验记录，主库重叠 50、专题独有 30，7 个安全子领域分组；达到至少 80 篇目标，未扩至 200。
- IAB：首页主库 304；网络安全摘要显示 80/50/30；7 组默认折叠，展开第一组生成 46 张卡，主库重叠入口显示主库 ID，专题独有入口显示 DOI；数学建模/论文库嵌套排序保持可用。
- 累计预算：发现 249/300、核验 499/1600、历史 Exa 32/24；网络安全失败 TLS 调用计入账本，未重发终态调用。
- 最终包待本轮网络安全整合后重建。


## 网络安全专题最终包（2026-11-25）

- `data/cybersecurity-papers.json`：80 篇唯一已核验记录，主库重叠 50、专题独有 30，7 个安全子领域分组；达到至少 80 篇最低目标，未扩至 200。
- 浏览器：主库 304；安全专题摘要 80/50/30；7 组默认折叠，展开后懒生成安全卡片；主库重叠回链、专题独有 DOI 入口有效。
- 预算：发现 249/300、核验 499/1600，Exa 历史 32/24；失败 TLS 请求已计入。
- 最终 ZIP：18 entries，393,773 bytes；SHA-256 `8015ac4a537c3b75b613cc6ba5b1a5c5c19f124730da35d61baf52b24a0ae3f3`。


## 数学与网络安全双专题 +40 验收（2026-11-25）

- 数学建模：86→126，新增 40 个全站未重复 DOI；清除单域工具/应用噪声及 Shannon 同作品重复 DOI，稳定 MM IDs 追加至 081。
- 网络安全：80→120，新增 40 个全站未重复 DOI；清除 4 条非网络安全语义记录，保留并补入认证协议、数字签名、数据持有证明等经 DOI 核验论文，NS ID 追加式保持稳定。
- 主库仍 304；CSV/BibTeX 各 304；canonical index 449；主题 manifests 的 baseline_unique_count / new_this_round 字段均通过检查。
- 预算：发现 520/520、核验 572/1600、Exa 32/24（历史超额，无新增）。


## 双专题再次扩展最终验收（2026-11-25）

- **数学建模**：86→126，总量 126；本轮净新增 40 篇。主库重叠 51、专题独有 75。范围清理移除 6 条仅软件/单领域应用或重复记录，再补入 DOI 核验通过的统计推断、数值优化及模型方法论文；canonical identity 无重复。
- **网络安全**：80→120，总量 120；本轮净新增 40 篇。主库重叠 50、专题独有 70。范围清理 4 条非网络安全语义记录，并补入数字签名安全证明、认证逻辑及云存储完整性证明等 DOI 核验作品；所有记录保持 NS 命名空间或主库稳定 ID。
- **主库不变**：304 篇，CSV 304、BibTeX 304；两个专题新增 DOI 集合交叉重复 0；canonical identity 总数 449。
- **预算**：累计 discovery 520/520、verification 572/1600；Exa 历史 32/24，本轮未调用 Exa。发现失败和 TLS 错误计入账本，无同调用终态重发。
- **验收通过**：topic builders 重跑，`validate_topic.py` 断言主库、专题 unique/overlap、稳定 IDs、证据文件和 canonical references；浏览器回归验证专题摘要数字与 40+40 本轮净新增。


## 双方向净新增40最终去重修订（2026-11-25）

- 全站 canonical 去重后，数学建模保持本轮新增 40，专题总量 126（51 主库重叠、75 专题独有）。
- 网络安全清理 4 条范围外记录、补入 3 条已核验密码学/认证/数据持有证明记录后，专题总量从临时 121 修订为 **120**；相对基线 80，净新增 **40**（50 主库重叠、70 专题独有）。
- 修订后两专题新增 DOI 集合交集为 0；主库不变 304；全站 canonical identities 为 449。
- 构建器与 validator 通过：math 126/new40、cyber 120/new40、main304、CSV/BibTeX304。


## 本轮新增40+40最终回归（2026-11-25）

- 可复现构建器重跑后：主库304；数学建模126（baseline86，净新增40）；网络安全120（baseline80，净新增40）；canonical identity 449。
- 最终复核对数学题名+首作者重复和网络安全范围做了检查：移除6条重复/范围边界数学新增，补入已核验统计/数值建模条目；网络安全从临时候选中排除非安全语义与跨专题重复，最终保留净新增40条。新增 DOI 集合互不重复。
- IAB桌面：首页显示304，数学126/51/75，安全120/50/70，数学6组、安全7组；移动390px无页面级横向溢出；深层专题卡懒加载不影响总数。
- 预算累计：发现520/520，核验572/1600，Exa历史32/24（未新增调用）。


## 网络安全扩容 +75 验收（2026-11-25）

- **范围**：仅网络安全专题；数学建模 126 与主库 304 保持不变，CSV/BibTeX 各 304。
- **构建**：`python -I scripts/build_cybersecurity.py` → verifiedUniqueCount 195、mainLibraryOverlap 50、securityOnlyCount 145、baselineUniqueCount 120、newThisRoundCount 75、requiredNetNew 75。
- **跨库身份**：`build_canonical_identity.py` → 524（449 + 75，无跨库合并冲突）；`validate_topic.py` → `PASS topic validation: main=304, math=126, cybersecurity=195, canonical=524`。
- **证据**：75 条新增均为 Crossref `works/{doi}` 逐条核验（1 条复用上一轮既有证据），`source_evidence_file` 全部存在；2 条 Crossref 缺 issued 年份的记录按容器题名/created 日期补年并记录 `year_basis`。
- **预算**：发现 563/620（本轮 43 次），核验/下载 646/1600（本轮 74 次），Exa 未新增（历史 32/24）。
- **ID 稳定性**：新增仅追加 NS-075…NS-149；既有 NS-001…NS-074 与主库 ML/DE/DB 等稳定 ID 未改动；`added_round` 标注 baseline / plus40 / cyber-expand 三批来源。
- **验收通过**：builder、canonical index、validator 全部通过；浏览器首页显示 304 / 数学 126 / 安全 195（50 重叠、145 独有），安全 7 组，展开密码学分组 55 条与 DOI 链接正常。
- **ZIP**：18 entries、421,088 bytes、SHA-256 `ee7e852e3accc015c91236cd7cb224235db0f86f15366aca0fb044148c3172a6`；解压复验 main304 / math126 / cyber195(+75) / canonical524，`FINAL_CYBER195_PACKAGE_PASS`。


## 网络安全第二批 +59 验收（2026-11-25，上限 320）

- **上限**：manifest `target_max` 与 `scope.targetMax` 由 200 改为 320，专题当前 254，处于 80–320 区间。
- **构建**：`build_cybersecurity.py` → 254 篇、重叠 50、独有 204、baseline 195、本轮 59、required 59。
- **跨库**：canonical identity 583（524+59）；`validate_topic.py` → `PASS main=304, math=126, cybersecurity=254, canonical=583`。
- **证据**：59 条全部有 `crossref_doi_*.json` 证据文件；1 条候选（Drebin）因证据文件缺失主动剔除，未计入。
- **预算**：发现 571/620，核验/下载 704/1600，Exa 未新增。
- **ID**：仅追加 NS-150…NS-208；`added_round=cyber-expand2-2026-11-25` 区分批次。
- **浏览器**：首页 304 / 数学 126 / 安全 254，摘要“254 篇 · 重叠 50 · 独有 204”，7 组；about 显示目标 80–320；1280px 无页面级横向溢出。
- **ZIP**：18 entries、431,732 bytes、SHA-256 `08664d5822bdf624330cd63c02e9007c2ab36ff57b62e0080ef4fc8ff3f2fed3`，解压复验 `PACKAGE_PASS`（main304 / math126 / cyber254+59 / canonical583）。


## 主库大数据批次 +56 验收（2026-11-25）

- **范围**：主库 304 → 360，差 140 到 500；数学 126、网络安全 254 不变。
- **方法**：110 条大数据作品提名 → 95 次 Crossref 题名检索（相似度 ≥0.88 才进入人工复核）→ 剔除 17 个假阳性 → 51 个 DOI 逐条核验入库；另 5 个高置信 DOI 手工核验入库（Spark SQL、Fellegi–Sunter、FAIR、MMDS、HITS）。1 个 DOI（Apriori）指向已入库作品，按重复剔除。
- **构建**：`build_data.py` → 360 篇；`export_data.py` → 360 条 CSV/BibTeX；`build_canonical_identity.py` → 639；`validate_topic.py` → `PASS main=360, math=126, cybersecurity=254, canonical=639`。
- **证据**：56 条均有 `.research/raw/crossref_doi_*.json`；3 条缺 issued 年份的记录已按容器题名/created 日期补年并记录依据。
- **预算**：发现 581/620，核验/下载 855/1600，Exa 未新增。
- **ID**：主库稳定 ID 由注册表追加；既有 ML/DM/DE/DC/SP/DB/VA/AP 编号未重排。
- **浏览器**：首页统计 360，论文库“共 360 篇”，55 个年份分组，方向筛选 8 项正常；1280px 无页面级横向溢出。
- **ZIP**：18 entries、455,711 bytes、SHA-256 `2ed3abec98640977a35e22c5c0e42f843b27a91f555f9a6ddd645864eeafe457`；解压复验 main360 / math126 / cyber254 / canonical639 / CSV360 / BibTeX360，`PACKAGE_PASS`。

## 历史：全国大学生数学建模竞赛论文展示 +10 验收（2026-11-25）

- **来源**：教育部中国大学生在线官方论文展示栏目；2024、2025 年国赛 A–E 题各选 1 篇，共 10 篇。每篇页面及首页扫描图均在 `.research/raw/` 留存，所有 source_evidence/cover_evidence 路径存在。
- **内容**：逐篇核对页面题名、年份、题目类别和展示队号；摘要从扫描首面读取。作品作者姓名未公开，使用“匿名参赛队 + 展示编号”；展示页无奖项信息，统一注明未核验，不将展示等同获奖。
- **构建（展示批次当时）**：专题 126 篇、主库重叠 51、专题独有 75、contestShowcaseCount 10；原先 DOI 净新增为 40。后续 6 篇方法论追加后，专题现为 142 篇，基线以来 DOI 净新增 46。
- **身份（展示批次当时）**：`build_canonical_identity.py` → 649（639+10）；展示批次 validator `PASS main=360, math=136, cybersecurity=254, canonical=649`。方法论追加后当前 canonical 为 655，validator 当前再通过 `PASS main=360, math=142, cybersecurity=254, canonical=655`。
- **ID**：仅追加 MM-082…MM-091；现有主库/专题 ID 未重排。
- **预算**：当前发现 598/620（余 22），核验/下载 909/1600（余 691），Exa 未新增（历史 32/24）。Crossref 方法检索噪声排除；终态未重发。
- **限制**：此次实际检索的是国赛公开展示作品；因没有同等级可公开核验的省赛论文来源，本轮不录入省赛奖项名单或无法打开的论文条目。所有 10 篇均未把展示状态推断成获奖状态。

- **浏览器（展示批次当时）**：首页显示主库 360、数学 136、安全 254；展示批次摘要 136 / 重叠 51 / 独有 85，组内含国赛展示案例 10 篇。方法论追加后复验：专题总量 142、分组“模型验证与敏感性分析”6 篇、“数值计算与参数估计”1 篇；1280px 无页面级横向溢出。
- **交付包**：展示批次后 18 项 ZIP 曾通过 main360/math136/cyber254/canonical649/CSV-Bib360 解压检验；本轮方法论文与文档同步后重建最终包并重验，最终 SHA-256、大小见最新下方记录。

## 历史：数学建模方法论文加深 +6 验收（2026-11-25）

- **新增**：仿真模型验证/确认、Morris 计算实验筛选、McKay 输入抽样设计、Saltelli 全局敏感性分析方法及专著、Marquardt 非线性最小二乘，共 6 篇 DOI 核验方法论文。
- **去重**：Sobol 全局敏感性经典论文 DOI `10.1016/S0378-4754(00)00270-6` 已是专题 MM-053，本批识别为重复并未重复添加。
- **构建**：专题 142、主库重叠 51、独有 91；从 baseline 86 起 DOI 净新增 46；10 篇官方国赛展示案例仍单列。`build_math_modeling.py`、canonical builder、topic validator 均通过。
- **验证状态**：本次方法 DOI 的入库证据均有 `.research/raw/crossref_doi_*.json`；预算账本目前 598/620 discovery、909/1600 verify，Exa 无新调用。

- **方法论文后续复验**：`validate_topic.py` 增加竞赛字段完整性和官方来源、奖项状态边界检查；重跑后 `PASS main=360, math=142, cybersecurity=254, canonical=655`。10 条竞赛案例的页面/摘要和首面扫描证据路径全部存在；6 条方法论文 DOI 原始证据存在；数学 DOI 净新增 46/46。

## 历史：数学建模严格补充最终包（2026-11-25）

- **最终专题**：数学 142 篇（主库重叠 51、专题独有 91）；此前原始基线 86 篇的 DOI 净新增现为 46，其中最新方法批次 +6；另有 10 篇国赛官方展示案例（2024–2025 A–E，队号匿名、奖项不推定）。
- **最终跨库验证**：`validate_topic.py` → `PASS topic validation: main=360, math=142, cybersecurity=254, canonical=655`；`node --check js/app.js` PASS。
- **浏览器**：首页主库 360 / 数学 142 / 网络安全 254；数学摘要 142 / 51 / 91，含“国赛论文展示案例”10、“模型验证与敏感性分析”5、“数值计算与参数估计”1；1280px 无页面级横向溢出。
- **最终交付**：18 entries；解压复验 main360 / math142（DOI净新增46、展示案例10）/ cyber254 / canonical655 / CSV360 / BibTeX360；最终归档 SHA-256 与文件大小以 `.research/state.json` 的 `delivery` 字段为准。
- **预算**：发现 598/620，核验/下载 909/1600；Exa 历史 32/24，本轮未新增。


## 网络安全 254 篇逐篇分析报告验收（2026-11-26）

- **全集覆盖**：`CYBERSECURITY_ANALYSIS.md` 包含 254 个安全专题 ID，各 ID 恰好一次；按 2024 至 1976 出版年份降序，3 个 `year=null` 条目置于末尾。
- **证据诚实性**：22 条 Crossref 原始摘要有简短改述；11 条主库摘要依据、8 条主库全文依据（本次均未重读原文）单独标注；其余仅书目/DOI 条目采用题名引导式核读问题。未复制 Crossref 摘要原文；明确专题泛化短注和范围噪声不作论文结论。
- **分析内容**：包含组内主题脉络、逐篇学习重点、较新/较早同簇参照、技能/创新切口、必备技能矩阵、未来创新方向与评估指标、范围/版本警示。报告未新增或改写论文计数。
- **静态检查**：报告脚本覆盖检查 254/254、重复 0、额外 0；年份顺序检查通过；`node --check js/app.js` 和 `validate_topic.py` 通过。


## 网络安全全集分析报告验收（2026-11-26）

- `CYBERSECURITY_ANALYSIS.md` 全集覆盖 254/254 个专题 ID，重复 0、缺失 0；数值出版年从 2024 递减至 1890，3 个无年份条目最后列示。
- 本地证据统计：Crossref 原始摘要 22、主库摘要依据 11、主库标注全文依据但本次未重读 8、主库书目/短注 31、Crossref 仅书目 182；报告未粘贴摘要原文。120 条通用 `note_zh` 被识别为模板，不用于内容结论。
- 报告含逐篇题录/学习抓手/证据等级/同簇时间参照/技能与创新问题，另含技能矩阵、可评估研究方向、范围边界审计。明确标出管理学错分、通用 AI/数据科学重叠项、隐私法学历史背景、信息隐藏边界与同题异 DOI 复核点。
- 不改主库/专题数据和计数；无新网络请求。`node --check js/app.js`、`validate_topic.py` 均 PASS。

## 历史：主库 +300 比例扩容验收（2026-11-26，部分完成 211/300，已被覆盖度目标取代）

- **目标与结果**：基线 360，目标净新增 300（累计 660）。实际净新增 **211**，主库 **571**，差 89。按方向配额（实收/配额）：统计学习与机器学习 126/126、数据挖掘 21/52、数据工程与治理 10/19、分布式存储与计算 9/29、流处理与实时分析 11/13、数据库与湖仓 9/26、可视化与分析 5/15、行业应用 20/20。
- **近期占比**：2021–2026 年新增 **175/211（82.9%）**，满足 ≥75% 目标；2021 年前经典/系统论文 36 篇（17.1%），低于 25% 上限。近期年份分布：2021 68、2022 41、2023 41、2024 23、2025 2；更早 36 篇分布于 1970–2019。
- **五轮入库**：首轮 140 篇来自 162 次 Crossref 定向检索（1,607 个近期 DOI 候选池）；发现额度 760/760 用尽后，第 2 轮只用本地 695 份原始响应和提名缓存，筛 41、逐 DOI 新核验 40 次并复用 1 条终态，入库 38 篇；3 条因题名已存在剔除。第 4 轮继续只用本地候选，新增 26 篇；第 5 轮仅用本地 Crossref 候选与原始缓存，新增 7 条经典/系统论文。
- **第 4 轮近年候选复核（+26）**：核对各 `mainplus300_*_selection.json` 与 1,607 DOI 池；`remaining_selection`、`exhaustive_selection` 等已全部入库，`ml_round3_selection` 尚有 30 条未入库。候选方向标签噪声严重（“数据库与湖仓”59 条中 50+ 为 NAR 生物数据库更新，“数据挖掘/数据工程/分布式/可视化”多为生物、医学、边缘计算误命中），因此只收录 ML 方法/综述 24 篇与 DM 2 篇，未向其他方向强推。26 个候选 DOI 均取得 Crossref 终态（25 次新请求成功 + 1 条复用既有终态）；另有 1 次误写 DOI 请求返回 404，不对应入库候选。新增 ID：ML-254…ML-277、DM-080…DM-081。17 条无 Crossref 摘要记为“书目”依据，9 条记为“摘要”依据。
- **第 5 轮经典/系统候选复核（+7）**：本地审查 `.research/main_bigdata_pool.json` 及 SIGMOD/TODS/VLDBJ 原始 Crossref 缓存；7 条候选 DOI 与主库、数学/安全语料及已选/接受清单按 DOI、规范化题名、题名+首作者均无冲突。7 次 Crossref `works/{doi}` 新请求全部成功，题名、作者、年份、载体类型、来源与本地候选一致。新增：DM-082/083（Automatic subspace clustering…；The WEKA data mining software）、DC-044（Map-reduce-merge）、SP-026/027（Mining data streams；TelegraphCQ）、DB-040（How good are query optimizers, really?）、DE-033（Semantic integration）。其中 3 条无 Crossref 摘要按书目依据注释，4 条按摘要依据注释；均未宣称全文已读。为保持近年比例，指定的 2021 IDS 章节（作者/类型缺失且仅 bulk 搜索命中）未纳入；同题异 DOI 的动态项集论文未入库待消歧；HadoopDB 仍因已有 title mismatch 拒绝记录排除。
- **去重与稳定性**：本轮新增记录与三语料按 DOI、规范化题名、题名+首作者三项检查通过；新增 ID 追加，既有 ID 未重排。`data/papers.json` 内部 DOI 重复 0。构建器仍报告 2 组既有题名碰撞（Squeeze-and-Excitation 的 CVPR/TPAMI 双 DOI、Dickey-Fuller 1979 的 JSTOR/期刊双 DOI），均存在于 360 篇基线，未由本轮引入。当前主库必需字段键齐全；2 条既有作者列表为空记录（DE-017、VA-016）亦为基线遗留。
- **静态校验**：本轮实测 `scripts/validate_topic.py` → `PASS topic validation: main=571, math=142, cybersecurity=254, canonical=866`；CSV 571 行、BibTeX 571 条与主库一致；`node --check js/app.js` PASS。
- **浏览器（本轮实测）**：本地 `http://127.0.0.1:8002/` 刷新后显示总量 571、重点推荐 22、方向 8、中英双语 2；“行业应用”筛选 44 篇，重置后 571；搜索 “Semantic integration” 命中 1 条 2004 年 DE-033，题名/作者/DOI/摘要依据均显示。390×844 手机视口 `scrollWidth=375 ≤ 390`，1280×720 桌面 `scrollWidth=1265 ≤ 1280`；均无页面级横向溢出，最后恢复桌面总览。
- **预算**：发现 760/760；核验/下载 1158/1600（第 4 轮 25 次成功 + 1 次 404 计数、1 条既有终态复用；第 5 轮 7 次成功）；Exa 历史 32/24，本轮未新增；账本 1918 次终态调用、sent 0。
- **交付包（本轮实测）**：已重建 `dist/data-science-paper-library.zip` 并实际解压复验 19 项白名单；`testzip()` PASS，main571 / math142 / cyber254 / CSV571 / BibTeX571；ZIP 不含 `.research` 或 canonical index。canonical=866 是工作区 validator 结果，不来自 ZIP。state 中 SHA-256 与大小已同步。
- **canonical 口径**：`canonical=866` 仅来自工作区 validator 读取 `.research/canonical_identity_index.json`；该文件不在 ZIP 白名单，本次 ZIP 解压不得表述为含 canonical 检查。

## 历史：完成度口径变更验收基线（2026-11-26，当时571篇，当前状态见下文）

- **变更决定**：停用“净新增 300、累计 660”作为完成标准。该目标按基线占比分配配额，导致 ML 从约 42% 升至 48.5%（277/571），而流处理、分布式、数据治理、数据库的近年论文分别只有 0、5、5、7 篇。总量指标掩盖了方向空心。
- **根因定位（历史诊断更正）**：当时先怀疑 162 次定向检索中 142 次集中在 ML 主题，第三批才出现数据治理查询；这只是查询分配现象。后续定位到直接根因是旧驱动默认按被引次数降序，而不是相关度排序。
- **新规则**：方向达标须同时满足“2021–2026 年论文 ≥ 该方向篇数 50%”与“≥ 15 篇”。规则定义于 `.research/coverage_target.json`，`scripts/check_coverage.py` 可复现，任一方向未达标返回非零退出码。
- **当前结果（该历史快照）**：当时 `check_coverage.py` 为 2/8 方向达标，近年缺口 82 篇（DM 16、DC 17、SP 15、DB 13、DE 12、VA 9）；当时 validator 为 `PASS main=571, math=142, cybersecurity=254, canonical=866`。后续 2026-11-27 扩容结果见下方当前最终验收。
- **可行性核查（历史快照）**：当时独立复核 1,607 条候选池，去噪后没找到五个缺口方向的近年论文；随后已获授权并在 2026-11-27 执行新发现检索，见当前验收章节。
- **状态与授权（历史快照）**：当时 discovery 760/760、verify 1125/1600，仍处于待授权阶段；用户之后追加授权并完成 1000 篇扩容。当前 state 的覆盖与预算状态位于文件最新最终验收和 `.research/state.json`。
- **文档同步**：README 顶部与方向表、首页状态说明、SEARCH_REPORT 决策章节均已改为按方向覆盖口径。

## 历史：缺口方向检索与排序根因诊断（2026-11-26，后续已继续扩容）

- **授权**：用户授权缺口方向新发现检索，发现上限 760→820（+60），核验上限仍 1600，不调用 Exa。授权记录在 `state.budget_extensions`，分配按覆盖缺口而非现有占比。
- **根因更正**：初判“检索分配不均”只是表象，真正机制是**驱动默认按被引次数排序**。Crossref 对任意主题返回海量结果，按被引排序后首页必为全局高被引论文。实测 `complex event processing stream query` 命中 150 万条，前 5 条为 ChatGPT 综述、蛋白质结构预测、临床指南。专有名词只缩小匹配范围、不影响排序，因此真正的领域系统论文无法浮现。这也解释了此前各轮为何只能捞到经典旧文、近年论文集中于 ML。
- **修复**：`scripts/crossref.py` 改为相关度优先（`--citesort` 保留为显式选项），并更新文档字符串。验证：`Apache Flink stream processing exactly-once fault tolerance` 现返回 Flink checkpoint、watermark、Kafka 等真正论文，不再返回高被引无关文献。
- **检索执行**：60 次相关度检索，按缺口方向分配（SP 10、DC 10、DB 10、DM 8、DE 6、VA 4，另 11 次旧排序批次作废 + 1 次排序验证）。发现额度 820/820 用尽。
- **筛选与核验**：人工筛选 64 条，排除 1 条 Crossref 类型为 `dataset` 的非论文，63 条逐 DOI 核验全部成功，无 DOI/题名/首作者冲突，年份均在 2021–2026。
- **入库结果**：流处理 12、分布式 12、数据库 14、数据挖掘 10、数据治理 9、可视化 6。其中 20 条有 Crossref 摘要、43 条仅书目。主库 571 → **634**；近年论文 262 → **325**；缺口 82 → **46**。`validate_topic.py` → `PASS main=634, math=142, cybersecurity=254, canonical=929`；DOI 与稳定 ID 重复均为 0，CSV/BibTeX 各 634。
- **覆盖度现状（本轮实测）**：`check_coverage.py` 仍为 2/8 方向达标；剩余缺口 DM 11、DC 11、SP 8、DE 7、DB 6、VA 3。
- **达标线移动效应**：因达标线随方向篇数上升，补 63 篇仅使缺口下降 36。已如实记录在 README 与 SEARCH_REPORT，未把它表述为执行不力。
- **预算**：发现 820/820；核验/下载 1222/1600，剩 378；Exa 历史 32/24，本轮未新增。
- **待决事项**：剩余 46 篇缺口需新的发现授权。是否改用固定篇数门槛（可更快收敛但削弱规模匹配）需单独决定。

## 扩容至 1000 篇与八方向达标验收（2026-11-27）

- **授权与决策**：用户要求直接扩容到 1000 篇，并确认：新增只投六个缺口方向（ML 与行业应用冻结在 277/44）、维持 50% 覆盖规则、核验上限 1600→2000。发现上限 820→1000，不调用 Exa。授权记录在 `state.budget_extensions`。
- **可行性核算**：ML+AP 冻结在 321，余 679 名额；按 50% 规则至少需 89 篇近年论文才能让六方向达标，其余名额只要同为近年论文即只会改善比例。故 1000 篇与全覆盖可同时达成，前提是新增全部为 2021–2026 年论文。
- **检索执行**：48 次相关度检索（DB 10、DC 10、SP 8、DM 8、DE 6、VA 4），每次 100 行。发现用量 820→860，上限 1000 未用尽。
- **候选清洗**：严格正向主题规则 + 噪声词表过滤，得 1,858 条候选。主要噪声为 "distributed generation"（电网）、"spark ignition"（内燃机）、"insider trading"（金融）等关键词误命中，已排除。
- **分批入库**：该轮筛选曾用“被引 ≥3（治理/可视化 ≥2）”作为排序/优先级启发式；这只是**历史批次的执行细节，不是质量判据，现已停用**——引用数此后仅作元数据，不参与相关性或准入门槛。四批核验 366 条，排除 12 条（题名已在库、Crossref 类型为 dataset、无作者、无原始证据），实际入库 **366 篇**。批 1 为 100 篇、批 2 为 37 篇、批 3 为 141 篇、批 4 为 80 篇、末批 8 篇。
- **结果**：主库 634 → **1000**；2021–2026 年论文 325 → **691**；八个方向**全部达标**，覆盖缺口 46 → **0**。各方向近年/总数：ML 189/277、DB 109/142、DC 102/141、DM 120/177、SP 65/92、DE 51/79、VA 31/48、AP 24/44。
- **验证（本轮实测）**：`validate_topic.py` → `PASS topic validation: main=1000, math=142, cybersecurity=254, canonical=1295`；`check_coverage.py` → `count_target=1000 count_met=True coverage_met=True release_complete=True` 与 `PASS release gates`（退出码 0）；DOI 与稳定 ID 重复均为 0；CSV/BibTeX 各 1000；必需字段缺失 0；`node --check js/app.js` PASS；21 个本地单元测试全通过。
- **证据口径**：有 Crossref 摘要者记为“摘要”依据，无摘要者记为“书目”依据；短注由摘要片段或题名生成并明确标注，不声称通读全文。
- **预算**：发现 860/1000（余 140）；核验 1595/2000（余 405）；Exa 历史 32/24，本轮未新增。
- **文档同步**：README 顶部与方向表、首页状态说明、SEARCH_REPORT 口径段与决策章节均已改为 1000 篇、八方向达标。
- **离线打开（2026-11-27 追加）**：`index.html` 现在先加载 `data/offline-data.js`（经典脚本，非 ES module），`js/app.js` 的 `loadJSON()` 优先取 `window.__LIBRARY_DATA__`，缺失时才回退 `fetch()`；因此双击 `index.html` 即可阅读，不再要求先起 HTTP 服务。离线包由 `scripts/build_offline_bundle.py` 从 7 个 `data/*.json` 生成（1,345,633 bytes），`validate_topic.py` 与 `tests/test_offline_bundle.py` 会在包与 JSON 不一致时失败。**验证方式**：临时服务对所有 `data/*.json` 返回 404，仅放行离线包，页面仍渲染 1000 篇、数学建模 142、网络安全 254、8 方向、专题重叠 101，方向筛选（数据工程与治理）返回 79 篇，且未出现加载失败提示。该验证证明页面不依赖 `fetch`；`file://` 下经典 `<script>` 可加载是浏览器标准行为，但本轮未直接在 `file://` 中实测。
- **板块拆分为独立页面（2026-11-27 追加）**：单页长文档改为 10 个页面：`index` 首页入口、`featured` 重点论文、`library` 论文库、`deep-reads` 深读、`career-topic` 职业推荐、`ai-supplement`、`math-supplement`、`math-modeling`、`cybersecurity`、`about`。页面由 `scripts/build_pages.py` 从 `site/base.html` + `site/pages/*.html` 生成，导航、页脚、脚本顺序与篇数/达标线数字均来自模板与数据；`--check` 模式、`validate_topic.py`（单 h1、无同页锚点、导航目标存在、生成物最新）与 `tests/test_pages.py` 共同防止手改漂移。`js/app.js` 增加各板块 DOM 守卫；原先把 `#library` 锚点 + 同页状态改写的 5 处入口，改为真实链接 `library.html?q=<题名>`，论文库页读取 `?q=`/`?direction=` 后首屏即过滤。共享脚本 URL 带基于 SHA-256 前 12 位的版本参数，避免浏览器复用旧 `app.js`。旧 `index.html#...` 书签增加兼容映射，使用 `location.replace()` 跳转到对应独立页且不堆叠历史记录。分拆目前只拆页面，不拆数据包：每页共享加载并解析约 1.35 MB 的 `offline-data.js`（ZIP 压缩后约 258 KB，HTTP URL 可复用浏览器缓存）；这是简化 `file://` 离线打开的有意权衡，页面级 bundle 是后续性能优化点，不在本轮扩大交付复杂度。**验证**：`build_pages.py --check` PASS（10 页）、`validate_topic.py` PASS（pages=10）、28 项单元测试通过；浏览器逐页核对渲染与导航，旧 `index.html#library` 实测跳到 `library.html`。
- **流程改进（2026-11-27 后续）**：发现客户端统一改为相关度优先（引用排序仅 `--citesort` 显式开启）；预算上限、请求身份（含完整参数）与 `sent` 中断恢复集中到 `research_runtime.py`；候选准入门槛合并为 `candidate_validation.py`；覆盖数学合并为 `coverage_metrics.py`，规划器按 `max(0, floor-R, ceil((pN-qR)/(q-p)))` 计算未来新增；新增 `evaluate_discovery.py`（6 查询人工判断样本：macro Precision@10=0.883、strict Precision@10=0.583、nDCG@10=0.893）与 `discovery_provenance.py`（DOI 必须在其声明的 rank 出现）。旧 366 条记录没有 query-level provenance，因此不把回溯结果页命中归因为检索式产出。
- **主库未分析论文深度提取（2026-11-29，第一批 40 篇）**：新增证据分层的分析管线：`scripts/build_analysis_queue.py` 扫描 `.research/raw` 建立 DOI→摘要索引（307 个 DOI 有摘要，命中主库 250 篇），并把 1000 篇分为已分析 74（深读 4、网络安全逐篇 50、重点论文结构化 20）、可深读 237、仅书目 689。第一批按 8 方向轮转各取 5 篇（2021–2026 优先），逐篇提取问题、方法/设计特征、创新点、局限与证据强度，结果写入 `data/paper-analyses.json` 并渲染为 `PAPER_ANALYSES.md`（40 篇、约 50 KB）。**防编造**：每条记录必须绑定一句原始摘要逐字引文，`paper_analysis.validate()` 会去标签、折叠 Unicode 连字符与空白后核对，`validate_topic.py` 与 `tests/test_paper_analysis.py`（含“伪造引文必须被拒”“重复/未知 ID 必须被拒”）共同把关。**本批质量发现**：DB-092/DB-093 同刊同题、主张重叠，疑似拆分发表；DC-090/DC-122/DC-126 与 DE-072/DE-073 为同书章节，不应分别计为独立贡献；ML-086（水文地质）与 SP-083（图像水印）方向标签与真实主题不符；DE-051 发表载体与主题严重不匹配且无评估。**验证**：34 项单元测试通过；`validate_topic.py` 输出 `analyses=40`；文档 `--check` 一致。本批未发起任何网络请求；689 篇仅书目记录若需深读须先补摘要，需单独授权。
- **第二批深读 40 篇与 Crossref 补摘要核查（2026-11-29）**：新增 40 条逐篇分析（累计 80），并修正队列口径：旧版 `fetch.py` 把 Crossref 响应存成 `.txt`，而摘要索引只扫 `.json`，扩展索引后**零成本找回 15 篇**摘要（可深读 237→252，仅书目 689→674）。**Crossref 实测**：对仅书目记录筛选“从未查过 Crossref”的候选，实发 60 次请求中 58 次被账本判定复用（原始响应本就无摘要），2 次新请求也仅返回元数据，**命中摘要 0**，仅消耗 3 次核验额度（1595→1598）。结论：这批记录的摘要缺失源于出版方未向 Crossref 提交，不是预算或遗漏；继续用 Crossref 无法解锁，需出版社页/arXiv/OpenAlex 等其他来源并另行授权。**第二批内容**：补入 DB-035（Spider 86.6%）、DB-041（10x 混合负载）、AP-037（90%/1380 目标优于业务 NWP）、AP-040（220 万低于凸包结构）等强证据条目，并标出 SP-075/SP-076 方向错配、DM-155/DE-054 低可信期刊、DC-131 为 NIST 报告。**验证**：34 项测试通过；`validate_topic.py` 输出 `analyses=80`；文档 `--check` 一致；80 条引文全部逐字命中原始摘要。
- **第三批深读 40 篇（2026-11-29）**：累计 120 条逐篇分析（34 项测试通过，120 条引文全部逐字命中）。本批补入系统经典线（MillWheel、Samza、Watermarks）、负结果（LTSF-Linear 质疑 Transformer 长时序优势）、数据基础设施（ERA5-Land、Dynamic World）与治理/审计（FAIR 原则、SHP 本体、MetaCat）。新增质量标记：DM-132（JHEP 喷注聚类）与 ML-090（Gaia DR3）方向错配；SP-045、DB-106 期刊可信度低；DC-135 摘要排版错乱且无实验；DC-134 书章数字缺基线。**测试修复**：证据测试原先用临时字符替换而非共享归一化，遇到跨 JATS 标签的引文（SP-039）误报；已改为调用 `normalize_abstract/normalize_quote`，与校验器口径一致。
- **第四批深读 40 篇（2026-11-29）**：累计 160 条分析，34 项测试通过，160 条引文逐字命中。本批补入系统源头（Bigtable、Cassandra、Spark、GraphLab、CloudSim、Hadoop-GIS）与流处理早期文献（2001 连续查询、2003 流管理、2005 8 项需求/流挖掘）；方法侧含 PEFT/高效 Transformer/不确定性/可信 AI 四篇综述、TranAD、FactorJoin、AutoSteer，以及两条对学习型优化器的反思。**新增严重错标**：DE-013（Journal of Finance 公司治理）被归入数据工程与治理、DC-016（Science 电网储能）被归入分布式存储与计算；已在文档中标注为 off_topic，不计入方向创新。另 DB-133 为低可信期刊且摘要无数值。**引文修正**：DC-005 引文时态写成 provides，原文为 providing，校验器拦截后已改正。
- **第五批深读 40 篇（2026-11-29）**：累计 200 条分析，34 项测试通过，200 条引文逐字命中。本批补入科学计算基础模型（ColabFold、RoseTTAFold、DeepXDE）、泛化负结果（随机标签拟合）、表格可解释模型（TabNet），系统侧含 CAP 原始证明、PNUTS、OceanBase、SQLite/DuckDB、Polaris、LPCE、NDP、FlatLSM、ER-tree。**新增错标**：DC-019（Science 的 MOF 甲烷储存）归入分布式存储与计算、ML-250（QJE 聚类标准误）归入机器学习、DB-013（NAR 耐药数据库）归入数据库与湖仓；DM-057 为教材、DM-147/DM-175 摘要无数字。**覆盖收敛**：剩余可深读 52 篇集中在 ML/DM/DB/DC 四方向，DE/SP/AP/VA 的可深读池已用尽。
- **第六批完成剩余 52 篇（2026-11-29）**：可深读池 **252/252 全部完成**，累计 252 条逐篇分析，34 项测试通过，252 条引文逐字命中。本批补入数据库史（Codd 1970 关系模型、ARIES 1992、数据仓库/OLAP 1997、DBMS 架构 2007、Eddies 2000、JOB 2015）、统计学习基石（EM 1977、Cox 1972、FDR 1995、梯度提升 2001、DBN 2006、LIBSVM）、聚类/离群经典（BIRCH、OPTICS、LOF、affinity propagation、HITS、WEKA），现代系统（Delta Lake、TiDB、PowerDrill、NVLSM/FlatLSM/PinK）与学习型基数估计生产性评估。**系统性问题确认**：本批 52 篇出现 13 处领域错标（Gaia DR2、MolProbity、ComplexHeatmap、DESeq2、ERA-Interim、PSO 混沌、admixture、面板单位根、PCSE、USEARCH、BMJ 元分析、HMDB/CSD 等），累计 `direction_mismatch` 标记 24 处；结论是方向标签噪声来自早期批量导入的关键词归类，把方向创新计数用于决策前必须先清洗标签。**文档收尾**：`PAPER_ANALYSES.md` 约 247 KB，含证据边界、方向总结、逐篇分析、质量观察与完成状态；剩余可深读 0，674 篇仅书目记录因出版方未向 Crossref 提交摘要而无法用 Crossref 补齐。
- **深度分析站内页面（2026-11-29）**：新增 `analyses.html`（第 11 个页面，导航第 3 项），从 `data/paper-analyses.json` 渲染 252 张分析卡；支持关键词、方向、证据强度与质量标记（含“仅方向错配”）筛选，卡片展示问题/特征点/创新点/局限/标记/原文引文。`data/paper-analyses.json` 已纳入离线包（`offline_bundle` 新增 `paper_analyses`），ZIP 白名单增至 31 项。**验证**：页面渲染 252 卡、“共 252 条”；方向筛选数据库与湖仓 59 条、叠加错配筛选 3 条；`validate_topic.py` 输出 `pages=11, analyses=252` 并断言离线包分析数与 JSON 一致；34 项测试通过。
- **深度分析页交互完善（2026-11-29）**：分析卡按方向分组为 8 个 `<details>`（首组默认展开），每卡新增“在论文库查看”链接（`library.html?q=<题名>`），页头显示证据强度与质量标记统计。浏览器实测：252 卡/8 组；统计“高 175 / 中 52 / 低 25；有标记 189（方向错配 24）”；从首卡跳转论文库得到「共 1 篇」且搜索框已填入题名。`build_pages --check`、`validate_topic`（pages=11, analyses=252）与 34 项测试均通过。
- **方向错配加注（2026-11-29，方案 1）**：对 24 条方向错配记录新增 `direction_note`，保留原 `direction` 不变，覆盖门禁与各方向篇数完全未动（ML 277 / DM 177 / DE 79 / DC 141 / SP 92 / DB 142 / VA 48 / AP 44，8/8 达标）。`scripts/add_direction_notes.py` 从分析 flag 生成注记并支持 `--check`；**发现并修复重建丢字段**：`build_data.py` 原先按字段白名单重建记录会抹掉 `direction_note`，已改为按稳定 key 从既有 `papers.json` 继承该字段，重建后 24 条注记保留。`validate_topic.py` 断言「有错配 flag 必有注记、无 flag 不得有注记、注记必须包含库内方向名」；新增单测覆盖同一约束。论文库卡片显示注记，浏览器实测搜索 “Corporate Governance” 得 1 篇并显示「领域注记：金融公司治理；库内方向「数据工程与治理」仅用于分组与检索，方向计数口径未改动。」**验证**：35 项测试通过；`validate_topic.py`（pages=11, analyses=252）、覆盖门禁 PASS。
- **OpenAlex 补摘要与第七批 40 篇（2026-11-29）**：新增 `scripts/fetch_abstracts_openalex.py`，按 DOI 查询 OpenAlex 并重建 `abstract_inverted_index` 为摘要文本，所有请求走共享账本（kind=verify, tool=openalex_doi）。探针 10 篇命中 6；随后用尽剩余 392 次额度，命中 **280 篇（71.4%）**，可深读池 252→536，核验额度达上限 2000/2000。第七批完成 40 篇（累计 292），补入 RT-DETR/YOLOv10 去 NMS、LLaVA 受控基线、Autumn/BushStore/ByteCard、Kronos/Manifoldchain/NSshard、AVEC、LiTS 等；新增两处方向错标（ML-084 医工软体机器人、DC-079 多智能体控制），注记总数 24→26，`build_data` 重建后保留。**队列状态**：剩余可深读 244 篇（DB 47、ML 44、SP 33、DC 31、DE 28、DM 27、VA 26、AP 8）；仍无摘要 390 篇，未进入任何分析。**验证**：35 项测试、`validate_topic`（pages=11, analyses=292）、覆盖 8/8 均通过。
- **第八批 40 篇（2026-11-29）**：累计 332 条分析，35 项测试通过，332 条引文逐字命中。本批补入 Depth Anything（6200 万无标注数据引擎）、YOLO-World（开放词表）、TRIPOD+AI 报告规范、Reticulum 分片、CARBINE 安全基数估计、ggdist 不确定性可视化、电价预测开放基准、单细胞多模态 WNN 等。新增 2 处方向错标（SP-071 LLM 水印归入流处理、AP-019 磁流变阻尼器归入行业应用），注记 26→28。队列剩余 204 篇（数据库与湖仓 42、统计学习与机器学习 39、流处理与实时分析 28、分布式存储与计算 26、数据工程与治理 23、数据挖掘 22、可视化与分析 21、行业应用 3）。
- **第九批 40 篇（2026-11-29）**：累计 372 条分析，35 项测试通过，372 条引文逐字命中。本批补入 MMMU、VBench、PagedAttention（vLLM）、EcoLife/GreenWhisk 碳感知调度、DCBFT 分层共识、ThanosKV 热冷分层、LTPG GPU 事务、FOSS 强化学习优化器、VegaFusion 服务端扩展、Amazon item-to-item 经典等。新增 2 处方向错标（ML-089 冶金软测量归入机器学习、AP-023 动态面板 GMM 归入行业应用），注记 28→30。队列剩余 164 篇。
- **第十批 40 篇（2026-11-29）**：累计 412 条分析，35 项测试通过，412 条引文逐字命中。本批补入 Segment Anything、ControlNet、EfficientViT、TPU v4 光交换、NeoBFT 网络内排序、LB-Chain 负载测量、PatchCore、DComp DPU 压缩卸载、实时 LSM HTAP、Gemini/Gemini²、Net2Vis、Anteater 等。本批 6 条引文被校验器拦下（4 条措辞不符、2 条过短），已对照原始摘要修正；注记总数 30 不变（本批无新错标）。队列剩余 124 篇。
- **第十一批 40 篇（2026-11-29）**：累计 452 条分析，35 项测试通过，452 条引文逐字命中。本批补入 GQA、Reflexion、DiT、I-JEPA、FasterNet、CutPaste、TranS、Layered Grammar of Graphics、Vega-Lite、ECharts、PM-Blade、持久 CPU 缓存 LSM、四框架故障恢复/扩展性基准等。**引文修正**：本批 17 条引文被校验器拦下——我最初多用题名做引文，而 OpenAlex 摘要措辞常与题名不同；已全部改为摘要正文中的逐字片段。注记 30 不变。队列剩余 84 篇。
- **第十二批 40 篇（2026-11-29）**：累计 492 条分析，35 项测试通过，492 条引文逐字命中。本批补入 Tree of Thoughts、DreamBooth、ConvNeXt V2、Provenance Semirings、Fellegi-Sunter、Rubin 缺失数据、Heron、Insanely Scalable SMR、Polaris、Cleveland & McGill 图形感知、Show Me、Matplotlib 等。新增 1 处方向错标（SP-081 NLP 时序关系抽取归入流处理），注记 30→31；另标注 DC-129 与 DC-119 为同一工作的重复发表。**数据修正**：本批 6 条引文被校验器拦下（题名措辞与摘要不同），已改为摘要正文片段。队列剩余 44 篇。
- **第十三批 44 篇，可深读池全部完成（2026-11-29）**：累计 **536 条**分析（13 批），35 项测试通过，536 条引文全部逐字命中原始摘要。本批补入 Chain-of-Thought、MAE、Mask2Former、潜在扩散、CoOp、ProtTrans、Restormer、UNETR；D-Streams/Naiad/S4 三个流处理源头；Bao、Nova-LSM、Pixels、Warper、MCSI、DeepO；AutoView/DB-083 标注重复发表。本批 12 条引文被校验器拦下（题名措辞 vs 摘要正文），全部改正。**最终覆盖**：主库 1000 篇 = 此前已分析 74 + 本轮 536 = **610 篇有逐篇分析**；仍无摘要 390 篇未进入任何分析。方向分布：DB 111、ML 105、DM 78、DC 64、SP 58、DE 55、VA 37、AP 28。累计 31 处方向错配已加 `direction_note`，方向计数与 8/8 覆盖未动。PAPER_ANALYSES.md 收尾改为「完成状态与边界」：明确未覆盖部分、补摘要实测结论、方向标签系统性问题。

## 发布候选验收（2026-12-07，897 篇逐篇分析）

- **交付口径**：主库 1000 篇；此前已有逐篇分析 74 篇（深读 4、网络安全 50、重点论文 20）；本轮可深读池 **897 篇全部完成**，合计 **971 篇**有逐篇分析；仅题名/书目、未进入深度分析 **29 篇**。方向覆盖仍为 8/8，近年 691 篇。
- **重建产物**：`scripts/build_analysis_doc.py` → `PAPER_ANALYSES.md`（897 篇，1,079,343 bytes）；`scripts/build_offline_bundle.py` → `data/offline-data.js`（2,294,782 bytes，papers 1000 / math 142 / cybersecurity 254 / paper_analyses 897）；`scripts/build_pages.py` → 11 页，`--check` PASS。
- **验证（本轮实测）**：`validate_topic.py` → `PASS topic validation: main=1000, math=142, cybersecurity=254, canonical=1295, offline_bundle=ok, pages=11, analyses=897`；`check_coverage.py` → `count_target=1000 count_met=True coverage_met=True release_complete=True` 与 `PASS release gates`；完整 unittest **55 项通过**；`node --check js/app.js` 与 `node --check data/offline-data.js` PASS。
- **交付包**：重建 `dist/data-science-paper-library.zip`，白名单 31 项源码/数据/文档；ZIP 完整性、解压复验 1000/142/254/897 与 CSV/BibTeX 1000 条待打包后复核。SHA-256 与大小记录在 `.research/state.json`（包内文件不自我引用哈希）。
- **上线目标**：GitHub Pages（静态站点，根目录即站点）。发布前需确认仓库可见性；`pdfs/` 仅含 CC-BY 4.0 的 seaborn_joss.pdf，其余 PDF 未随包分发。
- **边界**：逐篇分析仍以摘要为证据单位，不声称通读全文或复现结果；方向错配 31 条仅加注记，不改方向计数；29 篇无摘要记录不进入分析页。

## GitHub Pages 部署验收（2026-12-07）

- **仓库**：https://github.com/LutherJmss/data-science-paper-library （Public，完整项目；`.research` 原始缓存、`research/lqo-gate/results/pgdata` 与 `.venv` 由 `.gitignore` 排除）。
- **站点**：https://lutherjmss.github.io/data-science-paper-library/ ；Pages 源为 `main` 分支根目录，构建状态 `built`。
- **静态冒烟**：`/`、`/analyses.html`、`/library.html`、`/data/offline-data.js`、`/css/style.css`、`/js/app.js`、`/pdfs/seaborn_joss.pdf` 均 HTTP 200。
- **浏览器渲染**：首页显示主库 1000、数学 142、网络安全 254、专题重叠 101；深度分析页显示「摘要级深度分析 · 897 篇」「共 897 条」，方向分组与引文卡片正常渲染；页脚更新日期 2026-12-07。
- **待办**：后续内容更新后重跑 `build_analysis_doc.py`、`build_offline_bundle.py`、`build_pages.py`、`package_delivery.py` 与完整验收，再提交推送触发 Pages 重建。

## 全站与移动端验收（2026-12-07）

- **文档一致性修复**：README 两处「10 页/10 个独立页面」改为 11 页；SHA-256 指引由被 `.gitignore` 排除的 `.research/state.json` 改为仓库内 `dist/SHA256SUMS`，并补充目录结构中的 `dist/` 说明。`scripts/package_delivery.py` 现在每次打包后自动重写 `dist/SHA256SUMS`（LF 换行，`sha256sum -c` 可复核），避免校验值与 ZIP 漂移。
- **页面元信息修复**：`analyses.html` 的 `<meta name="description">` 仍写「252 篇」，已改为 897 篇（来源为 `scripts/build_pages.py` 的页面描述配置）。
- **修复移动端横向溢出（实测缺陷）**：`analyses.html` 在 390px 视口出现 122px 页面级横向溢出。根因是 `.analysis-list` / `.analysis-group-body` 为 grid，且卡片与分组未设 `min-width:0`，英文长词（题名与等宽字体的摘要引文）把网格轨道撑到 481px。已改为 `grid-template-columns: minmax(0, 1fr)`，并对分析卡片、题名、引文等加 `min-width:0` / `overflow-wrap:anywhere`。复测 390px 与 320px 溢出均为 0。
- **CSS 缓存版本号**：`site/base.html` 的样式表链接改为 `css/style.css?v={{CSS_VERSION}}`，`build_pages.py` 以样式表 SHA-256 前 12 位生成版本号，与既有 `app.js` / `offline-data.js` 的缓存策略一致；`tests/test_pages.py` 的断言同步改为正则匹配版本参数。
- **本地全站浏览器验收（http://127.0.0.1:8123，Chromium）**：
  - 11 页在 1280×900、390×844、320×720 三档视口逐页打开；`document.documentElement.scrollWidth - clientWidth` 全部为 0（修复后），无「加载失败」，导航条目齐全。
  - 首页统计 1000 / 22 / 8 / 2，方向表 8/8；重点论文 22 卡；深度分析 897 卡、8 个方向分组；论文库 1000 篇、57 个年份分组且分组篇数合计 1000，展开全部年份后渲染 1000 张卡片；深读 4 卡可展开（正文 611→2865 字符）；数学建模 9 组合计 142，网络安全 7 组合计 254，首组展开分别为 86 / 55 卡；AI 补充 15 个 details、数学补充 7 个 details、职业推荐与说明页正常渲染。
  - 深链与筛选：`library.html?q=MapReduce` → 2 篇且搜索框回填；`?direction=数据工程与治理` → 79 篇；题名 + 方向组合（seaborn + 可视化与分析）→ 1 篇；无结果搜索显示空状态；清除后恢复 1000 篇。`analyses.html` 方向「数据库与湖仓」→ 137 条，叠加「方向错配」→ 3 条，证据强度「高」→ 438 条，清除后恢复 897 条。
  - 回链：数学建模首卡「在主库查看 AP-004」跳转 `library.html?q=<题名>` 并得「共 1 篇」。
  - 移动端交互：390px 下论文库搜索 Flink → 5 篇、输入框宽 237px；分析页证据强度「高」→ 438 条；均无横向溢出。
- **打包复验**：改动后重打包 `package_delivery.py` → 31 entries；ZIP 内 `papers/math/cyber` 为 1000/142/254，离线包 `paper_analyses` 为 897，CSV 1000 行、BibTeX 1000 条，README 已含 11 页与 `dist/SHA256SUMS` 指引；`sha256sum -c` OK。最终 SHA-256 与大小以仓库内 `dist/SHA256SUMS` 及 ZIP 文件为准（包内文件不自我引用哈希）。
- **边界**：本轮用本地 HTTP 服务验收，未直接以 `file://` 双击打开；线上 GitHub Pages 在推送重建后另行复验。1280px 下顶部导航因条目较多会换行到第二行（「数据与说明」），不影响点击与布局，未改动。

## GitHub Pages 全站复验（2026-12-07，提交 89286fc）

- **部署**：推送 `89286fc` 后 Pages 构建状态 `built`；`/`、10 个子页面、`css/style.css`、`js/app.js`、`data/offline-data.js`、`dist/SHA256SUMS` 共 15 个 URL 均 HTTP 200。
- **线上版本确认**：`analyses.html` 的样式链接为 `css/style.css?v=3fe4451ba371`，meta description 已为「897 篇」；线上 `dist/SHA256SUMS` 与本地 ZIP 一致，SHA-256 `e9e9b3f8…85ad5`，大小 1,640,421 bytes。
- **11 页浏览器复验**：1280×900 下逐页打开，均无横向溢出、无加载失败；首页 1000/22/8/2，重点论文 22 卡，深度分析 897 卡/「共 897 条」，论文库「共 1000 篇」、年份分组 1000，深读 4 卡，专题与说明页标题正常。
- **移动端**：11 页在 390×844 与 320×720 下页面级横向溢出均为 0（含修复后的 `analyses.html`）。
- **线上交互**：`library.html?q=MapReduce` → 2 篇并回填搜索框；`?direction=数据工程与治理` → 79 篇；分析页「数据库与湖仓 + 方向错配」→ 3 条；数学建模 9 组合计 142，网络安全 7 组合计 254；移动端操作后溢出仍为 0。
- **结论**：本轮 README/SHA 指引、分析页移动端布局与描述元信息修复已在线上生效；本地与线上验收口径一致。仍以摘要级证据为边界，未声称通读全文或复现结果。
