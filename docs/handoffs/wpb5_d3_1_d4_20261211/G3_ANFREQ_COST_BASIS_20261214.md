# WPB5 G3 复核：AnFreq 实测成本基（两次 pass）+ 成本效益重评

- 日期：2026-12-14
- 分支：`codex/wpb5-d6-d8-20261212`
- 新增脚本：`analysis/build_anfreq_cost_basis.py`、`analysis/build_wpb5_cost_reassessment.py`
- 新增测试：`tests/test_wpb5_cost_basis.py`（22 项）
- 未改动：`work/blind_replay*`、`wp5_v3/`、`production_cost_ledger.csv`（`ledger_untouched=true`）、D6/D7/D8 全部冻结产物

---

## 1. 结论先行

| 项 | D8 原记录 | 本次复核后 |
|---|---|---|
| G3 完整绝对成本分母 | `NOT_ASSESSABLE`（DEC 缺成本，全池分母不存在） | **`ASSESSABLE`**：48 个 label 全部实测，DEC 在内 |
| 全池（48 个 label）总成本 | 不存在 | **102.384138 core-h**（两次频率运行之和；上游 Opt 未计量，见 §2 错误三） |
| D7.4 抵消案例（5 个） | 2 个 `UNKNOWN`（DEC 未定价） | **5/5 `EXACT`** |
| 成本效益认证 | `NOT_CERTIFIED` | 仍 `NOT_CERTIFIED`，但理由已换（见下） |
| 认证阻塞点 | 缺数据 | **缺优势**：没有质量增益可供成本去"购买" |

关键点：把"算不出来"变成了"算出来了，而且没有优势"。这是认识状态的净提升，不是结论的反转——D7.2 的 `NO_DEMONSTRATED_ADVANTAGE` 没有被成本侧翻案。

---

## 2. 复核过程中发现并修正的三处错误（重要）

这三处都会让脚本**自称完整**却给出错误数字，属于"完整但错"的失败模式，故单独记录。

### 错误一：refill 数组下标被当成 cohort 5 态序号

`wpb5_anfreq_cost_refill_20261213` 是**扁平 15 任务**数组，元素号 0..14 对应
`manifest.tasks` 列表位置；cohort 是每分子 5 态，EC/LiM_plus 的 cohort 序号是 18，
不是 0。首版按 cohort 序号查 refill，会把价格配到别的态上。现已在脚本内固化
`REFILL_ORDER`（逐字取自 manifest），并断言它恰好覆盖"sacct 丢失的 accepted 腿集合"，
不等即 `SystemExit`。

### 错误二：accepted 的 `M` 槽不是 cohort 的 `M` 腿

cohort 每分子跑 5 条腿：`M`（def2-**TZVP**）+ `M_tzvpd` / `M_plus` / `LiM_plus` /
`LiM_2plus`（def2-**TZVPD**）。但 48 个 accepted 标签中的中性 `M` 槽，证据来自
**`M_tzvpd` 腿**：

```
production_ensemble_structures.csv (status=ready, member_role=primary)
  DMC slot=M  method=wB97X-D4 def2-TZVPD  log=.../hpc_runs/DMC_M_tzvpd/job.log
  ...
  TMP slot=LiM_plus                      log=work/wp2prod/TMP/LiM_plus/anfreq_rescue/job.log
```

即 48 个 accepted 标签**全部是 TZVPD**。首版用 `M`（TZVP）腿给 12 个中性态定价，
定价对象不在证据集里；48 个"完整"里有 12 个错，另有一次 refill 的 4 条腿
（PC/M、DME/M、DOL/M、GBL/M）也因此测错。改正分两步：先按 `log_path` 重新映射
（12 个中性态改用 `M_tzvpd` 腿），再补测原来该测的 4 条 `M_tzvpd` 腿（job `5110593`，
已全部 `ORCA TERMINATED NORMALLY`）。

### 错误三：只算了"证据 pass"，漏了第二次频率运行——成本少报一半

cohort manifest 里每条腿的 `geometry_source` 都指向
`work/wp2prod/<mol>/<state>/<mol>_<state>_opt.xyz`，而那是一次**同协议运行**的产物
（`! wB97X-D4 def2-TZVPD AnFreq SMD(acetonitrile) TightSCF SlowConv`）。首版只计了
cohort 那一次。补上后全池从 49.024 变成 **102.384 core-h**——**原先少报 52%**。

**但这两次运行的准确性质是"同一计算的重复"，不是"优化 + 频率"**（这一点后来才查清）：

```
几何来源（日志未保留，未计量）
        └─ geom.xyz ──Opt──► <mol>_<state>_opt.xyz
                                   ├─ wp2prod AnFreq（频率-only）  → 本地日志
                                   └─ cohort  AnFreq（频率-only）  → sacct，accepted 证据
```

依据：`AnFreq` 在 ORCA 6.1.1 里是**单点 + 解析 Hessian、不优化**；主集两条腿的日志
里 `FINAL SINGLE POINT ENERGY` 都只有 **1** 次、`GEOMETRY OPTIMIZATION` **0** 次；生产
记录自述"frequency Hessian from AnFreq … **no Opt**"。而
`work/wp2prod/DMC/M/DMC_M_trj.xyz` 有 6 帧、首帧 = `geom.xyz`、末帧 = `_opt.xyz`
（均 0.000000 Å），证明那次 Opt 确实发生过，**只是它的日志没保留**。

所以本基的构成必须这样读：

| 阶段 | 计量 | 值 |
|---|---|---|
| Opt（产出收敛几何） | **未计量**（日志缺失） | 未知，非零 |
| wp2prod AnFreq（频率-only，重复） | wall 推导 | 53.360 core-h |
| cohort AnFreq（频率-only，accepted） | sacct / 复测 | 49.024 core-h |

准备 pass 已逐腿与 manifest 的 `geometry_source` 对齐校验（48/48 `complete`，
0 `MISMATCH`）。**"全池 102.384 core-h" 因此不是生产总成本的完整值，而是"两次频率运行"
的值**；上游 Opt 缺失使真实总成本更高。这一点写在
`prep_pass.unmeasured_opt_stage` 里，不允许被读成"已经全部包含"。

> 记录性质：这三处均未进入任何对外数字前被修正；错误一/二那版从未提交，错误三那版
> 提交过一次（`d296f75`）随即被更正。此处如实记录以避免后人重犯。

---

## 3. 成本基：48/48 个 label，度量分列不混用

```
outputs/physics_completion/cost/anfreq_cost_basis.csv     48 行
outputs/physics_completion/cost/anfreq_cost_basis.json    汇总 + 校准 + 审计
```

### 3.1 证据 pass（accepted 证据的那次运行）

| 度量 | 行数 | 含义 |
|---|---|---|
| `sacct_TotalCPU` | 32 | 产出该 accepted 证据的那次集群运行的 slurm 记账 |
| `refill_sacct_TotalCPU` | 15 | 证据来自本地/救援运行，无记账；用**同一条腿**的集群复测记账 |
| `log_wallclock_x_nprocs` | 1 | 仅 `TMP/LiM_plus` 救援腿；ORCA `TOTAL RUN TIME × %pal nprocs`（wall 推导） |

accepted 证据来源本就混合：32 条 `hpc_runs`、15 条 `local_runs`、1 条
`wp2prod/TMP/LiM_plus/anfreq_rescue`。本地运行没有 slurm 记账，只有把同一腿在集群上
复测，才能让 **47/48** 行统一到同一个度量上。

### 3.2 wp2prod 那次频率运行（与 accepted 腿同一计算的重复）

| 项 | 值 |
|---|---|
| 腿数 | **48/48 `complete`**（0 `MISMATCH`，逐腿对齐 manifest `geometry_source`） |
| 度量 | `log_wallclock_x_nprocs`（全部本地运行，无记账） |
| 合计 | **53.360222 core-h** |

**上游链条（Opt 未计量；xTB 已记录但不摊入）**：`scripts/build_physics_completion_batch.py`
记录了几何流水线 `RDKit ETKDG+MMFF 嵌入 → xTB GFN2 Opt（气相）→ 准备 AnFreq → 证据
AnFreq`。xTB 那一步在同文件的 `PILOT_COST_JOBS` 里有逐态 wall 记录：48 态合计
**0.0033 core-h**，比单个 label 低两个数量级，故不摊入、但也不假装为零。同表里还有
一个 `orca_sp` 阶段（60 job，5.2882 core-h），它属于单点/IP pilot、**不在** Gibbs label
链条上，因此不计入 label 成本——这一点写在
`prep_pass.upstream_pipeline.not_attributed_stage`，避免被当成漏算。再往前的 SMILES
准备等无记录，既不计也不声称是零。

### 3.3 三项交叉校验（都通过）

1. **线程利用率**：32 条 TotalCPU 腿的 `TotalCPU / (wall × nprocs)` 均值 **0.9679**
   （0.8764–0.9880）。说明 `wall × nprocs` 系统性高估约 3%，wall 推导值是**上界**。
2. **本地 vs 集群**（11 条同腿双测）：比值 `HPC TotalCPU / 本地 wall×nprocs` 均值
   **0.8205**，范围 **0.6574–1.3576**。比值显著不为 1、离散度大于均值一半——这正是
   **不能**把两种度量静默混用的理由，也是"有集群记账就用集群记账"的依据。
3. **全池守恒**：task B 在 `n_T = n_pool = 12` 时恰好付完全部 48 个 label，其
   `mean_total_core_hours` = **102.384138**，与本基 label 合计**逐位相等**
   （测试 `test_full_pool_cost_equals_the_sum_of_the_48_measured_labels` 钉死）。

> 另有一组实测但**不入基**的数据：batch 1 按错误假设测了 `PC/M`、`DME/M`、`DOL/M`、
> `GBL/M` 四条 TZVP 腿（0.542 / 0.511 / 0.301 / 0.425 core-h）。它们定价的是不在
> accepted 标签集里的态，只出现在 `refill_legs_not_in_basis` 里，**不进入**任何每分子
> 合计——删掉实测数据才是浪费，混进合计才是错误。

### 3.4 每分子成本（core-h，= accepted 频率运行 + wp2prod 重复频率运行）

| 分子 | free 对 (A) | Li 对 (B) | 四态合计 |
|---|---|---|---|
| AN | 0.512 | 0.645 | **1.157** |
| DMSO | 1.608 | 1.903 | 3.511 |
| EC | 2.777 | 3.084 | 5.860 |
| DOL | 2.717 | 3.365 | 6.082 |
| DMC | 2.915 | 3.409 | 6.324 |
| GBL | 3.400 | 3.636 | 7.036 |
| EMC | 4.850 | 4.999 | 9.850 |
| DME | 4.901 | 5.220 | 10.121 |
| PC | 4.901 | 5.783 | 10.684 |
| SL | 5.868 | 6.921 | 12.789 |
| DEC | 6.505 | 7.110 | 13.616 |
| TMP | 7.349 | 8.004 | **15.354** |

12 分子 label 合计 **102.384138**；中位 **8.442981**，均值 **8.532011**，
范围 1.157–15.354（**13.3 倍**）。

### 3.5 DEC 的"补"其实不需要新算力

D8 的 G3 曾把这两个数当作 DEC 的成本障碍：

```
dec_M_plus_hpc_segment_core_hours   17.211738   ("HPC SEGMENT ONLY -- not a leg total")
dec_LiM_plus_hpc_segment_core_hours 17.452770
```

实测 AnFreq 协议下 DEC 对应腿是 **1.795278**（M_plus）与 **1.456111**（LiM_plus）
core-h，加上准备 pass 后为 **3.614** 与 **2.933**——仍比 17.x 低约 **5 倍**。那两个
17.x 来自被取代的 NumFreq 层（与 D3.1 对 `hpc_wall_sec` 的判定同源）。DEC 的 AnFreq
sacct 记录（元素 11–14）一直存活，所以"补 DEC"没有动用任何新算力，只是把口径换对。

---

## 4. G3 重评：分母有了，优势没有

```
.../wpb5_full12_20261211/cost_reassessment/cost_reassessment.json
```

对**已冻结回放**重新计价（不重跑、不改冻结产物），成本模型与 D7.4 的依赖身份一致：

- task A：查询分子 X 付 X 的 free 对 label 成本（`M` + `M_plus`，含两次 pass）
- task B：先一次性付全池 free 对作前置（**48.304059** core-h），再按查询分子付 Li 对

### 4.1 可识别性：5/5 EXACT

D7.4 里 2 个案例是 `UNKNOWN`（DEC 未定价）。在实测基上所有残差组件都有实测成本，
5 个案例**全部**转为 `EXACT_COST_DIFFERENCE`（`identifiability.all_exact=true`）。

### 4.2 配对成本差（model_v2 − knn_v1）

| 采集机制 | 聚焦带 n_T=5–9 的成本差 | 同期 ΔO₃ |
|---|---|---|
| random | **恒 0**（80 对/格，sd=0） | 恒 0 |
| diversity | **恒 0**（80 对/格，sd=0） | 恒 0 |
| A / uncertainty | **+1.585**（sd 2.33–5.11） | −0.051（最大 −0.037） |
| A / ranking_aware | +0.057（sd 1.93–2.61） | −0.058（最大 −0.033） |
| B / uncertainty | **−0.999**（sd 2.73–4.93） | −0.034（最大 +0.008） |
| B / ranking_aware | +0.605（sd 2.59–3.73） | −0.010（最大 +0.017） |

读法：

- **label-free 采集路径的成本差严格为 0**，与 D6 的行为学身份证明一致（模型无法影响
  查询集，自然无法影响查询成本）。
- 只有模型驱动采集时成本才可能不同，而 **sd 普遍是 |均值| 的 2–4 倍**，且符号在 task A
  （+1.59）与 task B（−1.00）之间**相反**——这是噪声，不是策略特性。
- 同时 **ΔO₃ 在聚焦带几乎每格都 ≤ 0**（task A 全负，均值 −0.05；task B 均值 −0.03，
  仅两格微正 +0.008/+0.017）。

即：没有"用成本换质量"或"用质量换成本"的一致交易。**无可认证的优势。**

### 4.3 一个值得记录的负结果：两条臂都是"价格盲"

单位 label 价格在池内跨度很大：

| | 最便宜 | 最贵 | 跨度 |
|---|---|---|---|
| free 对（A） | AN 0.512 | TMP 7.349 | **14.4×** |
| Li 对（B） | AN 0.645 | TMP 8.004 | 12.4× |

在同样 `n_T` 下"选便宜分子"本可以显著降本，但 `model_v2` 与 `knn_v1` **都不以价格为
采集目标**——观察到的成本差只是它们查询了不同分子带来的副作用。这解释了为什么成本差
是噪声量级，也指明了一个可能的后续实验（价格感知采集）；本次**未**授权、**未**运行。

---

## 5. 这次复核**不**主张什么

- 不主张 active learning 击败 random：D7.2 仍是 `model_v2_BETTER 3 / MIXED 20 /
  WORSE 9`，聚焦带 ΔO₃ 逐点为负。
- 不主张成本效益已认证：`full_certification = NOT_CERTIFIED`。分母存在不等于有收益。
- 不报"相对全池的节省百分比"：没有可比的整体分母，也没有优势。
- 不把 wall 推导行当作 TotalCPU：准备 pass 全部、以及 1 条证据腿，都单列
  `prep_core_hours` / `local_wall_core_hours`，不与 sacct 记账混用。
- 不声称链条已完全闭合：上游 xTB 那步（0.0033 core-h）记录但不摊入，`orca_sp` 阶段
  明确不属于 label 链条，SMILES 之前的准备无记录。哪些算了、哪些没算，都写在
  `prep_pass.upstream_pipeline` 里。
- 不改写 D6/D7/D8 任何冻结产物：本次只新增 `cost/` 与 `cost_reassessment/`。

---

## 6. 复现

```bash
python scripts/production/analysis/build_anfreq_cost_basis.py      # 48/48, missing=0
python scripts/production/analysis/build_wpb5_cost_reassessment.py # G3 重评
python -m pytest tests/test_wpb5_cost_basis.py -q                   # 22 passed
```

两个脚本确定性：输入只有工作区内的 sacct 导出、cohort manifest、本地 ORCA 日志
与冻结回放表；无网络、无时钟依赖。三份 sacct 导出已从被 gitignore 的 `work/` 复制到
**受版本控制**的 `outputs/physics_completion/cost/sacct_exports/`，干净检出即可重建：

```
outputs/physics_completion/cost/sacct_exports/
  _anfreq_sacct.csv   43 行  sha256 a1b6f095…31d82（原始 cohort，41 元素存活）
  _refill_sacct.csv   15 行  （batch 1，扁平 15 任务序）
  _mtzvpd_sacct.csv    4 行  （batch 2，4 条 M_tzvpd 腿）
```

---

## 7. 遗留

1. `TMP/LiM_plus` 的证据 pass 仍是 wall 推导（1.653072 core-h），没有同腿集群复测；
   这是 47/48 之外唯一一条。若要完全统一，需另行授权 1 条腿（约 1.6 core-h）。
2. 准备 pass 全部是 wall 推导，且已知本地机器在部分分子上比集群慢（比值低至 0.657），
   因此这 53.36 core-h 里有系统性**高估**成分；方向明确（偏高），未做修正——修正需要
   对每条腿单独复测，属额外算力。
3. 全量 `pytest` 里有 3 个 `wp3` 失败与 11 个 `test_run_wp2_pool_p0` 错误，原因都是
   **解释器未处于钉死的 WP2 环境**（`rdkit 2026.09.2 ≠ 2026.09.1`、
   `numpy 1.26.4 ≠ 2.2.6`，`require_pinned_environment` 主动 `SystemExit`）。与本轮改动
   无关，本轮范围内 68 项全绿。
4. 价格感知采集（4.3）未被授权、未运行；它只是本复核暴露出的下一个可做实验。
