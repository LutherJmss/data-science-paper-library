# 学习型优化器可移植回退门控：试点实验包

对应 `INNOVATION_BRIEF.md` 机会 5（优先级排名第 1）。

## 问题

学习型优化器（LQO）在生产中最大的风险不是平均收益不够，而是**个别查询性能回退**。Eraser 用计划级可信度门控消除回退，AutoSteer 强调跨引擎通用性，Bao 用 bandit 做实用化。缺口是：**同一套门控阈值能否跨数据规模/引擎迁移**，缺少对照实验。

## 假设

- **H1（门控有效）**：在预测增益上再加一个保守下界，能显著降低回退率，同时保留大部分收益。
- **H2（阈值可移植）**：在一个尺度上调出的全局 margin，迁移到另一个尺度时增益损失很小。
- **H3（动作多样）**：收益不应只来自单一动作类型，否则门控学到的是“开关某个设置”而非计划选择。

## 设计

| 项 | 设置 |
| --- | --- |
| 引擎 | DuckDB 2.0.0，TPC-H 扩展，内存库 |
| 训练尺度 | SF 0.02（lineitem 120,515 行） |
| 测试尺度 | SF 0.05（约 2.5×） |
| 查询 | TPC-H 22 条 |
| 动作空间 | 7 个真实配置：default、no_filter_pushdown、no_stat_prop、no_late_mat、no_topn_limit、single_thread、four_threads |
| 重复 | 每点 1 次预热 + 7 次测量，取中位数 |
| 看门狗 | 单次执行超过 4 秒即 `interrupt()`，记 timeout |
| 预测器 | 8 个 SQL 结构特征（join/表/谓词/聚合/group/order/子查询/limit）+ 标准化 + kNN(k=5) |
| 门控 | 选 `argmax pred_gain`，仅当 `pred - 1.0*sd > margin` 时采用，否则 default |
| 调参 | margin 在训练尺度上做 LOO 网格搜索，约束训练回退率 ≤10% |

指标：几何平均加速、平均 log 增益、回退率（慢于 default 10% 以上）、最差减速、oracle 捕获率、bootstrap 95% CI。

## 结果（SF0.02 → SF0.05）

| 策略 | 几何平均加速 | 平均 log 增益 | 回退率 | 最差减速 |
| --- | ---: | ---: | ---: | ---: |
| 默认 | 1.000 | 0.000 | 0.0% | 1.00x |
| 总是采用预测最优 | 1.113 | +0.107 | **13.6%** | **1.60x** |
| 门控（全局 margin=-0.01） | 1.082 | +0.079 | **0.0%** | **1.00x** |
| 门控（测试尺度重调，上界） | 1.091 | +0.087 | 0.0% | 1.00x |
| Oracle 最优 | 1.271 | +0.240 | 0.0% | 1.00x |

- Oracle 捕获率：**32.8%**；门控均值 log 增益 95% CI **[+0.015, +0.166]**。
- 全局 margin 与测试尺度最优 margin 的增益差：**0.9 个百分点**（支持 H2）。

**关键限定（H3 不成立）**：门控选中的 6 次全部是 `single_thread`，优化器开关被选中 **0 次**。也就是说，本试点的收益来自“小尺度下少线程更快”，不是计划选择。它验证的是**门控机制**（H1、H2 在该代理空间内成立），**没有**验证计划级提示的跨引擎可移植性。

## 第二轮：PostgreSQL 真实计划开关

用本地 Docker 里的 PostgreSQL 16 跑同一套 TPC-H（SF0.02→0.05），动作空间换成 9 个**真实 planner 开关**：default、`enable_hashjoin=off`、`enable_mergejoin=off`、`enable_nestloop=off`、`enable_seqscan=off`、`enable_indexscan=off`、`enable_bitmapscan=off`、`work_mem=64kB`、`random_page_cost=8`。共 396 个测量点、0 超时。

| 策略 | 几何平均加速 | 平均 log 增益 | 回退率 | 最差减速 |
| --- | ---: | ---: | ---: | ---: |
| 默认 | 1.000 | 0.000 | 0.0% | 1.00x |
| 总是采用预测最优 | 0.882 | -0.126 | **31.8%** | **17.50x** |
| 门控（全局 margin=-0.04） | 1.001 | +0.001 | **0.0%** | 1.03x |
| 门控（测试尺度重调，上界） | 1.004 | +0.004 | 0.0% | 1.03x |
| Oracle 最优 | 1.278 | +0.245 | 0.0% | 1.00x |

结论与第一轮形成互补：

- **安全性成立**：无门控时最差查询慢 17.5×；门控把回退压到 0、最差 1.03×。
- **收益性不成立**：只捕获 oracle 正增益的 **1.7%**（门控 17 次选 default，5 次选 planner 开关）。
- **margin 仍可移植**：训练 -0.04 与测试最优 -0.05 仅差 0.3 个百分点。

因此第一版 SQL-only 预测器在旧的 query-level 评估方式下收益不足；这成为后续重新设计 action-level 配对评估的动机。旧口径结果不与下面的新评估横向合并。

## 第三轮：加入 EXPLAIN 估算计划特征（2026-12-01）

为 9 种配置 × 22 查询 × 2 个尺度采集 `EXPLAIN (FORMAT JSON)`，共 396/396 个计划，与 timing matrix 的 key 覆盖率 100%。仅使用计划树结构、节点类别计数和估算行数/宽度/成本；不使用 `EXPLAIN ANALYZE`、实际行数或实际时间。对照 SQL-only 与 SQL+plan 时，采用同一套 action-level kNN、`log(default/runtime)` 目标及按 query 分组 LOO；标准化和 margin 都只用训练尺度拟合，测试尺度 timeout 作为有界失败计分。

| SF0.02→0.05 策略 | 几何平均加速 | 回退率 | timeout率 | 最差减速 | Oracle 捕获率 |
| --- | ---: | ---: | ---: | ---: | ---: |
| SQL-only + 门控（margin=-0.04） | 1.1865× | 0.0% | 0.0% | 1.097× | 75.4% |
| SQL + EXPLAIN plan + 门控（margin=0.02） | 1.0967× | 0.0% | 0.0% | 1.033× | 38.7% |

- 按预设的绝对门槛（回退率≤2%、最差减速≤1.05×、oracle 捕获率≥25%），SQL+plan **三项均通过**；但其捕获率相对配对 SQL-only **下降 36.7 个百分点**，几何平均加速也从 1.1865× 降至 1.0967×。因此计划特征门控达到绝对安全/收益底线，却没有证明相对现有 SQL-only 模型有增益，呈现更保守且牺牲收益的取舍。
- 这并不证明“计划特征无用”：当前样本只有 22 个相同 query template、两个小尺度、单实例，使用的是简单 kNN；计划成本与 cardinality estimate 可能失准。并且该实验的 action-level 评估架构与旧 1.7% 结果不同，不能将 75.4% 与 1.7% 解读成单纯模型提升。
- 上述第三轮是尚未计入 EXPLAIN 获取成本的特征诊断结果；第四轮已补做特征族消融与决策成本评估。

结果详见 `results/pg/plan_gate_report.md` 与 `results/pg/plan_gate_metrics.json`。

## 第四轮：计划特征族消融与 EXPLAIN 决策成本（2026-12-02）

在查看新的 SF0.05 结果前固定三组特征：计划树结构、估算行数/宽度、优化器成本；对照 SQL-only、各单组与组合。计时契约改为每个 query 一个 psql 会话，依次生成 9 个候选配置的 EXPLAIN。按 psql `Time:` 累加每个候选计划的 statement 时间，作为候选计划生成的成本估计；另外记录该 query 的 Docker/psql session wall time，但不把客户端/进程开销误报为服务器纯规划时间。

本轮共 396/396 个计划和 timing key 完整。SQL-only 执行加速 1.1865×、回退 0%、oracle 捕获 75.4%；`SQL + plan costs` 的执行指标与它相同，因为成本数值本身没有增加区分信息。可是生成全部候选计划平均额外耗时约 **15.9 ms/query**；对当前许多亚毫秒级查询，这一开销超过执行收益。所有使用计划的策略计入该决策成本后，几何平均端到端 speedup 约 **0.44–0.47×**，且严重回退比例很高。该结果是当前动作空间与短查询上的直接反例，不可外推为所有数据库/长查询都不适合 EXPLAIN 门控。

**决策**：暂不把“每次请求都生成所有候选计划”作为可部署策略。下一轮研究应先问能否复用/缓存候选计划、通过低成本筛选减少候选配置，或仅对预测风险高的查询触发计划级检查；只有把选择性规划成本计入后仍有净收益，才值得扩大基准。

## 第五轮：按风险触发 EXPLAIN 与缓存摊销情景（2026-12-04）

沿用同一 22 条 TPC-H 查询与 SF0.02→0.05 split。SQL-only kNN 先给出低成本动作预测；训练阶段按 query 分组 LOO 联合选择风险阈值、SQL/plan margin 与 Top-k，测试阶段仅在触发后读取 default + Top-k 对应计划，并只计入这些请求的 EXPLAIN statement 时间。另测训练集 p50/p75 风险阈值作为固定触发基线。完全不触发的 SQL-only 门控是零计划成本对照。

- 联合训练调参选出的策略在 LOO 上触发率 0%；SF0.05 上也没有触发，重现 SQL-only 基线（加速 1.1865×、回退 0%、最差慢 1.097×）。这说明当前小样本没有给出“值得调用 EXPLAIN”的训练证据，不是风险触发计划门控已获验证。
- 训练集 p50/p75 阈值在测试集分别触发 91–95.5% 查询；Top-1/2/4 策略的 E2E 加速仅约 0.60–0.69×，E2E 回退约 81.8–90.9%。联合调优中非零触发的测试表现也差（0.7045×、72.7% 回退）。触发率高并未换来足够执行收益以抵消计划成本。
- 全候选策略为 0.4588× E2E speedup，95.5% E2E 回退，作为成本上界对照。
- 缓存仅做“同一精确 SQL/参数、SF、统计信息版本、planner 配置重复”的成本摊销情景：全候选成本重复 2/5/10 次后，E2E speedup 约 0.633/0.835/0.943×，仍未转正。没有真实请求轨迹或实测缓存命中率；这不是部署缓存的实验证据。

**结论**：当前数据支持保留 SQL-only 门控，不支持按现有风险分数触发 EXPLAIN；计划复用可能有用，但需要真实重复请求轨迹与缓存失效实现验证，不能用重复次数假设替代命中率。结果详见 `results/pg/plan_gate_report.md` 和 `plan_gate_metrics.json`。

## 第六轮：逐查询决策价值诊断（2026-12-06）

在固定 SF0.02 训练 / SF0.05 测试、冻结 SQL-only margin=-0.04 与 EXPLAIN margin=0.02 后，逐 query 比较两种策略实际选中的动作和 held-out 运行时；不使用预测收益或 oracle 来代替实际策略结果。EXPLAIN 假设需要先生成 9 个候选计划，成本按实际记录的 psql EXPLAIN statement 时间求和。

- 22 条测试查询中，EXPLAIN 有 **12 次改变动作**；其中 7 次执行更快、5 次更慢。但平均配对变化为 **多花 1.03 ms**（SQL-only runtime − EXPLAIN-selected runtime = -1.03 ms），平均 log-gain 差 **-0.0787**。
- 全候选 EXPLAIN 平均成本 **15.87 ms/query**，没有任何查询的执行节省覆盖这笔成本（0/22）；EXPLAIN 相对 SQL-only 的 E2E 几何平均比 **0.387×**，没有一个查询的 E2E 结果优于 SQL-only。
- 动作未变的 10 条查询同样产生完整候选计划成本；这直接说明在动作不改变时，计划信息没有决策收益，成本是纯负担。
- 其中 7 次“执行更快”的动作改变仍不足以覆盖计划成本；动作改变本身不是计划信息有价值的证据，关键是动作改变带来的 held-out 净收益。

**结论**：本试点中 EXPLAIN 确实会改动作，但没有形成足以支付其获取成本的净价值。下一步若要验证“只为少数改变决策的查询取计划”，必须测实际的动态候选获取/早停成本与顺序；当前逐查询全候选数据只能给出上界式成本诊断，不能声称已证明某个子集早停策略有效。


```text
research/lqo-gate/
├── run_pilot.py              # DuckDB 配置矩阵，带看门狗
├── run_pg_pilot.py           # PostgreSQL planner 开关矩阵（psql 内计时）
├── analyze_gate.py           # DuckDB 与旧版通用门控分析
├── setup_pg.py               # 创建隔离的 PostgreSQL TPC-H 试点数据库
├── extract_pg_plans.py       # 采集 EXPLAIN JSON 与估算计划特征
├── analyze_pg_plans.py       # PostgreSQL 特征族消融、门控和含 EXPLAIN 成本评估
└── results/
    ├── runtime_matrix.csv    # DuckDB：308 个测量点（2 次 timeout）
    ├── gate_metrics.json
    ├── gate_report.md
    └── pg/
        ├── runtime_matrix.csv   # PostgreSQL：396 个测量点，0 timeout
        ├── raw_timings.json
        ├── gate_metrics.json
        └── gate_report.md
```

## 复现

```bash
# PostgreSQL：本地 postgres:16-alpine 镜像；setup 只移除/创建命名的 lqo-pg 试点容器
python -I -X utf8 research/lqo-gate/setup_pg.py --force
python -I -X utf8 research/lqo-gate/run_pg_pilot.py --repeats 5 --timeout 2.5
python -I -X utf8 research/lqo-gate/extract_pg_plans.py
python -I -X utf8 research/lqo-gate/analyze_pg_plans.py
# 实验结束后清理唯一试点容器
# docker rm -f lqo-pg

# DuckDB
python -I -X utf8 research/lqo-gate/run_pilot.py --repeats 7 --timeout 4
python -I -X utf8 research/lqo-gate/analyze_gate.py

# PostgreSQL（需本地 postgres:16-alpine 镜像与已加载数据）
python -I -X utf8 research/lqo-gate/run_pg_pilot.py --repeats 5 --timeout 2.5
python -I -X utf8 research/lqo-gate/analyze_gate.py \
  --matrix research/lqo-gate/results/pg/runtime_matrix.csv \
  --queries research/lqo-gate/results/pgdata/queries.json \
  --outdir research/lqo-gate/results/pg --label "PostgreSQL planner switches"
```

首次运行 DuckDB 会加载 `tpch` 扩展；PostgreSQL 数据由 DuckDB 导出 CSV 后 `COPY` 载入（建表/索引脚本见实验记录）。

## 下一步（按选择性规划结果修正）

1. 不部署当前 margin-proximity 风险触发器：在本轮固定阈值基线上，触发率 91–95.5%，E2E speedup 约 0.60–0.69×；联合选择有 77.3% 触发，E2E 约 0.70×，都劣于零触发 SQL-only。
2. 若研究缓存，先获取真实重复请求轨迹，明确 SQL/参数/SF/统计信息版本/planner 配置的缓存键与失效规则，再测命中率和冷/热混合 E2E 成本；目前 1/2/5/10 次重复只是假设情景。
3. 若继续风险触发，需改用可校准且成本低于 EXPLAIN 的风险信号，扩充独立查询模板；预注册 E2E 净收益与回退阈值，训练/验证/测试按模板分组。
4. 当前直接决策：对本数据规模保留 SQL-only 门控；不为短查询生成所有或多数候选 EXPLAIN。

## 效度威胁

- 22 条查询、两个小尺度，统计功效有限；kNN 远弱于论文中的学习模型。
- 时间受缓存、后台负载与线程调度影响；中位数与 bootstrap 只能部分缓解。
- TPC-H 查询为固定参数，未覆盖参数敏感性。
- PostgreSQL 数据为内存库 + 单机容器，未覆盖并发与冷缓存。
- DuckDB 的优化器开关与 PostgreSQL 计划提示不是同一动作空间，结论不可直接外推。