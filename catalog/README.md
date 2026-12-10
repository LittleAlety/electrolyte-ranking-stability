# catalog/ —— 计算的「通讯录」

> **真实计算文件一律不动。** 本目录只有索引与导航视图，可随时删除重建。
> 复杂编号（`job_id` / package / manifest row / sha256）继续当**身份证**；这里当**通讯录**。

## 三层查法

| 我想… | 打开 |
|---|---|
| **按分子找**（这个分子所有态/批次/结论） | `views/by_molecule/DMC.md` |
| **按态找**（所有分子的 M_plus 情况） | `views/by_state/M_plus.md` |
| **按方法找** | `views/by_method/dft_wb97xd4_def2tzvpd_smd_mecn.md` |
| **按状态找**（哪些 unresolved / accepted） | `views/by_status/*.md` |
| **按批次找**（某次 HPC 包的全部腿） | `views/by_batch/hpc_strict48_v2_dmc_repro_20261210.md` |
| **审计**（要复杂编号/哈希/路径） | `index.csv` 的 `raw_ref` / `ledger_ref` / `job_id` |

## 统一代号规范（2026-12-10）

所有计算单元的 `calc_key` / `alias` 一律按 **`{分子}-{态}-{方法码}-{批次码}`** 命名：

```
DMC-M_plus-M2-R1-R4        ← calc_key（正式）
dmc-mplus-m2-r1-r4         ← alias（人读）
```

### 方法码（`methods.csv`）

| 码 | 含义 |
|---|---|
| `M1` | DFT `wB97X-D4/def2-TZVPD/SMD(MeCN)` 标准生产（Normal Opt） |
| `M2` | 同上的 **VeryTight** 严格 tier |
| `X1` | GFN2-xTB 初筛 |

### 批次码（`batches.csv`）

结构化前缀 + 序号，**不再用随手缩写**：

| 前缀 | 含义 | 例 |
|---|---|---|
| `PREP` | 生产前准备（anfreq cohort） | `PREP-1` |
| `PROD` | 生产主腿 | `PROD` |
| `R1` / `R2` | round-1 / round-2 扩展 | `R1-018-035`、`R1-R4`（reopt4）、`R1-C4`（continuation4） |
| `REC1` | strict_recovery_v1 | `REC1-0`、`REC1-B2`、`REC1-R` |
| `TORS` | 扭转探针 | `TORS-1`、`TORS-2F` |
| `DLEC` | DOL/EC 恢复批次 | `DLEC-0`、`DLEC-R` |
| `EC2` | EC 第二战役 | `EC2`、`EC2-S` |
| `S48` | WP2-STRICT-48 | `S48-EC`、`S48-DMC` |
| `DMCVT` | DMC LiM²⁺ VT-SCF 诊断 | `DMCVT` |

后缀：`-R{n}` = reopt 第 n 次，`-C{n}` = continuation 第 n 次，`-B2` = batch 2，`-{a}-{b}` = 任务区间。

### 图例文件

- `catalog/methods.csv` —— 方法码 ↔ 完整方法键 + 单元数
- `catalog/batches.csv` —— 批次码 ↔ 原包名 + 单元数

**规则**：`calc_key` 全局唯一；若同一 (分子,态,方法,批次) 有多条腿，用 `#seed.attempt` 区分（如 `DMC-M_plus-M2-R1-R4#28.0`）。

## 阶段统一代号（E / WPA / WPB）——解决 weekN 与 wpN 撞车

**`weekN` 和 `wpN` 是同一层（阶段/工作包），但仓库里有两代 WP，编号会撞。**
统一规则：世代用 `E{era}`，旧 WP 用 `WPA{n}`，新 WP 用 `WPB{n}`，**不要裸写 "WP3"**。

| 世代码 | 周范围 | WP 代号 | 内容 |
|---|---|---|---|
| `E1` | week1–week23 | — | 计划 v1：代理量→决策稳定性 |
| `E2` | week24–week27 | — | 主协变对齐 + 论文 v6 前段 |
| `E2` | week28–week34 | **WPA1–WPA7** | 评审实施方案（**旧** WP，`src/electrolyte_ranking/wp*.py`） |
| `E2` | week35 | — | 论文 v6 收尾 |
| `E3` | week37–week43 | **WPB0–WPB6** | physics_completion_v1（**当前** WP，`scripts/production/`） |
| `E4` | week44 | — | 结题提交包（仅 part2 镜像） |

**易混对照**：裸写 ~~WP3~~ → 旧是 `WPA3`（week30）／新是 `WPB3`（week40）；~~WP2~~ → `WPA2`（week29）／`WPB2`（week39）。
完整表见 `catalog/stages.csv`（生成器从 `STAGES` 常量输出）。

## 文件

| 文件 | 作用 |
|---|---|
| `index.csv` | 总表，一行一个可追踪计算单元 |
| `index.json` | 机器可读同款 |
| `aliases.csv` | 短别名 ↔ calc_key |
| `views/**` | 生成的导航视图（可重建） |

## `index.csv` 列

```
calc_key          稳定逻辑名  pc1_{分子}_{态}_{方法}_{批次}
alias             人类短名    dmc-mplus-strict48dmc
molecule / state  标签
method_key        方法/基组/溶剂 键
batch_or_package  批次短码（对应 work/ 下的包）
job_id            HPC 作业号（审计锚点）
role              primary | round1_extra | recovery_v1_start | ...
status            ready | computed | superseded | pending | technical_complete_qc_failed | failed
failure_class     失败分类（若失败）
acceptance        该态的验收结论（accepted / limited / provisional）
reliability       A=收敛且零虚频 / B=生产但有限 / C=草稿或失败
raw_ref           原始计算文件路径（work/ 下，机器本地）
derived_ref       派生账本路径
ledger_ref        账本中的 分子/态 键
```

## 重新生成

```bash
python scripts/production/release/build_catalog.py
```

输入全部来自既有账本（`production_ensemble_structures.csv` / `labels.csv` /
`job_archive_manifest.csv`），**不新增手写内容**。

## 规则

- `views/**` 是派生物，**不要手改**；改账本后重跑生成器。
- `catalog` **不复制**大文件，只存路径。
- 每个 `alias` 必须有可解析的 `raw_ref` 或 `ledger_ref`（`tests/test_catalog.py` 守卫）。
