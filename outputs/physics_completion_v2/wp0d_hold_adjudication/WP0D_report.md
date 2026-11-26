# WP0-D 报告：C17 元数据修正 · C04 零计算对账 · 扩展集 24 位置标签矩阵

**日期：** 2026-11-26 · **任务：** t5 (`WP0-D`)
**生成脚本：** [`build_wp0d_hold_adjudication.py`](../../../scripts/production/validation/build_wp0d_hold_adjudication.py)
**产物：** `c17_metadata_correction_v1.json`、`c04_reconciliation_v1.json`、`extension_label_matrix_24.csv`、`extension_label_evidence_check.csv`（28 行）、`extension_label_matrix_summary.json`
**自检：** 三组硬不变量全过（`invariant failures: (none)`），且 `build_physics_completion_batch.py --check` 仍 `89 files byte-identical`
**边界（Lead 指令 D）：** **没有就地改写任何验收/标签表**；所有修正都是版本化记录 + ledger 指向。

---

## 0. 三句话

1. **C17|LiM_plus**：`li_o_ang = 1.769` 来自被取代的失败 NumFreq 腿，正确值是 **1.988**（同一行 `li_donor_min_contact_ang` 已经是 1.9876）。HOLD 可降为**「已解释并修正」**；修正写在版本化账本里，冻结表一字未动，且**不改任何标签**（1.769 与 1.988 同侧于 2.45 Å 阈值）。
2. **C04**：它在三种编号里是**三件不同的事**。分开读之后两组记录**不矛盾**——一个说"验收档位"（limited/provisional，都不是 accepted），一个说"池子为什么浅"（QC 筛选失败 + 预算耗尽）。采取**保守读法**：三个位置都不算系综，且**同一起始物料继续采样不能补出成员** ⇒ 禁止加算有据。
3. **扩展集**：24 个位置逐条建矩阵。**4 个 accepted 无一能确认**，但原因不同：`SN|M` 只缺一次 owner 裁决（技术项 6/7 通过）；另外 3 个还违反了 `sampling_limited ⇒ limited`；其余 20 个位置**连系综行都没有**。⇒ **0/24 confirmed accepted**（OD-7 成立），但这不是"24 个都失败"。

---

## 1. C17|LiM_plus：版本化元数据修正

### 1.1 修正内容

| 项 | 值 |
|---|---|
| 字段 | `li_o_ang`（最近 Li–(O/N) 距离，Å） |
| old → new | **1.769 → 1.988** |
| old 从哪来 | `work/wp2prod/TMP/LiM_plus/superseded_numfreq/TMP_LiM_plus.pre_rescue.json`：`status=failed`、`imaginary_modes=2`、`li_o_ang=1.769`；由 `TMP_LiM_plus_opt.xyz`（sha256 `1495034e…`）单齿 P=O 接触复现 |
| new 从哪来 | 主/rescue 几何 `work/wp2prod/TMP/LiM_plus/anfreq_rescue/geom.xyz`（job **3704628_3**，`VeryTightOpt`，sha256 `0fa42c38c8c761a8b4b84a51c84b2663a4b55bb1206f457f45cd33fd2724dc62`，1,306 B）的两个 Li–O 接触 **1.987573 / 1.996320 Å**（Li–P 2.728 Å 不算给体）⇒ 三位小数 **1.988** |
| 独立于新计算 | 是。**同一行 `state_identity_qc.csv` 的 `li_donor_contacts_ang = O:1.9876;O:1.9963`、`li_donor_min_contact_ang = 1.9876` 已经写着正确值**——这一行自相矛盾，正是 R1-P53 的硬矛盾现场 |

### 1.2 四个载体（Lead 说的「3 处」+ 1 个下游拷贝）

| # | 载体 | 字段 | 角色 |
|---|---|---|---|
| 1 | `outputs/physics_completion/free_states/production_ledger.csv` | `li_o_ang` | 权威生产账本 |
| 2 | `outputs/physics_completion/free_states/production_qc.csv` | `li_o_ang` | 生产 QC 表 |
| 3 | `outputs/physics_completion/state_identity/state_identity_qc.csv` | `li_o_ang` | 状态身份 QC 表 |
| 4 | `outputs/physics_completion/li_coordination/c1_leg_evidence.csv` | `ledger_li_o_ang` | WP4 的下游拷贝（字段名就叫 ledger_*，不是第二真源） |

### 1.3 为什么"不影响已发布数值"（可复核）

- `production_redox.csv` **没有** `li_o_ang` 列 ⇒ 已发布 redox 数值不可能携带它。
- 消费者清点（`scripts/` + `src/` 全扫）：**133 处**，分类为 `DATA_LITERAL` 88（账本快照被硬编码进生成器）、`PROSE` 19、`CARRY` 11、`THRESHOLD_COMPARISON` 8、`FALLBACK_LITERAL` 3、`FUNCTION_SIGNATURE` 2、`FIELD_ASSIGNMENT` 2；**无法归类的算术 0 处**。
- 唯一真正的语义使用是阈值比较：`_wp2_production_identity()`（`build_physics_completion_batch.py:954-960`）用 **2.45 Å** 判 `bound` / `dissociated`。**1.769 与 1.988 都 < 2.45 ⇒ 同一分支 ⇒ `identity_label` 仍是 `bound`，零标签变化**（脚本内 `label_invariance.label_changes = False`）。

### 1.4 为什么不同步改冻结表
Lead 指令 D：不就地改写，走版本化文件 + ledger 指向。**另外**：生成器 `WP2_PRODUCTION_LEDGER`（`build_physics_completion_batch.py:1010`）里这一格也硬编码着 `1.769`；只改表不改生成器会被 `--check` 判为不一致。因此端到端修改需要**一次授权迁移**：改生成器 1 格 + 重新生成 3 张表 + 保留旧字节快照。本报告给出精确位置，等 Lead 裁决。

---

## 2. C04：零计算对账（三个对象分开）

### 2.1 三种编号里的 C04

| 编号体系 | C04 指什么 |
|---|---|
| A00-v1.3 的 26 条主张 | `DMC|M_plus` + `DMC|LiM_2plus`（C01 两个位置），conflict_class=`METRIC_DEFINITION`，verdict=HOLD |
| A00-v2 owner 决定 **OD-4** | `EC|LiM_2plus`（C04 位置）：保持 limited/provisional，不升级 |
| FINAL_VERDICT 的 A5 分解 | `C01|M_plus`、`C01|LiM_2plus`、`C04|LiM_2plus` **三个** E 类位置 |

### 2.2 逐位置对账

| 位置 | 冻结标签档位 | 冻结 n_reg / passed / failed / members | A5 证据类 | 候选 / 保留 / QC-unresolved / 预算耗尽 | 恢复作业 | 几何重复 |
|---|---|---|---|---|---|---|
| `C01|M_plus` (DMC) | **limited**（sampling_limited, rescue_budget_exhausted） | 2 / 1 / 2 / 1 | `E_single_screened_QC_failed` | 3 / 1 / 2 / 2 | — | **0.0351–0.0483 Å** |
| `C01|LiM_2plus` (DMC) | **limited**（同上） | 2 / 1 / 2 / 1 | `E_single_screened_QC_failed` | 3 / 1 / 2 / 2 | — | **0.0432–0.0773 Å** |
| `C04|LiM_2plus` (EC) | **provisional**（in_progress, rescue_budget_exhausted） | 4 / 1 / 2 / 1 | `E_single_screened_QC_failed` | 5 / 1 / 4 / 2 | 4369376 | 0.1199 Å |

**对账结论：两组记录不矛盾——它们在回答两个不同的问题。**
- 冻结标签表回答「**验收档位**」：limited / provisional，**两者都不是 accepted**；
- A5/FINAL_VERDICT 回答「**池子为什么浅**」：E_single_screened_QC_failed（3–5 个候选只留 1 个，2–4 个 QC 未解，2 次救援全部预算耗尽）；
- 唯一真正冲突的是 `limitation_reason` 一个字符串（`rescue_budget_exhausted` vs `E_single_screened_QC_failed`），而**没有任何一方声称 accepted**。

**权威判定（写进账本）：**
| 问题 | 权威记录 |
|---|---|
| "这个位置是否被接受？" | **冻结标签表**：三个位置都不是 accepted |
| "池子为什么这么浅？" | **A5_EVIDENCE.csv / FINAL_VERDICT**：筛选失败 + 预算耗尽 |
| "最终能不能升级？" | **owner（OD-4 / OD-7）**：不升级、不加算 |
| 映射记录在哪 | `c04_reconciliation_v1.json`（`authority_decision` 段）；**没有改写任何冻结表** |

### 2.3 保守读法 + 为什么禁止加算

- **保守读法（已采纳）**：三个位置一律按 **QC 失败的单成员点估计**处理，**不作为系综**使用，直到用**不同的起始池**建出系综。
- **为什么加算没用**：FINAL_VERDICT 已给出"同一起始物料的几何重复"证据 —— `C01|M_plus` 0.0351–0.0483 Å、`C01|LiM_2plus` 0.0432–0.0773 Å、`C04|LiM_2plus` job 4369376 重复 0.1199 Å，并明确写 "the A5 gap at these three positions cannot be closed with the existing starting material"。**继续从同一个盆地采样不能新增成员** ⇒ 禁止加算有据。
- **零计算**：本条没有提交任何作业、没有解析任何新能量；所有数字都来自既有表。

---

## 3. 扩展集：24 位置逐条矩阵

### 3.1 三个视图

| 视图 | 内容 |
|---|---|
| 标签表 `production_ensemble_labels_extension_v1.csv`（11-17） | **4 行**（全是 SN/C18），`acceptance_status` **4/4 = accepted** |
| A13 `verdict.confirmed`（11-22） | "24/24 extension ensemble missing" ⇒ **0 confirmed** |
| 注册表 `core18_v2_state_registry.csv` | C18 四行 `a5=MISSING_EVIDENCE` |

### 3.2 24 位置矩阵（`extension_label_matrix_24.csv`）

| 结论 | 数量 |
|---|---:|
| `CLAIMED_BUT_UNVERIFIED`（有 accepted 字符串、逐项复核后不能确认） | **4** |
| `NOT_ACCEPTED_NO_ROW`（连系综行都没有） | **20** |
| `CONFIRMED_ACCEPTED` | **0** |

**A13 源逐位置核验：24/24 存在且 sha256 与 A13 记录一致。** 规范日志的 Opt 三态（复用 WP0-B 的判据）：
**19 个 PASS**（含 ORCA 收敛声明）、**5 个 UNKNOWN/OPT_SECTION_MISSING**（`EA|LiM_plus` 与 TEGDME 四态——都是 AnFreq-only 日志）。
⇒ 扩展集的 Opt 证据**比主集好**（主集 60/60 无 Opt 段），这是本轮的一个正面发现。

### 3.3 4 个 accepted 的逐项复核（7 项，`extension_label_evidence_check.csv` 28 行）

| 位置 | 候选清单 | 去重记录 | Opt+AnFreq QC | 能量与权重 | 冻结规则 | 来源 sha/协议 | per-position 裁决 | 结论 |
|---|---|---|---|---|---|---|---|---|
| `SN|M` | PASS（2 成员） | PASS（0.9058 Å ≥ 0.35 门限） | **PASS**（规范日志有收敛声明） | PASS（Σw=1，G_ens 复算差 −4.e‑06 kcal/mol） | PASS（sampling=complete） | PASS | **UNKNOWN（从未裁决）** | `CLAIMED_BUT_UNVERIFIED` |
| `SN|M_plus` | PASS（1 成员） | PASS（单成员 N/A） | PASS | PASS | **FAIL：sampling_limited ⇒ 应为 limited** | PASS | UNKNOWN | `CLAIMED_BUT_UNVERIFIED` |
| `SN|LiM_plus` | PASS | PASS | PASS | PASS | **FAIL（同上）** | PASS | UNKNOWN | `CLAIMED_BUT_UNVERIFIED` |
| `SN|LiM_2plus` | PASS | PASS | PASS | PASS | **FAIL（同上）** | PASS | UNKNOWN | `CLAIMED_BUT_UNVERIFIED` |

**逐行读法（不能一刀切）：**
- `SN|M`：技术项 6/7 通过，**唯一缺口是从未做过 per-position 裁决**。补一次 append-only 裁决即可确认，不需要新计算。
- `SN|M_plus` / `SN|LiM_plus` / `SN|LiM_2plus`：另有**硬冲突**——`sampling_status=sampling_limited` 却写 `accepted`，违反冻结裁定（`sampling_limited ⇒ limited`）。要么降为 `limited`，要么补采样后再议。
- 其余 20 个位置：**没有任何系综行**，其中 5 个的 A13 规范日志无 Opt 段。

**⇒ `0/24 confirmed accepted` 成立（OD-7），但"0/24"是"当前可确认的数量"，不是"24 个全部失败"。**

---

## 4. 复查与不变量

```bash
cd 电解液溶剂HB-Code
./.venv/Scripts/python.exe -B scripts/production/validation/build_wp0d_hold_adjudication.py
python scripts/build_physics_completion_batch.py --check
```

脚本内硬不变量（任一失败即非零退出）：
1. C17 的 4 个载体都找到唯一一行，且 old 值确实是 `1.769`；
2. 同一行 `li_donor_min_contact_ang` 与 rescue 几何复算一致（1.9876）；
3. `li_o_ang` 在 `scripts/`+`src/` 中无法归类的算术使用 **0 处**；`production_redox.csv` 无 `li_o_ang` 列；
4. C04 三个位置的冻结档位**都不是 accepted**，A5 类都必须是 `E_single_screened_QC_failed`，`recovery_adds_member` 都不是 yes；
5. 扩展集 A13 的 24 个源都存在且哈希匹配；**不得出现 CONFIRMED_ACCEPTED**；claimed 行必须恰好 4 行。

当前全过；`--check` 仍 `CHECK OK -- 89 batch files are byte-identical`。

---

## 5. 需要 Lead 决策

1. **C17 端到端迁移是否授权**：改 `build_physics_completion_batch.py:1010` 那一格（1.769 → 1.988）并重生成 3 张表（保留旧字节快照）。不授权的话，冻结表里仍是 1.769，读取方必须查 `c17_metadata_correction_v1.json`。
2. **`SN|M` 是否确认接受**（零计算，只需一次 append-only 裁决）；另外 3 个 SN 位置是**降为 limited** 还是**补采样**。
3. **C04 的保守读法是否作为正式口径**（三个位置按 QC 失败的单成员点估计处理，不加算）；若要闭合，需要**不同的起始池**，属新计算。

---

## 6. 状态声明

- `EVIDENCE_RECORD_AUDIT` 仍 **HOLD**；本条不升级、不传播 `CHEMICAL_IDENTITY_AUDIT` 的 PASS。
- 本轮**没有新增任何电子结构计算**、没有改冻结阈值、没有重开已裁决事项（Gate 1 仍 NOT CLOSABLE、C26 仍 CLOSED）。
- 所有"修正"都是**版本化记录**；冻结表的 sha256 记在 `c17_metadata_correction_v1.json` 的 `artifacts_unchanged_sha256` 里，可用于证明它们未被改写。
