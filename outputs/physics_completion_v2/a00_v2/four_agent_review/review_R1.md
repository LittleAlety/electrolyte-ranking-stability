# R1 —— 化学与分子身份审查（只读审计）

**审查角色：** R1 化学与分子身份审查员
**仓库：** `E:\Claude Code\电解液溶剂-HB\电解液溶剂HB-Code`
**基准：** 分支 `codex/coverage-v4-freeze-20261107`，HEAD `93a09e9`（2026-11-24 复核）
**日期：** 2026-11-24
**范围：** 18 个分子 × 4 个主态（`M` / `M_plus` / `LiM_plus` / `LiM_2plus`）= **72 个 canonical positions**
**性质：** 只读。未提交 HPC、未运行 ORCA/xTB、未修改任何冻结文件或正式生产表、未删除证据。

> 本报告的全部判断来自本会话**重新读取 72 个 `declared_source_path` 指向的原始 ORCA 日志**（`job.out` / `.log`），
> 不采信文件名、列名或既有标签的结论。凡与既有标签一致处标「复核一致」，凡冲突处单列 §5。
> 每行主张给出 `claim_id / evidence_id / verdict / reason / affected_files / risk / proposed_action / reproducibility`。

---

## 0. 只读边界与工作树（自证）

| 项 | 实测值 | 说明 |
|---|---|---|
| `production_ensemble_labels.csv` sha256 | `c21003f5…38ae0c80` | = `EXTENSION_TABLE_REGISTRY.json` 记录的冻结值，**未改** |
| `production_ensemble_labels_extension_v1.csv` sha256 | `1c8ab396…5524af` | = 注册值，**未改** |
| `git status --porcelain` | `?? .py`、`?? docs/handoffs/a_v2_closeout_20261124/` | 唯一新文件是本报告目录；无跟踪文件改动 |
| 新提交 / 新计算 | 无 | 未触碰 ORCA/xTB/HPC |
| 删除证据 | 无 | — |

---

## 1. 总体裁决（先给结论）

**总体裁决：`HOLD`。**

理由必须分两层说清，否则会被误读：

| 层 | 结论 |
|---|---|
| **化学层：这 72 个物种是不是它声称的东西？** | **是。72/72 通过**（组成、电荷、多重度、NEL、原子数、重原子连接性、Li 计数全部与「SMILES + 态定义」一致，声明源哈希 72/72 匹配） |
| **记录层：档案是否忠实记录了这就是那个物种？** | **不通过（HOLD）**：1 处硬矛盾（`C17\|LiM_plus` 的 Li 配位数与 `li_o_ang` 对不上）、1 处证据源错位（`EA\|LiM_2plus` 的声明源不含其 G）、1 处跨文档冲突（扩展系综「0/24 accepted」vs 扩展标签表 4 行 accepted） |

**一句话：问题不在化学，在记录。** 72 个物种的身份可以签字；但上述 3 处必须先修。

### 1.1 关键计数

| 维度 | 结果 |
|---|---|
| canonical positions | 72（主集 12×4 = 48，扩展 6×4 = 24） |
| 分子式与「SMILES + 态定义」一致 | **72 / 72** |
| NEL 与组成自洽（NEL = ΣZ − q） | **72 / 72** |
| 电荷一致 | **72 / 72** |
| 多重度一致（并核宇称） | **72 / 72** |
| 原子数一致 | **72 / 72** |
| 重原子连接性 / 异构体一致 | **72 / 72** |
| LiM 位置恰好 1 个 Li | **36 / 36** |
| M / M_plus 位置 0 个 Li | **36 / 36** |
| 日志正常终止、无 SCF 失败 | **72 / 72** |
| 声明源 SHA256（逐文件重算） | **72 / 72** |
| A3 目标物种 | **71 VERIFIED + 1 FAILED**（唯一 FAILED 独立复现） |
| `G_qRRHO` 能在声明源中逐字找到 | **70 / 72**（EA 错位、MA 按设计留空） |
| 声明源含频率块 | **71 / 72**（缺的正是 `EA\|LiM_2plus`） |
| 逐位置 verdict | **34 PASS / 35 PASS_WITH_LIMITATION / 2 HOLD / 1 FAIL** |

---

## 2. 证据基线与方法

### 2.1 证据编号

| ID | 文件 | 规模/用途 |
|---|---|---|
| E01 | `outputs/physics_completion_v2/a00_v1_3/A13_evidence_roots.csv` | 72 行；每个位置的 `declared_source_path`、证据根、记录/实测 SHA256 |
| E02 | `outputs/physics_completion_v2/a00_v1_3/core18_v2_state_registry.csv` | 72 行；expected/observed charge/multiplicity、A1–A5、G_qRRHO |
| E03 | `work/evidence18_strict_closure_20261116_codex/EVIDENCE_MATRIX_18x4.csv` | 72 行；A3/A5 标签的上游来源 |
| E04 | `outputs/physics_completion/free_states/production_ledger.csv` | 60 行（12 分子，含 12 条 `M_tzvpd` 腿）；charge/mult/`li_o_ang`/`nonli_components` |
| E05 | `outputs/physics_completion/ensembles/production_ensemble_labels.csv` | 48 行冻结主集标签 |
| E06 | `outputs/physics_completion/ensembles/production_ensemble_labels_extension_v1.csv` | 4 行（仅 SN）；含 charge/mult/NEL/formula |
| E07 | `outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json` | 证据根、72/72 哈希、三布尔量 |
| E08 | `outputs/physics_completion_v2/a00_v1_3/A00_validation.json` | A00-01…A00-12；含 A00-06 扩展系综断言 |
| E09 | `work/evidence18_strict_closure_20261116_codex/GAPS_AND_DISPOSITION_V2.csv` | 48 行；`MA\|LiM_2plus` 的官方处置原文 |
| E10 | `outputs/physics_completion/ensembles/production_ensemble_manifest.json` | `li_contact_a = 3.0`、`connectivity = 1.3× covalent radii`、`neutral_slot_mapping` |
| E11 | `outputs/physics_completion/ensembles/production_ensemble_structures.csv` | 246 行成员；charge/mult/`candidate_species_ok`/`li_denticity` |
| E12 | `outputs/physics_completion/ensembles/production_ensemble_dispositions.csv` | 103 行成员处置 |
| E13 | **原始 ORCA 日志**（72 个，路径见 E01） | 本报告第一手证据 |
| E14 | `data/metadata/core_set.csv`、`physics_completion_set.csv`、`physics_completion_extension_pool.csv` | SMILES / cohort 登记 |
| E15 | `work/evidence18_strict_closure_20261116_codex/EXTENSION_TABLE_REGISTRY.json` | 扩展表 4 行 / sha `1c8ab396…` |
| E16 | `../work/acceptance_4new_20261117/ACCEPTANCE_4NEW_SUMMARY.json` | EA/SN/PC/SL 四个位置的 charge/mult/composition/parity 验收 |
| E17 | `work/wp2prod/TMP/LiM_plus/` 下的 `TMP_LiM_plus.log`、`anfreq_rescue/geom.xyz`、`TMP_LiM_plus_opt.xyz`、`superseded_numfreq/TMP_LiM_plus.pre_rescue.json` | `C17\|LiM_plus` 矛盾的三方对质 |

### 2.2 我从日志里核了什么（判据写死，可复现）

1. **电荷 / 多重度 / 电子数**：ORCA 头部的 `Total Charge …`、`Multiplicity …`、`Number of Electrons NEL …`。每个日志必须只有**唯一**取值（72/72 是唯一值）。
2. **组成与分子式**：取日志**末次** `CARTESIAN COORDINATES (ANGSTROEM)` 块数元素；与 RDKit 从 `core_set.csv` SMILES 生成的 `AddHs` 分子式相比，`LiM_plus`/`LiM_2plus` 再加 1 个 Li。
3. **NEL 自洽**：`NEL_expected = ΣZ(组成) − charge`；并核宇称（NEL 偶 ⇔ 多重度奇）。72/72 通过。
4. **连接性 / 异构体**：由末次几何按 `1.30 × 共价半径` 建**重原子**邻接图，与 RDKit 重原子图比 `(元素, 度)` 多重集 + 键对计数。这一步专为区分同分异构体（`DOL` 与 `MA` 同为 `C3H6O2`）而设。
5. **Li 身份与配位**：Li 原子计数；最近 Li–供体（O/N/S/P/F）距离；按项目规则 `li_contact_a = 3.0 Å`（E10）判断是否仍在接触；另用更严格的 `1.20 × 共价半径`（Li–O 阈值 2.33 Å）做 union-find 片段计数，作为「是否真的分开」的敏感性检查。
6. **数值可追溯**：把 E02 的 `G_qRRHO_eh` 与日志里的 `Final Gibbs free energy …` 逐字比对。

**方法边界（必须随结论一起引用）**

- 只比**重原子邻接**，不比键级：共振式/互变异构级别的差异不会被我这一步抓到（但分子式、NEL、多重度、Li 计数会约束）。
- H 原子不比坐标：其数量由分子式约束。
- 主集 `M` 位置的声明源是 `M_tzvpd` 腿；ledger 里另有一条 def2-TZVP 的 `M` 腿，**不在 A13 证据集内**，本轮不审其身份。
- 「2 片段」在我的严格判据下会把 `C09|LiM_2plus`（2.415 Å）与 `C14|LiM_2plus`（2.439 Å）判成分开；按项目 3.0 Å 规则二者仍算成键。两个口径都写进 §3，不择一隐藏。

### 2.3 已知关键事实的独立核验（复核一致）

| 事实（来自总控只读审计） | 本会话复核 | 结论 |
|---|---|---|
| A13 证据根两个：repo 59 + parent 13 = 72 | 按 `evidence_root` 逐行计数 59/13；13 个 parent 全为扩展（EA×4、MA×4、`SN\|LiM_2plus`、TEGDME×4） | **一致** |
| `MA\|LiM_2plus`：A1 COMPLETED、A2 VERIFIED、**A3 FAILED**（Li 解离成 2 片段） | 优化 `HURRAY` 收敛、正常终止；端点 Li–最近 O = **3.956 Å**；片段 = `C3H6O2` + `Li`；官方 `why_stopped` 原文复现 | **一致** |
| 主集 accepted 45 / limited 2 / provisional 1（48 行） | 逐行重算 45/2/1；三个非 accepted 位置为 `C01\|M_plus`、`C01\|LiM_2plus`、`C04\|LiM_2plus` | **一致** |
| 扩展 24/24 执行、23/24 有频率 | 24/24 正常终止；含频率块 **23/24** | **一致**；缺者为 **`EA\|LiM_2plus`**（§5 IC-3） |
| 扩展系综 0/24 accepted | A13/E08 如此声明；但 E06 有 4 行 `accepted` | **两文档冲突**（§5 IC-4） |

---

## 3. 逐位置明细（72 行）

> 每行对应一个 canonical position。`evidence_id` 指向该位置的原始日志（E13）＋E01/E02。
> `reproducibility` 的 S 编号见 §8。

### 3.1 `M` 态（18 个位置）

| claim_id | position | evidence_id | verdict | reason | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|---|
| R1-P01 | FEC\|M | E13(job.out@recovery_4301233)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：中性态 q0/m1，NEL=54，C3H3FO3，10 原子；重原子图与 SMILES 一致，1 片段 | work/fec_execution_20261113_codex/recovery_4301233/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P02 | VC\|M | E13(job.out@recovery_4314412)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：中性态 q0/m1，NEL=44，C3H2O3，8 原子；重原子图与 SMILES 一致，1 片段 | work/vc_execution_20261114_codex/recovery_4314412/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P03 | TEGDME\|M | E13(job.out@TEGDME_M_ANFREQ)+E01+E02 | **PASS** | 中性态 q0/m1，NEL=122，C10H22O5，37 原子；重原子图与 SMILES 一致，1 片段 | ../work/tegdme_m_anfreq_result_20261118/TEGDME_M_ANFREQ/job.out | low | none | S1,S2,S3 |
| R1-P04 | EA\|M | E13(job.out@EA_M)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：中性态 q0/m1，NEL=48，C4H8O2，14 原子；重原子图与 SMILES 一致，1 片段 | ../docs/handoffs/evidence18_20261107/batch1_recovery_20261109/EA_M/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P05 | MA\|M | E13(job.out@recovery_4260451)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：中性态 q0/m1，NEL=40，C3H6O2，11 原子；重原子图与 SMILES 一致，1 片段 | ../docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4260451/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P06 | SN\|M | E13(job.out@recovery_4318445)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：中性态 q0/m1，NEL=42，C4H4N2，10 原子；重原子图与 SMILES 一致，1 片段 | work/sn_execution_20261115_codex/recovery_4318445/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P07 | C01\|M_tzvpd | E13(DMC_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=48，C3H6O3，12 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/DMC/M_tzvpd/DMC_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P08 | C02\|M_tzvpd | E13(EMC_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=56，C4H8O3，15 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/EMC/M_tzvpd/EMC_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P09 | C03\|M_tzvpd | E13(DEC_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=64，C5H10O3，18 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/DEC/M_tzvpd/DEC_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P10 | C04\|M_tzvpd | E13(EC_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=46，C3H4O3，10 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/EC/M_tzvpd/EC_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P11 | C05\|M_tzvpd | E13(PC_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=54，C4H6O3，13 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/PC/M_tzvpd/PC_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P12 | C08\|M_tzvpd | E13(DME_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=50，C4H10O2，16 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/DME/M_tzvpd/DME_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P13 | C09\|M_tzvpd | E13(DOL_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=40，C3H6O2，11 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/DOL/M_tzvpd/DOL_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P14 | C13\|M_tzvpd | E13(GBL_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=46，C4H6O2，12 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/GBL/M_tzvpd/GBL_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P15 | C14\|M_tzvpd | E13(SL_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=64，C4H8O2S，15 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/SL/M_tzvpd/SL_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P16 | C15\|M_tzvpd | E13(DMSO_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=42，C2H6OS，10 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/DMSO/M_tzvpd/DMSO_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P17 | C16\|M_tzvpd | E13(AN_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=22，C2H3N，6 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/AN/M_tzvpd/AN_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |
| R1-P18 | C17\|M_tzvpd | E13(TMP_M_tzvpd.log)+E01+E02 | **PASS_WITH_LIMITATION** | 中性态 q0/m1，NEL=74，C3H9O4P，17 原子；重原子图与 SMILES 一致。A13 能量取自 M_tzvpd 腿（def2-TZVPD），ledger 另有 def2-TZVP 的 'M' 腿未用于 A13（registry neutral_leg_note 已声明） | work/wp2prod/TMP/M_tzvpd/TMP_M_tzvpd.log | low | A00-v2 正文写明 'position C0x\|M → 证据源 C0x\|M_tzvpd' 的映射，避免把中性生产腿与 def2-TZVP 敏感性腿混淆 | S1,S2,S3,S6 |

### 3.2 `M_plus` 态（18 个位置）

| claim_id | position | evidence_id | verdict | reason | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|---|
| R1-P19 | C01\|M_plus | E13(DMC_M_plus.log)+E01+E02 | **PASS_WITH_LIMITATION** | 身份 PASS（阳离子自由基 q1/m2，NEL=47，C3H6O3，12 原子；重原子图与 SMILES 一致，1 片段）。但 accepted=limited / sampling_limited：n_registered=2、n_qc_failed=2、n_unique=1、rescue_budget_exhausted——限制在构象采样，不在分子身份 | work/wp2prod/DMC/M_plus/DMC_M_plus.log | medium | 报告中把身份（q/m/组成）与采样限制分开陈述；不得把 limited 读成身份失败 | S1,S2,S3,S4,S7 |
| R1-P20 | C02\|M_plus | E13(EMC_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=55，C4H8O3，15 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/EMC/M_plus/EMC_M_plus.log | low | none | S1,S2,S3 |
| R1-P21 | C03\|M_plus | E13(DEC_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=63，C5H10O3，18 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/DEC/M_plus/DEC_M_plus.log | low | none | S1,S2,S3 |
| R1-P22 | C04\|M_plus | E13(EC_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=45，C3H4O3，10 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/EC/M_plus/EC_M_plus.log | low | none | S1,S2,S3 |
| R1-P23 | C05\|M_plus | E13(PC_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=53，C4H6O3，13 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/PC/M_plus/PC_M_plus.log | low | none | S1,S2,S3 |
| R1-P24 | FEC\|M_plus | E13(job.out@recovery_4303013)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：阳离子自由基 q1/m2，NEL=53，C3H3FO3，10 原子；重原子图与 SMILES 一致，1 片段 | work/fec_execution_20261113_codex/recovery_4303013/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P25 | VC\|M_plus | E13(job.out@recovery_4315040)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：阳离子自由基 q1/m2，NEL=43，C3H2O3，8 原子；重原子图与 SMILES 一致，1 片段 | work/vc_execution_20261114_codex/recovery_4315040/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P26 | C08\|M_plus | E13(DME_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=49，C4H10O2，16 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/DME/M_plus/DME_M_plus.log | low | none | S1,S2,S3 |
| R1-P27 | C09\|M_plus | E13(DOL_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=39，C3H6O2，11 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/DOL/M_plus/DOL_M_plus.log | low | none | S1,S2,S3 |
| R1-P28 | TEGDME\|M_plus | E13(job.out@M_plus)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=121，C10H22O5，37 原子；重原子图与 SMILES 一致，1 片段 | ../work/tegdme_m_plus_anfreq_result_20261120/M_plus/job.out | low | none | S1,S2,S3 |
| R1-P29 | EA\|M_plus | E13(job.out@EA_M_plus)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：阳离子自由基 q1/m2，NEL=47，C4H8O2，14 原子；重原子图与 SMILES 一致，1 片段 | ../docs/handoffs/evidence18_20261107/batch1_recovery_20261109/EA_M_plus/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P30 | MA\|M_plus | E13(job.out@recovery_4245538)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：阳离子自由基 q1/m2，NEL=39，C3H6O2，11 原子；重原子图与 SMILES 一致，1 片段 | ../docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4245538/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |
| R1-P31 | C13\|M_plus | E13(GBL_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=45，C4H6O2，12 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/GBL/M_plus/GBL_M_plus.log | low | none | S1,S2,S3 |
| R1-P32 | C14\|M_plus | E13(SL_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=63，C4H8O2S，15 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/SL/M_plus/SL_M_plus.log | low | none | S1,S2,S3 |
| R1-P33 | C15\|M_plus | E13(DMSO_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=41，C2H6OS，10 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/DMSO/M_plus/DMSO_M_plus.log | low | none | S1,S2,S3 |
| R1-P34 | C16\|M_plus | E13(AN_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=21，C2H3N，6 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/AN/M_plus/AN_M_plus.log | low | none | S1,S2,S3 |
| R1-P35 | C17\|M_plus | E13(TMP_M_plus.log)+E01+E02 | **PASS** | 阳离子自由基 q1/m2，NEL=73，C3H9O4P，17 原子；重原子图与 SMILES 一致，1 片段 | work/wp2prod/TMP/M_plus/TMP_M_plus.log | low | none | S1,S2,S3 |
| R1-P36 | SN\|M_plus | E13(job.out@recovery_4318965)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：阳离子自由基 q1/m2，NEL=41，C4H4N2，10 原子；重原子图与 SMILES 一致，1 片段 | work/sn_execution_20261115_codex/recovery_4318965/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3 |

### 3.3 `LiM_plus` 态（18 个位置）

| claim_id | position | evidence_id | verdict | reason | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|---|
| R1-P37 | C01\|LiM_plus | E13(DMC_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=50，C3H6LiO3，Li 数=1，最近 Li–供体 1.821 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/DMC/LiM_plus/DMC_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P38 | C02\|LiM_plus | E13(EMC_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=58，C4H8LiO3，Li 数=1，最近 Li–供体 1.816 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/EMC/LiM_plus/EMC_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P39 | C03\|LiM_plus | E13(DEC_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=66，C5H10LiO3，Li 数=1，最近 Li–供体 1.810 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/DEC/LiM_plus/DEC_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P40 | C04\|LiM_plus | E13(EC_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=48，C3H4LiO3，Li 数=1，最近 Li–供体 1.834 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/EC/LiM_plus/EC_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P41 | C05\|LiM_plus | E13(PC_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=56，C4H6LiO3，Li 数=1，最近 Li–供体 1.833 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/PC/LiM_plus/PC_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P42 | FEC\|LiM_plus | E13(job.out@recovery_4305889)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：Li 条件态 q1/m1，NEL=56，C3H3FLiO3，Li 数=1，最近 Li–供体 1.852 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/fec_execution_20261113_codex/recovery_4305889/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3,S4 |
| R1-P43 | VC\|LiM_plus | E13(job.out@recovery_4315679)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：Li 条件态 q1/m1，NEL=46，C3H2LiO3，Li 数=1，最近 Li–供体 1.842 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/vc_execution_20261114_codex/recovery_4315679/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3,S4 |
| R1-P44 | C08\|LiM_plus | E13(DME_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=52，C4H10LiO2，Li 数=1，最近 Li–供体 1.906 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/DME/LiM_plus/DME_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P45 | C09\|LiM_plus | E13(DOL_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=42，C3H6LiO2，Li 数=1，最近 Li–供体 2.083 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/DOL/LiM_plus/DOL_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P46 | TEGDME\|LiM_plus | E13(job.out@LiM_plus)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=124，C10H22LiO5，Li 数=1，最近 Li–供体 1.941 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | ../work/tegdme_lim_plus_anfreq_result_20261121/LiM_plus/job.out | low | none | S1,S2,S3,S4 |
| R1-P47 | EA\|LiM_plus | E13(job.out@recovery_4239715)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：Li 条件态 q1/m1，NEL=50，C4H8LiO2，Li 数=1，最近 Li–供体 1.814 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | ../docs/handoffs/evidence18_20261107/batch2_EA_Li_20261110/recovery_4239715/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3,S4 |
| R1-P48 | MA\|LiM_plus | E13(job.out@recovery_4272013)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：Li 条件态 q1/m1，NEL=42，C3H6LiO2，Li 数=1，最近 Li–供体 1.818 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | ../docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4272013/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3,S4 |
| R1-P49 | C13\|LiM_plus | E13(GBL_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=48，C4H6LiO2，Li 数=1，最近 Li–供体 1.833 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/GBL/LiM_plus/GBL_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P50 | C14\|LiM_plus | E13(SL_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=66，C4H8LiO2S，Li 数=1，最近 Li–供体 2.053 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/SL/LiM_plus/SL_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P51 | C15\|LiM_plus | E13(DMSO_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=44，C2H6LiOS，Li 数=1，最近 Li–供体 1.778 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/DMSO/LiM_plus/DMSO_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P52 | C16\|LiM_plus | E13(AN_LiM_plus.log)+E01+E02 | **PASS** | Li 条件态 q1/m1，NEL=24，C2H3LiN，Li 数=1，最近 Li–供体 1.935 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/AN/LiM_plus/AN_LiM_plus.log | low | none | S1,S2,S3,S4 |
| R1-P53 | C17\|LiM_plus | E13(TMP_LiM_plus.log)+E01+E02 | **HOLD** | 元素身份 PASS（q1/m1、NEL=76、C3H9LiO4P、18 原子、Li 数 1），但 ledger li_o_ang=1.769 Å 与其声明证据矛盾：anfreq_rescue/geom.xyz 与 log 输入逐原子一致（max Δ=0.0000 Å），实测 Li–O=1.988/1.996 Å（双齿）；1.769 Å 来自被取代的失败 NumFreq 腿（TMP_LiM_plus_opt.xyz） | work/wp2prod/TMP/LiM_plus/TMP_LiM_plus.log; work/wp2prod/TMP/LiM_plus/anfreq_rescue/geom.xyz; work/wp2prod/TMP/LiM_plus/TMP_LiM_plus_opt.xyz; work/wp2prod/TMP/LiM_plus/superseded_numfreq/TMP_LiM_plus.pre_rescue.json | high | A05/A00-v2：①li_o_ang 改为与 primary 几何一致（1.988/1.996 Å 两个接触）或双值并列；②geometry_producer_input 由 superseded_numfreq 改为 c04/rescue 几何；③C17 Li 配位重述为双齿 | S1,S4,S6 |
| R1-P54 | SN\|LiM_plus | E13(job.out@recovery_4323275)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：Li 条件态 q1/m1，NEL=44，C4H4LiN2，Li 数=1，最近 Li–供体 1.943 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/sn_li_execution_20261115_codex/recovery_4323275/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3,S4 |

### 3.4 `LiM_2plus` 态（18 个位置）

| claim_id | position | evidence_id | verdict | reason | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|---|
| R1-P55 | C01\|LiM_2plus | E13(DMC_LiM_2plus.log)+E01+E02 | **PASS_WITH_LIMITATION** | 身份 PASS（Li 条件态 q2/m2，NEL=49，C3H6LiO3，Li 数=1，最近 Li–供体 1.927 Å，片段数 1；去 Li 重原子图与 SMILES 一致）。但 accepted=limited / sampling_limited：n_registered=2、n_qc_failed=2、n_unique=1、rescue_budget_exhausted——限制在构象采样，不在分子身份 | work/wp2prod/DMC/LiM_2plus/DMC_LiM_2plus.log | medium | 报告中把身份（q/m/组成）与采样限制分开陈述；不得把 limited 读成身份失败 | S1,S2,S3,S4,S7 |
| R1-P56 | C02\|LiM_2plus | E13(EMC_LiM_2plus.log)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=57，C4H8LiO3，Li 数=1，最近 Li–供体 1.901 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/EMC/LiM_2plus/EMC_LiM_2plus.log | low | none | S1,S2,S3,S4 |
| R1-P57 | C03\|LiM_2plus | E13(DEC_LiM_2plus.log)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=65，C5H10LiO3，Li 数=1，最近 Li–供体 1.905 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/DEC/LiM_2plus/DEC_LiM_2plus.log | low | none | S1,S2,S3,S4 |
| R1-P58 | C04\|LiM_2plus | E13(EC_LiM_2plus.log)+E01+E02 | **PASS_WITH_LIMITATION** | 身份 PASS（Li 条件态 q2/m2，NEL=47，C3H4LiO3，Li 数=1，最近 Li–供体 1.903 Å，片段数 1；去 Li 重原子图与 SMILES 一致）。accepted=provisional / in_progress：A5 复核为 1 kept of 5 candidates、4 unresolved QC failures、rescue 4369376 与已有成员重复（RMSD 0.1199 Å） | work/wp2prod/EC/LiM_2plus/EC_LiM_2plus.log | medium | 维持 provisional；补到第二个不同成员前不得升级为 accepted。身份字段无需重算 | S1,S2,S3,S4,S7 |
| R1-P59 | C05\|LiM_2plus | E13(PC_LiM_2plus.log)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=55，C4H6LiO3，Li 数=1，最近 Li–供体 1.896 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/PC/LiM_2plus/PC_LiM_2plus.log | low | none | S1,S2,S3,S4 |
| R1-P60 | FEC\|LiM_2plus | E13(job.out@recovery_4307027)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：Li 条件态 q2/m2，NEL=55，C3H3FLiO3，Li 数=1，最近 Li–供体 1.977 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/fec_execution_20261113_codex/recovery_4307027/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3,S4 |
| R1-P61 | VC\|LiM_2plus | E13(job.out@recovery_4316936)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：Li 条件态 q2/m2，NEL=45，C3H2LiO3，Li 数=1，最近 Li–供体 2.007 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/vc_execution_20261114_codex/recovery_4316936/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3,S4 |
| R1-P62 | C08\|LiM_2plus | E13(DME_LiM_2plus.log)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=51，C4H10LiO2，Li 数=1，最近 Li–供体 1.903 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/DME/LiM_2plus/DME_LiM_2plus.log | low | none | S1,S2,S3,S4 |
| R1-P63 | C09\|LiM_2plus | E13(DOL_LiM_2plus.log)+E01+E02 | **PASS_WITH_LIMITATION** | 身份 PASS（Li 条件态 q2/m2，NEL=41，C3H6LiO2，Li 数=1，最近 Li–供体 2.415 Å，片段数 2；去 Li 重原子图与 SMILES 一致）。但 2.415 Å 是除 MA 外最长的 Li–O 接触：按项目 3.0 Å contact 规则仍判成键（A3=VERIFIED），按 1.20×共价半径严格判据则判为 2 片段——A3 分类对阈值敏感 | work/wp2prod/DOL/LiM_2plus/DOL_LiM_2plus.log | medium | A00-v2/A05 明写 A3 的 Li–contact 判据（manifest li_contact_a=3.0 Å）与 denticity，避免“2 片段”措辞歧义 | S1,S4 |
| R1-P64 | TEGDME\|LiM_2plus | E13(job.out@LiM_2plus)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=123，C10H22LiO5，Li 数=1，最近 Li–供体 1.931 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | ../work/tegdme_lim_2plus_anfreq_result_20261122/LiM_2plus/job.out | low | none | S1,S2,S3,S4 |
| R1-P65 | EA\|LiM_2plus | E13(job.out@EA_parent_opt_4359476)+E01+E02 | **HOLD** | 元素身份 PASS（q2/m2、NEL=49、C4H8LiO2、15 原子、Li–O=1.942 Å、1 片段；Opt 4359476 与 freq 4363501 几何逐原子一致），但 A13 声明证据是 Opt-only 的 EA_parent_opt_4359476/job.out（无频率、无 G）；G_qRRHO=-315.00882351 来自 4363501（EA_LiM_2plus/job.out），不在 A13 的 72 个哈希证据内——这正是 23/24 频率缺口的唯一来源 | ../work/acceptance_4new_20261117/EA_parent_opt_4359476/job.out; work/acceptance_4new_20261117/EA_LiM_2plus/job.out; work/acceptance_4new_20261117/ACCEPTANCE_4NEW_SUMMARY.json | high | A00-v2 把该位置证据源改为 freq 腿 4363501（或双源并列+双哈希），并把该 job.out 纳入证据集 | S1,S4,S6 |
| R1-P66 | MA\|LiM_2plus | E13(job.out@recovery_4279762)+E01+E02 | **FAIL** | A3=FAILED 独立复现：q2/m2、NEL=41、C3H6LiO2、12 原子；优化已收敛（HURRAY），但收敛端点 Li 距最近 O=3.956 Å（3.0 Å 接触规则外），几何分成 C3H6O2 + Li 两片段，目标物种 [LiMA]2+ 在端点不存在；与 GAPS_AND_DISPOSITION_V2 的 why_stopped 一致 | ../docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4279762/job.out | high | 不得重跑同一解离路径；按官方 minimum_next_step 换 bidentate 生成器或单独立项；该位置的 d2 数值不得进入正式差值 | S1,S2,S3,S4 |
| R1-P67 | C13\|LiM_2plus | E13(GBL_LiM_2plus.log)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=47，C4H6LiO2，Li 数=1，最近 Li–供体 1.923 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/GBL/LiM_2plus/GBL_LiM_2plus.log | low | none | S1,S2,S3,S4 |
| R1-P68 | C14\|LiM_2plus | E13(SL_LiM_2plus.log)+E01+E02 | **PASS_WITH_LIMITATION** | 身份 PASS（Li 条件态 q2/m2，NEL=65，C4H8LiO2S，Li 数=1，最近 Li–供体 2.439 Å，片段数 2；去 Li 重原子图与 SMILES 一致）。但 2.439 Å 是除 MA 外最长的 Li–O 接触：按项目 3.0 Å contact 规则仍判成键（A3=VERIFIED），按 1.20×共价半径严格判据则判为 2 片段——A3 分类对阈值敏感 | work/wp2prod/SL/LiM_2plus/SL_LiM_2plus.log | medium | A00-v2/A05 明写 A3 的 Li–contact 判据（manifest li_contact_a=3.0 Å）与 denticity，避免“2 片段”措辞歧义 | S1,S4 |
| R1-P69 | C15\|LiM_2plus | E13(DMSO_LiM_2plus.log)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=43，C2H6LiOS，Li 数=1，最近 Li–供体 1.990 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/DMSO/LiM_2plus/DMSO_LiM_2plus.log | low | none | S1,S2,S3,S4 |
| R1-P70 | C16\|LiM_2plus | E13(AN_LiM_2plus.log)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=23，C2H3LiN，Li 数=1，最近 Li–供体 2.180 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/AN/LiM_2plus/AN_LiM_2plus.log | low | none | S1,S2,S3,S4 |
| R1-P71 | C17\|LiM_2plus | E13(TMP_LiM_2plus.log)+E01+E02 | **PASS** | Li 条件态 q2/m2，NEL=75，C3H9LiO4P，Li 数=1，最近 Li–供体 1.834 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | work/wp2prod/TMP/LiM_2plus/TMP_LiM_2plus.log | low | none | S1,S2,S3,S4 |
| R1-P72 | SN\|LiM_2plus | E13(job.out@SN_LiM_2plus)+E01+E02 | **PASS_WITH_LIMITATION** | 官方证据链缺 charge/multiplicity（BLOCKED-in-source：EVIDENCE_MATRIX 该列空、registry 记 not_evaluated）；本审计从 job.out 重建：Li 条件态 q2/m2，NEL=43，C4H4LiN2，Li 数=1，最近 Li–供体 1.958 Å，片段数 1；去 Li 重原子图与 SMILES 一致 | ../work/acceptance_4new_20261117/SN_LiM_2plus/job.out | medium | 将从 job.out 解析的 q/m/NEL/组成登记为独立复核记录（不改冻结表），供 A00-v2 引用 | S1,S2,S3,S4 |

---

## 4. 全局主张表

| claim_id | claim | evidence_id | verdict | reason | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|---|
| R1-G01 | 72 个 canonical position 完整且唯一（18×4；主 48 + 扩展 24） | E01,E02,E03 | **PASS** | 三份文件均 72 行；`(mol_id,state)` 无重复；主集 12×4、扩展 6×4 | E01/E02/E03 | low | 无 | S7 |
| R1-G02 | 72/72 声明源的 SHA256 与 A13 记录一致 | E01 | **PASS** | 逐文件重算：72 匹配、0 不符、0 缺失 | E01 | low | 无 | S5 |
| R1-G03 | 证据根是**两个**：repo 59 + parent 13 | E01,E07 | **PASS** | 按 `evidence_root` 计数 59/13；13 个 parent 全属扩展（EA×4、MA×4、`SN\|LiM_2plus`、TEGDME×4） | E01,E07 | medium | A00-v2 必须双根扫描；任何只扫仓库目录的审计会漏 13 个位置 | S5 |
| R1-G04 | A3：71 VERIFIED + 1 FAILED（`MA\|LiM_2plus`） | E02,E03,E09,E13(MA) | **PASS_WITH_LIMITATION** | 计数复核一致；唯一 FAILED 独立复现（Li 3.956 Å、2 片段）。但 A3 的数值判据未在冻结文档中定义，只能由 E10 的 `li_contact_a=3.0` 反推 | E02,E03,E09,E10 | medium | A00-v2 明文写 A3 判据（Li–contact 阈值 + 片段的图论定义），否则 `C09/C14`（2.42–2.44 Å）无法被复现判定 | S1,S4 |
| R1-G05 | 主集 48 行标签：45 accepted / 2 limited / 1 provisional | E05 | **PASS** | 逐行重算 45/2/1；`sampling_status` 为 complete 45 / sampling_limited 2 / in_progress 1；非 accepted 为 `C01\|M_plus`、`C01\|LiM_2plus`、`C04\|LiM_2plus` | E05 | low | 无 | S7 |
| R1-G06 | 72/72 的组成、电荷、多重度、NEL、原子数与「SMILES + 态定义」自洽 | E13×72,E02,E14 | **PASS** | 由 SMILES 生成中性分子式，LiM 态 +1 Li，`NEL=ΣZ−q`；72/72 全部相等；宇称全部正确 | E13×72,E14 | low | 无 | S1,S2 |
| R1-G07 | 72/72 的重原子连接性（异构体）与 SMILES 一致 | E13×72,E14 | **PASS** | 末次几何建重原子图 vs RDKit 图；72/72 一致。`DOL` 与 `MA` 同为 `C3H6O2`，图不同且各自对上（排除同分异构体错配） | E13×72,E14 | low | 无 | S3 |
| R1-G08 | 36 个 LiM 位置恰好 1 个 Li；36 个 M/M_plus 位置 0 个 Li | E13×72 | **PASS** | 逐位置计数：36/36 与 36/36 | E13×72 | low | 无 | S1 |
| R1-G09 | 身份字符串（SMILES / name）在各产物间一致 | E02,E04,E05,E06,E14 | **PASS** | registry `canonical_smiles` vs `core_set.csv` 0 处不一致；labels/ledger 的 `name` 0 处不一致 | E02,E04,E05,E06,E14 | low | 无 | S7 |
| R1-G10 | 扩展 24 个位置在官方证据链中留有逐位置 charge/multiplicity 记录 | E02,E03,E06,E16 | **FAIL** | 20/24 为 `not_evaluated`（E03 该列为空、E02 记 `charge_multiplicity_absent_in_source`）；仅 SN（E06 4 行）与 TEGDME（E03 有 `+1/2` 等）有记录 | E02,E03,E06 | medium | 把本审计从 `job.out` 解析的 q/m/NEL/组成登记为独立复核清单（不改冻结表），供 A00-v2 引用 | S1,S2 |
| R1-G11 | 12 主集与 6 扩展的身份来源**独立记录** | E14,E05,E06,E15 | **PASS_WITH_LIMITATION** | 是「分开登记」而非「独立来源」：两个 cohort 有各自登记文件与批次（`physics_completion_set.csv` 的 `in_main`、`physics_completion_extension_pool.csv`、独立扩展标签表 E15 注册），但 **SMILES 同源于 `core_set.csv`**（扩展池 SMILES 与 core_set 逐字相同） | E14,E15 | medium | A00-v2 写清两个 cohort 的 provenance：共同 metadata 源 + 各自 cohort 登记 + 各自证据根 | S7 |
| R1-G12 | 扩展 24 位置的化学身份可由原始日志独立重建 | E13×24,E14 | **PASS** | 24/24 从 `job.out` 重建 q/m/NEL/formula/原子数/连接性，全部与期望一致（见 §3） | E13×24 | low | 无（缺的只是归档，不是事实） | S1,S2,S3 |
| R1-G13 | 扩展集「0 个 accepted 系综 / 24/24 ensemble missing」 | E06,E07,E08,E15 | **FAIL** | A13 `verdict.confirmed` 写 `24/24 extension ensemble missing`，A00-06 写 `0 with an accepted ensemble`；但 E06 有 **4 行 `acceptance_status=accepted`**（SN 的四个态，`SN\|M` 为 2 成员系综），且 E15 以 sha `1c8ab396…` 把该表注册为唯一权威 | E06,E07,E08,E15 | high | 裁决哪份权威（建议：扩展表是系综标签权威，A13/A00 的措辞改为「无 conformer search」而非「无 accepted 系综」），不得两头引用 | S7 |
| R1-G14 | 每个位置的 `G_qRRHO` 都能在声明源中逐字找到 | E01,E02,E13 | **PASS_WITH_LIMITATION** | 70/72 逐字命中；`EA\|LiM_2plus` 声明源无 G（G 在 4363501）；`MA\|LiM_2plus` 官方留空（A3 FAILED，符合设计） | E01,E02,E13 | high | 修 `EA\|LiM_2plus` 证据源（§5 IC-3） | S6 |
| R1-G15 | 扩展 23/24 有频率，缺者需逐项查明 | E01,E13 | **PASS_WITH_LIMITATION** | 复核 23/24；缺者 = **`EA\|LiM_2plus`**，原因同 IC-3（声明源是 Opt 腿） | E01,E13 | high | 同 IC-3 | S1 |
| R1-G16 | `n_registered` 列可与 `n_qc_passed/failed/unresolved/pending` 自洽对账 | E05,E12 | **FAIL** | 48 行中 19 行 `n_registered = 成员总数`、27 行 `= 成员总数−1`、2 行二者都不是（`C09\|LiM_2plus` 3 vs 2、`C14\|LiM_2plus` 4 vs 3）；3 个焦点位置属「extras=成员数−1」口径（EC 与 A5「5 candidates」吻合）。另 `C04\|LiM_2plus` 标签 `n_pending=0`，但 E12 有 2 条 `pending` 成员 | E05,E12 | medium | 定义列义或新增 `n_candidates_total`/`n_pending_qc`；EC 的 2 条 pending 必须计入 | S7 |
| R1-G17 | 主集 12 个 `M` 位置的能量来自 def2-TZVPD 的 `M_tzvpd` 腿 | E02,E04,E13 | **PASS_WITH_LIMITATION** | 12/12 的 registry G 精确等于 ledger `M_tzvpd` 的 `g_single_eh`；ledger 另有 def2-TZVP 的 `M` 腿未用于 A13；E02 `neutral_leg_note` 已声明 | E02,E04,E13 | low | A00-v2 正文写明「position `C0x\|M` → 证据源 `C0x\|M_tzvpd`」映射，避免把 def2-TZVP 敏感性腿当成中性生产腿 | S6 |
| R1-G18 | 位置键在产物间统一 | E01,E02,E04,E14 | **PASS_WITH_LIMITATION** | A13 用 `C01\|M_tzvpd`，registry 用 `C01\|M`；扩展 A13 用 `MA\|LiM_2plus`，registry 用 `C12\|LiM_2plus`；crosswalk 可从 E14 构造 | E01,E02,E04,E14 | medium | A00-v2 附一张 crosswalk（name ↔ mol_id ↔ leg key），否则 72 行无法机械 join | S7 |
| R1-G19 | 电荷/多重度字段格式统一 | E02 | **PASS_WITH_LIMITATION** | TEGDME 的 `observed_charge_multiplicity_raw` 为 `+1/2`、`+1/1`、`+2/2`（带正号），而其他行为 `1/2` 形式；数值语义正确但字符串不统一 | E02 | low | 统一为无符号整数串，或在 schema 中声明允许前导 `+` | S1 |

---

## 5. 身份异常与矛盾清单

> 编号 IC = identity contradiction / anomaly。严重度按「是否改变该位置的科学结论或可复现性」定。
> 每条都给出可直接复查的文件与数值，不含推测。

### IC-1 `C17|LiM_plus`：`li_o_ang` 与其声明证据的几何互相矛盾 ｜严重度 高 ｜verdict **HOLD**

- **事实三方对质**
  1. `E04` ledger：`C17|LiM_plus` 的 `li_o_ang = 1.769 Å`，`geometry_start = work/wp2prod/TMP/LiM_plus/anfreq_rescue/geom.xyz`，`g_single = -769.78159723`。
  2. `E13` 声明源 `work/wp2prod/TMP/LiM_plus/TMP_LiM_plus.log`：与 `anfreq_rescue/geom.xyz` **逐原子一致（max Δ = 0.0000 Å）**；该几何里 Li 与两个甲氧基 O 的距离为 **1.988 Å 与 1.996 Å**（双齿），日志 `Final Gibbs free energy = -769.78159723`。
  3. **1.769 Å 来自另一个结构**：`TMP_LiM_plus_opt.xyz`（Li 与 P=O 氧 1.769 Å，单齿）。该结构属于被取代的失败 NumFreq 腿：`superseded_numfreq/TMP_LiM_plus.pre_rescue.json` 记录 `status=failed`、`imaginary_modes=2`、`li_o_ang=1.769`。
- **根因**：primary 行在 rescue 导入时更新了 `g_single` 与 `geometry_start`，但没有重算 `li_o_ang`；`E03` 的 `geometry_producer_input` 仍写着 `superseded_numfreq/TMP_LiM_plus.inp`（旧几何）。
- **影响**：元素身份不受影响（q1/m1、C3H9LiO4P、18 原子、Li 数 1 全部正确）；但**配位数/齿数描述错误**（实际为双齿，档案写单齿 1.769）。任何用 `li_o_ang` 判「Li 是否单齿/是否保持接触」的分析在 C17 上会得出错误结论。自由能本身仍是该双齿结构的 G，故 d1/d2 的数值不被这一条推翻，但「这个数属于哪个结构」必须改述。
- **建议动作**：①`li_o_ang` 改为与 primary 几何一致（1.988/1.996 Å，或双值并列）；②`geometry_producer_input` 改为 c04/rescue 几何；③C17 的 Li 配位重述为双齿；④若 C1 的 dGdG_coord 讨论用到齿数，需复核该结论。

### IC-2 `MA|LiM_2plus`：目标物种在收敛端点丢失（A3=FAILED，复现一致）｜严重度 高 ｜verdict **FAIL**

- **事实**：`E13`（`../docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4279762/job.out`）显示优化 `HURRAY / THE OPTIMIZATION HAS CONVERGED`（第 50145 行）后，末次几何（第 50238 行起）中 Li 距最近 O **3.956 Å**，几何分解为 `C3H6O2` + `Li` 两片段；q2/m2、NEL=41、12 原子、组成 `C3H6LiO2` 均与 `[LiMA]2+` 的元素定义一致。日志自身有 `Final Gibbs free energy = -275.67679062`，但 `E09` 明确 `target_quantity_available = none`、`G_qRRHO` 留空。
- **性质**：这不是「记录矛盾」，而是**已声明的失败被独立复现**。元素身份 PASS、目标物种 FAIL。
- **影响**：该位置不能提供 `[LiMA]2+` 的 d2；任何把它当作完整 Li 配合物的用法都无效。
- **建议动作**：按 `E09` 的 `minimum_next_step` 执行——换 bidentate 生成器或单独立项；**不得重跑同一条解离路径**；该位置的正式差值不得进入 d2 统计。

### IC-3 `EA|LiM_2plus`：声明证据源不是产出 G 的源（且是 23/24 频率缺口的唯一来源）｜严重度 高 ｜verdict **HOLD**

- **事实**
  - `E01` 声明源 = `../work/acceptance_4new_20261117/EA_parent_opt_4359476/job.out`（Opt 腿，121 个几何块，**无频率块、无 G**）。
  - `G_qRRHO = -315.00882351` 实际出现在 `../work/acceptance_4new_20261117/EA_LiM_2plus/job.out`（job 4363501，freq-only，45 个频率、0 虚频），`E16` 判 `ACCEPT`，且两腿几何**逐原子一致（max Δ = 0.0000 Å）**。
  - 全 72 位置扫描：只有该位置声明源缺频率块 → A13 的 `23/24` 由此而来。
- **影响**：元素身份无矛盾（q2/m2、NEL=49、C4H8LiO2、15 原子，两条日志一致）；但「72/72 声明源哈希」证明的是 Opt 腿，**不是**产出自由能的腿。A00-v2 若沿用该证据根，会把一个不含 G 的文件当作 G 的证据。
- **建议动作**：把该位置证据源改为/并列为 4363501 的 `job.out`（双源 + 双哈希），并把该文件纳入证据集；A13 的 `23/24` 应改述为「声明源中 23/24 含频率，缺者为 EA（G 来自另一已验收腿）」。

### IC-4 扩展系综状态：两份「权威」互相冲突｜严重度 高 ｜verdict **FAIL**

- **事实**
  - `E07`（A13 `verdict.confirmed`）：`24/24 extension ensemble missing`；`E08`（A00-06）：`0 with an accepted ensemble`。
  - `E06`（`production_ensemble_labels_extension_v1.csv`，4 行）把 SN 的四个态全部标为 `acceptance_status = accepted`，其中 `SN|M` 为 2 成员系综（`gauche`/`anti`，权重 0.619/0.381），并带 `charge/multiplicity/n_electrons/formula/n_atoms`。
  - `E15` 以 sha `1c8ab396…` 把该表注册为「the single authoritative registry」（4 行 / 41 列），实测 sha 一致。
- **影响**：不能同时引用「扩展 0 个 accepted 系综」和这张表；SN 的两成员系综会被抹掉。这直接影响「扩展 6 分子的身份/系综状态」在 v2 报告中的表述。
- **建议动作**：裁决权威（建议以 E06 为系综标签权威、以 E03 为执行/证据权威），并把 A13/A00 的措辞改为「扩展无 conformer search / 无候选池」，而不是「无 accepted 系综」。

### IC-5 20/72 位置的官方记录缺 charge/multiplicity（BLOCKED-in-source）｜严重度 中 ｜verdict **PASS_WITH_LIMITATION**

- **事实**：`E03` 的 `charge_multiplicity` 列对 FEC、VC、EA、MA、SN 的 20 个位置为空；`E02` 将它们记为 `charge_mult_consistent = not_evaluated` 并列出 gap `charge_multiplicity_absent_in_source`。本审计从 20/20 个 `job.out` 重建 q/m/NEL/组成，**全部与期望一致**（见 §3）。TEGDME 与 SN 另有记录（TEGDME 在 E03，SN 在 E06）。
- **影响**：事实不缺，**归档缺**。任何只读官方表的读者无法自证这 20 个位置的身份。
- **建议动作**：把 §3 的 20 行（含解析命令与日志 sha）登记为独立复核清单，供 A00-v2 引用；不得改写冻结表。

### IC-6 `n_registered` 语义不统一 + EC 的 pending 未计入｜严重度 中

- **事实**：48 行中 `n_registered` 有 19 行等于成员总数、27 行等于「成员总数−1」、2 行二者都不是（`C09|LiM_2plus` 3 vs 2、`C14|LiM_2plus` 4 vs 3）。三个焦点位置属「extras」口径：`C01|M_plus` 2（=1 pass + 2 fail − 1）、`C01|LiM_2plus` 2、`C04|LiM_2plus` 4（与 A5「5 candidates」吻合）。另 `C04|LiM_2plus` 标签 `n_pending = 0`，但 `E12` 有 2 条 `latest_status = pending`（`tors_2_3_4_10`、`tors_5_3_4_10`）。
- **影响**：`n_registered = 2 / 4` 的表述本身可复现，但**列义未定义**；EC 的 `in_progress` 实际有 2 条 pending 未进标签。
- **建议动作**：在 schema 中定义该列（建议改为 `n_registered_extras` 并新增 `n_candidates_total`、`n_pending_qc`），EC 的 2 条 pending 计入。

### IC-7 位置键不统一 + 两个证据根｜严重度 中

- **事实**：A13 用 `C01|M_tzvpd`、registry 用 `C01|M`；扩展 A13 用 `MA|LiM_2plus`、registry 用 `C12|LiM_2plus`；13/72 的证据在父目录（`../docs/handoffs/...`、`../work/...`）。
- **影响**：机械 join 会失败或错配；只看仓库目录会漏 13 个位置（全为扩展）。
- **建议动作**：A00-v2 附 crosswalk（`name ↔ mol_id ↔ leg key`），并显式双根解析。

### IC-8 `C09|LiM_2plus` / `C14|LiM_2plus`：Li–O 接触处于判据边界｜严重度 低

- **事实**：末次几何 Li–最近 O = **2.415 Å（DOL）** / **2.439 Å（SL）**，均只有 1 个接触（次近 4.566 / 3.572 Å）。按 E10 `li_contact_a = 3.0` 仍算接触、A3=VERIFIED、标签 accepted；按本报告 1.20×共价半径（Li–O 阈值 2.33 Å）则判为 2 片段。
- **影响**：这是全部 36 个 LiM 位置中除 MA 外最长的两个接触。分类对阈值敏感，报告若只写「完整配合物」会掩盖该弱接触。
- **建议动作**：A00-v2/A05 明写 A3 的 Li–contact 阈值与 denticity；这两个位置在正文中标注「长接触（2.4 Å 级）」。

### IC-9 TEGDME 的 charge/multiplicity 字符串带正号｜严重度 低

- **事实**：`E02` 的 `observed_charge_multiplicity_raw` 为 `+1/2`、`+1/1`、`+2/2`，其余行为 `1/2` 形式；数值语义正确（`charge_mult_consistent = match`）。
- **影响**：任何按字符串严格匹配的下游会比较失败（按 `int()` 解析则无碍）。
- **建议动作**：统一为无符号整数串，或在 schema 声明允许前导 `+`。

### IC-10 主集中性腿命名：`M` 位置实际使用 `M_tzvpd` 腿｜严重度 低

- **事实**：12/12 的 registry `G_qRRHO` 精确等于 ledger `M_tzvpd` 的 `g_single_eh`；ledger 另有 def2-TZVP 的 `M` 腿（如 `C01|M` = -343.78928945 vs `C01|M_tzvpd` = -343.79135035），未用于 A13。`E02 neutral_leg_note` 已声明该映射。
- **影响**：身份无影响（同一中性分子、同 q/m），但「M 位置的证据是哪个文件」容易被误读为 def2-TZVP 腿。
- **建议动作**：A00-v2 正文写明映射；任何按 record_id 取 `M` 的自写脚本必须显式走 `M_tzvpd`。

---

## 6. 总体裁决与 A00-v2 前置条件

### 6.1 裁决

| 裁决对象 | 裁决 | 依据 |
|---|---|---|
| **72 个位置的化学身份**（组成/电荷/多重度/NEL/连接性/Li 计数） | **PASS_WITH_LIMITATION** | 72/72 通过；限制在 20 个位置的归档缺失（IC-5）与 3 处记录性异常 |
| **A3 目标物种** | **PASS_WITH_LIMITATION** | 71/72 可签、`MA\|LiM_2plus` 的 FAILED 已独立复现（见 R1-P66）；`C09/C14` 依赖 3.0 Å 阈值（IC-8） |
| **档案对身份的忠实性** | **HOLD** | IC-1（硬矛盾）、IC-3（证据源错位）、IC-4（跨文档冲突） |
| **总体（本报告）** | **HOLD** | 记录层未过；化学层可签 |

**结论句：** 这 72 个物种的化学身份是干净的——元素组成、分子式、NEL、电荷、多重度、重原子连接性、Li 计数全部逐位置对得上，且 72/72 的原始日志哈希可复验。**但档案不是干净的**：`C17|LiM_plus` 的 Li 配位记录属于另一个（被取代的失败）几何；`EA|LiM_2plus` 的声明证据源不含它的自由能；扩展系综状态在两份「权威」里相反。因此总体 `HOLD`，而**不是**因为化学有问题。

### 6.2 A00-v2 的前置条件

**P0（阻塞，必须修完才能冻结）**

1. **IC-1**：`C17|LiM_plus` 的 `li_o_ang` / `geometry_producer_input` / 齿数描述三处改正。
2. **IC-3**：`EA|LiM_2plus` 的证据源改为/并列 4363501，并把该 `job.out` 纳入证据集；A13 的 23/24 改述。
3. **IC-4**：裁决扩展系综状态的权威表述，消除「0/24 accepted」与 4 行 accepted 的并存。

**P1（应修，不阻塞化学结论）**

4. **IC-5**：把 20 个位置的日志重建身份登记为独立复核清单。
5. **IC-6**：定义 `n_registered` 列义；EC 的 2 条 pending 计入。
6. **IC-7**：附 crosswalk + 双根声明。
7. **IC-8/9/10**：写明 A3 的 3.0 Å 判据与 denticity；统一 charge/mult 字符串；写明 `M → M_tzvpd` 映射。

### 6.3 明确不受本轮影响、也不得借本轮改动的项

- 不得把任何 `limited`/`provisional` 升级为 `accepted`。
- 不得为 `MA|LiM_2plus` 重跑同一解离路径。
- 不得用旧 p90（15.2–20.0 CH/leg）估算扩展系综预算。
- 不得把 A13「24/24 extension ensemble missing」与 E06 的 4 行 `accepted` 同时引用。
- 本报告**没有**改动上述任何冻结文件；§0 的 sha256 即为自证。

---

## 7. BLOCKED 清单（缺证据 / 需裁决，不补造）

| 编号 | 项 | 状态 | 处理 |
|---|---|---|---|
| BLOCKED-1 | 20 个扩展位置的官方 `charge/multiplicity` 字段（IC-5） | **官方档案缺**；本审计已从 20/20 个 `job.out` 重建并全部通过 | 事实不 BLOCKED，归档 BLOCKED；登记复核清单即可 |
| BLOCKED-2 | `C17|LiM_plus` 的「primary 几何」应由作者裁决（单齿 1.769 vs 双齿 1.988/1.996） | **需裁决**；三方事实已列（IC-1），本报告不代替作者选择 | 作者决定后改述；不得由审计员擅自改冻结表 |
| BLOCKED-3 | 扩展系综状态的权威性（E06 扩展表 vs A13/A00 表述） | **需裁决**（IC-4） | 建议以 E06 为标签权威；裁决前不得在 v2 报告下结论 |
| — | 72 个声明源日志本身 | **无缺失**（72/72 存在且 sha256 匹配） | 本报告没有任何一项因「日志缺失」而无法判定 |

---

## 8. 复现附录

### 8.1 复现编号

| 编号 | 复现内容 | 命令/脚本 |
|---|---|---|
| S1 | 从日志取 charge / multiplicity / NEL / 原子数 / 末次几何 | 见 §8.3 脚本 `parse()` |
| S2 | 分子式与 NEL（RDKit + ΣZ−q） | 见 §8.3 脚本 |
| S3 | 重原子连接性图（异构体） | 见 §8.3 脚本 |
| S4 | Li 计数 / Li–最近供体 / 片段数 | 见 §8.3 脚本 |
| S5 | 72 个声明源 SHA256 重算 | 见 §8.2 |
| S6 | `G_qRRHO` 是否逐字出现在声明源 | 见 §8.2 |
| S7 | 标签/账本计数与身份字符串一致性 | 见 §8.2 |

### 8.2 三个可粘贴的复核脚本（仓库根目录运行，输出与正文数字一一对应）

**S5 —— 72 个声明源 SHA256 重算**（期望 `72 / 72`）

```python
import csv, hashlib, os
R = os.getcwd()
ok = n = 0
for r in csv.DictReader(open('outputs/physics_completion_v2/a00_v1_3/A13_evidence_roots.csv', encoding='utf-8-sig')):
    d = r['declared_source_path']
    p = os.path.normpath(os.path.join(R, d)) if d.startswith('../') else os.path.join(R, d)
    n += 1
    ok += hashlib.sha256(open(p, 'rb').read()).hexdigest() == r['recorded_sha256']
print(ok, '/', n)
```

**S6 —— registry 的 `G_qRRHO` 是否逐字出现在声明源**（期望只打印
`EA|LiM_2plus` 与 `MA|LiM_2plus`）

```python
import csv, os, re
R = os.getcwd()
NAME = {'FEC':'C06','VC':'C07','EA':'C11','MA':'C12','SN':'C18','TEGDME':'C10'}
reg = {r['position_id']: r for r in csv.DictReader(open('outputs/physics_completion_v2/a00_v1_3/core18_v2_state_registry.csv', encoding='utf-8-sig'))}
for r in csv.DictReader(open('outputs/physics_completion_v2/a00_v1_3/A13_evidence_roots.csv', encoding='utf-8-sig')):
    mol, state = r['position_id'].split('|')
    state = 'M' if state == 'M_tzvpd' else state
    mid = mol if mol.startswith('C') else NAME[mol]
    g = reg[mid + '|' + state]['G_qRRHO_eh']
    d = r['declared_source_path']
    p = os.path.normpath(os.path.join(R, d)) if d.startswith('../') else os.path.join(R, d)
    txt = open(p, 'rb').read().decode('utf-8', 'replace')
    found = bool(g) and any(abs(float(x) - float(g)) < 1e-7 for x in re.findall(r'Final Gibbs free energy\s+\.{2,}\s*(-?\d+\.\d+)', txt))
    if not found:
        print('NO-G', r['position_id'], 'registry', g or '(empty)')
```

**S7 —— 标签计数与 SMILES 一致性**（期望 `48 Counter({'accepted': 45, 'limited': 2, 'provisional': 1})`、`smiles drift: 0`）

```python
import csv
from collections import Counter
lab = list(csv.DictReader(open('outputs/physics_completion/ensembles/production_ensemble_labels.csv', encoding='utf-8')))
print(len(lab), Counter(x['acceptance_status'] for x in lab))
core = {r['mol_id']: r for r in csv.DictReader(open('data/metadata/core_set.csv', encoding='utf-8'))}
reg = list(csv.DictReader(open('outputs/physics_completion_v2/a00_v1_3/core18_v2_state_registry.csv', encoding='utf-8-sig')))
print('smiles drift:', sum(r['canonical_smiles'] != core[r['mol_id']]['smiles'] for r in reg))
```

### 8.3 自包含复现脚本（S1–S4）

在仓库根目录（`电解液溶剂HB-Code/`）保存为任意 `r1_repro.py`，用 `.venv\\Scripts\\python.exe` 运行：

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""R1 self-contained reproduction: 72-position molecular-identity re-derivation.

Reads only frozen inputs:
  outputs/physics_completion_v2/a00_v1_3/A13_evidence_roots.csv   (72 declared sources)
  outputs/physics_completion_v2/a00_v1_3/core18_v2_state_registry.csv (expected q/m)
  data/metadata/core_set.csv                                      (SMILES)
Parses each declared ORCA log (repo_root or ../parent_root) and prints:
  position, q, mult, NEL, natoms, formula, Li, Li-nearest-donor, fragments, verdict
Exit code 0 always; mismatches are printed with '!!'.
"""
import csv, math, os, re, sys
from collections import Counter
from rdkit import Chem
from rdkit.Chem.rdMolDescriptors import CalcMolFormula

REPO = os.getcwd()  # run from the repository root 电解液溶剂HB-Code/
Z = {"H":1,"C":6,"N":7,"O":8,"F":9,"P":15,"S":16,"Si":14,"Li":3,"Cl":17}
RAD = {"H":0.31,"C":0.76,"N":0.71,"O":0.66,"F":0.57,"P":1.07,"S":1.05,"Si":1.11,"Li":1.28,"Cl":1.02}
ST = {"M":(0,1,0),"M_plus":(1,2,0),"LiM_plus":(1,1,1),"LiM_2plus":(2,2,1)}
NAME = {"FEC":"C06","VC":"C07","EA":"C11","MA":"C12","SN":"C18","TEGDME":"C10",
        "DMC":"C01","EMC":"C02","DEC":"C03","EC":"C04","PC":"C05","DME":"C08","DOL":"C09",
        "GBL":"C13","SL":"C14","DMSO":"C15","AN":"C16","TMP":"C17"}
EL = re.compile(r"^\s*([A-Z][a-z]?)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s*$")
LI_CONTACT = 3.0   # production_ensemble_manifest.json rules.li_contact_a

def read(p):
    return open(p, "rb").read().decode("utf-8", "replace")

def parse(txt):
    ch = set(re.findall(r"Total Charge\s+Charge\s+\.{2,}\s*(-?\d+)", txt))
    mu = set(re.findall(r"Multiplicity\s+Mult\s+\.{2,}\s*(\d+)", txt))
    nel = set(re.findall(r"Number of Electrons\s+NEL\s+\.{2,}\s*(\d+)", txt))
    lines = txt.splitlines()
    idx = max(i for i, l in enumerate(lines) if "CARTESIAN COORDINATES (ANGSTROEM)" in l)
    atoms = []
    for l in lines[idx+1:]:
        if not l.strip():
            if atoms: break
            continue
        m = EL.match(l)
        if not m:
            if atoms: break
            continue
        atoms.append((m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(4))))
    return ch, mu, nel, atoms

def sub(comp):
    d = dict(comp)
    seq = (["C"] + (["H"] if "H" in d else []) + sorted(k for k in d if k not in ("C","H"))) if "C" in d else sorted(d)
    return "".join(e + (str(d[e]) if d[e] > 1 else "") for e in seq if d.get(e))

def frags(atoms):
    n = len(atoms); par = list(range(n))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    for i in range(n):
        for j in range(i+1, n):
            if math.dist(atoms[i][1:], atoms[j][1:]) <= 1.20*(RAD.get(atoms[i][0],0.8)+RAD.get(atoms[j][0],0.8)):
                par[f(i)] = f(j)
    g = {}
    for i in range(n): g.setdefault(f(i), []).append(i)
    return list(g.values())

def main():
    root = REPO
    src = list(csv.DictReader(open(os.path.join(root,"outputs/physics_completion_v2/a00_v1_3/A13_evidence_roots.csv"), encoding="utf-8-sig")))
    core = {r["mol_id"]: r for r in csv.DictReader(open(os.path.join(root,"data/metadata/core_set.csv"), encoding="utf-8"))}
    reg = {r["position_id"]: r for r in csv.DictReader(open(os.path.join(root,"outputs/physics_completion_v2/a00_v1_3/core18_v2_state_registry.csv"), encoding="utf-8-sig"))}
    nbad = 0
    print("position,q,mult,NEL,natoms,formula,Li,Li_nearest,fragments,verdict")
    for s in src:
        pid, state = s["position_id"], s["position_id"].split("|")[1]
        st = "M" if state == "M_tzvpd" else state
        mid = pid.split("|")[0]
        mid = mid if mid in core else NAME[mid]
        d = s["declared_source_path"]
        path = os.path.normpath(os.path.join(root, d)) if d.startswith("../") else os.path.join(root, d)
        txt = read(path)
        ch, mu, nel, atoms = parse(txt)
        comp = Counter(a[0] for a in atoms)
        f = sub(comp)
        exp = Chem.AddHs(Chem.MolFromSmiles(core[mid]["smiles"]))
        f0 = CalcMolFormula(exp)
        d0 = {}
        for m in re.finditer(r"([A-Z][a-z]?)(\d*)", f0):
            d0[m.group(1)] = int(m.group(2)) if m.group(2) else 1
        q, mm, nli = ST[st]
        d0["Li"] = d0.get("Li", 0) + nli
        nel0 = sum(Z.get(e,0)*n for e, n in d0.items()) - q
        f0s = sub(d0)
        # heavy-atom graph signature
        hv = [a for a in atoms if a[0] not in ("Li","H")]
        def sig(h):
            deg = [0]*len(h); bd = Counter()
            for i in range(len(h)):
                for j in range(i+1, len(h)):
                    if math.dist(h[i][1:], h[j][1:]) <= 1.30*(RAD.get(h[i][0],0.8)+RAD.get(h[j][0],0.8)):
                        deg[i]+=1; deg[j]+=1; bd[tuple(sorted((h[i][0],h[j][0])))]+=1
            return sorted((h[i][0],deg[i]) for i in range(len(h))), bd
        sg, bg = sig(hv)
        m0 = Chem.RemoveHs(Chem.MolFromSmiles(core[mid]["smiles"]))
        sg0 = sorted((a.GetSymbol(), a.GetDegree()) for a in m0.GetAtoms())
        bg0 = Counter(tuple(sorted((b.GetBeginAtom().GetSymbol(), b.GetEndAtom().GetSymbol()))) for b in m0.GetBonds())
        li = [i for i,a in enumerate(atoms) if a[0]=="Li"]
        lidist = ""
        if li:
            ds = sorted((math.dist(atoms[li[0]][1:], a[1:]), a[0]) for a in atoms if a[0] in ("O","N","S","P","F"))
            lidist = "%.3f" % ds[0][0] if ds else ""
        nf = len(frags(atoms))
        ok = (len(ch)==1 and len(mu)==1 and len(nel)==1 and f == f0s and str(nel0) in nel
              and int(list(ch)[0]) == q and int(list(mu)[0]) == mm and len(li) == nli
              and sg == sg0 and bg == bg0)
        if not ok:
            nbad += 1
        print("%s,%s,%s,%s,%d,%s,%d,%s,%d,%s" % (
            pid, list(ch)[0], list(mu)[0], list(nel)[0], len(atoms), f, len(li), lidist, nf,
            "PASS" if ok else "!!MISMATCH"))
    print("# mismatches:", nbad, "of", len(src))

if __name__ == "__main__":
    main()
```

运行结果应为末行 `# mismatches: 0 of 72`。

### 8.4 本报告未能自动化、须人工复核的三处

1. IC-1 的「哪个几何是 primary」——需要作者裁决（BLOCKED-2）。
2. IC-3 的「声明源应取哪条腿」——需要作者裁决（双源并列是可执行方案）。
3. IC-4 的「哪份扩展系综表述权威」——需要作者裁决（BLOCKED-3）。

---

*本报告为只读审计结论。所有数字均可在 §8 复现；所有 verdict 只取 `PASS / PASS_WITH_LIMITATION / HOLD / FAIL` 四值。*
