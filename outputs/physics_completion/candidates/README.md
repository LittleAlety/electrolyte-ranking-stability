# WP2 分子数据集扩展（task t7）

本目录是 **第三层 cheap pool（310 个候选）** 与 **第二层 core 集（72 个）** 的产物目录，
由 `scripts/build_wp2_pool.py` 与 `scripts/run_wp2_pool_p0.py` 确定性生成。

> 本 README 是**手写**说明文档；本目录下其余文件都是脚本产物，不要手改，
> 改生成脚本后重跑即可。

## 产物清单

| 文件 | 内容 | 规模 | 生成脚本 |
|---|---|---|---|
| `wp2_cheap_pool.csv` | 扩展 cheap pool：结构 + 多轴 metadata + 结构距离 | 310 行 | `build_wp2_pool.py` |
| `wp2_core_selection.csv` | 第二层 core 集：分层选择 + `priority_rank` 降级顺序 | 72 行 | `build_wp2_pool.py` |
| `wp2_coverage_report.md` | 化学空间覆盖分析 + core 选择依据 | — | `build_wp2_pool.py` |
| `wp2_pool_manifest.json` | 脚本/输入/输出 SHA256、工具版本、标签一致性审计 | — | `build_wp2_pool.py` |
| `wp2_p0_pool.csv` | 每个分子的 GFN2-xTB P0 proxy（ox/red/gap/dipole/α） | 310 行 | `run_wp2_pool_p0.py` |
| `wp2_p0_summary.json` | P0 汇总：计数、家族/氟化对比、输入输出哈希、引擎版本 | — | `run_wp2_pool_p0.py` |

## 分层口径

- **已冻结的 18 个 seed core**（`data/metadata/core_set.csv`）与 **40 个 broad pool**
  （`data/metadata/broad_pool.csv`）原样并入，id 不变，P0 数字按 mol_id + SMILES
  校验后**复用账本 `outputs/week3/p0_{core_set,broad_pool}.csv`**，不重算。
- 新增候选 252 个（显式 187 + 同系物 65），id 从 `P001` 起。
- 去重按 InChIKey，对已注册 58 个分子与池内彼此都去重：声明 277 条 → 去重 25 条 →
  拒收 0 条 → 接受 252 条。

## 重新生成

需要同时具备 `rdkit` 与 `scipy` 的解释器（本仓库 `.venv` 是 Python 3.12 但缺 scipy，
`scripts/run_broad_pool_p0.py` 会因此无法导入）。本机实测可用的调用方式：

```bash
$env:PYTHONPATH = 'E:\Claude Code\电解液溶剂-HB\.deps-wp2'   # 项目自带 cp310 离线 wheel 的 --target 目录
& 'C:\Users\Little Alety\AppData\Local\Programs\Python\Python310\python.exe' scripts/build_wp2_pool.py
& 'C:\Users\Little Alety\AppData\Local\Programs\Python\Python310\python.exe' scripts/run_wp2_pool_p0.py --jobs 4
```

只校验、不写入：

```bash
& <python> scripts/build_wp2_pool.py --check     # 四个产物逐字节比对重建结果
& <python> scripts/run_wp2_pool_p0.py --check    # 用账本 + 逐分子记录重建 P0 表并比对，不跑 xTB
& <python> -m pytest tests/test_build_wp2_pool.py tests/test_run_wp2_pool_p0.py -q
```

`build_wp2_pool.py --check` 会**排除** manifest 里的 `runtime_environment` 块再比对——
该块记录「在哪台机器、用哪个解释器构建」，不是「构建了什么」；其余内容（含每个产物的
sha256）都逐字节比较，输出行会显式标注这一排除。

### P0 层的运行语义

| 选项 | 作用 |
|---|---|
| （无） | 全量运行，写正式产物 `wp2_p0_pool.csv` / `wp2_p0_summary.json` |
| `--limit` / `--only` | **局部运行只写 `*.partial.csv`**，正式产物不可能被局部结果覆盖 |
| `--out PATH` | 显式指定输出（覆盖上面的默认） |
| `--check` | 从账本 + 逐分子记录重建并逐字节比对，**不执行 xTB** |
| `--spot-check N` | 抽取 N 个分子（每 k 个取一个、跨家族）全新重算，报 max\|ΔP0\| 作为确定性证据 |

复用账本 58 行时会同时校验 **SMILES 与 xTB 版本**：版本不一致则在隔离 scratch 里重算
至多 5 个重叠分子并报 max\|ΔP0\|；超过 0.05 eV 拒绝合并，改写成
`*.cross_version.csv` 并返回非零（需人工审阅后加 `--allow-cross-version`）。
本批账本与当前引擎均为 `6.7.1pre`，`n_rows_with_different_version = 0`。

## 可复算证据

- `build_wp2_pool.py --check` 对本目录 4 个产物逐字节比对，退出码 0。
- `tests/test_build_wp2_pool.py` 16 项断言：池规模 ≥300、InChIKey 唯一、家族/角色受控词表、
  氟化不是家族、core 在 60–100、18 seed 与 5 个冻结扩展全在 core、11 个家族全覆盖、
  预算降到 60 仍保 11 家族、产物与重建一致。
- `wp2_p0_pool.csv` 在"缓存命中"与"删除缓存强制重算"两种状态下字节一致
  （xTB 单线程固定，见 `src/electrolyte_ranking/xtb.py` 的确定性说明）。

## 计算范围声明

只做 **cheap 层**：RDKit 2D 描述符 + GFN2-xTB `--opt` 单构象 P0 proxy。
**没有 DFT**。P1/P2/C1 配对计算属 WP3/WP4，不在此目录。
