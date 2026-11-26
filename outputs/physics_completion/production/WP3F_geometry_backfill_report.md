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

---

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
