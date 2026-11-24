# 旧结论 vs 新结论（逐条对照）

**用途：** 这一份只做一件事——把**每一条旧结论的原文**与**当前可支持的结论**并排放，并写清"变的是数、是口径、还是结论本身"。
被推翻的旧结论**原样保留**，不做措辞美化，不删除。

图例：`Δ` = 变化类型
`N` 数值 · `S` 范围/cohort · `D` 定义/口径 · `I` 解释 · `R` 撤回（结论方向被推翻） · `–` 无变化

---

## 0. 一张总表

| # | 旧结论（原文） | 新结论 | Δ | 裁决 |
|---|---|---|---|---|
| C01 | 48 main states pass main-state acceptance **48/48** | 48/48 执行 + 48/48 数值可追溯；几何优化状态 = `NOT_VERIFIED / OPT_SECTION_MISSING`（60 行） | `D` | CORRECTED |
| C02 | strict ensemble = **44 accepted / 4 limited** | **45 accepted / 2 limited / 1 provisional**（分母 48） | `N` | CORRECTED |
| C03 | **four limited** states: DMC\|M_plus, DMC\|LiM_2plus, DOL\|LiM_2plus, EC\|LiM_2plus | **2 limited** + **1 provisional** + **1 released**（DOL） | `N S` | CORRECTED |
| C04 | DMC 两态是**数值验收**问题 | 三种互斥分类学（预算耗尽 / 候选 QC 重复 / 收敛 QC），**未裁定** | `I` | **HOLD** |
| C05 | A04 须走 DMC **几何五阈值**清单 | 失败是**收敛 QC**（ΔE 4.344e-7 > 2e-7）+ 候选 QC，**不是**几何五阈值 | `D` | CORRECTED |
| C06 | DOL\|LiM_2plus 是待救援的 limited 态 | **accepted**，历史 `n_limited=1` 保留，缺口 = "试过、没产出可分辨成员"（重复 0.1683 Å）；附 Li–O 2.415 Å 长接触限定 | `–` (+限定) | CONFIRMED |
| C07 | 扩展 24 态**一个都没跑** | **24/24 执行完成**（A1 = COMPLETED 72/72），24/24 有频率证据；缺的是**系综轴** | `R` | CORRECTED |
| C08 | 扩展执行 **20 完成 / 4 未开始** | **24/24 完成**；冲突归因于 2026-11-17 的陈旧 summary（自称 v3 却带 v2 tally） | `N D` | CORRECTED |
| C09 | `ROBUST_INVERSION = 0`（双源 σ）**意味着排序稳定** | 0 是**定义性零**（`z*=0.7071 < z_primary=1.0`，代数上不可能非零）；`2` 是另一套约定（全局 σ=0.2065 eV 的绝对阈值检验）；**两个都不是显著性结论** | `R` | **WITHDRAWN** |
| C10 | 主集 Top-3 = {AN, DMC, EC} 是**稳定决策** | **TOP2 稳定**（{AN, DMC}）；**第三席在方法轴上不可估计**（PC 不在 8 分子方法审计 cohort） | `R` | **WITHDRAWN** |
| C11 | 跨集 Top-3 = {SN, AN, FEC}，间距 **13.153** | 13.153 与成员不变；扰动比较只能引**逐对**量（≤3.851 / ≤5.971），分子级 1.062/2.051 另表 | `–` (+限定) | CONFIRMED |
| C12 | LiM2+ 的第二次氧化是**锂氧化** | **溶剂中心** 12/12（`max spin_share_li = 0.001083`）；LiM_plus 为 **Li 中心** 12/12（`charge_share 0.9219–0.9666`） | `R` | CORRECTED |
| C13 | 存在 **18 分子严格排序** | **不存在**：27/72 无 accepted 系综、MA 目标物种丢失、TEGDME 单构象、扩展 0/24 confirmed | `R` | **WITHDRAWN** |
| C14 | 热修正**不改变**任何可分辨的逐对方向 | 成立：66 对中 1 次符号翻转（DMC-EC，0.19 kcal/mol）裁为 **UNRESOLVED** | `–` | CONFIRMED |
| C15 | Li 配位**抬高**氧化自由能差 | 成立：10/10、+9.117…+26.106 kcal/mol；**新增强制限定**：`n_source=1` ⇒ source-clustered SE = **NOT_ESTIMABLE**；层轴 6.006 > 分子 SE 1.802 | `–` (+强制限定) | CORRECTED |
| C16 | 两套集合的构象搜索深度**足够** | **不足**：约 2 候选/位置、最大 3、24/48 只有 1 个成员；四个位移是**下界**；3 个 `n_registered=0` 位置仍标 accepted | `R` | CORRECTED |
| C17 | 60 主腿共享**一套几何协议**，故 7 分子洁净子集是分析基础 | 前提**假**：58/58 是 TightOpt、58/58 至少违反 1 项冻结阈值、46/48 vs 2/48 两档；主分析 cohort（12/7/8）**未定** | `R` | **HOLD** |
| C18 | closure 证据集**不在**可审计仓库内 | **仍成立**；且 OD-9 的 47 MB 快照已落盘但 `git ls-files evidence/` = **0** ⇒ 是"磁盘快照"不是"入库" | `–` (+量化) | CONFIRMED |
| C19 | **557.185 CH 是项目计算总量** | 是 **60 腿主表小计**；3 条腿工时未知（≠0）；2 行 `incomplete` 是设计使然；预算只能用逐腿 4.75–7.61× | `D` | CORRECTED |
| C20 | 6 扩展分子 + 5 broad-pool 候选构成扩展 cohort | 只有 **6 core_remaining** 在核心集内；两 cohort 是"**分开登记**"不是"独立来源"（SMILES 同源） | `S D` | CORRECTED |
| C21 | 18 母体分子**有**中性 InChIKey | `data/` 下 **0 命中**，registry 记 `not_available_in_source`，回退 SMILES | `–` | **HOLD** |
| C22 | **72 个位置都**登记了电荷/多重度 | **52/72** 有源记录；20/72 为空但可从 `job.out` 全部重建（20/20 一致）；注册表的 basis 与 q/m 是**推断值** | `N D` | CORRECTED |
| C23 | 计算排序**已被实验验证** | **未验证且不可闭合**（Gate 1 NOT_CLOSABLE，tier_1 = 0/87）；只能说"已计算条件下的决策质量" | `R` | **WITHDRAWN** |
| C24 | 60 运行腿映射到 48 canonical 位置 | 成立（60 = 12×5，`M` 与 `M_tzvpd` 折叠）；附两处限定：12 条 TZVP 行违反 `basis_by_state`、位置键不统一 | `–` (+限定) | CONFIRMED |
| C25 | 72 键注册表可从账本**机械生成** | **不可能**（会得 84 或 60）；必须以 `EVIDENCE_MATRIX` 为位置权威、账本为腿溯源 | `D` | CORRECTED |
| C26 | 06fca61 归档的 coverage 证据"**磁盘上没有字节**" | **53 幻影 + 1 个 R100 重命名，零字节丢失**；`git status` 删除数 = 0 | `D` | CORRECTED (CLOSED) |

**分布：** CONFIRMED 5 · CORRECTED 14 · WITHDRAWN 4 · HOLD 3 · BLOCKED 0。

---

## 1. 四条被撤回的结论（保留原文，写明推翻理由）

### C09 —— `ROBUST_INVERSION = 0`（双源 σ）意味着排序稳定

- **原文保留：** "ROBUST_INVERSION = 0 (two-source sigma) means the ranking is stable"。
- **推翻理由：** σ_ij ≡ |d0−d1|/√2 由被比较的两个模型自身给出 ⇒ `z* = 1/√2 = 0.7071`，而主口径 `z_primary = 1.0`。
  于是"超过 z·σ"永远不可能发生 ⇒ `f_robust_inv ≡ 0` 是**代数必然**。8 个 block 逐对复算的最大偏差 8.88e-16 eV；
  z=1.0 下双方解析 504 对中 discordant = 0。这不是"我们没观测到翻转"，而是"这套估计量在结构上不产生翻转"。
- **为什么不能改写：** "0 ⇒ 稳定"这一读法的全部信息量来自"0 是观测值"这个前提。前提没了，句子只剩同义反复。
- **替代表述：** `f_robust_inv = 0` 是定义性零（T6a/T6b），必须与分母同报（z=1.0 下 504 对、z=1.96 下 383 对）；
  0 与 2 **都不许**引作显著性。
- **仍未闭合：** 4 处正式产物（`frozen_rung_ladder.csv`、`week40/wp3_pair_evidence.json` + `wp3_summary.md`、
  `统一数据文档.md:408`、`FINAL_CONCLUSIONS.md:9/49/53`）仍把它当观测值列；`README.md:54` 有口语化注记但未说"代数必然"。

### C10 —— 主集 Top-3 = {AN, DMC, EC} 是稳定决策

- **原文保留：** "main-set Top-3 = {AN, DMC, EC} is a stable decision"，理由 "k=3 margin 2.906 kcal/mol < measured
  functional pairwise shift 3.851 (adiabatic) / 5.971 (vertical)"。
- **推翻理由（三条独立，任一成立即推翻）：**
  1. **不可比**：2.906 是 12 分子 L2 系综层 EC–PC 的单个相邻间距；3.851 是 8 分子方法审计 cohort 的 28 对最大值，且属于
     **EC–DME**。cohort / pair / layer / operator 四项全不同。
  2. **比较本身不成立**：3.851 所属那一对的间距是 **37.916**，比值 0.102；28 对中 0 对翻转，最大比值 **0.487**。
  3. **第三席根本没测**：PC（C05）不在方法审计 cohort 里，EC–PC 的泛函轴位移**不存在于证据中** ⇒ 不可估计。
- **为什么不能改写：** "第三席 UNRESOLVED"仍然是一个**关于测量结果**的断言，而这里是**没有测量**。UNRESOLVED 与
  NOT_ESTIMABLE 是两种不同的认识论状态，不能互换。
- **替代表述：** `TOP2_STABLE` + `THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS`（见 `t1_headline_correction.md`）。
- **仍未闭合：** 5 个文件里 11 个行位置仍写着 `2.906 < 3.851`；第三席的最终措辞与是否补算 PC 需一句裁决。

### C13 —— 存在 18 分子严格排序

- **原文保留：** "an 18-molecule strict ranking exists"。
- **推翻理由：** 27/72 位置没有 accepted 系综（主集 3 + 扩展 24）；`MA|LiM_2plus` 的目标物种在收敛端点丢失
  （Li 从 1.818 Å 解离到 3.956 Å）；TEGDME 单构象；扩展 0/24 confirmed accepted。**没有任何一层覆盖 18 个分子。**
- **为什么不能改写：** 18 分子排序不是"精度不够"，而是"层不齐"——不同分子属于不同证据层，层间不可差。
- **替代表述：** 两条分开的封闭主张——12 分子 L2 系综层（只到 Top-2）与 17 分子跨集单结构层。

### C23 —— 计算得到的氧化还原排序已被实验验证

- **原文保留：** "the computational redox ordering is experimentally validated"。
- **推翻理由：** Gate 1 锚点审计 87 行，`tier_1 = 0`、`tier_2 = 14`、`tier_3 = 73`，并带永久 transcription 限制；
  门槛要求 ≥7 条**同源可比**实验序列。不放宽门槛、不用内部计算替代、不拼接不同来源。
- **为什么不能改写：** "验证"是一个二值状态，不是程度问题。
- **替代表述：** "在已计算条件下的决策质量"。

---

## 2. 十四条被改写但结论仍可用的（变的是什么）

| # | 变的东西 | 没变的东西 |
|---|---|---|
| C01 | "acceptance" 的依据（硬编码 → OD-2 `NOT_VERIFIED`） | 48/48 执行、48/48 数值可追溯 |
| C02 | 三个分项数（44/4/0 → 45/2/1） | 分母 48、三个非 accepted 位置的集合 |
| C03 | limited 的个数与身份（4 → 2 + 1 provisional + 1 released） | EC 仍未接受、DMC 两态仍未接受 |
| C05 | 判据类别（几何五阈值 → 收敛 QC + 候选 QC） | 失败这件事本身 |
| C07 | 从"0 执行"到"24/24 执行" | 扩展缺的是系综轴 |
| C08 | 20/4 → 24/24，并把冲突归因到陈旧 summary | 执行轴已闭合 |
| C12 | 氧化中心（Li → 溶剂） | 12/12 的一致性、数值本身 |
| C15 | 不确定度的表述（分子 bootstrap → NOT_ESTIMABLE + 层轴主导） | 10/10、效应量级、符号一致 |
| C16 | "adequate" → "不足，是下界" | 四个位移数值 |
| C19 | "项目总量" → "60 腿主表小计" | 557.185 这个数 |
| C20 | cohort 成员与"独立性"措辞 | 6 个 core_remaining |
| C22 | "全部 72" → "52 有源记录 + 20 可重建" | 20 行的 q/m 事实正确 |
| C25 | 构建来源（账本 → 矩阵 + 账本） | 72 这个键数 |
| C26 | "54 删除/无字节" → "53 幻影 + 1 R100" | 证据完好 |

---

## 3. 五条确认不变、三条仍挂起的

**CONFIRMED（5）：** C06、C11、C14、C18、C24。
注意 C18 与 C24 是"**带新增限定**的 CONFIRMED"——C18 补了"OD-9 的 47 MB 快照未入库"，C24 补了"12 条 TZVP 行违反
`basis_by_state` / 位置键不统一"。**确认不等于无缺陷**，只表示原句子的主张方向没被推翻。

**HOLD（3）：** C04（DMC 分类学，真科学卡点）、C17（主分析 cohort，真科学卡点）、C21（InChIKey，需一句裁决）。
这三条的共同点：**缺的不是数据，是决定**。

**BLOCKED（0）：** 见 `claim_review.md` §3——阻塞出现在子项层（6 条 pin 失效、EC–PC 不可估计、来源 SE 不可估计、
OD-9 未提交），而不是主张层。

---

## 4. 与 A00-v2 那 7 条的关系（避免误读）

| A00-v2 条目 | 本文件对应 | 关系 |
|---|---|---|
| C04 = EC\|LiM_2plus 保留 HOLD（OD-4） | 本文件 C04 = **DMC** 分类学（HOLD，无 OD） | **不同对象**；OD-4 不裁本文件 C04 |
| C17 = TMP\|LiM_plus 七点核验（OD-5） | 本文件 C17 = **几何协议 / cohort**（HOLD，无 OD） | **不同对象**；七点核验结果见 `c17_seven_point_verification.json` |
| C26 = 幻影删除 CLOSED（OD-6） | 本文件 C26 | **同一对象**；两者一致 |
| CP-DEC-M：DEC\|M adiabatic 撤回（OD-3） | 不在 26 条内（属 A00-v2 新增的协议主张） | 影响的是 `production_redox.csv` 的 DEC 行，不改变 26 条中任何一条的裁决；但它是 C17（几何协议）这一族缺陷的具体实例 |
| CP-EXT-LABEL：扩展 0/24 confirmed（OD-7） | C13、C16、C07 | 直接支撑这三条的改写 |
| CP-FREQ-EXT：扩展频率 24/24（指针修正） | C07 | 支撑"24/24 有频率证据" |
| CP-GATE1：Gate 1 保持 NOT_CLOSABLE（OD-8） | C23 | 是 C23 撤回的依据 |

**DEC\|M 的交叉影响（必须明说）：** DEC\|M 的几何是 `work/pilot12/C03/xtb_M/xtbopt.xyz`（xTB 极小点，无任何 DFT Opt 日志），
因此 `production_redox.csv` 的 `eox_adiabatic_ev = 7.375665` **不是 DFT 绝热值**。这条**不动** 26 条中任何一条的裁决，
但它是 C17（"共享一套几何协议"）这一族缺陷**最硬的单个实例**：连"几何是 DFT 产出"这个最低前提在一个位置上都不成立。
