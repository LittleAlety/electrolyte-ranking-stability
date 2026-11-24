# A03 成本审计 — 假设逐条登记

**目录：** `outputs/physics_completion_v2/a03_cost_audit/`
**基准提交：** `93a09e9ab3f941599f5babeb4d6ffbb57d381110`（`codex/coverage-v4-freeze-20261107`）
**性质：** 只读 + 离线分析 + 本地工程。未提交 HPC、未运行 ORCA/xTB、未修改冻结阈值或正式生产表。
**单位：** core-hours（CH）。**未知一律 `null`，从不填 0。**

本文件把这条流水线上每一个数字背后的假设逐行写清。凡是「假设」，都标 `[ASSUMPTION]`；凡是「实测」，都标 `[MEASURED]` 并给证据路径；凡是「无法确定」，标 `[UNKNOWN]`。

---

## A. 计量口径假设

| # | 假设 / 口径 | 类别 | 依据 | 若不成立会怎样 |
|---|---|---|---|---|
| A1 | **核数固定为 4**。所有生产腿、TEGDME 腿、扩展腿都按 `%pal nprocs 4` / sacct `AllocCPUS=4` 计 | `[MEASURED]` | 20/20 扩展 `job.out` 内 `nprocs 4`；TEGDME 8 条 `job.out` 同上；`TEGDME_PROBE_4368186_CLOSEOUT.md` §一 `AllocCPUS 4` | 若某作业实际多核，CH 会翻倍，整张表等比例失效 |
| A2 | **CH = cores × elapsed_sec / 3600** | `[MEASURED]` | 探针核收文档 §一逐字：「实耗（口径 `CH = AllocCPUS × ElapsedRaw / 3600`）」 | 换口径（如按 CPU-time）会让所有数不可比 |
| A3 | elapsed 取**实测**，不取计划墙钟 | `[MEASURED]` | 探针文档：「按实测 12.016667 CH 登记，不按计划值 12.0 截断」 | 用计划值会把 12.0167 写成 12.0，低估 |
| A4 | **失败作业的成本必须保留**，绝不因为没产出结果就删掉 | `[MEASURED]` | `RECOVERY_TIMEOUT_4217930.md`、`RECOVERY_TIMEOUT_4240716_CONCLUSION.md` 均把 TIMEOUT 的 CH 计入 | 删掉失败成本会把 TEGDME 从 431.08 洗成 335.08（−22.3%） |
| A5 | **共享作业只计一次**，不摊到单分子腿 | `[ASSUMPTION]` | WP1 方法审计 161 个单点（10.951 CH）服务 8 分子 × 4 态；摊到单分子会重复计费 8 次 | 摊派会让每分子成本虚增约 1.37 CH |
| A6 | 未知 = `null`，**不得填 0，也不得用 HPC 段冒充总计** | `[MEASURED]` | `cost_segments()` 明文 `do not substitute zero or HPC runtime` | 填 0 会让 DEC 看起来只要 55.85 CH；用 HPC 段顶替会把 17.21 伪装成腿总计 |
| A7 | 只有同一行内的 `wall_sec × cores / 3600 == core_hours` 才算自洽；容差 1e-5 | `[ASSUMPTION]` | 60 行实测 0 例外（见 `cost_audit.json → ledger_consistency`） | 容差放宽会掩盖舍入造假 |

## B. 数据来源假设

| # | 假设 | 类别 | 证据 |
|---|---|---|---|
| B1 | `production_ledger.csv` 的 `wall_sec` 是**本地段实测**墙钟（不是计划值） | `[MEASURED]` | 58 行 `wall_sec × 4/3600` 与 `core_hours` 逐行相等，0 例外 |
| B2 | `hpc_wall_sec` / `hpc_core_hours` 是 HPC 段实测（sacct） | `[MEASURED]` | 同一自洽规则 0 例外；`C04..C17` 的 `hpc_*` 与 `wall_sec` 逐位相同（同一作业的本地/HPC 双写） |
| B3 | TEGDME 逐作业 CH 用**已登记值**（`build_tegdme_matrix_rows.py` 的 `STATES` 表），`job.out` 只作复核 | `[MEASURED]` | 8/8 一致，最大偏差 0.003688 CH（见 `cost_audit.json → tegdme.job_level_cross_check`）。偏差来源：登记值用整数秒，`TOTAL RUN TIME` 带毫秒 |
| B4 | 扩展 20 位置用 `job.out` 的 `TOTAL RUN TIME` 派生（**B 级**，非已登记） | `[ASSUMPTION]` | 与已登记值在 15 条重叠腿上一致（≤0.3%，见 `cost_reconciliation.md` §4）。B 级值**不得**被引用为「已登记实际」 |
| B5 | `C03|M_plus` / `C03|LiM_plus` 的 HPC 段 17.211738 / 17.452770 CH 精确，**腿总计不可知** | `[MEASURED]` | 均满足 `hpc_wall_sec × 4/3600`；本地段被中断且无 elapsed |
| B6 | TEGDME 第 1 次 Opt 的 96.004444 CH = 4 × 86404 s，86404 s = 24 h 墙钟上限 + 4 s | `[ASSUMPTION]`（C 级） | 该作业 `job.out` 被截断、**无** `TOTAL RUN TIME`、**无** `CANCELLED` 行；原始 sacct 不在仓库。数值来自 `build_tegdme_matrix_rows.py` 注释「第 1 次 96.004444（TIMEOUT）」 |

## C. TEGDME 四条腿的口径（本轮最重要的一处纠正）

| # | 陈述 | 类别 |
|---|---|---|
| C1 | 四条 **AnFreq** 作业的 `job.inp` **确实都没有 Opt 关键字**（4/4 复核：`! wB97X-D4 def2-TZVPD AnFreq SMD(acetonitrile) TightSCF SlowConv`） | `[MEASURED]` |
| C2 | 但矩阵登记的 **431.08111 不是 AnFreq-only 的数**，它是「Opt + AnFreq（+ 1 次 TIMEOUT Opt）」的**合成值** | `[MEASURED]` |
| C3 | 拆分：Opt **290.247777** + AnFreq **44.828889** + 失败 Opt **96.004444** = **431.081110** | `[MEASURED]` |
| C4 | 因此「431.08 只是在别人给的几何上做一次频率点」这个说法**方向错了**：AnFreq 只占 10.4%，Opt 占 67.3%，失败占 22.3% | `[MEASURED]` |
| C5 | 431.08 仍然是**下界**，但原因是**单构象**（每态 1 个几何、无系综、无构象搜索），不是「只做了频率」 | `[MEASURED]` + `[ASSUMPTION]`（系综缺口由 A00-v2 冻结为 `A5=MISSING_EVIDENCE`） |
| C6 | 逐腿倍数必须**状态匹配**：M 对 `free_neutral_def2TZVPD`、M_plus 对 `free_cation`、LiM_plus/LiM_2plus 对 `li_complex` | `[ASSUMPTION]`（按态语义匹配，A13 未说明分母） |
| C7 | **7.61× 有 63% 来自失败摊销**：LiM_2plus 登记值 152.196 = 成功路径 56.191 + TIMEOUT 96.004；按成功路径只有 **2.81×** | `[MEASURED]` |
| C8 | 6.03× 是「四腿合计 ÷ 4 ÷ 三个 p90 的算术平均 17.875」，**分母混用类**，不得单独引用 | `[MEASURED]`（复算 = 6.0292） |

## D. 为什么旧 p90 **不能**用于扩展集（逐条否证）

旧 p90 = `cost_scenario_index.measured.per_class.p90`：`free_neutral_def2TZVPD` 15.212764（n=12）、`free_cation_def2TZVPD` 18.406222（n=11）、`li_complex_def2TZVPD` 20.005613（n=23）。

| # | 理由 | 证据 |
|---|---|---|
| D1 | **样本只来自 12 分子主集**（外加 12 条 `M_tzvpd`），一条 TEGDME、一条 FEC/VC/EA/MA/SN 都没有 | `cost_scenario_index.measured.per_class`；`COST_LEDGER.csv` 中 TEGDME 行为 `NOT_SUBMITTED / 0`（旧台账冻结时 TEGDME 尚未提交） |
| D2 | **主集的经验上界根本不覆盖 TEGDME 的体量**：主集 58 条已知腿最大 31.921889 CH，TEGDME 的成功路径**最小**一条 56.191111 CH —— 两个分布**不重叠** | `cost_distribution.csv` |
| D3 | 用 p90 算 TEGDME 会低估 **4.75–7.61 倍**（逐腿），用均值比会低估 6.03 倍 | `cost_audit.json → tegdme.per_state` |
| D4 | 反过来，用 p90 算其余五个扩展分子会**高估**：实测 20 条扩展腿中位 **3.982 CH**、p90 **6.594 CH**，而 p90 口径是 17.6 CH | `cost_distribution.csv → extension6_excl_TEGDME` |
| D5 | n=11 的「p90（最近秩）」实际是第 10 小的值，**在 11 个样本里第 10 名就是次大值** —— 它不是尾部统计量，是伪装的极值 | `cost_scenario_index` 的 n 与 p90 并列即可复核 |
| D6 | **A13 自己已经写明禁令**：`legacy p90 … describes the 12-molecule main set only. A06 cannot be budgeted from the legacy p90.` | `A13_refinement_verification.json → cost_audit.consequence` |
| D7 | 而「乐观 791 CH」用的正是这个 p90 的均值 18 CH/腿 ⇒ **情景与自己的禁令冲突** | `A_plan_v13_refinement.md:269` |

## E. A13 三个预算情景的输入假设（逐个拆开）

| 情景 | 原式（逐字） | 拆出的输入 | 输入性质 | 本审计判断 |
|---|---|---|---|---|
| 乐观 **791** | `~5×18×4 + 431 ≈ 791 CH` | (a) 其余 5 分子 **18 CH/腿**；(b) 4 态/分子；(c) TEGDME 取实测 431.08111；(d) **系综成员数 = 1** | (a) = 旧 p90 均值 17.875（被 D6 禁止）；(d) = 不补系综 | **自相矛盾**：既用被禁的 p90，又把 A06 的标的不算进预算。它实际是「5 分子各重算一遍单构象」的钱，不是「补齐系综」的钱 |
| 中性 **4,100** | `~24×4×0.4×107 ≈ 4,100 CH`（复算 4,138.379） | (a) 24 位置；(b) **4 成员/位置**；(c) **0.4 折算系数**；(d) 单价 = TEGDME 均值 107.770278 | (b) 与 A06 正文「每位置需 2–3 个候选」矛盾；(c) **无任何来源** | 只能当量级。按 A06 自述的 2/3 成员重算为 2,069 / 3,104 CH（`SA1`/`SA2`） |
| 保守 **10,300** | `~10,300 CH`（复算 10,345.947 = 24×4×107.770278） | (a) 24 位置；(b) 4 成员；(c) **扩展全部按 TEGDME 量级** | (c) 被 20 条实测扩展腿否证：最大 16.595 CH，TEGDME 均值 107.77 的 15% | 作为**上界**可用；作为「预期」高估约 5 倍（见 `S4_A03_rebased_N3`） |
| 三者共同的缺口 | — | 都没有包含：失败/重试（实测占比 **19.5–22.3%**）、方法审计共享成本（10.951 CH 实测）、2 条 `unknown` 的 DEC 腿、主集未枚举的恢复尝试、内存与排队 | — | 前四项相对 791–10,346 的量级都 <2%，但**失败份额不是**（22% 会改变结论） |

**E-last（必须写死）：791 / 4,100 / 10,300 三个数只是规划情景，不是已批准预算，不是实际成本，也不是任何人的承诺。本审计不提升、不延长、不冻结任何额度。**

## F. A03「重基」情景的假设（`S4_A03_rebased_N*`）

| # | 假设 | 类别 | 说明 |
|---|---|---|---|
| F1 | 每位置单价用**本审计实测**的扩展集单价：TEGDME 四态合计 431.081（含失败）＋ 其余五分子 20 条腿合计 99.387 | `[MEASURED]` + B 级（4 条腿是 `job.out` 派生） | 单价不再猜；未知量只剩成员数 |
| F2 | 系综成员数 N ∈ {2,3,4} | `[ASSUMPTION]` | 取自 A06 正文的 2–3，另给 4 作对照 |
| F3 | 同一分子第 N 个构象 ≈ 第 1 个构象的成本（**线性外推**） | `[ASSUMPTION]` | 没有实测依据；构象相似度高时是真线性，差异大时会低估 |
| F4 | TEGDME 的 4 态仍按 431.081 计（含它自己的 96.004 TIMEOUT） | `[MEASURED]` | 若新一批不再 TIMEOUT，可下调 22% |
| F5 | 不加并行加速假设（保持 4 核） | `[MEASURED]` | 探针文档：「核数：**不提高**」 |
| F6 | 结果值：N=2 → **1,060.937**；N=3 → **1,591.405**；N=4 → **2,121.874** CH | 估算 | 加实测失败率后：N=3 → 1,901–1,946 CH |

## G. 明确**拒绝**的假设（以及为什么）

| # | 拒绝的写法 | 理由 |
|---|---|---|
| G1 | 用 **6.03×** 单值代表 TEGDME 的倍数 | 分母混用三个 p90；逐腿为 4.75/5.85/5.12/7.61，两套数不能互换 |
| G2 | 把 **557.184769 CH** 当作「项目总成本」 | 它只是 60 条**成功**生产腿；另有 120.033 失败成本、34.665 HPC 段、10.951 共享、3.393 探针、以及主集**未枚举**的历史尝试 |
| G3 | 把 `remaining_cost_scenarios.csv` 的 `low=mid=high=0.0` 读成「成本为零」 | 那是「已登记待补腿 = 0」的计划表达，`cost_scenario_acceptance.csv` 第 4 条已写 `pending=0`；**零行 ≠ 零成本** |
| G4 | 把 `C03|M_plus` 的 17.211738 CH 当腿成本 | 只是 HPC 段；本地段被中断 ⇒ 腿总计不可知 |
| G5 | 用内存维度加权成本 | `pilot_cost_ledger.csv` 实测 `memory_MISSING=109`；A03 台账同样无逐作业 `ReqMem`。内存只能定性（实测峰值 132 MB vs 申请 22500 MB，超配 170 倍） |
| G6 | 把 A13 的 **486.566663** 当主集总成本 | A13 的 per-molecule 表用 `M_tzvpd` 替代了 `M(TZVP)`；12 条 TZVP 中性腿 **70.618106 CH** 不在那张表里 |

---

## 六种 `cost_class` 的定义与落表情况

| `cost_class` | 定义 | 本台账条数 |
|---|---|---|
| `actual` | 实测且正常终止的单段成本 | 86 |
| `failed` | 未正常终止（TIMEOUT）但真实消耗了机时；**必须保留** | 3（TEGDME ×1、EA ×2） |
| `retry` | 在前一次失败/中断之后重新提交的那一段 | 5（TEGDME LiM_2plus Opt 续算 1 + EA 链 4） |
| `shared` | 服务多个位置、只计一次的联合作业 | 1（WP1 161 单点 10.951 CH） |
| `estimated` | 由假设推出的规划值，**永不进 actual 汇总** | 1（靶向复核 1.420008 CH） |
| `hypothetical` | 无任何依据的假设值 | 0 —— 本轮没有任何数需要落到这一档；791/4,100/10,300 属**规划情景**，登记在 `budget_scenarios.csv`，不冒充台账行 |
| `unknown` | 无法确定 | 2（`C03|M_plus`、`C03|LiM_plus`，`core_hours` 留空） |

`total_rollup` 列决定一个数能不能被加：`leg_total` 才是腿总计，`failed_extra` 单列，`partial_not_summed` 永不加，`not_a_leg` 不是腿。
