# WP4 附录 A — 两个配位诱导翻转（DEC|SL、DME|DOL）必做案例

**纳入 t9（Lead 2026-11-26 决定）；状态：provisional / NOT_CERTIFIABLE。**
**新增电子结构计算：零。** 认证所需的 16 个单点已登记为 manifest，**未提交**。

> **cohort 声明（每次引用必须写明）：本文与主报告全程使用 cohort P —— 12 个 `in_main` 分子，含 DEC、不含 SN（C18）。**
> 它不是 cohort R（含 SN、不含 DEC）。"12 分子 66 pair"在本交付物里一律指 cohort P，与 WP5 的 A2 轴同一队列。
> 推论：**DEC|SL 只存在于 cohort P**（cohort R 里没有 DEC）；**DME|DOL 在两个 cohort 里都存在**。

---

## 0. 一句话结论

两个翻转都是**真实的配位诱导排序翻转**（在三种构造下都反向），但**没有一个是电子态身份变化**：四个分子在 2+ 态全部是 `molecule_centered_redox`（Li 自旋份额 ≤0.00107）。
- **DEC|SL**：只由 **SL 一侧**的配位结构变化（双齿→长接触单齿 + S–C 起始裂解 0.287 Å）与 **DEC 一侧未被结构解释的强电子响应**（1.17 eV，motif 与键都没变）共同造成；SL 的位移本身对几何来源极敏感（0.531 eV，几乎等于它全部位移）⇒ **翻转符号有风险**。
- **DME|DOL**：**两侧都换了配位结构**（双齿→单齿、双齿→长接触单齿），DME 一侧的响应几何稳定（0.049 eV）且确实失去一个 Li–O 接触 ⇒ **结构驱动**；但 DOL 不在方法审计队列内，其位移的灵敏度不可估。
- 两者**都不能写成"已认证的稳健翻转"**：A2 轴的 **method 覆盖 = 0/66**（`uncertainty_index.json` → `source_coverage_pairs.A2_li.method`），缺 method 轴即属 `NOT_CERTIFIABLE`；numerical 覆盖已是 66/66。补 method 轴只需 16 个单点、**≈0.975 core-h（中位）/ 1.643（最坏）**。

---

## 1. 四分子两态的生产级标签与身份

生产级（wB97X-D4/def2-TZVPD SMD(ACN)，AnFreq，0 虚频，几何全部 `intact`，分子连通性无断裂）：

| ID | 分子 | 态 | q/m | E_sp (Eh) | G_single (Eh) | Li 电荷 (Mull) | Li 自旋份额 | 3.0 Å 给体数 | Li–给体 (Å) | 结构类 | 系综验收 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C03 | DEC | M_tzvpd | 0/1 | −422.571509 | −422.452615 | — | — | — | — | — | accepted/complete |
| C03 | DEC | M_plus | 1/2 | −422.300458 | −422.185000 | — | — | — | — | — | accepted/complete |
| C03 | DEC | LiM_plus | 1/1 | −430.026680 | −429.907242 | 0.9403 | 闭壳 | 1 | O4 1.810 | intact | accepted/complete |
| C03 | DEC | LiM_2plus | 2/2 | −429.707495 | −429.596651 | 0.9671 | **0.000017** | 1 | O4 1.905 | intact | accepted/complete |
| C14 | SL | M_tzvpd | 0/1 | −706.156222 | −706.062653 | — | — | — | — | — | accepted/complete |
| C14 | SL | M_plus | 1/2 | −705.865719 | −705.777191 | — | — | — | — | — | accepted/complete |
| C14 | SL | LiM_plus | 1/1 | −713.610114 | −713.516557 | 0.9219 | 闭壳 | 3 | O0 2.053; O2 2.054; S1 2.503 | intact | accepted/complete |
| C14 | SL | LiM_2plus | 2/2 | −713.298218 | −713.210769 | 0.9802 | **0.000078** | 1 | O0 **2.439** | **intact_long_contact** | accepted/complete |
| C08 | DME | M_tzvpd | 0/1 | −309.103722 | −308.993361 | — | — | — | — | — | accepted/complete |
| C08 | DME | M_plus | 1/2 | −308.859474 | −308.751031 | — | — | — | — | — | accepted/complete |
| C08 | DME | LiM_plus | 1/1 | −316.578625 | −316.465746 | 0.9393 | 闭壳 | 2 | O1 1.906; O4 1.907 | intact | accepted/complete |
| C08 | DME | LiM_2plus | 2/2 | −316.287195 | −316.180407 | 0.9436 | **0.001065** | 1 | O1 1.903 | intact | accepted/complete |
| C09 | DOL | M_tzvpd | 0/1 | −268.553005 | −268.486992 | — | — | — | — | — | accepted/complete |
| C09 | DOL | M_plus | 1/2 | −268.290797 | −268.228951 | — | — | — | — | — | accepted/complete |
| C09 | DOL | LiM_plus | 1/1 | −276.001171 | −275.933489 | 0.9470 | 闭壳 | 2 | O2 2.083; O4 2.090 | intact | accepted/complete |
| C09 | DOL | LiM_2plus | 2/2 | −275.721415 | −275.661003 | 0.9902 | **−0.000170** | 1 | O2 **2.415** | **intact_long_contact** | accepted/complete |

（`M_tzvpd` 是自由分子的 def2-TZVPD **Opt+Freq** 腿，E_sp 与 G_single 不相等是正常的；它才是所有 redox 标号用的 C0 参考，`M`（def2-TZVP）腿不参与标号。完整机器可读表：`flip_case_four_molecules.csv`，逐腿含 log 路径与 sha256。）

**四分子的单分子条件位移（单构象 G / 电子 / 系综三档）：**

| ID | 分子 | S_f (G) | S_Li (G) | **ΔΔG (G)** | ΔΔG (电子级) | ΔΔG (系综) | 热项 (G−E) 差 |
|---|---|---|---|---|---|---|---|
| C03 | DEC | 7.2822 | 8.4516 | **1.1695** | 1.3098 | 1.1321 | −0.1404 |
| C14 | SL | 7.7678 | 8.3209 | **0.5531** | 0.5821 | 0.5003 | −0.0291 |
| C08 | DME | 6.5941 | 7.7645 | **1.1703** | 1.2839 | 1.0235 | −0.1136 |
| C09 | DOL | 7.0217 | 7.4147 | **0.3931** | 0.4775 | 0.3994 | −0.0844 |

---

## 2. 身份分类：四个分子都没有电子态身份变化

| ID | 分子 | 1+ 身份 | 2+ 的 redox 局域 | 结构（1+→2+） | motif | 判据 |
|---|---|---|---|---|---|---|
| C03 | DEC | molecule_centered | molecule_centered（Li 份额 0.000017） | intact→intact | **同一给体** | molecule_centered_redox |
| C14 | SL | molecule_centered | molecule_centered（0.000078） | intact→**intact_long_contact** | **改变**（双齿 O,O→单齿 O 2.439 Å） | motif_switch |
| C08 | DME | molecule_centered | molecule_centered（0.001065） | intact→intact | **改变**（双齿 O,O→单齿 O） | motif_switch |
| C09 | DOL | molecule_centered | molecule_centered（−0.000170） | intact→**intact_long_contact** | **改变**（双齿 O,O→单齿 O 2.415 Å） | motif_switch |

- **没有任何一个分子出现** `Li_centered_or_mixed_redox` / `no_intact_minimum_found` / `dissociated_optimized_product`（生产级）。四分子的 2+ 态全部分子中心。
- 因此**两个翻转都不属于"电子态身份变了"**这一类；连续回归在这四个分子上仍然适用。
- 但 SL、DOL 的 2+ 态落在**长接触边界**（2.439 / 2.415 Å：3.0 Å 接触规则内算有接触，1.20×共价半径 2.328 Å 下会裂成两片段），必须单列，不能当等权成员。
- **C08 DME 另有一处层级依赖**：GFN2 pilot 的 2+ 态是解离的（Li–O 11.298 Å），生产腿却是成键的（1.903 Å）——这条腿的 2+ 身份在两级之间不一致，已登记 `pilot_vs_production = pilot_dissociated_production_bound`。

---

## 3. 翻转分解：三档构造下都反向，缺口主要由电子级贡献

D 的定义：`D_X = X(a) − X(b)`（a = 前者，b = 后者），翻转 = `sign(D_Sf) ≠ sign(D_SLi)`。

### 3.1 DEC|SL（cohort P）

| 构造 | D_Sf | D_SLi | 翻转 | 缺口 (eV) |
|---|---|---|---|---|
| 单构象 G | −0.4857 | **+0.1307** | 是 | 0.6164 |
| 系综 G（= WP5 A2 口径） | **−0.4344** | **+0.1974** | 是 | 0.6318 |
| 电子级 | −0.5293 | +0.1984 | 是 | 0.7277 |

缺口的**同层级分解**（`d_coord_G = d_coord_E + 热项差`，两部分相加**等于**缺口，不作跨层级相除）：
**电子部分 0.7277 eV + 热部分 −0.1113 eV = 0.6164 eV。**

### 3.2 DME|DOL（cohort P；亦存在于 cohort R）

| 构造 | D_Sf | D_SLi | 翻转 | 缺口 (eV) |
|---|---|---|---|---|
| 单构象 G | −0.4275 | **+0.3497** | 是 | 0.7773 |
| 系综 G | **−0.4102** | **+0.2138** | 是 | 0.6240 |
| 电子级 | −0.4887 | +0.3177 | 是 | 0.8064 |

**电子部分 0.8064 eV + 热部分 −0.0291 eV = 0.7773 eV。**

> WP5 的 A2 数值（−0.4344±0.0524 → +0.1974±0.0433；−0.4103±0.0583 → +0.2138±0.0209）与本报告**系综 G** 行逐位一致（±0.0001）。

---

## 4. 归因：到底是"电子态变了"还是"配位结构变了"

六项候选原因逐分子核查（完整表：`flip_case_attribution.csv`）：

| 分子 | ①电子身份变化 | ②配位 motif 变化 | ③长接触边界 | ④共价重排 | ⑤pilot/生产层级不一致 | ⑥几何来源灵敏度 |
|---|---|---|---|---|---|---|
| DEC | **no**（0.000017） | **no**（O4 1.810→1.905） | no | modest（C1–O2 0.119 Å） | no | **不可估**（不在审计队列） |
| SL | **no**（0.000078） | **yes**（3→1 给体，双齿→长接触） | **yes**（2.439 Å） | **起始裂解**（S1–C6 +0.287 Å） | no | **0.531 eV** |
| DME | **no**（0.001065） | **yes**（2→1 给体） | no | modest（O4–C5 0.032 Å） | **yes**（pilot 解离 / 生产成键） | 0.049 eV |
| DOL | **no**（−0.000170） | **yes**（2→1 给体） | **yes**（2.415 Å） | modest（C3–O4 0.078 Å） | no | **不可估**（不在审计队列） |

**DEC|SL 的判定：不是电子态变化；是"一侧结构 + 一侧电子响应"的混合，且翻转符号有风险。**

- DEC 一侧：motif 不变（同一 O4）、共价键只变 0.119 Å、无长接触、pilot 与生产一致，却有本队列**第二大**的位移（1.1695 eV，仅次于 DME 的 1.1703）——**这部分电子响应目前没有被任何已测结构量解释**（Li–O 只伸长 0.095 Å；与 ΔΔG 的相关系数 r = −0.06，见主报告 §5/§6）。
- SL 一侧：位移 0.553 eV，但同一 S2 级别在 pilot 几何上算出 **1.114 eV**——**几何来源项 0.531 eV 几乎等于它整个位移**。也就是说 SL 的位移本身不稳；SL 又是"双齿→长接触单齿 + S–C 起始裂解"的那一侧。⇒ 这个翻转能否在 motif 系综/几何扰动下存活，**不能只靠补 method 轴回答**，需要 SL 的 motif 级核查（主报告 §8.3 的 P1 项已含 SL|LiM_2plus）。
- 结论：DEC|SL 是 **"配位结构（SL 侧）+ 未解释的强电子响应（DEC 侧）"**，**非电子身份变化**；其稳健性弱于 DME|DOL。

**DME|DOL 的判定：配位结构驱动，且两侧都变，但没有电子身份变化。**

- DME 一侧：双齿（O1 1.906 + O4 1.907）→单齿（O1 1.903），**氧化直接丢掉一个 Li–O 接触**；位移 1.170 eV，几何来源项只有 0.049 eV（稳定）。
- DOL 一侧：双齿（2.083/2.090）→单条长接触（2.415），位移 0.393 eV；不在审计队列，几何灵敏度不可估。
- 关键区别在**丢掉接触的代价**：DME 从 1.906 Å 的双齿直接塌成单齿，DOL 只是两条中等长度接触塌成一条长接触（仍在 3.0 Å 规则内）。⇒ 缺口 0.777 eV 是"失去一个真实 Li–O 键"造成的。
- 结论：DME|DOL 是 **"配位结构变化"**（两侧），**非电子身份变化**。

---

## 5. 认证状态：provisional / NOT_CERTIFIABLE（未变）

| 项 | 状态 | 证据 |
|---|---|---|
| 三个构造下的符号 | 都反向（2/2 pair × 3 rung） | 本文 §3 |
| 电子身份 | 两侧都 molecule_centered | 本文 §2 |
| **method 轴（A2）** | **0/66 覆盖** | `active_learning/wp5_v3/uncertainty_index.json` → `source_coverage_pairs.A2_li.method = 0`；`applicability.A2_li.method = "S_f only, and only for the 3 molecules the recheck measured at two settings; no method audit of S_Li exists -- that is the main certification gap"` |
| numerical 轴（A2） | 66/66 覆盖 | 同上 `numerical = 66` |
| 定性 | **NOT_CERTIFIABLE**（缺 method 即不得升级） | WP5 `frozen_decisions.certification`：BASIS(method+numerical) 必须在两个模型上都齐备 |

**为什么 method 轴是 0**：8 分子方法审计队列是 DMC/EMC/EC/DME/GBL/SL/AN/TMP，**DEC 与 DOL 都不在内**；而两个翻转各含一个非队列分子（DEC|SL 含 DEC，DME|DOL 含 DOL）。所以这两个 pair 的 method 轴无法从既有 128 点审计得到，只能补算。

**引用纪律**：在任何下游文档里，这两个 pair 只能写
`provisional ROBUST_INVERSION / NOT_CERTIFIABLE (method axis missing on cohort P)`，
**不得**写成"已认证""稳健翻转已确认"，也不得进入"可认证翻转"计数（该计数目前为 0）。

---

## 6. 认证 manifest（REQUEST ONLY，等批准）

**设计**：4 分子 × 4 态 × 第二个设定 = **16 个单点**（不优化、不算频率）。

- 设定：**S4 = PBE0-D4/def2-TZVPD**。S1/S3 无弥散函数，对 Li 态 `valid_for_decision=false`，不能用；S2 就是现有生产腿（已付费），所以新增只需 S4。
- 几何：每条腿**自己的生产 Opt 几何**（`<NAME>_<STATE>_opt.xyz`；自由态用 `M_tzvpd` 的几何以与现有 S2 参考同基组），逐条登记 sha256，全部 16/16 存在。
- **为什么是四个态而不是只补 Li 两态**：翻转是 `D_Sf` 与 `D_SLi` 之间的符号变化，method 轴必须在**两个模型**上都有；只补 Li 两态（8 个单点）只能给 `D_SLi` 一个轴，`D_Sf` 仍缺。

| 项 | 值 |
|---|---|
| 单点数 | 16（DEC/SL/DME/DOL × {M, M_plus, LiM_plus, LiM_2plus}） |
| 单点成本估计 | 中位 **0.0609 core-h/SP**（实测 12 个既有 S4 单点的中位），区间 0.0427–0.1027 |
| 合计估计 | **0.975 core-h（中位）/ 1.643（最坏）** |
| 与 WP5 外推对比 | WP5 给的是 0.9–1.8 core-h（ESTIMATE）；本 manifest 用**实测**单点成本重算，落在同一区间 |
| 最小替代方案 | 只 8 个 Li 态单点 ≈0.49 core-h，但 `D_Sf` 的 method 轴仍缺（不推荐） |
| 核心数 / 并发 | 2 cores/job，≤4 并发（≤8 CPU） |
| 配额纪律 | **不抢占、不取消 b742（占 16 CPU GrpTRES）**；提交前核对 squeue/sacctmgr 实测占用；本包总量 <2 core-h，可与 b742 共存 |
| 工作目录 | `work/hpc_wp4_flip_cert_v1/`，逐作业不可变目录 + 输入/日志/sha256 |
| 状态 | `REQUEST_ONLY`、`authorisation_required = true`、`submitted_jobs = 0` |

**预注册判据（在任何结果之前登记）：**

| 量 | 定义 |
|---|---|
| `D_Sf(s)`、`D_SLi(s)` | 设定 s 下的配对差（两分子之差） |
| `h_method` | `|D(S4) − D(S2)| / 2`（两个可接受设定上的半宽） |
| **certified** | 两个设定下符号都反向，**且** `D_SLi(S2) ± (h_method + h_numerical)` 与 `D_Sf(S2) ± …` 都不接触 0 |
| **rejected** | S4 下符号反转消失，或任一区间跨 0 |
| **still unresolved** | numerical 腿届时未闭合 ⇒ 仍报 `NOT_CERTIFIABLE`，不升级（fail-closed） |
| 后果 | certified → 可写成配位诱导 ROBUST_INVERSION 并记录 method basis；rejected → 从主报告翻转清单与 WP5 A2 表中撤回；unresolved → 措辞不变 |

机器可读：[`flip_certification_manifest.json`](flip_certification_manifest.json)（含 cohort、设定、设计、成本、配额纪律、预注册判据）与逐作业清单 [`flip_certification_manifest.csv`](flip_certification_manifest.csv)。

---

## 7. 复现

```bash
cd 电解液溶剂HB-Code
.venv/Scripts/python.exe scripts/wp4_li_coordination/build_flip_cases.py
.venv/Scripts/python.exe scripts/wp4_li_coordination/verify_wp4.py
```

`verify_wp4.py` 现含 12 项检查，其中与本附录相关的 3 项：
① 2/2 pair 在三个 rung 上都翻转；② 四个分子 `electronic_identity_changed = no`；③ 缺口的电子部分 + 热部分 = 缺口（±1e-3 eV）；④ manifest 为 REQUEST_ONLY、`submitted_jobs = 0`、16 个单点、16/16 几何存在且有 sha256。当前 **12 通过 / 0 失败**。

---

## 9. 等 t6 的 PC method band 到位后如何升级 Top-3/4 边界（预注册，在任何 PC 结果之前）

**现状**：Top-3/4 边界是 EC `8.7520` vs PC `8.5583`，间距 **0.1937 eV**（系综 G）；EC 的**几何来源带**实测 0.1752 eV，PC **既不在 8 分子方法审计队列、也没有几何来源带的实测**。

**预注册规则（两层，先登记再用）：**

1. **method 层**：设 `H_X = |d_coord(S4) − d_coord(S2)| / 2`（与 `c1_method_band.csv` 同口径，固定几何）。
   - 若 `H_PC + H_EC < 0.1937 eV` → 该边界在 **method 轴**上可判（EC 稳进 Top-3）；
   - 否则 → method 轴上不可判，报数值与区间。
2. **几何层**：即使 method 轴可判，**PC 的几何来源带仍未测**（t6 只给 S2/S4 单点，不改几何）。
   - 因此完整可判还差一步：PC × {M_tzvpd, M_plus, LiM_plus, LiM_2plus} 在 **pilot 几何上的 S2 单点**（4 SP，按实测 0.068 core-h/SP ≈ **0.27 core-h**），用来量 PC 的几何来源项；EC 已有 0.1752 eV。
   - 若补到：判定条件为 `H_PC + H_EC + |geo_PC| + 0.1752 < 0.1937`（四项都是半宽/绝对值，保守相加，不做平方和）。
3. **在任一条件未满足之前**，主报告的 Top-3/4 结论保持 **unresolved**；满足后可升级为"EC 在 Top-3（method+geometry 双轴可判）"，并同时报四条带的数值。

这条规则与主报告 §6.2 的"不变不能升级为已认证"是同一判据的推广，**不改变**已发布的 Top-k 选集。

---

## 10. Stage A 已执行子项：给体位点 ESP 极小（零新增 SCF）

Lead 批准的 Stage A 里"xTB ESP_min（秒级）"这一项**已执行**，但实现方式比原计划更省：不用 xTB 重算，而是用 **`orca_vpot` 读既有的生产波函数**（`<NAME>_M_tzvpd.{gbw,densities}`），对给体周围的探针点求静电势 —— **零新增 SCF、零新增几何、零新增频率**。

登记的口径（见 `esp_site_basicity.json` 的 `registered_protocol`）：探针方向 = 200 点 Fibonacci 球；半径 = {1.0, 1.2, 1.4, 1.6, 1.8} × **r_vdW**（Bondi）；可及性 = 与任何其它核的距离 ≥ 1.0 × r_vdW；站点值 = 该给体所有可及点的 V 最小值（Eh/e 与 kcal·mol⁻¹/e）。

**覆盖：6/12 分子**（有保留波函数的：DMC、EMC、DEC、GBL、SL、TMP）；其余 6 个 fail-visible 记 `wavefunction_not_kept`（EC、PC、DME、DOL、DMSO、AN）——补它们需要一次单点（不在本包内，属于 Stage B 可选）。

| 分子 | 波函数档 | 站点数 | 最强站点 | ESP_min (kcal·mol⁻¹/e) | 生产 1+ 实际结合的给体 |
|---|---|---|---|---|---|
| DMC | M_tzvpd | 3 | **O3** | **−38.97** | O3（1.821 Å）✓ |
| EMC | M_tzvpd | 3 | **O4** | **−45.38** | O4（1.816 Å）✓ |
| DEC | M_tzvpd | 3 | **O4** | −38.89 | O4（1.810 Å）✓ |
| GBL | M_tzvpd | 2 | **O0** | −18.52 | O0（1.833 Å）✓ |
| SL | M_tzvpd | 3 | **O2**（O0 次之 −29.52） | −30.97；**S1 = +0.25（不是给体）** | O0+O2（2.053/2.054）✓ |
| TMP | M（TZVP 波函数） | 5 | **O3** | −46.56 | 1+ 用 O4/O6（1.988/1.996）；**2+ 恰好用 O3（1.834）** |

**两条值得记的结果：**

1. **独立交叉验证**：在 5 个"生产几何里 O 给体明确"的分子上（DMC/EMC/DEC/GBL/SL），**ESP 极小预测的最强给体 = 生产几何实际结合的给体，5/5 一致**。这说明 ESP_min 可以作为 motif 枚举的给体排序依据，而不是只能靠 Löwdin 电荷代理。
2. **TMP 的例外很有信息量**：ESP 最强站点是 **O3**，而 1+ 态用的是 O4/O6、2+ 态用的正是 O3。这与 §2 的 TMP `motif_switch` 相互印证：**氧化把 Li⁺ 推到 ESP 更负的站点**——这是"配位结构变化"的一个独立支持证据（也解释了 TMP 的位移对两把尺子敏感 0.24 eV）。

**局限（必须一起报）**：①只覆盖 6/12；②ESP 是**气相、无 Li、无溶剂**的量，只作位点排序，不是结合能；③TMP 用的是 def2-TZVP 波函数（TZVPD 的 gbw 未保留），档位差异已登记在 `wavefunction_leg` 列。

---

## 11. 未做与限制

1. **没有提交任何作业**；manifest 是请求。
2. **没有把这两个翻转升级**：在三档构造上一致 ≠ 已认证；method 轴 0/66 的事实未变。
3. **DEC 的强电子响应未被解释**：本文只证明它与已测结构量无关（Pearson r：Li–O 伸长 −0.06、共价重排 −0.49、Li⁺ 相对结合 −0.71，n=12），没有给出机理；需要 DEC 的 motif 级或畸变扫描（不在本包内）。
4. **DOL 的几何灵敏度不可估**（不在 8 分子方法审计队列），SL 的 0.531 eV 是实测值但只代表"pilot 几何 vs 生产几何"这一条路径，不等于 motif 系综的完整散布。
5. cohort 纪律：本附录所有计数属 **cohort P**；若下游要引用 cohort R，必须重新计算（DEC|SL 在 R 里不存在）。
