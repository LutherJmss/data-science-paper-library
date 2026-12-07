# PostgreSQL LQO 门控：逐查询决策价值诊断

- Split：SF 0.02 train → SF 0.05 test；同 22 个查询 ID，仅代表 scale-transfer。
- Plan key coverage 100.0%；cost key coverage 100.0%；timeouts 0.
- SQL-only margin=-0.04、EXPLAIN margin=0.02 为冻结的训练侧配置；本诊断不在 SF0.05 调 margin/选策略。
- 在 22 个配对查询中，EXPLAIN 改变动作 12 次；其中执行更快 7 次、更慢 5 次。
- 配对平均 delta（SQL-only runtime − EXPLAIN-selected runtime）=-1.03 ms；EXPLAIN 选中动作平均 log-gain delta=-0.0787。
- 全候选 EXPLAIN 平均成本 15.87 ms/query；改选带来的执行节省覆盖成本 0/22 queries；EXPLAIN/SQL-only E2E 几何平均比=0.387×。
- 实际配对收益取自 held-out timing matrix，不使用预测 gain 或 oracle 决策；oracle 不参与本诊断。
- EXPLAIN `Time:` 是 psql statement elapsed；Docker/psql query-session wall 单独记录，不解释成纯 server planning CPU。

## 每查询决策与结果
完整精度、timeout 标志和成本数据见 `plan_gate_metrics.json` 的 `decision_value_diagnostic.per_query`。成本列是为本次决策生成全部 9 个候选计划的费用；未实测动态早停子集成本，不能从此表声称按需早停已验证。

| Query | SQL-only 动作 | EXPLAIN 动作 | 改变 | SQL-only runtime(ms) | EXPLAIN runtime(ms) | 配对节省(ms) | 全候选 EXPLAIN(ms) | 净节省(ms) |
| ---: | --- | --- | :---: | ---: | ---: | ---: | ---: | ---: |
| 1 | no_indexscan | default | 是 | 62.71 | 60.89 | +1.82 | 7.90 | -6.08 |
| 10 | no_hashjoin | no_seqscan | 是 | 12.43 | 13.08 | -0.65 | 14.46 | -15.10 |
| 11 | no_mergejoin | default | 是 | 4.31 | 4.11 | +0.20 | 13.38 | -13.18 |
| 12 | low_work_mem | default | 是 | 22.68 | 22.26 | +0.42 | 9.96 | -9.54 |
| 13 | no_indexscan | default | 是 | 20.34 | 19.94 | +0.40 | 7.59 | -7.19 |
| 14 | no_hashjoin | no_hashjoin | 否 | 4.66 | 4.66 | +0.00 | 8.10 | -8.10 |
| 15 | no_hashjoin | no_hashjoin | 否 | 5.61 | 5.61 | +0.00 | 8.19 | -8.19 |
| 16 | no_hashjoin | default | 是 | 10.82 | 11.07 | -0.25 | 27.59 | -27.84 |
| 17 | no_seqscan | no_seqscan | 否 | 3.77 | 3.77 | +0.00 | 8.49 | -8.49 |
| 18 | no_seqscan | low_work_mem | 是 | 62.83 | 54.93 | +7.90 | 15.70 | -7.80 |
| 19 | no_bitmapscan | no_bitmapscan | 否 | 3.07 | 3.07 | +0.00 | 11.09 | -11.09 |
| 2 | no_mergejoin | default | 是 | 12.38 | 12.00 | +0.38 | 18.08 | -17.70 |
| 20 | no_bitmapscan | default | 是 | 4.50 | 21.83 | -17.33 | 32.82 | -50.14 |
| 21 | no_mergejoin | no_mergejoin | 否 | 14.97 | 14.97 | +0.00 | 20.47 | -20.47 |
| 22 | no_mergejoin | no_mergejoin | 否 | 3.36 | 3.36 | +0.00 | 23.79 | -23.79 |
| 3 | default | default | 否 | 18.18 | 18.18 | +0.00 | 12.49 | -12.49 |
| 4 | default | default | 否 | 7.52 | 7.52 | +0.00 | 9.32 | -9.32 |
| 5 | no_mergejoin | no_mergejoin | 否 | 10.31 | 10.31 | +0.00 | 26.01 | -26.01 |
| 6 | no_indexscan | no_indexscan | 否 | 10.17 | 10.17 | +0.00 | 5.08 | -5.08 |
| 7 | no_mergejoin | default | 是 | 13.96 | 13.86 | +0.10 | 18.81 | -18.70 |
| 8 | no_mergejoin | default | 是 | 13.85 | 14.43 | -0.58 | 23.54 | -24.12 |
| 9 | no_nestloop | default | 是 | 38.76 | 53.80 | -15.04 | 26.31 | -41.35 |

## 风险触发与缓存敏感性（次级诊断）

- 风险阈值、Top-k 和 margin 仅由 SF0.02 的 query-grouped LOO 决定；测试 SF 不调参。
- 风险分数为 SQL-only 最佳候选下置信界超过门槛的幅度；只有触发后才读取候选计划。
- cache 情景严格要求精确 SQL/参数、scale、统计信息版本和 planner 配置一致；无真实请求轨迹，重复次数仅做情景分析。

| 策略 | 触发率 | 平均请求计划数 | 执行 speedup | E2E speedup | E2E回退率 | 最差慢化 | E2E计划成本(s/query) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| risk_p50_top1 | 95.5% | 1.91 | 1.0701x | 0.6809x | 86.4% | 2.840x | 0.0064 |
| risk_p50_top2 | 95.5% | 2.86 | 1.0931x | 0.6578x | 90.9% | 3.075x | 0.0074 |
| risk_p50_top4 | 95.5% | 4.77 | 1.0931x | 0.6015x | 90.9% | 3.567x | 0.0093 |
| risk_p75_top1 | 90.9% | 1.82 | 1.0701x | 0.6910x | 81.8% | 2.840x | 0.0061 |
| risk_p75_top2 | 90.9% | 2.73 | 1.0931x | 0.6685x | 86.4% | 3.075x | 0.0070 |
| risk_p75_top4 | 90.9% | 4.55 | 1.0931x | 0.6130x | 86.4% | 3.567x | 0.0089 |
| risk_joint_tuned | 77.3% | 1.55 | 1.0692x | 0.7045x | 72.7% | 2.840x | 0.0055 |
| risk_never_trigger | 0.0% | 0.00 | 1.1865x | 1.1865x | 0.0% | 1.097x | 0.0000 |
| sql_only_baseline | 0.0% | 0.00 | 1.1865x | 1.1865x | 0.0% | 1.097x | 0.0000 |
| all_candidates_always | 100.0% | 9.00 | 1.0931x | 0.4588x | 95.5% | 8.337x | 0.0159 |

## 缓存复用摊销情景（全候选冷计划成本摊销）

| 完全相同请求次数 | E2E speedup | E2E回退率 | 每请求计划成本(s) |
| ---: | ---: | ---: | ---: |
| 1 | 0.4588x | 95.5% | 0.0159 |
| 2 | 0.6326x | 81.8% | 0.0079 |
| 5 | 0.8350x | 63.6% | 0.0032 |
| 10 | 0.9425x | 54.5% | 0.0016 |

## 局限

- 22 个固定 query template、两个小尺度、单一 PostgreSQL 实例；这不是 unseen-query 或跨引擎泛化验证。
- 当前触发信号是未经概率校准的 kNN margin proximity；本轮调参只有 22 个训练折，触发策略选择可能过拟合。
- 缓存只是完全重复请求的成本摊销模型，不是实现或实测命中率；任何数据/统计信息/参数/配置变化必须失效。
- 对短查询，EXPLAIN 成本仍会压过收益；风险策略若训练为零触发，只能说明此小样本未提供值得调用计划的证据。
