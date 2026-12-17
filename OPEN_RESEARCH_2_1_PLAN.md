# OPEN RESEARCH 2.1 PLAN — Physical Origins and Transferability of Chemical Environment Response

- 日期：2026-12-17
- 历史基准：Repo A `3d27995`（OPEN RESEARCH 2.0 最终报告）
- 基线复核（启动时）：
  - Repo A 远端 `origin/codex/wpb5-d6-d8-20261212` = `3d27995`（同步；无新提交）
  - Repo B 只读锚点 `617be6c`（`design02`/`design03`；工作区有未提交改动，**不作为证据**）
- 阶段定位：**Q1/Q2 的物理起源与可迁移性**；OPEN RESEARCH 2.0 是工程性阶段结案，不是科学结题。
- 计算原则：先复用历史数据、零新计算优先；只有在能区分竞争机制且现有数据不足时才做小规模
  诊断/区分计算；正式独立确认必须在冻结设计后进行，并先获得预算/授权。
- 历史负结果：Gate 1 NOT_PASSED、H701–H703 FAIL、OR-P6 FAIL、T6 不启动、STRICT-48 等全部保留。

## 1. 科学问题

- Q1：孤立分子电子结构（轨道/总能量/垂直与绝热/EA/构象/还原态合法性）。
- Q2：环境响应（Li⁺ 配位、净电荷、极化、连续介质、显式溶剂、配位数、构象重分布）。
- Q3/Q4/Q5：与 Repo B 的液相/机器学习/可信筛选接口（本阶段只做第一仓库能负责的部分）。

## 2. 工作包

| WP | 优先级 | 内容 | 初始状态 |
|---|---|---|---|
| **WP1** | P0 | 跨仓库分子身份、描述符、provenance、泄漏审计；CORE239/W21-246 并集（预期 360） | 本轮执行 |
| **WP2** | P0 | 静态量 vs 差分响应量迁移理论：推导 + 经验检验 + 竞争解释（Batt-P30K/RX-392/W21/CORE/ORCA/WPB） | 待做 |
| **WP3** | P0/P1 | 净电荷、极化、Li⁺ 特异性配位起源；Born 型基线；最小区分性计算设计 | 待做 |
| **WP4** | P0 | 参考构象偏差 vs 真实系综统计贡献（G_primary→G_min→G_ensemble；TMP 专项） | 待做 |
| **WP5** | P0 | OR-P5 统计功效与独立确认设计（52 vs 77 等；诊断/中等/完整方案） | 待做 |
| **WP6** | P1 | 还原态/异常电子态合法性（SCF、STAB、自旋、束缚、弥散、垂直/绝热 EA） | 待做 |
| **WP7** | P1 | 显式局域环境与多体响应（DEC C2 补充、历史 method audit、非加和） | 待做 |
| **WP8** | 证据决定 | 独立物理预测与跨家族验证；查看结果前冻结 | 待做 |
| **WP9** | 常驻 | 开放性探索与新假设生成 | 持续 |

## 3. 交付约定

- 新目录：`outputs/physics_completion/open_research_2_1/<wp>_20261217/`
- 文档：`docs/OPEN_RESEARCH_2_1_<WP>_20261217.md`
- 假设登记：`HYPOTHESIS_REGISTER_2_1.md`
- 脚本：`scripts/production/analysis/build_open_research_2_1_*.py`
- 测试：`tests/test_open_research_2_1_*.py`
- 阶段最终交付（§9）：
  `OPEN_RESEARCH_2_1_FINAL_REPORT.md`、`HYPOTHESIS_REGISTER_2_1.md`、
  `PHYSICAL_THEORY_CANDIDATES.md`、`COMPETING_MECHANISMS_MATRIX.csv`、
  `INDEPENDENT_PREDICTION_REGISTER.csv`、`ELECTRONIC_STATE_VALIDITY_AUDIT.md`、
  `CONFORMATIONAL_DECOMPOSITION_REPORT.md`、`POWER_AND_COMPUTE_BUDGET.md`、
  `CROSS_REPO_HANDOFF_2_1.md`、`OPEN_QUESTIONS_AND_NEXT_RESEARCH.md`、
  `REPRODUCIBILITY_MANIFEST.json`

## 4. 证据与假设纪律

- 假设状态：PROPOSED / EXPLORATORY / SUPPORTED_WEAK / SUPPORTED_CONDITIONAL /
  SUPPORTED_STRONG / CONTRADICTED / INCONCLUSIVE / NOT_IDENTIFIABLE / METHOD_LIMITED。
- 不把统计不显著等同于理论被否定；不把探索性发现冒充独立确认；不改门槛提高支持率；
  修改假设必须保留历史版本。
- 恒等式/会计关系（D_coord 分解、δ 状态会计、翻转条件）不是预测理论。
- 方法属于观测/近似层，不与物理状态变量混为一谈；不同方法/定义不得直接混合做显著性比较。
- 所有关键数字由脚本从真实产物复算；不复制历史报告数字。

## 5. 启动状态

- WP1 已开始（身份/描述符/泄漏审计）。
- WP2/WP4/WP5 可并行复用历史数据。
- 需授权/预算的新计算（WP6/WP7/OR-P5 确认）先形成区分性设计与成本评估，再决定是否请求确认。
