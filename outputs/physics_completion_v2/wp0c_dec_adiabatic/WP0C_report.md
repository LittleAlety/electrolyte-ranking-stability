# WP0-C 报告：DEC|M 的 adiabatic 声明撤回

**日期：** 2026-11-26 · **任务：** t4 (`WP0-C`)
**依据：** owner 裁决 **OD-3**（撤回 adiabatic、保留能量与几何、**不得悄悄改称 vertical**、按实际计算定义如实标注）
**账本：** [`thermodynamic_definition_ledger.csv`](thermodynamic_definition_ledger.csv)（12 行）
**撤回记录：** [`DEC_M_adiabatic_withdrawal.json`](DEC_M_adiabatic_withdrawal.json)
**生成脚本：** [`build_wp0c_thermo_definition_audit.py`](../../../scripts/production/validation/build_wp0c_thermo_definition_audit.py)
**自检：** 硬不变量 4 条全过（`invariant failures: (none)`）

---

## 0. 一句话

`production_redox.csv` 的 `C03`（DEC）行过去写 "adiabatic E"。**撤回**：该行中性腿的几何是
**GFN2-xTB 极小点**上的 DFT 单点，阳离子腿用的是**另一个**几何 ⇒ 这个差值是**混层差**，
既不是绝热，也不是垂直。数值 7.375665 eV 与几何**原样保留**，改的只是**定义标签**。

---

## 1. 实测证据（全部可复算）

| 项 | 值 | 怎么查 |
|---|---|---|
| 中性腿几何 | `work/pilot12/C03/xtb_M/xtbopt.xyz` | `production_ledger.csv` 的 `C03|M_tzvpd.geometry_start` |
| 几何文件头 | `energy: -28.036299122957 gnorm: 0.000885068563 xtb: 6.7.1pre (5071a88)` | 文件前 2 行 |
| 几何 sha256 | `54141191476485798bcffedb58e65bb3992623a35dfb5d2574f112b82f483635`（1,499 B） | `Get-FileHash` |
| 中性腿日志 | `work/pilot12/C03/sp_C03_M/DEC_M.log`（76,224 B） | 账本 `neutral_leg_log` |
| 中性腿输入 | `! wB97X-D4 def2-TZVP SMD(acetonitrile) SP SlowConv` ⇒ **纯单点** | `sp_C03_M/DEC_M.inp` |
| 中性腿三态 | **UNKNOWN / OPT_SECTION_MISSING**（日志里 `SINGLE POINT` 有、`GEOMETRY OPTIMIZATION` 无） | `opt_converged_qc.classify_file` |
| `work/pilot12/C03/` 里有无 DFT Opt | **没有**（只有 `xtb_M` / `xtb_M_plus` / `xtb_LiM_*` 的 xTB opt，与 5 个 `sp_*` 单点目录） | 目录遍历 + 按引擎过滤 |
| 阳离子腿几何 | `work/wp2prod/DEC/M_plus/DEC_M_plus.xyz`（与 `_opt.xyz` 逐字节相同） | `production_ledger.csv` |
| 阳离子腿日志 | `work/wp2prod/DEC/M_plus/DEC_M_plus.log`（151,497 B）= `AnFreq`，**无 Opt 段** | 账本 `cation_leg_log` |
| 阳离子腿三态 | **UNKNOWN / OPT_SECTION_MISSING** | 同模块 |

**⇒ 结论链：** 中性腿没有 DFT 几何弛豫（几何 = xTB 极小点）⇒ 不是"弛豫后能量差" ⇒ **不是绝热**；
两条腿几何不同 ⇒ 也不是"同一几何上的垂直差"。旧 `note` 的 "adiabatic" 对 DEC **不成立**。

---

## 2. 12 个分子的定义账本（`thermodynamic_definition_ledger.csv`）

| 定义类 | 数量 | 含义 |
|---|---:|---|
| `NOT_ADIABATIC_XTB_GEOMETRY` | **1（C03 DEC）** | 中性几何是 xTB 极小点：只能表述为"xTB 几何上的 DFT 单点" |
| `ADIABATIC_GEOMETRY_EVIDENCED` | 11 | 中性几何旁边**有** ORCA Opt 收敛日志（`*_optfreq.out` / HPC `job.log`） |

> **注意区分两件事**：11 个分子的**几何**有 Opt 收敛证据，但它们的**生产腿**日志是 AnFreq-only，
> 所以 `declaration_status` 一律记为 `UNVERIFIED`（见 t3/WP0-B）。"几何有证据" ≠ "这条腿的
> `opt_converged` 可判 PASS"。

**交叉验证（顺带得到，值得记一笔）：** 这 11 个几何生产者里，`C08 DME`、`C09 DOL` 的几何来自
`work/hpc_verytight_rescue_20261015/`，其 `job.inp` 是 `VeryTightOpt`；其余多为 `TightOpt`。
这与 t3 从 `GEOMETRY_PROVENANCE_V3_AUTHORITATIVE.csv` 得到的"**58 TightOpt / 2 VeryTightOpt，
且两个 VeryTight 正是 `C08|M_tzvpd`、`C09|M_tzvpd`**"独立吻合 —— 两条路径互证。

**同时暴露一处新的来源不一致（登记不裁决）：** `C01 DMC` 的中性几何来自
`outputs/week4/t2_opt_freq/DMC/DMC_G2.xyz`，其输入是 `! r2SCAN-3c`（不是 wB97X-D4/TightOpt）。
所以"生产者等级 = 冻结生产等级"对 C01 不成立，V3 的等级列按位置记录的是哪一层需要复核。

---

## 3. 改了哪些文本（数值一处没动）

| 文件 | 改动 | 性质 |
|---|---|---|
| `outputs/physics_completion/free_states/production_redox.csv` | `C03` 行 `note` 改为 "NOT adiabatic (declaration withdrawn per OD-3): …"（336 字符，无逗号以免破坏 CSV） | 只改措辞 |
| `scripts/build_physics_completion_batch.py` | 生成器加 `C03` 特例，重生成时不再写回 "adiabatic" | 让修法可复现 |
| `scripts/production/ingest/emit_wp2.py` | 同上（该脚本是生成器补丁器，两处 string 必须一致） | 同上 |
| `outputs/week39/wp2_summary.md` | 限制段追加"勘误"一条 | 追加，不改数 |
| `docs/60_week39_wp2_free_energy_labels.md` | 同上（该文件与 week39 那份此前**逐字节相同**） | 同上 |

**未改**：任何 `eox_adiabatic_ev` / `gox_single_ev` / 热校正数值；`production_ledger.csv`；
`production_qc.csv`；任何冻结阈值。`production_redox.csv` 仍是 12 行 × 15 列。

**为什么列名还是 `eox_adiabatic_ev`**：改名会破坏既有消费者与冻结账本。列名是**历史命名**，
不是对 DEC 的定义；逐行的真实定义在 `thermodynamic_definition_ledger.csv` 里。

**为什么没有改称 vertical**：OD-3 明令禁止。而且按定义它也不成立——垂直值要求中性腿与阳离子腿
**同一几何**，DEC 的两条腿几何不同层。

---

## 4. 历史派生里仍带这个数的地方（只登记，不重写）

| 产物 | 状态 |
|---|---|
| `outputs/week39/wp2_free_energy_labels.json` | 键 `eox_adiabatic_ev: 7.375665` 仍在（JSON 结构，属冻结期产物）；对外引用须带本撤回记录 |
| `outputs/week39/wp2_summary.md` / `docs/60_week39_wp2_free_energy_labels.md` | 已加勘误条 |
| `outputs/physics_completion/li_coordination/c1_redox_labels.csv` | 同值 7.375665，列名 `eox_free_ev`（未称 adiabatic），provenance 同一几何 |
| `outputs/physics_completion/definition/quantity_registry.csv` | `Eox_adiabatic` 的定义行本身正确；**DEC 行违反了该定义** |

这些是冻结期产物。**重写它们等于改历史交付**，不属本轮授权；本轮的做法是"登记 + 勘误 + 撤回记录"，
并明确"不得单独引用 7.375665 作 adiabatic 证据"。

---

## 5. 要不要重算？（不需要，但需授权）

得到一个**真正的** DEC 绝热值需要：DEC 中性腿在 production 层做 DFT Opt（VeryTightOpt）→ **新计算，需授权**。
在没做之前，DEC 的 eox **只能**表述为"xTB 几何上的 DFT 单点差"，且**不得**与其它分子的 adiabatic 值
放在同一方法学表里当同层量比较。

---

## 6. 复现

```bash
cd 电解液溶剂HB-Code
./.venv/Scripts/python.exe -B scripts/production/validation/build_wp0c_thermo_definition_audit.py
```
期望：`definition_class: {'ADIABATIC_GEOMETRY_EVIDENCED': 11, 'NOT_ADIABATIC_XTB_GEOMETRY': 1}` /
`neutral geometry kind: {'ORCA_OPT_CONVERGED': 11, 'XTB_MINIMUM': 1}` / `invariant failures: (none)`。

---

## 7. 状态声明

- `EVIDENCE_RECORD_AUDIT` 仍 **HOLD**；本条不升级、也不传播 `CHEMICAL_IDENTITY_AUDIT` 的 PASS。
- 本条只改**标签与措辞**，不改任何数值、不改冻结口径、不重开已裁决事项。
