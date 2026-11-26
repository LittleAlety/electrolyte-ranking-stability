# t13 / WP3-F：五项几何数值回填 + Opt 收敛证据可恢复性探针（只读）

**日期：** 2026-11-26
**脚本：** [`build_wp3f_geometry_backfill.py`](../../../scripts/production/validation/build_wp3f_geometry_backfill.py)
**产物：** `strict_geometry_backfill_v1.csv`（48 行）、`opt_evidence_recoverability.csv`（48 行）、`opt_evidence_calibration.csv`（14 行）、`wp3f_summary.json`
**边界：** 未运行任何 ORCA/xTB/HPC；未改动任何 acceptance/label 表；`.opt` 是二进制，未做逆向解析。

---

## 0. 三句话

1. **五项数值**：48 条 SMD 腿逐条登记；**20 条能复算**（来自 `.engrad` + `_trj.xyz`），**28 条不能**（目录里没有 Opt 副产物）⇒ 已填的按位记录，缺的一律空并标 `UNKNOWN`，不猜。
2. **五项数值的主证据不是副产物，而是生产者日志**（t22 后）：`work/wp2prod/<NAME>/<STATE>/superseded_numfreq/` 下的 Opt 日志末几何与标签几何逐坐标一致 ⇒ **60/60 腿的标签几何可归属**，48 行验收表中 **48 条**记 `RECOVERABLE_FROM_PRODUCER_LOG`（t13 的 44 PARTIAL + 4 UNRECOVERABLE 全部升级，见 §8）。
3. 但**等级没变**：48/48 仍是 `TightOpt`（`OPT_TIER_MISMATCH`），统一 `LEGACY_PILOT`——**标签几何可归属 ≠ 协议合规**，冻结的 `VeryTightOpt` 从未在这 48 个生产位置执行。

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

1. **t3 的 `opt_converged = UNKNOWN` 仍成立**（腿日志是 AnFreq、无 Opt 段），但**收敛声明可由生产者日志转述**：见 §8——`superseded_numfreq/` 下的 Opt 日志同时提供了收敛声明与五项数值，且几何逐坐标可归属。
2. 严格几何验收的路线已经改变：不是"找不到 Opt 日志"，而是"**t13 一开始找错了阶段**"（找的是 week4 的起点日志）。原始 Opt 日志就在腿目录里，见 §8。
3. 折中口径（不改冻结标签、不加算）：接受"复算但未认证"的五个数值作为 PARTIAL 证据写进 limitation——**这条已不再需要**：主证据是生产者日志自己的收敛表（§8），副产物路线（§3–§4）只保留为"为什么不能替代"的反例。

---

## 6. 复现

```bash
cd 电解液溶剂HB-Code
./.venv/Scripts/python.exe -B scripts/production/validation/build_wp3f_geometry_backfill.py
```
期望：`legs: 48` / `calibration: FAILED`（这是副产物路线的结论）/ `recoverability: {'UNRECOVERABLE': 28, 'PARTIAL': 20}` /
`producer evidence: {'RECOVERABLE_FROM_PRODUCER_LOG': 48} | attributable: 48 / 48 + 12 outside table` /
`canonical log tri-state: {'UNKNOWN': 48}` / `invariants: (none)`。
`--check` 在 **Python 3.12（`.venv`）与 3.10（review venv）都必须 CHECK OK**（见 §8.7）。

---

## 7. 状态声明

- `EVIDENCE_RECORD_AUDIT` 仍 **HOLD**；本条不升级、不传播 `CHEMICAL_IDENTITY_AUDIT` 的 PASS。
- 零新增电子结构计算；未改任何 acceptance/label 表；Gate 1 仍 NOT CLOSABLE、C26 仍 CLOSED。

---

## 8. t22：按 superseded 生产者证据重新归属（**取代旧 §8 的 0 attributable 结论**）

**触发：** t14 的几何归属对账（`config/geometry_source_attribution_v1.{json,md}`）与 Lead 的独立复算。
**边界：** 只改 t13 产物；**未改** acceptance/label 表、**未改**冻结 pin、**零**新增电子结构计算。

### 8.1 结论（headline 已改写）

> **60/60 腿的标签几何可归属**；48 行 SMD 验收表中 **48 条** `RECOVERABLE_FROM_PRODUCER_LOG`；
> **1 条 AnFreq 输入例外**（`TMP|LiM_plus`）。等级**不变**：48/48 `TightOpt`（`OPT_TIER_MISMATCH`），
> 统一 `LEGACY_PILOT`。

| 档（`producer_opt_evidence.csv`） | 升级前（t13） | 升级后（t22） |
|---|---:|---:|
| `RECOVERABLE_FROM_PRODUCER_LOG` | 0 | **48** |
| `PARTIAL`（readable-but-unattributed） | 44 | 0 |
| `UNRECOVERABLE` | 4 | 0 |
| `attributable = yes` | 0 | **48**（+ 表外 `M_tzvpd` 12 条同法验过 ⇒ 60/60） |

t13 的原档位不删，逐行保留在 `t13_previous_tier` 列里（实测分布仍是 **44 PARTIAL / 4 UNRECOVERABLE**，
builder 有断言），升级因此可逐行审计。

### 8.2 证据源换到 `superseded_numfreq/`（逐腿登记 + 双向闭合）

**标签几何的生产者**是腿目录下的 `work/wp2prod/<NAME>/<STATE>/superseded_numfreq/<...>.log`
（wB97X-D4 TightOpt Opt NumFreq），不是 week4。`producer_opt_evidence.csv` 逐腿登记：

| 列 | 内容 |
|---|---|
| `producer_log` / `producer_log_sha256` / `producer_log_stage` | superseded 日志路径、哈希、阶段标签（`LABEL_GEOMETRY_SUPERSEDED_OPT`） |
| `producer_input` / `producer_input_sha256` | 对应的 `.inp` 与其哈希 |
| `producer_converged_marker` | 日志是否含 `THE OPTIMIZATION HAS CONVERGED`（实测 48/48 = yes） |
| `log_input_keyword_matches` | 日志回显 `!` 行 == `.inp` 的 `!` 行（48/48 = yes） |
| `energy_change_eh`、`max_gradient_eh_bohr`、`rms_gradient_eh_bohr`、`max_step_bohr`、`rms_step_bohr` | 生产者日志**最后一张** `Geometry convergence` 表的五项 |
| `sup_final_vs_label_rmsd` / `sup_final_vs_label_verdict` | 日志**末几何** vs 标签几何（`_opt.xyz`）——终点闭合 |
| `sup_first_vs_start_rmsd` / `sup_first_vs_start_verdict` | 日志**首几何** vs 腿的 `geom.xyz`——起点闭合 |
| `start_stage_log` / `start_stage_log_sha256` / `week4_final_vs_start_rmsd` | 起点阶段日志（week4）与其闭合情况 |
| `canonical_anfreq_input_vs_label_rmsd` | 规范 AnFreq 日志首几何 vs 标签几何（用于例外判定） |
| `source_split_classification` | `STAGE_MISMATCH_START_VS_LABEL`（44）/ `SINGLE_STAGE_OR_UNKNOWN`（4，DEC 无 week4 日志） |
| `exception` | 例外说明（只应有 1 行） |

**归属判定四条件**（全满足才记 `RECOVERABLE_FROM_PRODUCER_LOG`）：
① 日志含收敛声明；② 日志回显 `!` 行 == `.inp`；③ 末几何 == 标签几何；④ 首几何 == 腿起点。
实测：**48/48 四项全中**（末几何 rmsd ~1e-7、首几何 0.0）；表外 12 条同法验过 ⇒ 60/60。

### 8.3 `LOG_INPUT_SOURCE_SPLIT` 的定性改为「阶段错配」

| 项 | 内容 |
|---|---|
| 旧 token | `LOG_INPUT_SOURCE_SPLIT`（t13：日志目录 ≠ V3 的 `geometry_opt_input` 目录） |
| 新定性 | **阶段错配**：week4 日志是**起点几何**的生产者，superseded 日志才是**标签几何**的生产者 |
| 根因 | t13 的映射按**分子**而非**状态**——week4 每分子只有一份中性 G2 日志，被套到该分子 4 个态上（**44 = 11 份日志 × 4 态**）；且搜索范围没有覆盖 `superseded_numfreq/` |
| 后果 | 两阶段是**同一链的两级**：`G1 --week4(r2SCAN-3c)--> geom.xyz --superseded(wB97X-D4/TightOpt)--> 标签几何`。因此该 flag 不再出现，改由 `source_split_classification` 记录阶段关系 |

与 t14 项1 的关系：这正是 MAIN 表那 8 条 `PRODUCER_INPUT_NOT_FOUND` 的同类根因（搜索范围产物），
两处结论一致、互相独立复算。

### 8.4 例外：`TMP|LiM_plus`（规范 AnFreq 输入与标签几何差 1.481 Å）

| 项 | 值 |
|---|---|
| `record_id` | **`C17|LiM_plus`** |
| 现象 | `canonical_anfreq_input_vs_label_rmsd` = **1.481286e+00 Å**（其余 59/60 腿 ≤ 0.05 Å） |
| 标签阶段本身 | **仍然闭合**（末几何 == 标签几何、首几何 == 起点），所以该腿的标签几何归属成立 |
| 可能原因 | ① 规范 AnFreq 作业跑的是另一个结构（Opt 前起点或某帧轨迹）；② 该腿的规范 AnFreq 日志属于同目录下另一个作业；③ 标签几何文件在 AnFreq 之后被替换/重导出 |
| 后续动作 | ① 比对 `C17|LiM_plus` 的 AnFreq `.inp` 几何引用、日志首块、superseded Opt 轨迹各帧，定位 AnFreq 实际吃的是哪一帧；② 若起点 ≠ 标签几何，则该腿热化学不是在标签几何上算的 ⇒ 是否重跑属**新计算**，需 Lead 授权；③ 授权前**不得**把这条腿当作与其余 59 条一致 |

**不静默归类为一致**：`exception` 列、`summary.producer_opt_evidence.exceptions[]` 与本表三处同时登记。

### 8.5 DEC 四腿：**SMD 生产腿** 升级，与 t4 撤回的 free-state 腿不是同一个产物

| 项 | 内容 |
|---|---|
| 升级对象 | `C03|M`、`C03|M_plus`、`C03|LiM_plus`、`C03|LiM_2plus`（+ 表外 `C03|M_tzvpd`） |
| 依据 | `work/wp2prod/DEC/...` 的 **SMD 生产腿**，其 `superseded_numfreq` Opt 日志存在，末几何 == 标签几何（rmsd ~4.5e-7）、含收敛声明、`!` 行一致 ⇒ 由 `UNRECOVERABLE` 升级 |
| **不是**同一个产物 | t4 撤回的 adiabatic 声明针对的是 **`free_states`/pilot12** 那条腿（xTB 几何 + DFT 单点）。它与 `work/wp2prod` 下的 SMD 生产腿**来源不同、产物不同** |
| 规则 | 本条只把 SMD 生产腿升级；对 pilot12 free-state 链**不作任何断言**，两者不得混为一句 |

### 8.5b 机器读取口径：`wp3f_summary.json` 的**完整嵌套路径**（此前写法差一层，必须以此为准）

下游是按路径取值的机器读者，**路径少一层 = 取到 `null`**。本报告任何地方若写成 `summary.dec_source_distinction`
或 `summary.exceptions[]`，一律作废，以本节为准：

| 内容 | 正确路径 |
|---|---|
| 48 腿归因表 headline | `summary.producer_opt_evidence.headline` |
| 可归属计数 | `summary.producer_opt_evidence.attributable_count` |
| 互斥来源拆分 | `summary.producer_opt_evidence.dec_source_distinction`（**不是**顶层） |
| AnFreq 单阶段例外 | `summary.producer_opt_evidence.exceptions`（**不是**顶层；当前恰 1 行：`C17|LiM_plus` 1.481286 Å） |
| t13 旧 tier 留存 | `summary.producer_opt_evidence.t13_previous_tiers` |
| 阶段错配拆分 | `summary.producer_opt_evidence.source_split_reclassification` |

实测：顶层 `set(summary)` 无 `dec_source_distinction` / `exceptions`；两者都在
`summary["producer_opt_evidence"]` 下（键表：rows, headline, attributable_count, attributable_all_legs,
legs_outside_table, tiers, t13_previous_tiers, protocol_tier_counts, flag_counts, level_mismatch_positions,
stage_chain, source_split_reclassification, exceptions, dec_source_distinction, reading）。

### 8.5c 通用规则：**字符化前量化，判定用原始值**（Lead 将并入 docs/65 §3.2 规则 4）

跨解释器 1-ULP 差异只能靠"量化"消除，不能靠"指定解释器"消除。统一做法：

| 层 | 做法 |
|---|---|
| CSV 浮点 | `%.6e`（固定有效数字）写出 |
| JSON 浮点 | 6 位有效数字后写出 |
| 近零 | `abs(x) < 1e-12` 钉为 `0` |
| 判定 | **仍用原始 float**（`1e-3`、`0.05 Å` 等判据比量化细约 4 个数量级，故 verdict/tier 不变） |

要点一句话：**量化只影响"怎么写"，不影响"怎么判"**。已按此执行的文件：`opt_evidence_calibration.csv`
（`_fmt_raw` → `%.9e`）、`producer_opt_evidence.csv`、`wp3f_summary.json`；t14 的
`geometry_source_attribution_v1.{json,md}` 与 `geometry_provenance_reconciliation_v1.{json,md}`
因同一规则再版本，**结论与计数不变**（60/60、48/48、同一例外），由 wp5 在其账本登记。

### 8.6 等级口径不变（`OPT_TIER_MISMATCH` 仍是 48/48）

| 判定 | 条数 |
|---|---:|
| 完全符合冻结等级（VeryTightOpt） | **0 / 48** |
| `OPT_TIER_MISMATCH`（TightOpt ≠ 冻结 VeryTightOpt） | **48 / 48** |
| `BASIS_MISMATCH`（中性 M 腿用 def2-TZVP，冻结要 TZVPD） | 12 |
| `LABEL_PRODUCER_LOG_VERIFIED`（本轮新增的正向 flag） | 48 |
| `LOG_INPUT_SOURCE_SPLIT` | **0**（已定性为阶段错配，见 §8.3） |

**可归属 ≠ 合规**：`protocol_tier` 仍统一 `LEGACY_PILOT`，冻结的 `VeryTightOpt` 从未在这 48 个生产位置执行。

### 8.7 跨解释器确定性（`.venv` 3.12 与 3.10 都必须过）

t22 新加的 rmsd 列一开始在 3.10 上 `--check` 失败，共 **17 行**差异、全部是 1e-7 量级的末位：

| 根因 | 修法 |
|---|---|
| `rmsd_kabsch` 走 numpy 的 SVD：不同 numpy 版本（2.2.6 vs 2.5.5）在近简并方向选到略不同的最优旋转，实测可差 **~1e-10 相对**；`rmsd_direct` 的 `sum` 归约顺序也会差 1 ULP | ① CSV 里 rmsd 用 **`%.6e`** 字符化；② 归属 JSON 里的浮点量化为 **6 位有效数字**，且 `|x| < 1e-12` 直接钉成 `0.0`（同一几何的重叠 rmsd 只有 1e-16，跨版本会差几十个百分点，绝对值仍是噪声） |

**为什么量化不改变结论**：判据是 `IDENTICAL ≤ 1e-3 Å`、`SAME_STRUCTURE ≤ 0.05 Å`，6 位有效数字比判据细 4 个数量级以上；
所有 `verdict` 与 tier 在量化前后完全一致。验证：`build_wp3f_geometry_backfill.py --check`、
`build_geometry_source_attribution.py --check`、`build_geometry_provenance_reconciliation.py --check`
三者在 **3.12.14 与 3.10.11 上全部 CHECK OK**。

### 8.8 变更归属与 pin

| 提交 | 作者 | 做了什么 |
|---|---|---|
| `a752b50`、`2dc36ab` | wp0-evidence | t13 主体：A 段五项回填、B1 副产物标定、B2 生产者日志路线、C 段等级对账 |
| `a8fc2e5` | wp0-evidence | 口径修订：44→`PARTIAL`（`attributable=no`）、统一 `LEGACY_PILOT` |
| `147ccdf` | wp3-redox | 确定性收口：LF 写盘、`--check`、`SOURCE_DATE_EPOCH` |
| `e93e521` | **wp5-stats-ml**（t14） | 几何归属对账：提供 60/60 逐腿证据（superseded 日志 vs week4 阶段） |
| t22（本条，2026-11-26） | **wp5-stats-ml** | 按该证据升级 t13 归属：48→`RECOVERABLE_FROM_PRODUCER_LOG`、阶段错配定性、例外单列、DEC 来源区分、跨解释器确定性 |

**当前 pin（t22 后）**：`producer_opt_evidence.csv` `8da21969a00ae3b3`、
`strict_geometry_backfill_v1.csv` `1389717b6ad1b66b`、
`opt_evidence_recoverability.csv` `fc6346b592878c78`、
`opt_evidence_calibration.csv` `8c02537f36a15f9a`。
`wp3f_summary.json` 含 `generated_utc` ⇒ **不要**用整文件哈希，改用 `--check` + 关键字段。
本报告**不列自身哈希**（改一次就变），需要时现算 `sha256sum`。

### 8.9 复现

```bash
cd 电解液溶剂HB-Code
# 生成（含 t22 的升级）
./.venv/Scripts/python.exe -B scripts/production/validation/build_wp3f_geometry_backfill.py
# 只读复核：两个解释器都必须 OK
./.venv/Scripts/python.exe -B scripts/production/validation/build_wp3f_geometry_backfill.py --check
../.venv-review-20261103/Scripts/python.exe -B scripts/production/validation/build_wp3f_geometry_backfill.py --check
# 归属证据（本条的上游）
./.venv/Scripts/python.exe -B scripts/production/validation/build_geometry_source_attribution.py --check
```

---

## 9. 附录：t13 时期（t22 之前）的 B/C 段记录 —— **已被 §8 取代，保留作历史**

> 下面保留 t13 在 `a8fc2e5` 时的原文（"0 attributable"口径），**只为留下修订轨迹**：
> 它描述的正是"按 week4 指针 + split 未解 ⇒ PARTIAL"的旧结论，已被 §8 的双向几何闭合推翻。
> 读结论请看 §8；读历史看这里。**下文的小节编号 `8.x` 是当时的，未改**（与 §8 的编号不冲突，
> 因为本节整体是附录）。

## 8. 追加：按 Lead 11-13 版改写后的 B/C 段（生产者日志）

§3–§4 是我先按"`.engrad`/`_trj.xyz` 副产物"路线做的，结论是**不可标定**。你随后把主证据改成
**几何生产者日志**，下面按新口径重做，产物 `producer_opt_evidence.csv`（48 行）。

### 8.1 B 段：生产者日志可恢复性

| 档 | 条数 |
|---|---:|
| `PARTIAL`（readable-but-unattributed） | **44** |
| `UNRECOVERABLE` | **4**（`C03` DEC 四条腿——DEC 的几何是 xTB 极小点，本来就没有 DFT 生产者日志） |

> **口径修订（Lead 2026-11-26）：** 44 条原记 `RECOVERABLE_FROM_PRODUCER_LOG`，现一律改记 **`PARTIAL`**——
> `LOG_INPUT_SOURCE_SPLIT` 未解前，"能读到数"≠"能证明这数属于该腿几何"，fail-closed 要求**可恢复必须可归属**。
> 数值与 flag 全部保留，只改 tier 与 headline：**0 attributable / 44 readable-but-unattributed / 4 unrecoverable**。
> 不新增第四类名。

五项数值**直接读自生产者日志自己的 `Geometry convergence` 表**（不是从副产物反推、也不是腿日志关键字自证），
随行记录 `producer_log` 路径 + sha256 + `producer_converged_marker`。

### 8.2 ⚠️ 但 44 条全部带 `LOG_INPUT_SOURCE_SPLIT`

我发现的生产者日志都在 `outputs/week4/t2_opt_freq/<MOL>/<MOL>_optfreq.out`，而 V3 记录的
`geometry_opt_input` 在 `work/wp2prod/<NAME>/<STATE>/superseded_numfreq/*.inp`——**两者不同目录**。
所以严格说法是：**收敛表确实存在且可读，但"这份日志对应该腿几何"的指针尚未被证明**。
这正是 t4 暴露、归 **t14** 裁决的 V3-vs-实际链条冲突；t13 只负责把指针与数值摆出来，不代裁决。

### 8.3 C 段：生产者等级 vs 冻结生产等级（wB97X-D4 / def2-TZVPD / VeryTightOpt）

| 判定 | 条数 |
|---|---:|
| 完全符合冻结等级 | **0 / 48** |
| `OPT_TIER_MISMATCH`（`TightOpt`，冻结要 `VeryTightOpt`） | **48 / 48** |
| `BASIS_MISMATCH`（`def2-TZVP`，冻结要 `def2-TZVPD`） | 12 |
| `LOG_INPUT_SOURCE_SPLIT` | 44 |
| `NO_PRODUCER_CONVERGENCE_TABLE` | 4 |

等级判定以 V3 的 `geometry_opt_level` 为准（t13 指定来源），同时保留 `.inp` 实读值 `producer_level_from_input` 供交叉核对。
**48/48 都是 `TightOpt`** —— 与 t3 的 `LEGACY_PILOT` 结论一致，也与 R3 的"冻结 VeryTightOpt 从未在生产位置执行"一致。
`C01 DMC` 另有 t4 实测的 `! r2SCAN-3c` 链条，本轮不在此消解（归 t14）；它的 `BASIS_MISMATCH;OPT_TIER_MISMATCH` 已如实标出。

### 8.4 一句话
**Opt 收敛的五项数值可以从 44/48 条腿的生产者日志里读到，但 (a) 指针来源分裂待 t14 裁决，
(b) 没有任何一条腿的生产者等级等于冻结生产等级（0/48）。**
所以"NOT_VERIFIED"的解除不能只看"能不能读到数"，还要看"读到的是不是这条腿的数、以及是不是冻结档位"。

### 8.5 口径修订记录（Lead 2026-11-26）

| # | 旧 | 新 | 理由 |
|---|---|---|---|
| 1 | 44 条 `RECOVERABLE_FROM_PRODUCER_LOG` | **44 条 `PARTIAL`**；另加列 `attributable=no`（0 attributable） | "可恢复"必须可归属；split 未解 ⇒ 数值可读但没有归属证明。不新增第四类名 |
| 2 | 等级不匹配逐腿罗列 | **统一 `protocol_tier=LEGACY_PILOT`（48/48）**，`producer_level` 只作逐腿细节 | 与 t3 的 `LEGACY_PILOT` 口径一致，避免两套分级 |
| 3 | C03 四腿可恢复性存疑 | **现在不新算 DFT Opt**，保持 `UNRECOVERABLE` | 属预算决定（t4 已登记为需授权的新计算） |

**修订后 headline**：`0 attributable / 44 readable-but-unattributed / 4 unrecoverable`
（`wp3f_summary.json → producer_opt_evidence.headline`，每次重跑都会重算，不是手写）。

**确定性（同一次修订的机械部分）**：四个 CSV 改用 `lineterminator="\n"`、summary 以 `newline="\n"` 写盘，
使工作树字节 = git blob 字节（此前 CSV/summary 在工作树是 CRLF、blob 是 LF，下游对文件做 sha256 会对不上——
与 t2 的 72 源文件、WP3 pilot 的 `start.xyz` 属同一类陷阱）。builder 新增 `--check`：在内存里重建全部
5 个产物并与磁盘逐字节比较（`generated_utc` 视为易变字段，两边替换成占位符后比较），不一致退出 1；
`SOURCE_DATE_EPOCH` 可固定时间戳（可复现构建）。实测：篡改 `producer_opt_evidence.csv` 一行 →
`CHECK FAIL: producer_opt_evidence.csv: MISMATCH at line 50`、退出 1；恢复后
`CHECK OK - 5 artefacts byte-identical (generated_utc excluded)`。pin 请用 CSV 的 sha256，
或 summary 去掉 `generated_utc` 后的哈希。

**未被修订影响的事实**：flag 计数不变（`OPT_TIER_MISMATCH` 48、`LOG_INPUT_SOURCE_SPLIT` 44、
`BASIS_MISMATCH` 12、`NO_PRODUCER_CONVERGENCE_TABLE` 4）；五项数值一列未改；
三态、副产物标定失败结论、48 腿覆盖与 45/2/1 档位分布全部不变。

### 8.6 作者与变更归属（供后人核对，避免两个作者改同一批文件起疑）

| 提交 | 作者 | 做了什么 | 裁决 |
|---|---|---|---|
| `a752b50`、`2dc36ab` | **wp0-evidence** | t13 主体：A 段五项回填、B1 副产物标定、B2 生产者日志路线、C 段等级对账 | 保留 |
| `a8fc2e5` | **wp0-evidence** | 口径修订：44→`PARTIAL`（`attributable=no`）、统一 `LEGACY_PILOT`、§8.5 记录 | 保留 |
| `147ccdf` | **wp3-redox**（在 Lead 指令误投下完成） | **确定性收口**：CSV 写 `lineterminator="\n"`、summary `newline="\n"`、新增 `--check`、`generated_utc` 支持 `SOURCE_DATE_EPOCH`、`commit_scopes.json` 加 `wp3f_geometry_backfill` 组 | **经 Lead 裁决保留** |

- **`147ccdf` 未改动任何科学内容**：`producer_opt_evidence.csv` 逐字节未变
  （`git diff a8fc2e5 147ccdf -- …/producer_opt_evidence.csv` 为空）；tier / headline / §8 措辞
  仍是 `a8fc2e5` 的版本。
- **保留理由**：它修的是 t2 同款陷阱（工作树 CRLF / git blob LF ⇒ 下游 sha256 对不上），
  且 `--check` 经 wp0-evidence **负向自测**证实是真门（篡改一个 token → `MISMATCH at line 2`、exit 1；
  首轮用相对路径做负向测试时篡改没落盘、`--check` 仍 PASS，该次"通过"是假阳性，已作废重做）。
- **本批产物 owner = wp0-evidence**；`147ccdf` 之后 wp3 不再代做 t13。
- **当前 pin（`147ccdf` 后，替换 `a8fc2e5` 时的旧前缀）**：
  `producer_opt_evidence.csv` `d49033f61bb15828`、
  `strict_geometry_backfill_v1.csv` `1389717b6ad1b66b`、
  `opt_evidence_recoverability.csv` `fc6346b592878c78`、
  `wp3f_summary.json` `bdd697242686fd77`、
  本报告 `5cfd61b23b892e28`。
  `wp3f_summary.json` 含 `generated_utc`，**pin 时不要用整文件哈希**，改用 `--check` + 关键字段值比对。

### 8.7 缺陷与修法：`--check` 曾依赖解释器（跨解释器 1 ULP，已修）

**报告者**：wp3-redox（owner 裁决：报告、不改）。**复现**：`.venv`（3.12）`CHECK OK` exit 0；
系统 Python（3.10）`CHECK FAIL: opt_evidence_calibration.csv: MISMATCH at line 7` exit 1。

**根因**：`calibrate()` 的 per-atom 复算把**裸 float** 直接交给 CSV 写入器，序列化走 `str(float)`；
两解释器在该值上差 1 ULP（`0.0007557690615407826` vs `…27`）。产物**没有漂**（3.12 重建与磁盘逐字节相同），
只是字符化不稳定——但任何人用 3.10 跑 `--check` 都会看到红，容易误判成产物被改。

**修法**：新增 `_fmt_raw()`，把标定表所有复算浮点以 `%.9e` 字符化后再写 CSV。该量级 1 ULP ≈ 1e-19 相对，
9 位有效数字远粗于 ULP ⇒ 任何 IEEE-754 兼容解释器得到同一字符串；**比较仍用原始 float**，
所以标定判定（仍 FAILED，那正是结论）不变。

**验证**：修后 3.12 与 3.10 **都** `CHECK OK`；只有 `opt_evidence_calibration.csv` 变（12 行格式化），
`producer_opt_evidence.csv` / `strict_geometry_backfill_v1.csv` / `opt_evidence_recoverability.csv`
`git diff --quiet` 返回 0（逐字节未变）。

**规则化**：通用规则已写进 `docs/65_repo_layout.md §3.2`（第 4 条「不得写裸 float repr」+
第 5 条「解释器约束只是兜底」）。
