# WP6 选择性显式微溶剂化（C2）——设计 + 算力请求（REQUEST ONLY）

> 本文件由 `scripts/production/validation/build_wp6_microsolvation_package.py`
> 确定性生成。**本轮没有提交任何 DFT 作业**（`submitted_jobs = 0`）。

## 1. 这一层要回答什么

C2 是 **定向敏感性检查**，不是溶剂化自由能。prereg 的修正案把它定义为
「first-shell microsolvation (coordination number 2)」，且 v2 §17.2 明令不得对
任意 cluster 系综做平均。本任务固定 **R = DME**，比较：

| 量 | 定义 | 状态 |
|---|---|---|
| `S_f` | `G_ens(M_plus) − G_ens(M)` | 已测（WP3/WP4），零新算 |
| `S_Li` | `G_ens(LiM_2plus) − G_ens(LiM_plus)` | 已测（WP4），零新算 |
| **`S_LiR`** | `G_ens(LiMR_2plus) − G_ens(LiMR_plus)` | **本请求** |

`S_LiR` 必须与 `S_Li` **同构构造**（同样是两个 Li 态的系综 Gibbs 能之差），
否则 pair 差不可比。

## 2. 选择：12 个分子，三个 tier，四条准则同时满足

选择依据不是印象，而是 WP5 `independent_uncertainty_pairs.csv` 的 A2 轴
（`S_f` vs `S_Li`）逐 pair 状态：

- **provisional 配位翻转 pair = 2**：DEC|SL、DME|DOL
- **UNRESOLVED pair = 11**
- 其余为 stable backbone

| tier | n | 准则 | 分子 |
|---|---|---|---|
| 1 | 4 | 排序翻转参与者（决策真正有争议处） | DEC、DME、DOL、SL |
| 2 | 4 | 高不确定性（unresolved pair 参与者） | EMC、GBL、PC、TMP |
| 3 | 4 | 家族覆盖代表 | AN、DMC、DMSO、EC |

12 个分子覆盖 **8 个家族**：cyclic_carbonate、ester、ether、linear_carbonate、nitrile、phosphate、sulfone、sulfoxide。逐分子依据见 `wp6_selection.csv`。

## 3. 预注册判据（在跑之前定死）

| 判定 | 条件 |
|---|---|
| `FLIP_SURVIVES_MICROSOLVATION` | sign(D_S_LiR) == sign(D_S_Li) and |D_S_LiR| > h_S_LiR |
| `FLIP_REVERSED_BY_MICROSOLVATION` | sign(D_S_LiR) == sign(D_S_f) and |D_S_LiR| > h_S_LiR |
| `UNRESOLVED_AT_C2` | |D_S_LiR| <= h_S_LiR |

其中 `h_S_LiR` = 数值项（新腿的 AnFreq/NumFreq 审计）+ 构象项（C2 系综 lowering）。
**method 轴对 `S_LiR` 不存在**，因此 C2 的一切结论只能是 `provisional`——
按 WP5 的认证口径，method 与 numerical 必须在两个模型上都齐备才算 certified，
所以 C2 结果**不得**进入「可认证翻转」计数。这一条先写死，避免事后解释。

## 4. 两个预注册风险（都要在 DFT 之前处理）

- **DME 可能把 M 从 Li 上挤掉**：DME 是强双齿醚；C2 态可能变成 Li(DME)2 + 游离 M，而不是 Li-M-DME——那样这条腿就不是「溶质 + 一个溶剂」的探针 → Step 0 的 xTB 筛逐腿报出实际配位 motif，然后再决定是否花 DFT；M 被挤掉的腿按 motif_switch 单独报，绝不静默平均
- **溶质等于溶剂（M = DME，C08）**：R = DME 且 C08 本身就是 DME，这条腿是均相 [Li(DME)2] → 保留（C08 是翻转参与者）并标注为均相；同时可作为与既有 Stage-9 shell 结构的锚点
- **系综 vs 单构象**：S_Li 是系综标签；只做单个 C2 构象不可比 → C2 腿沿用同一系综协议（每 motif ≥3 构象）

第一条尤其关键：DME 是强双齿醚，**可能把 M 从 Li 上挤掉**。若真是
`Li(DME)2 + 游离 M`，那这条腿就不是「溶质 + 一个溶剂」，必须按 `motif_switch`
单独报，不能混进 S_LiR 的比较。所以**先用 cheap 层（GFN2-xTB）筛 motif，再决定是否花 DFT**。

## 5. 算力请求（实测成本外推，非拍脑袋）

锚点：既有 `LiM_plus`/`LiM_2plus` 腿的**实测** core-h（4 核、def2-TZVPD、SMD、Opt+AnFreq），
乘一个「加一个 DME（15 原子双齿配体）」的因子。

| 档 | 分子数 | 腿数 | 预估 core-h（中心） | 区间 |
|---|---|---|---|---|
| Tier 1 | 4 | 8 | 165.16 | 144.51 – 227.09 |
| Tier 2 | 4 | 8 | 180.37 | 157.83 – 248.01 |
| Tier 3 | 4 | 8 | 85.05 | 74.42 – 116.95 |

**合计：24 腿 / 12 分子 / 中心估计 430.58 core-h（区间 376.76 – 592.05）。**

因子取 1.6（区间 1.4–2.2）是 **ESTIMATE**：解析 N³ 投影在 30 原子量级会高估，而 Stage 9 的 r2SCAN-3c shell 与冻结方法不可比，所以给区间而不是单值。

另有 **Step 0 廉价筛（GFN2-xTB motif，本地、约 0.2 core-h）**，不在上表内。

## 6. 我做了什么 / 没做什么

- **做了**：选择（零计算）、设计、预注册判据、QC 清单、按实测成本外推的预算、
  以及 `S_Li` baseline 的 66 对 pair 快照（`wp6_pair_baseline.csv`）。
- **Step 0 已执行并批准**（本地 GFN2-xTB motif 筛，无 HPC）：36 条腿全部正常终止，
  QC 质子迁移 0、DME 全腿未解离；**没有任何分子出现「游离态是更低极小」**，
  即 DME 不把 M 挤掉，Tier 1 的「溶质 + 一个 DME」探针设计成立。
  结果见 `wp6_step0_report.md` 与 `wp6_step0_dme_screen.csv`。
- **没做**：没有提交任何 DFT；没有改任何冻结表；`S_f`/`S_Li` 一个数都没动。
- 所以本任务交付的是**可授权的执行包**，不是 C2 结论。要得到 C2 结论必须先被授权算力。
