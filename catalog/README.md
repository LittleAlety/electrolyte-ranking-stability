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
