# OPEN RESEARCH 2.2 MASTER PLAN — Mechanistic Identification and Predictive Molecular Microphysics

- 日期：2026-12-17
- 历史基准：Repo A `0fcac62`；启动时远端同步确认
- 第二仓库：历史只读锚点 `617be6c`；最新已提交 `0e048bc`（`design03`，只读使用其已提交结果；工作区未提交改动不作证据）
- 阶段定位：从“发现现象/统计框架”进入**竞争机制识别 + 最小区分性计算 + 独立预测**
- 保留：全部历史负结果、STRICT-48、H701–H703 FAIL、OR-P6 FAIL、Gate1 NOT_PASSED、T6 不启动

## 1. 阶段目标

1. 独立复审 2.1 并修正错误解释（特别是 Pair A 的平均截距解释）；
2. 用第一批 6–8 分子小规模区分性计算，分离：
   - 净电荷/反应场 vs 局域电场/极化 vs Li 特异性配位/电荷转移 vs 几何弛豫；
3. 建立可预测的响应迁移理论，并用独立变量预测响应误差/边界；
4. 检查低能构象搜索 vs 完整系综的计算充分性；
5. 还原态合法性诊断（diffuse/STAB/adiabatic/explicit EA）；
6. 显式配位/多体/非加和与 DEC C2 完整性；
7. OR-P5 分阶段确认设计与 552 碳酸酯候选审计；
8. 跨仓库 2.2 接口；
9. 文献查新与开放理论探索。

## 2. 工作包

| WP | 优先级 | 内容 | 本轮状态 |
|---|---|---|---|
| **WP0** | P0 | 2.1 独立复审；Pair A 更正；电子态/轨道/符号/构象/电荷/合法性复核 | 已执行（零新计算） |
| **WP1** | P0 | 环境响应：共同势移 vs 内部电子结构重排；核心轨道/密度/偶极/极化率 | 待执行（用首批 ORCA） |
| **WP2** | P0 | 净电荷、局域电场、Li/Na/点电荷/自由基/冻结构型对照计算 | **首批 6 分子已启动** |
| **WP3** | P0 | 响应迁移理论的独立预测；SNR/残差/环境斜率；九条冻结预测 | 待执行（零新计算 + 首批计算） |
| **WP4** | P0/P1 | 构象搜索充分性 C0–C3；TMP/异常/柔性/刚性 | 待执行（零新计算为主） |
| **WP5** | P1 | 还原态合法性诊断（diffuse/STAB/adiabatic/explicit）；Li 电荷异常 | 待执行（小计算/审计） |
| **WP6** | P1 | 显式配位、DEC LiMR+、C2 完整性、S2/S4 方法敏感性 | 待执行（DEC LiMR+ 计算） |
| **WP7** | P1/P2 | OR-P5 分阶段确认；552 碳酸酯审计；12–20 诊断 | 待执行 |
| **WP8** | P0 | 跨仓库微观物理接口 2.2；L0–L4 分层；读取 Repo B design03 | 待执行 |
| **WP9** | 常驻 | 开放理论探索、文献查新、新问题 | 持续 |

## 3. 第一批计算设计（WP2）

分子（6 个，覆盖家族/负对照）：
- DMC（线性碳酸酯）
- DME（醚）
- AN（腈）
- DMF（羰基/酰胺）
- TMP（含磷）
- n-Hexane（非配位负对照）

每个分子 7 个对照 × 2 环境（gas, SMD(water)），共 **84 个单点**：
- `A_neutral`：中性分子。
- `B_pc`：中性 + 外部 +1 点电荷（Li 位置，1.9 Å）。
- `E_li_frozen`：中性几何 + Li⁺（charge +1, mult 1）——即 C/E 冻结构型。
- `F_li_relaxed`：xTB 弛豫的 LiM⁺ 几何（charge +1, mult 1）。
- `D_na_frozen`：中性几何 + Na⁺（同 Li 位置）。
- `G_cation`：中性几何，charge +1, mult 2（自由基阳离子）。
- `H_pc_far`：外部 +1 点电荷在 3.8 Å（距离/场强对照）。

计算方法：ORCA 6.1.1 `r2SCAN-3c TightSCF`，gas 或 `SMD(water)`；`%pal nprocs 4`；
保留输入/输出/几何/点电荷文件。
**边界**：点电荷/Na⁺ 与真实 Li⁺ 的连续介质空腔/反应场/电子态不完全相同；
不能直接做唯一物理贡献减法；先做对照与敏感性。

## 4. HPC 与计算价值策略

- 本阶段先用本地 ORCA（小规模 SP）做第一批；记录作业目录、核心数、walltime、状态。
- 不启动 552 碳酸酯全批或 77–105 正式 OR-P5 确认；如需扩展先做价值/合法性/预算评估。
- 第一批结束后由 Lead 评估：是否区分竞争机制、是否获得有效电子态、方法依赖、预测价值、
  成本；再决定第二批。
- 所有实际计算保留原始输出；HPC 台账 `HPC_RESOURCE_LEDGER.csv` 记录作业。

## 5. 独立验证与证据等级

- 历史数据再分析 / 内部稳健性 / 新计算验证 / 独立分子验证 / 独立方法验证 / 独立实验验证
  严格分开。
- 2.1 的九条冻结预测不修改；新预测另立版本（`INDEPENDENT_PREDICTION_RESULTS.csv` 记录
  2.2 检验结果与原预测状态）。
- 不使用待预测的真实响应误差反向构造预测描述符。

## 6. 交付（核心文件）

`OPEN_RESEARCH_2_1_INDEPENDENT_AUDIT.md`、`ELECTROSTATIC_REFERENCE_AUDIT.md`、
`CHARGE_FIELD_COORDINATION_DECOMPOSITION.md`、`RESPONSE_TRANSFERABILITY_THEORY.md`、
`CONFORMATIONAL_SUFFICIENCY_REPORT.md`、`REDUCTION_STATE_DIAGNOSTICS.md`、
`MANY_BODY_RESPONSE_REPORT.md`、`ORP5_SEQUENTIAL_DESIGN.md`、
`CROSS_REPO_HANDOFF_2_2.md`、`INDEPENDENT_PREDICTION_RESULTS.csv`、
`HYPOTHESIS_REGISTER_2_2.md`、`NOVELTY_AND_COMPETING_THEORIES.md`、
`HPC_RESOURCE_LEDGER.csv`、`OPEN_RESEARCH_2_2_FINAL_REPORT.md`。

## 7. 启动状态

- WP0 独立复审已执行（`outputs/physics_completion/open_research_2_2/wp0_20261217/`）。
- WP2 首批 6 分子 ORCA 作业已启动（`work/or_2_2/batch1/`）。
- 其余 WP 同步推进；不等待所有计算才写理论/接口。
