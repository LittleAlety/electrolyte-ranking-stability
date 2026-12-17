# OPEN RESEARCH 2.1 最终报告 — Physical Origins and Transferability of Chemical Environment Response

- 日期：2026-12-17
- 历史基准：Repo A `3d27995`；启动时远端同步确认
- 第二仓库：只读锚点 `617be6c`；未修改 Repo B；未使用其未提交改动
- 计算：**零新 DFT/构象计算**；全部为已有冻结数据的预注册/审计/重分析
- 历史负结果：STRICT-48、H701–H703 FAIL、OR-P6 FAIL、Gate 1 NOT_PASSED、T6 不启动等全部保留

## 0. 执行总览

| WP | 问题 | 主要结果 | 状态 |
|---|---|---|---|
| **WP1** | 身份/描述符/泄漏 | CORE239∩W21=125；并集 **360**，360/360 InChIKey 验证；27 salt +1 metal complex；4 name synonym +1 tautomer；81 provenance；`target_*` 隔离 | 完成 |
| **WP2** | 静态 vs 差分迁移 | Pair A 静态 −0.981 / 响应 −0.370；Pair B 0.810/0.404；Pair C 0.947/0.930；SNR/残差框架 | 完成 |
| **WP3** | 电荷/极化/Li 起源 | neutral −0.058、M+ +4.578、LiM+ +3.388 eV；历史 52× 主要是带电态；Born 只适用于 IP；剔除 60 无给体+2 负电荷 Li 态 | 完成 |
| **WP4** | 参考构象 vs 统计 | 7/12 参考主导；TMP C_ref_D +0.253 vs C_stat_D −0.0107 eV；历史 D_ens 高估统计 8/12 | 完成 |
| **WP5** | OR-P5 功效/设计 | E1 n≈51.5；E2 n≈76.1；联合点 80 / CI 105；候选池缺碳酸酯，外部新找到 552 | 完成 |
| **WP6** | 还原态合法性 | GFN2 legal 52/154/154/161；ORCA gas 0/28、SMD 4/28；paired κ=0；维持 NOT established | 完成 |
| **WP7** | 显式局域环境 | DEC missing；S2/S4 h_method 0.18–0.74 eV、DEC|SL 符号翻转；C1→C2 |ΔIP| 1.37/|ΔEA| 0.89；非加和不可识别 | 完成 |
| **WP8** | 独立预测 | 9 条前瞻性预测冻结；内部跨家族稳健性（7/7 家族电荷态方向一致；LOO Pair A 符号稳健）；**未独立验证** | 完成（前瞻） |
| **WP9** | 开放探索 | 10 个新问题 + 5 个新假设 | 持续 |

## 1. 本阶段最重要的新认识

### 1.1 历史“Li-vs-free 大幅响应”主要不是 Li⁺ 特异性配位

- 中性 HOMO gas→water 响应平均 **−0.058 eV**。
- 无 Li 的 M⁺（+1 自由基阳离子）平均 **+4.578 eV**。
- LiM⁺（+1 闭壳层）平均 **+3.388 eV**。
- M⁺ 与 LiM⁺ 响应相关 Pearson **0.756**、Spearman **0.699**；median Li/M⁺ = **0.747**。
- 因此历史约 52×（Li vs free）的幅度差，**主要是“带电态/电子态”效应**；
  Li 配位有额外差异，但被 M⁺（自由基）vs LiM⁺（闭壳层）的电子态差异混杂，
  不能单独归因于 Li 特异性。**这是对 2.0 结论的重要修正**（2.0 未做此对照）。
- 需要第二阶段点电荷/Na⁺/同电子态对照才能分离 Li 特异性。

### 1.2 静态高相关 ≠ 差分可迁移

- Pair A（free HOMO vs IP）：静态 Pearson **−0.981**，但 gas→water 响应 **−0.370**
  （Spearman −0.294）；SNR=−0.642、rδ=+0.257。
- Pair B（LUMO vs gap）：静态 0.810，响应 0.404。
- Pair C（Li D_orb vs D_IP）：静态 0.947，响应 0.930（SNR=2.678；正例/对照）。
- 原因是静态信号 `aσ(X)` 大、而响应信号 `aσ(ΔX)` 小、残差变化大；
  Pair A 的 IP 平均响应 −2.25 eV vs HOMO −0.03 eV，主要是环境改变截距/平均残差，
  不是静态非线性（线性 R²=0.962；二次项不改善）。
- 这是代数/统计控制框架（`ρΔ` 恒等式），**不是新的物理定律**；三对同平台、非独立。

### 1.3 参考构象选择是历史系综标签的一阶误差源

- TMP：`D_primary=0.349`、`D_min=0.602`、`D_ensemble=0.591 eV`；
  `C_ref_D=+0.253`、`C_stat_D=−0.0107`、`C_total_D=+0.242 eV`；
  历史 `D_ens=−0.242 eV` 几乎完全来自参考构象选择。
  TMP LiM⁺ `G_primary−G_min=7.656 kcal`、`G_min−G_ensemble=0.407 kcal`。
- 7/12 分子参考主导；8/12 历史 |D_ens| 大于 |C_stat|；31/48 状态 |C_stat|<0.01 eV；
  n_eff 中位 1.000。
- 以 G_min 为参考后，真实统计只造成 3/66 翻转、Top-6 不变；
  历史 primary→ensemble 8/66 翻转主要是参考选择。
- 结论：历史 `D_ens` 不能全部叫“真实统计系综”；多数状态 pool_limited，覆盖仍不足。

### 1.4 OR-P5 的 52 样本方案只回答“相关性是否存在”

- 历史效应：r=0.382（95% CI 0.042–0.720）；Spearman 0.535；ratio 1.369（1.112–1.728）。
- E1（ρ≠0）需 n≈**51.5**；E2（ρ<0.6 单侧）需 n≈**76.1**；联合点判据 80；
  联合 ratio CI 下限判据 105。
- 逐分子 ratio 不稳定（[−9.51, 8.90]）；正式分析应用 mean difference / OLS slope /
  ratio-of-means，不用逐分子 ratio 均值。
- 候选池 198 中 177 neutral + 21 salt，且**缺 A23 碳酸酯**；从外部 Batt/RX 找到
  **552** 个新中性碳酸酯候选（549+3），但尚无 Li 态 Gibbs。
- **未冻结 12–24 确认样本**；未启动新计算。

### 1.5 还原轴仍不可判定；Li 数据含非目标态

- 还原：GFN2 legal 52/154/154/161；ORCA gas legal 0/28、SMD 4/28；paired κ=0；
  EA 符号一致率 0.318；GFN2 EA>0 vs bound gas 0.593；缺 diffuse/STAB/adiabatic/
  explicit-solvent EA、自旋/电荷局域化、反应/解离证据。
- Li：236 个三态分子中 **60 个 donor_atoms=0**、**2 个 Li Mulliken 电荷≈−8**
  （n-Hexane、Ethylcyclobutane；Li–C 1.15–1.18 Å）；不是目标 Li⁺ 配位。
  若混入，Pearson 相关会从弱正翻成强负；最终中性给体有效 n=156。
- Born 只适用于总电荷/IP 基线：ΔIP −2.262 vs Born q=1 −3.280 eV（ratio 0.69，
  Spearman 0.935）；直接套 HOMO 预测负移，而实测 cation/Li HOMO 为正 → 符号/量级失败。
- C2：DEC `MISSING_STATE`；S2/S4 冻结 SP：D 变 0.36–1.49 eV，h_method 0.18–0.74 eV；
  DEC|SL 配对符号翻转；C2 仍 **PROVISIONAL**；非加和/配位数阈值**不可识别**。

## 2. 阶段验收（§10）逐项回答

1. **已有统计/物理定义错误是否修正？**
   是。2.1 新修正/显式化：Li 荷电态 vs 中性态的主因（WP3）；历史 D_ens 拆成参考选择与
   统计（WP4）；无效 Li 态 QC（WP3）；C2 方法敏感性（WP7）；OR-P5 52 样本目标界定（WP5）。
   2.0 的 ORCA/xTB gap 口径修正继续保留。
2. **跨仓库资源是否有效整合？**
   是。360 身份并集、125 重合验证、81 provenance、8 适用域、33 身份冲突/分类、
   目标泄漏审计；2.0 handoff + 2.1 身份/QC 表。
3. **是否建立可检验候选物理机制？**
   是。C1 带电态/Born 基线；C2 SNR/残差框架；C3 多机制；C4 参考构象分解；
   `COMPETING_MECHANISMS_MATRIX.csv` 13 条机制。
4. **是否区分部分竞争解释？**
   部分。已区分/提供证据：带电态 vs Li 特异性（部分）、Born 总能量 vs HOMO、
   静态非线性 vs 截距/残差、参考选择 vs 统计、家族/极化率、方法轴/还原轴。
   未区分：Li 特异性 vs 静电场、非加和/配位阈值、OR-P5 独立确认。
5. **是否获得可信的新科学认识？**
   是：历史 52× 主要是带电态；TMP 历史系综主要是参考构象选择；静态高相关/差分低相关的
   定量控制；OR-P5 52 样本目标过窄；Li 数据存在大量非目标 Li 态。
6. **是否明确理论适用边界？**
   是：W21 GFN2/ALPB、CORE239、Repo A 23、C2、外部排序链、还原轴、Li 有效集合；
   每条都有域/等级/失效条件。
7. **是否形成冻结独立预测？**
   是。9 条 `FROZEN_FOR_FUTURE_VALIDATION`，未验证；基线/替代/失败条件明确。
8. **是否存在值得继续投入的问题？**
   是。P0：cation/Li 正 HOMO 响应机制、Li 特异性点电荷/Na+ 对照、Li QC、DEC C2+method audit。
9. **结果是否真实、可复现、可审计？**
   是。脚本/输出/测试/布局/registry/SCRIPT_INDEX；未新造计算；历史负结果保留；
   所有关键数字由脚本复算；见 `REPRODUCIBILITY_MANIFEST.json`。

## 3. 证据等级与未解决项

- **A**：外部独立排序链（2.0 WP4：Batt/RX），不覆盖 Li 配位。
- **B**：方法排序迁移、能隙翻转、Born/Onsager、Li 响应>free、同层 orbital≈IP、
  Li 态主导 D_ens（同平台/同方法）。
- **C**：Repo A 23、显式 C2、W21 结构/描述性相关。
- **D/不可判定**：还原轴、EA/legal。
- **PROVISIONAL**：C2 S_LiR（DEC missing、composition、method sensitivity）。
- **EXPLORATORY**：OR-P5。
- **NOT_IDENTIFIABLE**：Li 特异性 vs 静电场（同电子态对照）、非加和/配位数阈值。
- **未验证**：WP8 的 9 条预测。

## 4. 主要交付文件

- 计划/假设：`OPEN_RESEARCH_2_1_PLAN.md`、`HYPOTHESIS_REGISTER_2_1.md`
- 理论/机制：`PHYSICAL_THEORY_CANDIDATES.md`、`COMPETING_MECHANISMS_MATRIX.csv`
- 预测：`INDEPENDENT_PREDICTION_REGISTER.csv`
- 状态：`ELECTRONIC_STATE_VALIDITY_AUDIT.md`
- 构象：`CONFORMATIONAL_DECOMPOSITION_REPORT.md`
- 功效/预算：`POWER_AND_COMPUTE_BUDGET.md`
- 接口：`CROSS_REPO_HANDOFF_2_1.md`
- 开放问题：`OPEN_QUESTIONS_AND_NEXT_RESEARCH.md`
- 可复现：`REPRODUCIBILITY_MANIFEST.json`
- WP 输出：`outputs/physics_completion/open_research_2_1/<wp>_20261217/`
- WP 报告：`docs/OPEN_RESEARCH_2_1_<WP>_20261217.md`
- 测试：`tests/test_open_research_2_1_wp1.py` … `wp7.py`，以及布局测试

## 5. 诚实结论（一句话）

OPEN RESEARCH 2.1 把“Li 配位响应为什么大”推进为“主要是带电态/电子态效应，Li 特异性和
Born 适用边界仍需同电子态对照”；把“历史系综修正”推进为“TMP 等主要是参考构象选择，
真实统计在当前池内较小”；把“静态高相关”推进为“差分可迁移由响应 SNR/残差协方差控制”。
但 **OR-P5 独立确认、还原轴、Li 特异性、非加和性均未解决**，没有统一 T5 理论；
所有历史负结果保持，所有 WP8 预测尚未验证。
