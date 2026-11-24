# R4 — 统计与决策审查报告

**审查员角色：** R4（统计与决策）
**仓库：** `电解液溶剂HB-Code` · 分支 `codex/coverage-v4-freeze-20261107` · HEAD `93a09e9ab3f941599f5babeb4d6ffbb57d381110`
**生成时间：** 2026-11-24
**性质：** 只读审计 + 离线统计复算。**未提交任何 HPC / ORCA / xTB 作业；未修改任何冻结文件、正式生产表、阈值；未删除任何证据；未编造任何区间。**
**复算脚本：** `docs/handoffs/a_v2_closeout_20261124/r4_offline_stats.py`（纯离线、只读、`numpy` + `csv`/`json`）
**完整输出：** `docs/handoffs/a_v2_closeout_20261124/r4_offline_stats.out.txt`

> 本报告所有数字均由本会话从盘上冻结产物**重新读取并重算**，未采信 Prompt 或既往报告给出的快照。
> 凡「不可估计」处，报告写「不可估计」，不插值、不补数、不扩大分母。

---

## 0. 总体裁决

| 项 | 裁决 |
|---|---|
| A13 的 `INCOMPARABLE_OPERANDS` 判定（2.906 vs 3.851） | **PASS** — 独立复现，且实际比 A13 的表述更严重 |
| 该判定在仓库内被真正执行 | **FAIL** — `FINAL_VERDICT.json` 的 T1 头条裁决仍以 `2.906 < 3.851` 为唯一理由 |
| estimator circularity（T1/T6a/T6b）定义性状态 | **PASS** — 代数证明 + 8 个 block 逐对复算全部成立 |
| `f_robust_inv = 0` 已停止作为独立经验证据 | **FAIL（部分）** — 4 处产物（含本周期正式 WP3 输出）仍把它当观测值列出，无 T6a 注记 |
| `f_robust_inv = 2` 侧（`pair_evidence.csv`）口径 | **PASS_WITH_LIMITATION** — 是另一套约定，单列、已声明 |
| S2 分子 bootstrap 的显著性可被来源聚类检验 | **HOLD** — 来源数 = 1，**不可估计** |
| `wp5_full_target_pool_evaluated` 的真实值 | **PASS** — 实测 **false**，理由逐字可复现 |
| 控制回放是否被冒充正式回放 | **FAIL（命名层）** — 数据层干净，命名/条目层有实质泄漏 |
| 7 条 `HOLD_NEEDS_DECISION` 主张的卡点 | **2 条真科学卡点（C04/C17）、1 条口径命名（C09）、3 条纯账务（C08/C21/C22）、1 条条件已消失（C26）** |
| 平均 MAE 式读数是否被用于判断筛选价值 | **PASS_WITH_LIMITATION** — 冻结表诚实（19/32），但平均列给出 31/32 的误读入口 |

**一句话：** 统计层的核心判定（不可比操作数、定义性零、全池未评估）**全部成立且可复现**；问题出在**判定没有被下游执行**——头条结论、plan-completion 条目名、周报表格仍在用被判为无效的操作数、被判为定义性的零、被判为子池的控制回放。这不是统计错误，是**裁定与引用之间的断裂**。

---

## 1. 审查范围与方法

| 项 | 内容 |
|---|---|
| 输入 | `AB_index.json`、`AB_axis_endpoint.csv`、`AB_round_summary.csv`、`AB_candidate_rounds.csv`、`plan_compliance.{md,csv}`、`A13_refinement_verification.json`、`science_claim_correction_matrix.csv`、`FINAL_VERDICT.json`、`METHOD_AXIS.json`、`COORDINATION_EFFECT.csv`、`pair_gap_sensitivity.csv`、`GEOMETRY_STRATIFIED_ANALYSIS_V2.json`、`pair_evidence.csv`、`frozen_rung_ladder.csv`、`EVIDENCE_MATRIX_18x4.{csv,summary.json}`、`estimator_circularity.json`、`production_ensemble_labels.csv`、`production_ledger.csv` |
| 方法 | 从冻结产物重算：排序/边界间距、泛函轴逐对位移与其比值、双源 σ 恒等式、discordant pair 计数、分子 bootstrap、层间离散度、停止预算联合达成的逐格判定 |
| 未做 | 未重算任何 DFT/xTB 量；未对缺失的逐对数值做插值；未把 8 分子 cohort 的位移外推成 12/17 分子 cohort 的区间 |
| 统计口径纪律 | ① 只在**同一 cohort、同一层、同一算子类型**内比较；② 报 bootstrap 必报重采样单位；③ 报比例必报分母；④ 样本不足报「不可估计」 |

---

## 2. 被审主张逐条裁定

> `verdict` 取值域：`PASS` / `PASS_WITH_LIMITATION` / `HOLD` / `FAIL`。
> `evidence_id` 是本报告内唯一、可回溯到文件行/sha 的证据编号。

| claim_id | evidence_id | verdict | reason | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|
| **R4-01** A13 判定 `2.906` 与 `3.851` 为 `INCOMPARABLE_OPERANDS` | `E-A1` | **PASS** | 独立复现：`2.905816` = L2 系综 12 分子 EC(190.9570)−PC(188.0512)；`3.851481` = 8 分子方法审计 cohort 的 S2→S4 绝热逐对位移，最大对为 **EC–DME(C04–C08)**。三者不同（cohort 12 vs 8、pair EC–PC vs EC–DME、layer 系综自由能 vs 单构型绝热单点）。**A13 的三条 `checks` 全部为 false，判定正确** | `A13_refinement_verification.json#operand_comparability`；`CLOSURE_REPORT_20261117.md:682,711`；`METHOD_AXIS.json#functional_axis_adiabatic`；`COORDINATION_EFFECT.csv` | 低（判定本身正确） | 保持 A13 判定，作为 A09 的输入契约 | `.venv\Scripts\python.exe docs\handoffs\a_v2_closeout_20261124\r4_offline_stats.py` §A1–A3 |
| **R4-02** 该判定已被下游执行 | `E-A2` | **FAIL** | `FINAL_VERDICT.json` 的 `selection_conclusions[0]`（T1，scope 明写 "main set, 12 molecules"）的 `verdict=TOP2_STABLE_THIRD_UNRESOLVED` **唯一理由**就是 `"k=3 margin 2.906 < measured functional pairwise shift 3.851 (adiabatic) / 5.971 (vertical)"`；`CLOSURE_REPORT` 另在 §(1503–1510, 1756–1757) 重复 3 次。A13 的 `consequence` 要求的改写**从未落地** | `work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json:113-115,230`；`CLOSURE_REPORT_20261117.md:727,1503-1510,1756-1757`；`outputs/physics_completion_v2/a00_v1_3/science_claim_correction_matrix.csv`（C10 行） | **高** — 头条裁决 `TOP2_STABLE_THIRD_UNRESOLVED` 建立在一个已被自评为无效的比较上；若审稿人复算会发现"用 28 对的最大值去比另一对分子的边界" | 把 T1 的 `reason` 改写为「不可估计 + 同 cohort 代理证据」二段式（见 §3.2 的替代算子）；`CLOSURE_REPORT` 相应 3 处加勘误；C10 的 `new_evidence` 补一条 `OPERAND_INCOMPARABLE` | §A1–A5；`grep -n "2.906" FINAL_VERDICT.json` |
| **R4-03** 第三席（EC vs PC）在方法轴上可判定 | `E-A3` | **FAIL** | **PC (C05) 从未进入方法审计 cohort**。`METHOD_AXIS` 的 28 行只含 `{C01,C02,C04,C08,C13,C14,C16,C17}`；EC–PC 那一行**不存在**（0 行）。因此「第三席在方法轴上 UNRESOLVED」在数据上**不可估计**——既不能证伪也不能证实 | `data/metadata/physics_completion_set.csv`（method_audit 块 = 8 分子）；`METHOD_AXIS.json`；`pair_gap_sensitivity.csv`（28 行） | **高** — 一个不可估计的量被写成了"已判定未解析" | T1 改为 `THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS`；若必须判定，需把 PC 补进方法审计（**新的量化计算，未授权**） | §A3：`EC-PC is row-present? False` |
| **R4-04** estimator circularity 的定义性状态（T1/T6a/T6b/T7） | `E-B1` | **PASS** | 从 `outputs/week4,p2/week5` 的 `pair_differences` 逐对重算：`max abs(σ − abs(dA−dB)/√2) = 8.882e-16 eV`（4 个 rung × 2 轴 = 8 block）；`z=1.0` 下双方解析 504 对中 **discordant = 0**；代数上 `z* = 1/√2 = 0.7071067811865475 < 1.0 < 1.96` ⇒ `ROBUST_INVERSION` **不可能**。三条定理全部独立成立 | `outputs/week27/estimator_circularity.{json,md}`；`docs/49_round3_adversarial_audit.md:37-41`；`src/electrolyte_ranking/uncertainty.py:159+` | 低（结论已被正确记录） | 保留；把 `z*` 与分母写进每处引用 | §B0–B1 |
| **R4-05** `f_robust_inv = 0` 已**不再**作为独立经验证据 | `E-B2` | **FAIL** | 仍有 4 处把 0 当观测值列出、**无 T6a/定义性注记**（`FINAL_CONCLUSIONS.md` 与 `统一数据文档.md` 有"≠排序稳定"的**口语化**注记，但都没说它是代数必然；`outputs/week40/**` 与 `frozen_rung_ladder.csv` 连注记都没有）：① `outputs/physics_completion/pair_evidence/frozen_rung_ladder.csv` 的 `f_robust_inversion` 列 10 行全 0；② `outputs/week40/wp3_pair_evidence.json` + `wp3_summary.md`（本周期正式 WP3 产物，10 列全 0）；③ `deliverables/part1/00_项目总览/统一数据文档.md:408`「40 个数全为 0」；④ `FINAL_CONCLUSIONS.md` Q4「两种 σ 约定下 max f_robust_inv = 0.00」＋「没有观察到」——**全仓库 `FINAL_CONCLUSIONS.md` 与 `outputs/week40/**` 中 `T6a` / `estimator_circularity` / `定义性` 三个关键词的命中数为 0**（已 grep 验证） | `outputs/physics_completion/pair_evidence/frozen_rung_ladder.csv:2-11`；`outputs/week40/wp3_pair_evidence.json`；`outputs/week40/wp3_summary.md`；`deliverables/part1/00_项目总览/统一数据文档.md:408`；`FINAL_CONCLUSIONS.md` Q4 | **高** — 这正是 week27 审计 §6.1 明文禁止的用法，且发生在**审计之后**（week40/43 周期）的正式产物里 | ① 在上述 4 处加 `definitional (T6a/T6b), not empirical` 注记；② `frozen_rung_ladder.csv` 增列 `f_robust_inversion_is_definitional=true`；③ 把 week27 §6.1 变成一条断言测试 | §B0–B1；`grep -c "T6a" FINAL_CONCLUSIONS.md` → 0（`定义性` 亦为 0） |
| **R4-06** `pair_evidence.csv` 的 `ROBUST_INVERSION = 2` | `E-B3` | **PASS_WITH_LIMITATION** | 该表 66 对的 `sigma_ev` **只有一个取值** `0.206521142 eV`（66/66 相同），`z=1.0`，`tol_ev=sigma_ev`；即它是**对两个层做固定绝对阈值的符号检验**，不是逐对不确定度。它与 T6a 的失效**无关**（σ 不来自被比较的两个模型），所以 2 不是定理的反例；但 2 也**不是显著性结论** | `outputs/physics_completion/pair_evidence/pair_evidence.csv`（55 STABLE / 9 UNRESOLVED / 2 ROBUST_INVERSION）；`mechanism_cases.md:89`（该 σ 是弛豫位移总体 std，非方法 spread） | 中 — 「2」易被读成"有 2 对鲁棒反转"，实为"2 对超过一个全局常数阈值" | 该列改名为 `state_abs_tol_z1_global_sigma`；论文只引 STABLE/UNRESOLVED 计数与 `mechanism_cases` 的反证（targeted_recheck 不复现负号） | §B1 |
| **R4-07** S2 分子 bootstrap 的显著性可被来源聚类检验 | `E-C1` | **HOLD** | S2（=C15，配位使氧化自由能差增大）的 10/10 是**分子计数**：`effect_L2` ∈ [9.1174(EMC), 26.1058(DEC)]，mean 15.0556，10/10 > 0；i.i.d. 假设下符号检验 p = 2⁻¹⁰ = 9.77e-4。但**来源数 = 1**：全部 10 个分子共用同一泛函（wB97X-D4）、同一基组（def2-TZVPD）、同一溶剂模型（SMD）、同一代码（ORCA）、同一几何协议 ⇒ **来源聚类方差不可估计**（分母 = 1）。分子 bootstrap 只能给分子轴区间 `[11.7682, 18.8198]`（B=2e4，SE=1.8023），**不能替代来源独立性检验** | `work/evidence18_strict_closure_20261116_codex/COORDINATION_EFFECT.csv`；`science_claim_correction_matrix.csv`（C15）；`docs/61_week40_wp3_pair_evidence_mechanism.md:54-58`（已声明方法轴只覆盖电子能层与氧化轴） | 中 — **未发现**任何报告把分子 bootstrap 明确写成"来源独立"；风险是潜在的（S2 表达为 10/10 时读者会默认独立） | 引用 S2 时必须并列：`n_molecule=10, n_source=1, source-clustered SE=NOT_ESTIMABLE`；符号检验 p 只能作为「分子轴」下界 | §C1–C4 |
| **R4-08** 层（L0/L1/L2）轴的不确定度被计入 | `E-C2` | **HOLD** | 层间离散**远大于**分子 bootstrap 宽度：`max abs(effect_L0 − effect_L2) = 6.0062 kcal/mol`（DME）、`median = 1.8442`，而分子 bootstrap `SE = 1.8023`。**层轴恰是主导不确定度，且它不在分子 bootstrap 区间里。** 另 `effect_L1` 最大偏离 5.5861 | 同上 | **高** — 用分子 bootstrap 区间报告 S2 的精度会低估不确定度：层轴最大偏离 6.0062 是分子 bootstrap SE 1.8023 的 **3.3 倍** | S2 的区间必须报成 `[min over layers, max over layers]` 的敏感性带，或明确声明「仅分子轴」；不得把 1.8 的 SE 当作总不确定度 | §C3 |
| **R4-09** τ_b 的 bootstrap CI 口径 | `E-C3` | **PASS_WITH_LIMITATION** | `bootstrap_tau_b_ci` 对 **N 个候选对**做配对重采样；66 对中每个分子出现在 11 对里 ⇒ 对之间**不独立**，把对当可交换会使区间**偏乐观**。仓库已在 `FINAL_CONCLUSIONS.md` Q2 limitation 中自述该缺陷（"10 个点不独立…bootstrap CI 把点当可交换 → 乐观"） | `src/electrolyte_ranking/uncertainty.py:117-156`；`FINAL_CONCLUSIONS.md` Q2 | 中 | 报 τ_b 的 CI 时并列「重采样单位 = 对（重叠），非分子非来源」；若要点估计稳健性，改用分子级 delete-1 jackknife 作交叉核对 | §C4；`uncertainty.py` 读源 |
| **R4-10** 主动学习的 bootstrap 口径 | `E-C4` | **PASS_WITH_LIMITATION** | `AB_index.json#protocol.acq_bootstrap_replicates = 8`。**8 次重复无法支撑 2.5/97.5 百分位区间**（分位点由 8 个顺序统计量决定，分辨率约 1/9）。当前未见用这 8 次报区间，属"参数已冻结但尚无消费者" | `AB_index.json:107-108` | 中 | 若将来要用，至少 2000；当前把该字段标注 `descriptive_only_insufficient_replicates` | §C5 |
| **R4-11** `wp5_full_target_pool_evaluated` 的真实值 | `E-D1` | **PASS** | 实测 **`false`**。`plan_compliance.csv:39` 逐字理由：「`('A','knn_baseline','random') n_pool=11 is not the full 12-molecule cohort`」；`AB_axis_endpoint.csv` 的 `n_pool` 只有 A=11 / B=10 两个取值（32/32 行）；`AB_index.subset_sizes_at_write = {A:11, B:10, target:12}`。`strict_readiness = 5/6` | `outputs/physics_completion/compliance/plan_compliance.{md:47,csv:39}`；`AB_axis_endpoint.csv`；`AB_index.json:11-15` | 低（值正确） | 保持 false；任何"补池后重跑"都必须走正式回放路径（见 §6） | §D1–D2 |
| **R4-12** 控制回放未被冒充正式回放 | `E-D2` | **FAIL** | **数据层干净**：`AB_index.outputs = {is_control_directory: true, acquisition_version: knn_v1}`、`acquisition_version` 32/32 = `knn_v1`、`acquisition_uses_executed_model` 32/32 = `false`、`model_is` 诚实区分 `baseline_not_formal:8 / formal_frozen_predictor:24`。**但命名层有 3 处实质泄漏**：① `plan_compliance` 条目 `wp5_formal_ab_source_consumed` 要求文本写「**正式**严格目标 A/B 回放」、状态 **satisfied**、实测列 `formal_rows=32` —— 它消费的正是一个自声明为 **control** 的目录；② `wp5_two_consecutive_points` 实测列写 `formal_reached=19 of 32 formal rows`，同一行又写 `replay_pool=legacy_18_not_blind`；③ `plan_compliance.csv:39` 的细目把 32 行称 `formal_rows` | `outputs/physics_completion/compliance/plan_compliance.{md:31-33,csv}`；`AB_index.json:93,117-118` | **高** — 这是"控制回放冒充正式回放"的**唯一实际发生形态**：不是伪造数字，而是把 control 目录的完备性通过一个叫 *formal* 的条目报成 satisfied | 条目改名为 `wp5_control_replay_source_consumed`，并把 `AB_index.outputs.is_control_directory` 作为该条目的一等输入；`formal_*` 字样在 `acquisition_version != model_v2` 时一律禁止出现（建议做成断言） | §D1–D2；`grep -n "formal" plan_compliance.csv` |
| **R4-13** `model_v2` 状态：已实现、未正式全池回放；当前 acquisition 固定为 `knn_v1` | `E-D3` | **PASS** | 逐字核实 `AB_index.contract.acquisition_v2_status`：「`model_v2` is IMPLEMENTED and dev-verified … the plan requires the formal full replay to wait for STABLE labels: the products here were produced by the default `knn_v1`, so this index describes the CONTROL run」。代码侧 `scripts/production/analysis/run_wp5_AB_replay.py:102` `ACQ_VERSIONS=("knn_v1","model_v2")`、`:295 _model_v2`、`:500-510` 有拒绝分支；测试 `tests/test_wp5_acquisition_v2.py` 存在。**实测：4 个模型共用同一查询序列（mismatching cells = 0）** ⇒ A/B 变的是**评估模型**，不是 acquisition | `AB_index.json:81-96`；`run_wp5_AB_replay.py`；`tests/test_wp5_acquisition_v2.py`；`tests/test_wp5_model_axis_invariants.py` | 中 — 结论只能表述为「固定 acquisition 下的模型轴比较」，不能表述为「主动学习有效」 | 预注册 `model_v2` 全池回放（标签冻结后），并明确它**会改变每一个已报数字** | §D3 |
| **R4-14** 「不得仅凭平均 MAE 判断筛选价值」 | `E-D4` | **PASS_WITH_LIMITATION** | 冻结表本身诚实：`AB_axis_endpoint.mean_is = "descriptive_statistic_not_stop_budget"`，`metric` 注明是 v3.0 §11.2 集合均值损失，停止结论只由 `stop_budget_status` 给。**但存在一个 12/32 的误读入口**：按 `mean_O_3 ≥ 2/3 且 mean_R_3 ≤ 0.10` 读平均列 → **31/32 通过**；按冻结联合规则（同一批 ≥16/20 回放在**两个连续非耗尽点**同时达标）→ **19/32 达成**。差异 **12 个格全部落在 task B**。此外 32 格在**耗尽端点**（n_T = n_pool）全部 `O_3=1.000 / R_3=0.000 / regret=0.000`——该端点是"把池子全选完"，**零信息量，不得用于比较模型或 acquisition** | `AB_axis_endpoint.csv`；`AB_round_summary.csv`（4800 行） | **高** — 平均列与耗尽端点是两个天然的"显著性制造器" | ① 报告停止预算时只准引 `stop_budget_status`，并附「平均列会读到 31/32」的警告；② 禁止把 n_T=n_pool 端点用作模型比较；③ 比较必须落在**中间预算点**并用 Top-k overlap / regret，而非 MAE | §D4, §D7–D8 |
| **R4-15** 冻结 rung ladder 的队列一致性 | `E-D5` | **HOLD** | `frozen_rung_ladder.csv` 10 行内 `n_molecules` 取 **18 / 12 / 10** 三种（P0→P1、P1→P2 为 18；G1→G2 为 12；C0→C1、C1→C2 为 10），却在同一张表内并列 `top_k_overlap_main`、`selection_regret_main_ev`、`f_robust_inversion`。**跨队列的最大偏移与边界间距被并置在一张表里**（正是本次审查禁止的形态） | `outputs/physics_completion/pair_evidence/frozen_rung_ladder.csv:2-11` | 中 | 增列 `cohort_id`，并按 cohort 分表；禁止跨行比较 regret | §D5（读源）；§B1 |
| **R4-16** C11（cross-set T2，13.153）的扰动比较 | `E-A4` | **PASS_WITH_LIMITATION** | `FINAL_VERDICT:132` 写「13.153 exceeds every measured perturbation **applicable to those molecules**（ensemble ≤1.062, functional ≤5.971/3.851, basis ≤2.051）」。**三个数字是两类算子的混合**：`1.062`（M_plus 逐**分子**系综偏移）与 `2.051`（DMSO 逐**分子**基组替换偏移）是**分子级**量，`5.971/3.851` 是**逐对**位移；而 13.153 是**逐对**边界间距。分子级量要对消一个 pair 间距，最坏需 `2·max abs(δ)`，故 1.062/2.051 若用来"上界" pair 间距会**低估威胁至多 2×**。结论方向仍成立（13.153 远大于 5.971），但措辞"applicable to those molecules" 对 5 个扩展分子**无测量可适用** | `FINAL_VERDICT.json:132`；`CLOSURE_REPORT_20261117.md:710,1477-1478`；`METHOD_AXIS.json#basis_axis_adiabatic.per_molecule_basis_effect_kcal` | 中 | 只保留**逐对**量（3.851/5.971）作为与 pair 间距可比的扰动尺度；分子级量移入单独的敏感性表并注明"单位不同"；"applicable to those molecules" 改为「在已测的 8 分子方法 cohort 上」 | §A4–A5；`CLOSURE_REPORT:710` |
| **R4-17** 交付报告与冻结表的标签一致 | `E-E1` | **FAIL** | `docs/physics_completion_final_report.md` **三处**（L27、L31、L51）写主集系综 `accepted 34 / limited 14 / provisional 0`（L31 另写"前者 34/48"）；冻结表 `production_ensemble_labels.csv` 为 **45 accepted / 2 limited / 1 provisional**（48 位置）。C02/C03 已在 claim matrix 里被 REVISED，但**该交付文档未重生成**。*与 R2 的 D12 独立同结论* | `docs/physics_completion_final_report.md:27,31,51`；`outputs/physics_completion/ensembles/production_ensemble_labels.csv`；`science_claim_correction_matrix.csv`（C02/C03） | **高** — 主交付文档的系综状态与冻结表差 11 个位置，且 L31 直接推出"总闸门未通过"的强度被高估 | 由冻结表重建该段（`plan_compliance` 已有现算脚本，直接重跑即可）；若保留旧代际数字，须加代际横幅；不得手改 | 重跑 `.venv\Scripts\python.exe scripts\wp_production\build_plan_compliance.py` 后比对 |

**裁决分布：** PASS 4 · PASS_WITH_LIMITATION 5 · HOLD 3 · FAIL 5。

---

## 3. 不可比操作数清单

> 判据：只有当两个数**同一 cohort、同一 layer、同一算子类型（逐对 vs 逐分子 vs 最大值 vs 单个间距）**时，才允许相减、相比或"大于/小于"。

### 3.1 清单

| # | 被比较的两个数 | 声称的关系 | 出问题的维度 | 实际身份（本次实测） | 结论 |
|---|---|---|---|---|---|
| **U1** | `2.906` vs `3.851` | "边界间距 < 泛函位移" ⇒ 第三席 UNRESOLVED | **cohort**（12 vs 8）、**pair**（EC–PC vs EC–DME）、**layer**（L2 系综自由能 vs 单构型绝热单点）、**算子**（单个相邻间距 vs 28 对最大值） | 2.905816 / 3.851481 | **不可比**（A13 判定正确） |
| **U2** | `2.906` vs `5.971` | 同上（vertical 版） | 同 U1；且 `5.971` 的最大对是 **DMC–AN(C01–C16)**，与第三席毫无关系 | 2.905816 / 5.970929 | **不可比** |
| **U3** | `2.906`（12 分子）vs `4.84`（7 分子） | 两个"Top-3 边界间距" | **cohort**（12 vs 7）且**座位不同**：12 分子表里第 3–4 是 **EC–PC**；7 分子 clean 表里第 3–4 是 **PC–TMP**，Top-3 = {AN, EC, PC}（DMC 被排除） | 2.905816 vs 4.8367 | **不可比**；README 与冻结表并列会造成"边界很宽"的错觉 |
| **U4** | `13.153` vs `1.062 / 2.051` | "扰动 < 边界间距" | **算子类型**：`1.062`（M_plus 逐分子系综偏移）、`2.051`（DMSO 逐分子基组替换）是**分子级**；`13.153` 是**逐对**间距。分子级上界对 pair 间距**低估 2×** | 13.153 / 1.062 / 2.051 | **类型不可比**（结论方向仍成立） |
| **U5** | `f_robust_inv = 0`（两臂 σ）vs `ROBUST_INVERSION = 2`（全局常数 σ） | "0 vs 2 无法调和" | **估计量约定**：前者 σ 由被比较的两模型自身定义（T6a 恒为 0）；后者 σ 是 66 对共用的一个常数 0.206521142 eV | 0（8 block）/ 2（66 对） | **不同约定**；两个数都不是显著性结论 |
| **U6** | `mean_O_3 ≥ 2/3` 读数 vs 冻结联合停止规则 | "达到停止预算" | **口径**：平均列是逐点回放频率；冻结规则要求同批 ≥16/20 在**两个连续非耗尽点**同时达标 | 31/32 vs 19/32 | **不可替代**；只准引后者 |
| **U7** | n_T = n_pool 端点（`O_3=1.000, R_3=0.000`）vs 中间预算点 | "模型/acquisition 无差别或全优" | **端点退化**：选完全池必然 O_3=1、regret=0 | 32/32 格均为 1.000/0.000 | **零信息量，禁止用于比较** |
| **U8** | `frozen_rung_ladder` 的 10 行 | "同一张表内的排序稳定性" | **cohort**：n = 18 / 12 / 10 混排 | 18,18,18,18,12,12,10,10,10,10 | **跨队列并置** |

### 3.2 替代算子（本次给出的唯一可比形式）

**要点：与"边界间距"可比的扰动必须是"逐对位移"，且必须对被比较的那一对本身取比值，而不是拿全体最大值去比。**

- 在唯一的同层逐对表（`pair_gap_sensitivity.csv`，方法审计 8 分子、绝热腿、S2 = wB97X-D4/def2-TZVPD → S4 = PBE0-D4/def2-TZVPD，**同一几何、同一基组**）上重算：

| 统计量 | 值 |
|---|---|
| 对数 | 28 |
| 符号翻转的对数 | **0** |
| `abs(shift) / abs(gap)` 中位 / p90 / 最大 | 0.0900 / 0.3565 / **0.4870** |
| 消耗自身间距 >50% 的对数 | **0** |
| `abs(shift) > 2.906`（绝对值判据会点名的对） | 4 对：DMC–DME(3.6136, ratio 0.103)、DMC–SL(2.9455, ratio 0.392)、**EC–DME(3.8515, ratio 0.102)**、EC–SL(3.1834, ratio 0.310) |
| cohort 内最小相邻间距 DMC–EC | gap −2.7488，shift −0.2379，ratio **0.087** ⇒ **不翻转** |
| **EC–PC** | **该行不存在** ⇒ **不可估计** |

- **正确表述：** 在已测的 8 分子方法 cohort 上，泛函轴最多消耗任一对自身间距的 **48.7%**，**0/28 对翻转**；因此"最大值 3.851 > 某间距 2.906"**不构成**对该间距的威胁——3.851 所属那对的间距是 37.916，比值仅 0.102。
- **EC–PC 那一席：** 不可估计。补 PC 进方法审计 = 新的量化计算 = **当前未授权**。
- **可用的有界代理（必须标注为外推）：** 在已测的比值包络（最大 0.487）下，2.906 的间距需要 1.415 kcal/mol 以上的逐对位移才会翻转；观测到的逐对位移上限 3.851 超过它，但该上限来自另一对分子且自带 37.9 的分母。**这是外推，不是测量**，写入报告时必须与"不可估计"并列。

---

## 4. 7 条 `HOLD_NEEDS_DECISION` 主张的卡点说明

> 来源：`outputs/physics_completion_v2/a00_v1_3/science_claim_correction_matrix.csv`（7/7 已核，`status == HOLD_NEEDS_DECISION` 精确为 C04, C08, C09, C17, C21, C22, C26）。
> **本次独立复核的重要结论：7 条里只有 3 条是真正的科学/裁决卡点，1 条的阻塞条件已消失，3 条是可离线闭合的账务卡点。**

| claim_id | evidence_id | verdict | reason（原表述 → 卡点） | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|
| **C04** | `E-F1` | **HOLD** | **卡点成立。** 原表述：「DMC\|M_plus 与 DMC\|LiM_2plus 是**数值验收**问题」。卡点：冻结表把两态记 `sampling_limited` + `limitation_reason=rescue_budget_exhausted`（`n_qc_failed=2`），而 `FINAL_VERDICT` 记 `E_single_screened_QC_failed` 并给出 `RMSD 0.035–0.048 Å`（M_plus）/`0.043–0.077 Å`（LiM_2plus）的"与保留成员几何重复"证据 ⇒ **"采样预算耗尽"与"候选池里没有新东西"是两种不同结论**，决定"再要预算"还是"这条路走不通"。**本次实测两者都逐字成立** | `production_ensemble_labels.csv`（C01 两行）；`FINAL_VERDICT.json:1815,1822-1823,2106` | 中 — 影响下一次采样预算申请的理由 | 采用 E 类理由并在处置表里同时写两个判据；在分类学修正前不开新数值救援臂。**需 PI 裁决**（科学） | `r4_offline_stats.py` §E；`grep -n "0.0351-0.0483" FINAL_VERDICT.json` |
| **C08** | `E-F2` | **HOLD** | **卡点成立，但可本轮离线闭合（不需 PI 裁决）。** 原表述：「扩展执行 = 20 COMPLETED / 4 NOT_STARTED」。卡点：`EVIDENCE_MATRIX_18x4_summary.json` 与 `EVIDENCE_MATRIX_18x4.csv` 冲突。**实测根因比原诊断更具体**：summary 自声明 schema = `evidence18_position_matrix/v3_geometry_authoritative`（**它自称 v3**），但 `axis_tally.A1_execution` 仍写 `extension6 / COMPLETED: 20, extension6 / NOT_STARTED: 4`，而 v3 CSV 为 `A1_execution = COMPLETED 72/72`。mtime：summary `2026-11-17 20:51`，CSV `2026-11-22 17:10` | `EVIDENCE_MATRIX_18x4_summary.json`；`EVIDENCE_MATRIX_18x4.csv` | 低（纯账务） | **从 CSV 重生成 summary（纯离线，零新计算）**，并在文件内记 supersession；不需要 PI 裁决 | §E2：`A1 execution values = {'COMPLETED': 72}` |
| **C09** | `E-F3` | **HOLD** | **卡点成立，但已降级为「口径命名」（不需新计算）。** 原表述：「`ROBUST_INVERSION = 0`（双源 σ）意味着排序稳定」。卡点：0 与 2 无法调和。**实测已可完整归因**：`0` = 两臂 σ（`outputs/week4,p2/week5` 的逐对 `sigma_ev`，T6a 定义性为零，本报告 §B0 已复算）；`2` = 单列全局常数 σ `0.206521142 eV`（`pair_evidence.csv` 66/66 相同）。**plan v1.2 所要求的"two-source σ"（方法源 + 构象源）工件确实不存在**——`scripts/v2/a00_audit.py:970-975` 的断言与之相符 | `pair_evidence.csv`；`outputs/week4/*decision_stability.json`；`outputs/week5/c1_decision_stability.json`；`scripts/v2/a00_audit.py:967-975` | 中 — 两者都不是显著性结论，但混用会给出相反印象 | 在 claim matrix 里把两个数各自绑定到具名约定；论文**两个都不引**，改引 `mechanism_cases` 的逐例证据 + `targeted_recheck` 的反证（生产几何不复现负号）。**仍需 PI 裁决"引哪个"**，但已不再需要新计算 | §B0–B1；`pair_evidence.csv` distinct sigma = 1 |
| **C17** | `E-F4` | **HOLD** | **卡点成立，且比原表述更严重。** 原表述：「60 主腿共享一套几何协议，故 7 分子 protocol-clean 子集是分析基础」。卡点：README（`2026-11-22 17:28`）写在 matrix v2 上而 matrix 文件是 v3。**本次实测到一处直接矛盾**：`README.md:22` 写 **`Top-3 = {AN, EC, PC}，第 3–4 名间隔 4.84 kcal/mol（L2）/ 5.83（L1）`**，而冻结的 12 分子表是 **`Top-3 = {AN, DMC, EC}`，间隔 2.906**。**两个数都已复现，且座位不同**（4.8367 = 7 分子 clean 的 PC–TMP；2.906 = 12 分子的 EC–PC；见 §3.1 U3）。`5.83` 需 L1 层 d1，本次未复算 ⇒ **不可估计/未复核** | `README.md:22`；`GEOMETRY_STRATIFIED_ANALYSIS_V2.json#d1_L2_ensemble_clean`（n=7, kth_margin 4.8367）；`COORDINATION_EFFECT.csv`；`FINAL_VERDICT.json:113` | **高** — 7 分子子集把占据第 2 席的 DMC 排除掉，于是"Top-3"与"边界间距"同时变了；两份文档并列会造成读者以为边界有 4.84 宽 | 在报告里写死 `cohort` 标签（12 / 7 / 8）；README 增加 supersession 段；**7 分子子集的 4.84 与 12 分子的 2.906 不得放在同一句**。**需 PI 裁决主分析 cohort** | §A1、§A4；`GEOMETRY_STRATIFIED_ANALYSIS_V2.json` |
| **C21** | `E-F5` | **HOLD** | **卡点成立。** 原表述：「18 个母体分子都有中性 InChIKey」。卡点：`data/` 下**无任何 InChIKey 列**；`data/metadata/core_set.csv` 列为 `mol_id,name,smiles,family,role,donor_atoms,…`，无 inchikey；registry 记 `not_available_in_source`，回退到 canonical SMILES | `data/metadata/core_set.csv`；`data/**`（`grep -rli inchikey data/` = 0 命中） | 中 — H1 交接无法构建 | 生成并复核 InChIKey（**离线，RDKit/OpenBabel 即可，不需电子结构计算**）；若决定不生成，则正式把 H1-01 降级为"SMILES-identity"并声明 | `grep -rli "inchikey" data/` → 0；§E |
| **C22** | `E-F6` | **HOLD** | **卡点成立，数量已复核。** 原表述：「72 个位置都登记了电荷/多重度」。卡点：`EVIDENCE_MATRIX_18x4.csv` 中 **20/72** 行的 `charge_multiplicity` 为空（FEC/VC/EA/MA/SN × 4 态）；其余 52 行有值（C22 声称与规范映射一致，本次未逐行复核该映射）。**本次实测 20/72 精确命中** | `EVIDENCE_MATRIX_18x4.csv` | 中 — QC 表有空洞 | 从扩展作业输入里回读并填 20 行；空格保持为 MISSING，**不得填 0/推断** | §E2：`rows with empty charge_multiplicity = 20` |
| **C26** | `E-F7` | **HOLD** | **卡点条件已消失，建议改判 CLOSED。** 原表述：「commit `06fca61` 归档的 coverage-v4 候选与有界回放证据存在于工作树」。卡点（生成时）：「54 个已跟踪文件在工作树中被删除……磁盘上没有字节」。**本次实测 54/54 全部可解释、零字节丢失**：① `git status --porcelain` 的删除数 = **0**；② `work/coverage_fix_20261106/` + `work/coverage_review_20261106/` 共 **53 个文件全部在盘、全部 `H` 标志**；③ 第 54 个 `scripts/wp_production/wp1_audit_src.txt` 看似删除，但 `git show --name-status 93a09e9` 记录为 **`R100` 重命名**到 `scripts/production/ingest/wp1_audit_src.txt`（100% 相似 ⇒ 逐字节相同），该文件在盘上存在 | `work/coverage_fix_20261106/`、`work/coverage_review_20261106/`、`scripts/production/ingest/wp1_audit_src.txt`；git 状态 | 低 — 阻塞条件已不存在 | 在 claim matrix 里把 C26 改判为 `CLOSED`（依据：53 个原地恢复 + 1 个 `R100` 重命名，零字节丢失），并把"恢复动作"写进 A12 复现清单；**不删除任何证据**。*与 R2 的交叉核对*：`review_R2.md` S-27 把第 54 个读作"真删除已入库"，`R100` 证据进一步表明它的字节在新路径上完好 | `git status --porcelain` 删除数 = 0；`git ls-files -v work/coverage_*20261106 \| awk '{print $1}' \| uniq -c` → `53 H`；`git ls-files \| grep wp1_audit_src` → 新路径 |

### 4.1 卡点归类小结

| 类别 | 主张 | 说明 |
|---|---|---|
| **真科学/裁决卡点（需 PI）** | C04、C17 | C04 = taxonomy 选择；C17 = 主分析 cohort 选择（12 / 7 / 8 三者不可混） |
| **口径命名卡点（可离线闭合，仍需一句裁决）** | C09 | 0 与 2 已各自归因，只差"论文引哪个" |
| **纯账务卡点（可本轮离线闭合，无需裁决）** | C08、C21、C22 | 重生成 summary、生成 InChIKey、回读电荷/多重度 |
| **条件已消失** | C26 | 53 个原地恢复 + 1 个 `R100` 重命名，**零字节丢失** |

⇒ `SCIENTIFIC_REPORT_COMPLETE` 的三个 false 中，`HOLD_NEEDS_DECISION = 7` **可以在不新增任何量化计算的前提下降到 2（C04、C17）**；真正的科学阻塞只有 2 条，而非 7 条。

---

## 5. 控制回放 vs 正式回放的边界

### 5.1 边界声明（逐条可核）

| 判据 | 控制回放（当前盘上这一份） | 正式全目标池回放（尚未存在） | 证据 |
|---|---|---|---|
| 目录自声明 | `AB_index.outputs = {is_control_directory: true, acquisition_version: "knn_v1"}` | 必须 `is_control_directory: false` | `AB_index.json:115-119` |
| acquisition 版本 | **`knn_v1`（32/32 行）** | `model_v2`，且 `acquisition_uses_executed_model = true` | `AB_axis_endpoint.csv`；`AB_index.json:81-96` |
| acquisition 是否使用被执行模型 | **`false`（32/32）** | 必须 `true` | 同上 |
| 查询序列 | **4 个评估模型共用同一序列**（mismatching cells = 0） | 每个模型有各自序列 | §D3 |
| 池大小 | **A = 11 / B = 10**（≠ 12） | 每组 `n_pool == 12` | `AB_index.json:11-15`；`plan_compliance.csv:39` |
| 停止预算的效力 | **子池结果**（"a stop point reached on a subset is a subset result by construction"） | 全池验收 | `AB_index.json:13`；`plan_compliance` 的 `pool_note` |
| 规模 | 20 repeats × 4 模型 × 4 acquisition × 2 task = **32 个 endpoint 组合**；`AB_round_summary` 4800 行、`AB_candidate_rounds` 50560 行 | 待预注册 | `AB_index.rows` |
| `wp5_full_target_pool_evaluated` | **`false`** | 达成后转 `true` | `plan_compliance.csv:39` |

### 5.2 本次发现的实际泄漏点（3 处，全部在命名/条目层，数据层干净）

1. **`wp5_formal_ab_source_consumed` = satisfied，实测列 `formal_rows=32`** —— 要求文本是「正式严格目标 A/B 回放（`blind_replay/AB_*`）按自身路径被消费」。它校验的只是「32 行齐、模型身份自洽、无结构非法行」，而所消费目录自声明为 **control**。⇒ 一个 control 目录的**完备性**被记为一个叫 *formal* 的条目**通过**。
2. **`wp5_two_consecutive_points` 的实测列 `formal_reached=19 of 32 formal rows`** —— 同一行还写着 `replay_pool=legacy_18_not_blind`。两个 "formal" 字样都指向控制回放。
3. **`plan_compliance.csv:39` 的细目把 32 行称为 `formal_rows`** —— 下游任何读 CSV 的脚本都会继承这个名字。

> **判断：** 没有发现伪造的数字，也没有发现把 19/32 说成 32/32。风险是**语义的**：一个自声明为 control 的产物，其完整性在一个名为 *formal* 的条目下被报成 satisfied。这正是"控制回放冒充正式回放"能发生的唯一形态。

### 5.3 允许的表述 / 禁止的表述

| 允许 | 禁止 |
|---|---|
| 「控制回放（knn_v1 acquisition，A 池 11 / B 池 10）上，19/32 个 endpoint 组合达到子池停止预算」 | 「正式全目标池回放达成 19/32」 |
| 「固定 acquisition 下，4 个评估模型的模型轴比较」 | 「主动学习有效 / acquisition 有增益」 |
| 「子池上的停止点是子池结果（by construction）」 | 把 19/32 与 `wp5_full_target_pool_evaluated` 并列成"已满足" |
| 「`model_v2` 已实现并在当前子池 dev-verified」 | 「`model_v2` 已完成正式回放」 |

### 5.4 走向正式回放的前置（不可绕过）

1. 标签冻结（ensemble 标签停止移动；当前仍有 2 limited + 1 provisional）。
2. 池补齐到 A = B = 12。
3. 预注册 `model_v2` 全池回放（**会改变每一个已报数字**，必须是一次单独声明的运行，不得原地覆盖 `blind_replay/`）。
4. 输出写入**兄弟目录**（`run_wp5_AB_replay.py:72` 已保证 formal 运行不会覆盖 control）。

---

## 6. bootstrap 与估计量口径（本次专项）

| 编号 | 量 | 重采样单位 | 分母 | 本次结论 |
|---|---|---|---|---|
| **B-a** | S2 配位效应 10/10 | **分子**（n=10） | 10 个 strict-applicable 分子 | 分子轴区间 `[11.7682, 18.8198]`（B=2e4，SE=1.8023）；符号 p=2⁻¹⁰=9.77e-4 **仅条件于 i.i.d. 分子** |
| **B-b** | S2 的来源独立显著性 | **来源** | **n_source = 1** | **不可估计**；不得用 B-a 代替 |
| **B-c** | S2 的层轴离散 | 层（L0/L1/L2，**嵌套非独立**） | 3 层 | `max abs(L0−L2) = 6.006`（DME）、`median = 1.844`；**大于** 分子 bootstrap SE 1.802 ⇒ 分子 bootstrap 低估总不确定度 |
| **B-d** | τ_b 的 CI | **候选对**（66/45/153，同一分子重复出现 11 次） | 对数 | 对间不独立 ⇒ 区间乐观；仓库已自述。建议补分子级 delete-1 jackknife 交叉核对 |
| **B-e** | AB 的 acquisition bootstrap | 未消费 | 8 次重复 | **不足以支撑 2.5/97.5 分位**；标注 `descriptive_only` |
| **B-f** | `f_robust_inv` 的分母 | 双方解析的 pair | 504（z=1）/ 383（z=1.96），8 个 block 求和 | **分母不含"未被两模型同时解析"的对**，故 f_robust_inv 的分母本身是被筛选后的；引用时必须与分母同报 |

**「不可估计」清单（本次明确拒绝插值/补数/扩分母）：**

1. EC–PC 的泛函轴逐对位移 —— PC 不在方法审计 cohort（8 分子无 C05）。
2. S2 的来源聚类标准误 —— 来源数 = 1。
3. README 的 L1 间隔 `5.83` —— 需 L1 层 d1，冻结表未含（只到 L2），**未复核**。
4. `wp5_full_target_pool_evaluated` 的全池值 —— 池 11/10 ≠ 12，**不可由子池外推**。
5. 扩展六分子的方法轴 —— `METHOD_AXIS.cohort_note = "extension six = NOT_AVAILABLE"`。

---

## 7. 复现

```powershell
cd 电解液溶剂HB-Code
git rev-parse HEAD                       # 93a09e9ab3f941599f5babeb4d6ffbb57d381110

# 全部 R4 数字（只读、离线、零新增电子结构）
.venv\Scripts\python.exe docs\handoffs\a_v2_closeout_20261124\r4_offline_stats.py

# 关键单项
git status --porcelain | grep -c "^ D"   # 0  -> C26 条件已消失
.venv\Scripts\python.exe -c "import csv;rows=list(csv.DictReader(open('outputs/physics_completion/pair_evidence/pair_evidence.csv',encoding='utf-8')));print(sorted({r['sigma_ev'] for r in rows}))"
.venv\Scripts\python.exe -c "import csv;rows=list(csv.DictReader(open('work/evidence18_strict_closure_20261116_codex/EVIDENCE_MATRIX_18x4.csv',encoding='utf-8-sig')));print(len(rows), sum(1 for r in rows if not r['charge_multiplicity'].strip()))"
.venv\Scripts\python.exe -c "import json;d=json.load(open('outputs/physics_completion/active_learning/blind_replay/AB_index.json',encoding='utf-8'));print(d['outputs'], d['contract']['subset_sizes_at_write'])"
grep -n "n_pool=11 is not the full 12-molecule cohort" outputs/physics_completion/compliance/plan_compliance.csv
```

---

## 8. 本轮明确未做的事

- 未提交任何 HPC 作业；未运行 ORCA / xTB；未做任何量化计算。
- 未修改任何冻结文件、阈值、正式生产表（`production_ensemble_labels.csv`、`production_ledger.csv`、`EVIDENCE_MATRIX_18x4.csv`、`pair_evidence.csv` 等均只读）。
- 未删除、未移动任何证据；未对 `work/` 下的删除状态做 `git restore`（仅**报告**其当前状态为已恢复）。
- 未把任何 `limited` / `provisional` 升级为 `accepted`；未改写任何 `HOLD_NEEDS_DECISION` 的状态（只给裁决建议）。
- 未用子池结果外推全池；未对任何"不可估计"的量做插值、补数或扩大分母。
- 未运行 `scripts/audit_estimator_circularity.py` 的写盘模式（会重写 `outputs/week27/*`）；改用本报告 §B 的独立重算，等价且零写入。

---

## 9. 三到六句总结

1. **A13 的 `INCOMPARABLE_OPERANDS` 判定完全正确**，而且比它的表述更严重：`3.851` 所属那一对是 EC–DME，其间距是 37.916，比值仅 0.102；而 `2.906` 所属那一对是 EC–PC，**PC 从未进入方法审计 cohort，该位移不可估计**。
2. **但判定没有被执行**：`FINAL_VERDICT` 头条裁决 `TOP2_STABLE_THIRD_UNRESOLVED` 的唯一理由仍是 `2.906 < 3.851`，`f_robust_inv = 0` 也仍在 4 处（含本周期正式的 week40 WP3 产物）被当观测值列出而无 T6a 注记。
3. **统计层的其余核心判定全部成立且可复现**：两臂 σ 恒等式误差 8.88e-16 eV、双方解析 504 对中 discordant = 0、`wp5_full_target_pool_evaluated = false`（逐字理由 `n_pool=11 is not the full 12-molecule cohort`）。
4. **控制回放的数据层是干净的**（`is_control_directory: true`、`knn_v1`、32/32 `acquisition_uses_executed_model=false`、4 模型共用同一查询序列），但从**命名层**漏了出去：一个 control 目录的完备性在 `wp5_formal_ab_source_consumed` 这个 *formal* 条目下被报成 satisfied。
5. **bootstrap 口径的真实缺口不是"分子当来源"，而是层级**：S2 的来源数 = 1（**不可估计**），而层轴离散（最大 6.006 kcal/mol）是分子 bootstrap SE（1.802）的 3.3 倍——用分子区间报 S2 会低估不确定度。
6. **7 条 HOLD 里只有 2 条是真科学卡点（C04、C17）**：C08/C21/C22 可离线闭合、C09 已可归因到两套具名约定、C26 的阻塞条件已因 `93a09e9` 恢复证据而消失。

**总体裁决：** 统计与决策层的**判定质量高、可复现**；**引用纪律不合格**。建议在写任何科学结论之前，先关闭"裁定未被执行"这一类缺陷（R4-02、R4-05、R4-12、R4-17），因为它们影响的正是头条结论与主交付文档。
