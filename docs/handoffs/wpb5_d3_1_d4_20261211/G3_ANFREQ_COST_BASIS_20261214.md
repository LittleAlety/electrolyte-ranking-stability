# WPB5 G3 复核：AnFreq 48 态实测成本基 + 成本效益重评

- 日期：2026-12-14
- 分支：`codex/wpb5-d6-d8-20261212`
- 新增脚本：`analysis/build_anfreq_cost_basis.py`、`analysis/build_wpb5_cost_reassessment.py`
- 新增测试：`tests/test_wpb5_cost_basis.py`（16 项）
- 未改动：`work/blind_replay*`、`wp5_v3/`、`production_cost_ledger.csv`（`ledger_untouched=true`）、D6/D7/D8 全部冻结产物

---

## 1. 结论先行

| 项 | D8 原记录 | 本次复核后 |
|---|---|---|
| G3 完整绝对成本分母 | `NOT_ASSESSABLE`（DEC 缺成本，全池分母不存在） | **`ASSESSABLE`**：48/48 腿实测，DEC 在内 |
| 全池（48 个 label）总成本 | 不存在 | **49.023916 core-h**（实测，非估算） |
| D7.4 抵消案例（5 个） | 2 个 `UNKNOWN`（DEC 未定价） | **5/5 `EXACT`** |
| 成本效益认证 | `NOT_CERTIFIED` | 仍 `NOT_CERTIFIED`，但理由已换（见下） |
| 认证阻塞点 | 缺数据 | **缺优势**：没有质量增益可供成本去"购买" |

关键点：把"算不出来"变成了"算出来了，而且没有优势"。这是认识状态的净提升，而不是结论的反转——D7.2 的 `NO_DEMONSTRATED_ADVANTAGE` 没有被成本侧翻案。

---

## 2. 复核过程中发现并修正的两个映射错误（重要）

这两处错误都会让脚本**自称 48/48 完整**却定价了错误的态，属于"完整但错"的失败模式，故单独记录。

### 错误一：refill 数组下标被当成 cohort 5 态序号

`wpb5_anfreq_cost_refill_20261213` 是一个**扁平 15 任务**数组，元素号 0..14 对应
`manifest.tasks` 的列表位置；而 cohort 是每分子 5 态（含 `M_tzvpd`），EC/LiM_plus 的
cohort 序号是 18，不是 0。首版按 cohort 序号去查 refill，会把 EC/LiM_plus 的价格配到
别的态上。现已在脚本内固化 `REFILL_ORDER`（逐字取自 manifest），并断言它恰好等于
"sacct 丢失的 accepted 态集合"，不等即 `SystemExit`。回归测试
`test_refill_order_maps_array_indices_not_cohort_ordinals` 钉死该差异。

### 错误二：accepted 的 `M` 槽不是 cohort 的 `M` 腿

这是更实质的一处。cohort 每分子跑 5 条腿：`M`（def2-**TZVP**）+
`M_tzvpd` / `M_plus` / `LiM_plus` / `LiM_2plus`（def2-**TZVPD**）。但 48 个 accepted
标签里的中性 `M` 槽，其证据来自 **`M_tzvpd` 腿**：

```
production_ensemble_structures.csv (status=ready, member_role=primary)
  DMC slot=M  method=wB97X-D4 def2-TZVPD  log=.../hpc_runs/DMC_M_tzvpd/job.log
  ...
  TMP slot=LiM_plus                      log=work/wp2prod/TMP/LiM_plus/anfreq_rescue/job.log
```

即 48 个 accepted 标签**全部是 TZVPD**。首版用 `M`（TZVP）腿给 12 个中性态定价，
定的是不在证据集里的态；48 个"完整"里有 12 个错，另有一次 refill 的 4 条腿
（PC/M、DME/M、DOL/M、GBL/M）也因此测错了对象。改正分两步：先按 `log_path` 重新
映射（12 个中性态改用 `M_tzvpd` 腿），再补测原来该测的 4 条 `M_tzvpd` 腿
（job `5110593`，已全部 `ORCA TERMINATED NORMALLY`）。

现版本改为**逐行从该 accepted 行自己的 `log_path` 解析**腿身份，并断言覆盖恰好
12 分子 × 4 槽、槽名 ∈ {M, M_plus, LiM_plus, LiM_2plus}；测试
`test_basis_prices_the_leg_the_evidence_came_from` 与
`test_no_accepted_row_is_priced_by_the_tzpv_m_leg` 钉死。

> 记录性质：首版从未提交、从未进入任何报告数字，此处如实记录以避免后人重犯。

---

## 3. 成本基：48/48，且**度量不混用**

```
outputs/physics_completion/cost/anfreq_cost_basis.csv     48 行
outputs/physics_completion/cost/anfreq_cost_basis.json    汇总 + 校准
```

| 度量 | 行数 | 含义 |
|---|---|---|
| `sacct_TotalCPU` | 32 | 产出该 accepted 证据的那次集群运行的 slurm 记账 |
| `refill_sacct_TotalCPU` | 15 | accepted 证据来自本地运行或救援运行；用**同一条腿**的协议同构集群复测记账 |
| `log_wallclock_x_nprocs` | 1 | 无任何集群记账（仅 `TMP/LiM_plus` 救援腿）；ORCA `TOTAL RUN TIME × %pal nprocs`（wall 推导，单列不与 TotalCPU 混用） |

accepted 证据的来源本就混合：32 条 `hpc_runs`、15 条 `local_runs`、1 条
`wp2prod/TMP/LiM_plus/anfreq_rescue`。本地运行没有 slurm 记账，所以只有把同一腿在
集群上复测，才能让 **47/48** 行统一到**同一个度量**上。

### 3.1 三项交叉校验（都通过了）

1. **线程利用率**：32 条 TotalCPU 腿的 `TotalCPU / (wall × nprocs)` 均值 **0.9679**
   （0.8764–0.9880）。说明 `wall × nprocs` 系统性地**高估**约 3%，因此那 1 个 wall
   推导值是**上界**，不会低估成本。
2. **本地 vs 集群**（11 条同腿双测）：比值 `HPC TotalCPU / 本地 wall×nprocs` 均值
   **0.8205**，范围 **0.6574–1.3576**。比值显著不为 1，且离散度大于均值的一半——
   这正是**不能**把两种度量静默混用的理由，也是本版选择"有集群记账就用集群记账"的
   依据。本地 wall 受当时机器负载污染（同批本地跑可能并行）。
3. **全池守恒**：task B 在 `n_T = n_pool = 12` 时恰好付完全部 48 条腿，其
   `mean_total_core_hours` = **49.023916**，与本基 12 个分子四态之和**逐位相等**。
   测试 `test_full_pool_cost_equals_the_sum_of_the_48_measured_legs` 钉死。

> 另有一组实测但**不入基**的数据：batch 1 按错误假设测了 `PC/M`、`DME/M`、`DOL/M`、
> `GBL/M` 四条 TZVP 腿（0.542 / 0.511 / 0.301 / 0.425 core-h）。它们定价的是不在
> accepted 标签集里的态，因此只出现在 `refill_legs_not_in_basis` 里，**不进入**任何
> 每分子合计——删掉实测数据才是浪费，混进合计才是错误。

### 3.2 每分子四态实测成本（core-h）

| 分子 | 四态合计 | 分子 | 四态合计 |
|---|---|---|---|
| AN | 0.548 | DMC | 3.123 |
| DMSO | 1.721 | GBL | 3.403 |
| DOL | 2.589 | PC | 4.456 |
| EC | 2.864 | DME | 4.701 |
| EMC | 4.882 | SL | 6.344 |
| DEC | 6.762 | TMP | 7.633 |

12 分子合计 **49.023916 core-h**；中位 **3.929367**，均值 **4.085326**，
范围 0.548–7.633（**13.9 倍**）。

### 3.3 DEC 的"补"其实不需要新算力

D8 的 G3 引用了两个数当作 DEC 的成本障碍：

```
dec_M_plus_hpc_segment_core_hours   17.211738   ("HPC SEGMENT ONLY -- not a leg total")
dec_LiM_plus_hpc_segment_core_hours 17.452770
```

实测 AnFreq 协议下 DEC 的对应腿是 **1.795278**（M_plus）与 **1.456111**（LiM_plus）
core-h——差约 **10 倍**。那两个 17.x 来自被取代的 NumFreq 层（与 D3.1 对
`hpc_wall_sec` 的判定同源），**不是** accepted 协议下的腿成本。DEC 的 AnFreq sacct
记录（元素 11–14）一直存活，所以"补 DEC"没有动用任何新算力，只是把口径换对。

---

## 4. G3 重评：分母有了，优势没有

```
.../wpb5_full12_20261211/cost_reassessment/cost_reassessment.json
```

对**已冻结回放**重新计价（不重跑、不改冻结产物），成本模型与 D7.4 的依赖身份一致：

- task A：查询分子 X 付 X 的 free 对（`M` + `M_plus`）
- task B：先一次性付全池 free 对作前置（**23.066644** core-h），再按查询分子付 Li 对

### 4.1 可识别性：5/5 EXACT

D7.4 里 2 个案例是 `UNKNOWN`（DEC 未定价）。在实测基上，所有残差组件的系数都有实测
成本，5 个案例**全部**转为 `EXACT_COST_DIFFERENCE`（`identifiability.all_exact=true`）。

### 4.2 配对成本差（model_v2 − knn_v1）

| 采集机制 | 聚焦带 n_T=5–9 的成本差 | 同期 ΔO₃ |
|---|---|---|
| random | **恒 0**（80 对/格，sd=0） | 恒 0 |
| diversity | **恒 0**（80 对/格，sd=0） | 恒 0 |
| A / uncertainty | **+0.707**（sd 1.13–2.53） | −0.051（最大 −0.037） |
| A / ranking_aware | −0.024（sd 0.95–1.32） | −0.058（最大 −0.033） |
| B / uncertainty | **−0.586**（sd 1.34–2.46） | −0.034（最大 +0.008） |
| B / ranking_aware | +0.266（sd 1.28–1.83） | −0.010（最大 +0.017） |

读法：
- **label-free 采集路径的成本差严格为 0**，与 D6 的行为学身份证明一致（模型无法影响
  查询集，自然也无法影响查询成本）。
- 只有模型驱动采集时成本才可能不同，而 **sd 普遍大于 |均值|**，且符号在 task A
  （+0.71）与 task B（−0.59）之间**相反**——这是噪声，不是策略特性。
- 同时 **ΔO₃ 在聚焦带几乎每个格子都 ≤ 0**（task A 全负，均值 −0.05；task B 均值
  −0.03，仅两格微正 +0.008/+0.017，远小于 A 的负偏）。

即：没有"用成本换质量"或"用质量换成本"的一致交易。**无可认证的优势。**

### 4.3 一个值得记录的负结果：两条臂都是"价格盲"

单位 label 价格在池内跨度很大：

| | 最便宜 | 最贵 | 跨度 |
|---|---|---|---|
| free 对（A） | AN 0.241 | TMP 3.646 | **15.1×** |
| Li 对（B） | AN 0.307 | TMP 3.987 | 13.0× |

也就是说，在同样的 `n_T` 下"选便宜分子"本可以显著降本，但 `model_v2` 与 `knn_v1`
**都不以价格为采集目标**——观察到的成本差只是它们查询了不同分子带来的副作用。
这解释了为什么成本差是噪声量级，也指明了一个可能的后续实验（价格感知采集）；
本次**未**授权、**未**运行。

---

## 5. 这次复核**不**主张什么

- 不主张 active learning 击败 random：D7.2 仍是 `model_v2_BETTER 3 / MIXED 20 /
  WORSE 9`，聚焦带 ΔO₃ 逐点为负。
- 不主张成本效益已认证：`full_certification = NOT_CERTIFIED`。分母存在不等于有收益。
- 不报"相对全池的节省百分比"：没有可比的整体分母，也没有优势。
- 不把 5 条 wall 推导行当作 TotalCPU：它们单列 `local_wall_core_hours`，且利用率证据
  表明其偏高约 3%（再加本地负载）。
- 不改写 D6/D7/D8 任何冻结产物：本次只新增 `cost/` 与 `cost_reassessment/`。

---

## 6. 复现

```bash
python scripts/production/analysis/build_anfreq_cost_basis.py      # 48/48, missing=0
python scripts/production/analysis/build_wpb5_cost_reassessment.py # G3 重评
python -m pytest tests/test_wpb5_cost_basis.py -q                   # 16 passed
```

两个脚本都是确定性的：输入只有工作区内的 sacct 导出、cohort manifest、本地 ORCA 日志
与冻结回放表；无网络、无时钟依赖。三份 sacct 导出已从被 gitignore 的 `work/` 复制到
**受版本控制**的 `outputs/physics_completion/cost/sacct_exports/`，因此干净检出即可重建：

```
outputs/physics_completion/cost/sacct_exports/
  _anfreq_sacct.csv   43 行  sha256 a1b6f095…31d82（原始 cohort，41 元素存活）
  _refill_sacct.csv   15 行  （batch 1，扁平 15 任务序）
  _mtzvpd_sacct.csv    4 行  （batch 2，4 条 M_tzvpd 腿）
```

---

## 7. 遗留

1. `TMP/LiM_plus` 的 accepted 证据来自 `wp2prod` 救援运行，**仍**是 wall 推导
   （1.653072 core-h），没有同腿集群复测；这是 47/48 之外的唯一一条。若要把度量
   完全统一，需另行授权 1 条腿（约 1.6 core-h）。
2. 全量 `pytest` 里有 3 个 `wp3` 失败与 11 个 `test_run_wp2_pool_p0` 错误，原因都是
   **解释器未处于钉死的 WP2 环境**（`rdkit 2026.09.2 ≠ 2026.09.1`、
   `numpy 1.26.4 ≠ 2.2.6`，`require_pinned_environment` 主动 `SystemExit`）。与本轮改动
   无关，本轮范围内 62 项全绿。
3. 价格感知采集（4.3 指出的空档）未被授权、未运行；它只是本复核暴露出的下一个可做
   实验，不是本轮的结论。
