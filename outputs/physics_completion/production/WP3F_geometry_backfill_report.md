# t13 / WP3-F：五项几何数值回填 + Opt 收敛证据可恢复性探针（只读）

**日期：** 2026-11-26
**脚本：** [`build_wp3f_geometry_backfill.py`](../../../scripts/production/validation/build_wp3f_geometry_backfill.py)
**产物：** `strict_geometry_backfill_v1.csv`（48 行）、`opt_evidence_recoverability.csv`（48 行）、`opt_evidence_calibration.csv`（14 行）、`wp3f_summary.json`
**边界：** 未运行任何 ORCA/xTB/HPC；未改动任何 acceptance/label 表；`.opt` 是二进制，未做逆向解析。

---

## 0. 三句话

1. **五项数值**：48 条 SMD 腿逐条登记；**20 条能复算**（来自 `.engrad` + `_trj.xyz`），**28 条不能**（目录里没有 Opt 副产物）⇒ 已填的按位记录，缺的一律空并标 `UNKNOWN`，不猜。
2. **可恢复性三档的答案是「不可恢复」**：唯一同时具备"带收敛表 Opt 日志 + 副产物"的两条标定腿上，复算值与日志印值**全部超容差**（MAX gradient 8.69e-05 vs 3.82e-05），而两者**能量逐位相同**（同一作业）⇒ **`RECOVERABLE_FROM_ARTIFACTS` = 0 条**。
3. 所以 `opt_converged = UNKNOWN` 目前**不能**靠现有产物救回来：归档里也只有 `.log/.xyz/.inp`（无 `.opt/.engrad`）。要拿到 ORCA 口径的五项，只能找到原始 Opt 日志（当前不存在）或重跑 Opt（新计算）。

---

## 1. 覆盖与 fail-closed

| 项 | 实测 |
|---|---|
| 腿数（`production_ensemble_labels.csv` 的 M/M_plus/LiM_plus/LiM_2plus） | **48**（12 分子 × 4 态；`M_tzvpd` 是基组参考腿，不在验收表内） |
| 归档档位 | **45 accepted + 2 limited + 1 provisional**（`limited` = `C01|M_plus`、`C01|LiM_2plus`；provisional = `C04|LiM_2plus`） |
| 规范日志三态 | **UNKNOWN 48/48**（与 t3 一致：AnFreq 日志无 Opt 段） |
| `<S**2>` | **0/48 有值**，全部标 `NOT_PRINTED_IN_CANONICAL_LOG`（这些日志根本没印 S²，不是解析失败） |
| 虚频数 | **48/48** 有值（来自 `production_ledger.csv`） |

> 注：票面写的"4 个 limited 系综"与本轮实测的 **2 个** 不符（45/2/1），以实测为准。

---

## 2. 五项数值从哪来（可复算定义）

| 项 | 来源 | 公式 |
|---|---|---|
| Energy change (Eh) | `_trj.xyz` 帧注释里的 `E`（每帧一行 `Coordinates from ORCA-job … E -343.85…`） | `E_last − E_prev`（保留符号，与 ORCA 一致） |
| MAX gradient / RMS gradient (Eh/bohr) | `.engrad` 的 `The current gradient in Eh/bohr` 段 | `max|g_i|` / `sqrt(mean g_i²)`，i 取 3N 分量 |
| MAX step / RMS step (bohr) | `_trj.xyz` 最后两帧坐标（Å → bohr，÷0.529177210903） | `max|d_i|` / `sqrt(mean d_i²)`，3N 分量 |

单位与分段都按 ORCA 的 `.engrad` 文本结构解析（`#` 分段，跳过空行），不做二进制逆向。

---

## 3. 标定：为什么"有副产物"不等于"能恢复"

`work/wp2prod/_saddle_attempt1/{GBL,SL}_LiM_2plus/` 是**唯一**同时具备下列两件东西的腿：
(a) 带 `Geometry convergence` 表的 Opt 日志；(b) `.engrad` + `_trj.xyz`。

| 腿 | 项 | 日志印值 | 副产物复算 | 判 |
|---|---|---:|---:|---|
| GBL | Energy change | −1.1019e−06 | +3.9364e−06 | ❌ |
| GBL | MAX gradient | 3.8218e−05 | 8.6925e−05 | ❌ |
| GBL | RMS gradient | 1.2678e−05 | 3.0899e−05 | ❌ |
| GBL | MAX step | 9.0749e−04 | 1.1395e−03 | ❌ |
| GBL | RMS step | 3.1365e−04 | 4.3634e−04 | ❌ |
| SL | MAX gradient | 6.0558e−05 | 9.5832e−05 | ❌ |
| SL | MAX step | 9.9175e−04 | 1.1773e−03 | ❌ |

**同一作业已证**：两条腿的 `.engrad` 能量与日志末条 `FINAL SINGLE POINT ENERGY` **逐位相同**
（GBL −313.877456869790、SL −713.295367005479），`_trj.xyz` 帧数也等于日志 SP 行数（37 / 40）。
⇒ 差异不是"拿错文件"，而是**口径不同**：ORCA 的收敛表打印在**迈步之前**（描述"当前几何将要做什么"），
而 `.engrad`/`_trj.xyz` 落在**末几何之后**。这个偏移在近收敛区恰好与判据同量级，所以不能互换。

**因此本任务的结论不是"五项拿到了"，而是"这些副产物不能按 ORCA 定义替代收敛表"。**

---

## 4. 三档结论（`opt_evidence_recoverability.csv`）

| 档 | 条数 | 含义 |
|---|---:|---|
| `RECOVERABLE_FROM_ARTIFACTS` | **0** | 必须通过标定；无一通过 |
| `PARTIAL` | **20** | 有 `.engrad`+`_trj.xyz`、五项可机械复算，但**未认证**（`calibration_status=NOT_CERTIFIED_CALIBRATION_FAILED`） |
| `UNRECOVERABLE` | **28** | 目录里没有任何 Opt 副产物 |

`PARTIAL` 的 20 条正好是保留副产物的 5 个分子 × 4 态：
`C01 DMC / C02 EMC / C03 DEC / C13 GBL / C14 SL`。
其余 7 个分子（C04/C05/C08/C09/C15/C16/C17）四条腿全部 `UNRECOVERABLE`。

**归档也补不上**：`_compute_archive/raw_jobs_2167_01413d4d237c_20261029.index.csv` 的 **6,566 个条目**里
只有 `.log`(2167) / `.xyz`(4150) / `.inp`(247)，**没有 `.opt` 或 `.engrad`**。

---

## 5. 对上层的直接影响

1. **t3 的 `opt_converged = UNKNOWN` 是正确的、且短期无法自动升级**：不是"没去找"，而是找到了也不合口径。
2. 若 Lead 要闭合 60 条主腿的严格几何验收，只有两条路：
   - (a) **找到原始 Opt 日志**（当前不存在：`work/` 无、`_compute_archive` 无）；
   - (b) **重跑 Opt**（新计算，需授权）。
3. 折中口径（不改冻结标签、不加算）：接受"复算但未认证"的五个数值，作为 **PARTIAL 证据**写进报告的 limitation，
   **不得**当作"通过 ORCA 收敛判据"。这需要 Lead 明确口径，我不自行采用。

---

## 6. 复现

```bash
cd 电解液溶剂HB-Code
./.venv/Scripts/python.exe -B scripts/production/validation/build_wp3f_geometry_backfill.py
```
期望：`legs: 48` / `calibration: FAILED`（这是结论）/ `recoverability: {'UNRECOVERABLE': 28, 'PARTIAL': 20}` /
`canonical log tri-state: {'UNKNOWN': 48}` / `invariants: (none)`。

---

## 7. 状态声明

- `EVIDENCE_RECORD_AUDIT` 仍 **HOLD**；本条不升级、不传播 `CHEMICAL_IDENTITY_AUDIT` 的 PASS。
- 零新增电子结构计算；未改任何 acceptance/label 表；Gate 1 仍 NOT CLOSABLE、C26 仍 CLOSED。
