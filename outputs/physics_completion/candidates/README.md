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
| `wp2_coverage_report.md` | 化学空间覆盖分析 + core 选择依据 + **勘误表** | — | `build_wp2_pool.py` |
| `wp2_pool_manifest.json` | 脚本/输入/输出 SHA256、环境 pin、标签一致性审计 | — | `build_wp2_pool.py` |
| `wp2_p0_pool.csv` | 每个分子的 GFN2-xTB P0 proxy（ox/red/gap/dipole/α） | 310 行 | `run_wp2_pool_p0.py` |
| `wp2_p0_summary.json` | P0 汇总：计数、家族/氟化对比、哈希、引擎版本、环境 | — | `run_wp2_pool_p0.py` |

## 规范环境（pinned）与 bootstrap

**Lead 裁决**：WP2 cheap 层的规范环境固定为

| 组件 | 版本 |
|---|---|
| Python | **3.10.11** |
| rdkit | **2026.09.1** |
| scipy | **1.15.3** |
| numpy | **2.2.6** |

这三个包通过仓外的 `pip --target` 目录 `.deps-wp2` 提供。**不要为了统一解释器而在
`.venv`（Python 3.12）下重装重生成**：rdkit 版本变化会改变 ETKDG 嵌入，进而改变 P0 的
几何与数值，破坏与已提交表的字节一致性。

三条硬规则：

1. **Python 3.10 是唯一支持的解释器**；`.venv`（3.12）**不受支持**，不要往 `.venv` 装 scipy
   当作替代路径（那会产出「看起来一样」的表，是最危险的失败）。
2. **`.deps-wp2` 不是安装契约**，它必须用 `scripts/bootstrap_wp2_env.ps1` 重建；该脚本会先
   逐条校验 4 个 wheel 的 sha256，任一不符即停、什么都不安装。
3. **入口 fail-closed**：两个脚本启动时先比对解释器与 rdkit/numpy（P0 还要 scipy）版本，
   不符直接退出并打印 bootstrap 指引——没有自动降级。

### bootstrap（从项目自带离线 wheel 重建）

**首选一条命令**（自动校验 4 个 wheel 的 sha256、自动绕开中文路径的 `--find-links` 问题、
装完自检版本）：

```powershell
pwsh ./scripts/bootstrap_wp2_env.ps1              # 重建 .deps-wp2
pwsh ./scripts/bootstrap_wp2_env.ps1 -VerifyOnly  # 只校验 wheel，不安装
pwsh ./scripts/bootstrap_wp2_env.ps1 -Force       # 先删 .deps-wp2 再重建
$env:PYTHONPATH = '<workspace>/.deps-wp2'
```

下面是等价的**手工**步骤，用于理解脚本做了什么或脚本不可用时兜底。

wheel 来源：`E:\Claude Code\电解液溶剂-HB\.venv-review-20261103\wheels`，其中 cp310 的四个包为

- `rdkit-2026.9.1-cp310-cp310-win_amd64.whl`
- `scipy-1.15.3-cp310-cp310-win_amd64.whl`
- `numpy-2.2.6-cp310-cp310-win_amd64.whl`
- `pillow-12.3.0-cp310-cp310-win_amd64.whl`

（四个文件的完整 sha256 已记入 `wp2_pool_manifest.json` 的
`runtime_environment.offline_wheels_sha256`，可逐条校验。）

```powershell
$python = 'C:\Users\Little Alety\AppData\Local\Programs\Python\Python310\python.exe'
$deps   = 'E:\Claude Code\电解液溶剂-HB\.deps-wp2'
$wheels = 'E:\Claude Code\电解液溶剂-HB\.venv-review-20261103\wheels'

# 注意：--find-links 指向含中文的路径时会被编码破坏。若 pip 报
# "Location ... is ignored"，先把 wheel 复制到纯 ASCII 目录再装：
#   $tmp = "$env:TEMP\wp2wheels"; New-Item -ItemType Directory -Force $tmp | Out-Null
#   Copy-Item "$wheels\*.whl" $tmp; $wheels = $tmp
& $python -m pip install --no-index --find-links $wheels --target $deps numpy scipy rdkit pillow

$env:PYTHONPATH = $deps
& $python -c "import numpy,scipy,rdkit;print(numpy.__version__,scipy.__version__,rdkit.__version__)"
# 期望输出：2.2.6 1.15.3 2026.09.1
```

`pip --target` 不写注册表、不改系统 Python，删掉 `.deps-wp2` 即完全撤销。

### 未固定环境的后果（fail-closed 是刻意的）

在 `.venv`（Python 3.12 + rdkit 2026.09.2）下跑 `--check` 会**失败**并明确指出差异：

```
[FAIL] wp2_pool_manifest.json differs from the rebuild (runtime_environment block excluded)
     expected:     "python": "3.12.14"      found: "python": "3.10.11"
     expected:     "rdkit": "2026.09.2"     found: "rdkit": "2026.09.1"
```

这是**设计行为**：`environment_pin` 块参与比较，换解释器必须拒绝，而不是产出一张
「看起来一样」的表。实测在 3.12 下三个数据集产物（CSV/MD）本身仍逐字节一致
（2D 描述符对小版本不敏感），**只有 pin 块不同**；真正对 rdkit 版本敏感的是 P0 的
ETKDG 几何层（3.12 缺 scipy 根本无法运行该层）。

## 分层口径

- **已冻结的 18 个 seed core**（`data/metadata/core_set.csv`）与 **40 个 broad pool**
  （`data/metadata/broad_pool.csv`）原样并入，id 不变，P0 数字按 mol_id + SMILES +
  xTB 版本校验后**复用账本 `outputs/week3/p0_{core_set,broad_pool}.csv`**，不重算。
- 新增候选 252 个（显式 187 + 同系物 65），id 从 `P001` 起。
- 去重按 InChIKey，对已注册 58 个分子与池内彼此都去重：声明 277 条 → 去重 25 条 →
  拒收 0 条 → 接受 252 条。

## 重新生成与校验

```powershell
$env:PYTHONPATH = 'E:\Claude Code\电解液溶剂-HB\.deps-wp2'
$python = 'C:\Users\Little Alety\AppData\Local\Programs\Python\Python310\python.exe'

# 生成
& $python scripts/build_wp2_pool.py
& $python scripts/run_wp2_pool_p0.py --jobs 4

# 只校验、不写入
& $python scripts/build_wp2_pool.py --check     # 4 个产物逐字节比对重建结果
& $python scripts/run_wp2_pool_p0.py --check    # 用账本 + 逐分子记录重建 P0 表并比对，不跑 xTB
& $python -m pytest tests/test_build_wp2_pool.py tests/test_run_wp2_pool_p0.py -q

# 复算报告里引用的每一个数（距离、覆盖 cell、成本）
& $python scripts/build_wp2_pool.py --stats
```

`build_wp2_pool.py --check` 会**排除** manifest 里的 `runtime_environment` 块再比对——
该块记录「在哪台机器、用哪个解释器构建」，不是「构建了什么」；其余内容（含每个产物的
sha256 与 `environment_pin`）都逐字节比较，输出行会显式标注这一排除。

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
- `build_wp2_pool.py --stats` 一条命令打印报告引用的全部数值（指纹设置、邻域规则、
  距离 min/median/max 与阈值计数、联合 cell、donor/柔性分布、成本）。**报告或汇报中
  出现的数字必须能由它复算**；`wp2_coverage_report.md` §10 记录了历史作废值及其来源。
- `tests/test_build_wp2_pool.py` 16 项断言：池规模 ≥300、InChIKey 唯一、家族/角色受控词表、
  氟化不是家族、core 在 60–100、18 seed 与 5 个冻结扩展全在 core、11 个家族全覆盖、
  预算降到 60 仍保 11 家族、产物与重建一致。
- `wp2_p0_pool.csv` 在"缓存命中"与"删除缓存强制重算"两种状态下字节一致
  （xTB 单线程固定，见 `src/electrolyte_ranking/xtb.py` 的确定性说明）；
  `--spot-check 5` 实测 max\|ΔP0\| = 0.0 eV。

## 权限（ACL）变更台账

本目录的产物之所以能落盘，依赖一次已登记的 Windows 文件权限修复（工作区子目录当时
对当前用户不可写，WRITE_OWNER 缺失导致 DSH 无法 provision 授权）。完整记录——改动路径、
原始 DACL、备份文件与 SHA256、回滚命令、生效时间、为什么需要——见：

```
../acl_change_ledger/ACL_CHANGE_LEDGER.md      （人类可读）
../acl_change_ledger/ACL_CHANGE_LEDGER.json    （机器可读）
```

> 规则：今后的任何 ACL 变更必须先在该台账登记，再执行。

## 计算范围声明

只做 **cheap 层**：RDKit 2D 描述符 + GFN2-xTB `--opt` 单构象 P0 proxy。
**没有 DFT**。P1/P2/C1 配对计算属 WP3/WP4，不在此目录。
