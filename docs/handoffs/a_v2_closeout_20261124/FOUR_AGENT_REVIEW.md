# FOUR_AGENT_REVIEW — 四子智能体独立审查合并报告

**日期：** 2026-11-24
**基准：** `93a09e9` / `codex/coverage-v4-freeze-20261107`
**性质：** 四个**独立**子智能体并行审查，各自完整读取仓库、各自写出报告，总控只做合并与交叉标记。

> 本文件**不替代**四份独立报告。任何单条裁决以对应 `review_Rn.md` 为准。
> `AI_REVIEW_UNANIMOUS_4_OF_4` 仅表示四方一致的**机器**审查结论，**不是人工签名**。
> 涉及新计算、预算、协议变更与不可逆操作，仍须真实用户授权。

---

## 0. 四份报告与裁决分布

| 审查员 | 文件 | 主张数 | PASS | PASS_WITH_LIMITATION | HOLD | FAIL | BLOCKED |
|---|---|---:|---:|---:|---:|---:|---:|
| **R1 化学与分子身份** | `review_R1.md` | 147 + 27 | 54 | 46 | 11 | 9 | 27 |
| **R2 来源与证据** | `review_R2.md` | 30 | 10 | 7 | 3 | **10** | — |
| **R3 计算与协议** | `review_R3.md` | 34 | 10 | 9 | 11 | 4 | — |
| **R4 统计与决策** | `review_R4.md` | 17 | 4 | 5 | 3 | 5 | — |

**四个总体裁决：**

| 审查员 | 总体裁决 | 一句话 |
|---|---|---|
| R1 | **HOLD** | 化学层 72/72 通过；**记录层**有 3 处必须先修 |
| R2 | **FAIL（10 条）** | 哈希没问题，**保存**有问题：72 个源文件 0 个在版本控制内 |
| R3 | **4 项实质缺陷** | 方法冻结、Opt 收敛、频率缺口、搜索覆盖各有硬伤 |
| R4 | **核心判定 PASS，执行 FAIL** | 裁定质量高，**引用纪律不合格** |

---

## 1. 🔴 四方交叉确认的发现（置信度最高）

### F1. `EA|LiM_plus` 的"缺频率"是**指针错误**，扩展频率实际是 **24/24** 而非 23/24

- **R2**：canonical source 指向 opt-only 腿 4359476，频率在 `EA_LiM_plus/job.out`（job **4363501**）
- **R3**：job 4363501 为 AnFreq，**45 = 3N、0 负频、6 零模、G = −315.00882351 与注册表逐位相同**
- **R1**：`EA|LiM_2plus` 的声明源不含其 G（证据源错位）

**⇒ 三方可独立复现。修指针后 23→24，是加强而非放宽。**
**但注意 R1 说的是 `EA|LiM_2plus`、R2/R3 说的是 `EA|LiM_plus`** —— 两个位置名字不同，**A05 必须分别核实**，不能合并处理。

### F2. 扩展集两份正式表互相矛盾

| 来源 | 声称 |
|---|---|
| `production_ensemble_labels_extension_v1.csv`（2026-11-17） | **4 行全 accepted**，且 3 行 `sampling_limited` 却 accepted |
| A13（2026-11-22，更新） | **0/24 accepted / 24/24 missing** |

**R3 判定 FAIL ×2**：前者违反冻结裁定 `sampling_limited ⇒ limited`；后者与前者冲突。
**R1 也单列这一处为跨文档冲突。**

**⇒ 裁决前「0/24」与「4/24」都不得写入任何报告。**

### F3. 裁定与执行之间的断裂（R4 的主结论，R2 同向）

| 已裁定为无效的东西 | 仍在使用 |
|---|---|
| `2.906 < 3.851` 不可比（A13 `INCOMPARABLE_OPERANDS`） | `FINAL_VERDICT.json` 的 T1 头条裁决的**唯一理由** |
| `f_robust_inv = 0` 是定义性零，不是观测 | **4 处**无 T6a 注记（含本周期正式 `outputs/week40/wp3_pair_evidence.json`） |
| 冻结表是 45/2/1 | `docs/physics_completion_final_report.md` L27/L31/L51 仍写 **34/14/0** |

**R4 原话：** 「这不是统计错误，是**裁定与引用之间的断裂**。」

### F4. 文档数字残留三个代际

**R2 + R4 独立同结论**：

| 文件 | 实测 |
|---|---|
| `计划.md:5`（**HEAD 提交 `93a09e9` 新写入**） | 「45 accepted／3 limited」← **错数，且是本次提交引入的** |
| `README.md:16` | `provisional 0·limited 3`（应 1·2）；`--check` 报 MISMATCH（9989 vs 10012） |
| `docs/PROJECT_GUIDE.md:33` | 仍 44/0/4，且把已放行的 `DOL\|LiM_2plus` 列为未 accepted |
| `docs/physics_completion_final_report.md` | 34/14/0，且被 `FINAL_CONCLUSIONS.md` 指为该批次权威入口 |
| `FINAL_CONCLUSIONS.md` | 不含 accepted 统计、`--check` 逐字节 OK |
| `strict_recovery_v1_report.md` / `plan_compliance.md` | **未过期** |

---

## 2. 🔴 R3 独有但最重的发现（单方，需用户裁决）

### R3-1. `opt_converged` 是**空值转真值**

- `production_qc.csv` **60/60 全 `true`**
- 但 60 条规范日志**全是 AnFreq-only，无一条含 Opt 段或收敛标记**
- 归档清单自记 `opt_converged=""`（60/62 空），**唯一为 `true` 的 2 条恰是被淘汰的 `_saddle_attempt1`**
- 源头：`import_hpc_numfreq.py:232` 写死常量；`emit_wp2.py:286` 的验收门**正是靠它通过**

**⇒ 这是"技术完成被当作科学验收"的教科书案例。**

### R3-2. 冻结的 VeryTightOpt 阈值**从未在生产位置执行**

- 58 条几何生产者日志**全部 `TightOpt`**
- **58/58 至少违反 1 项冻结阈值**：ΔE 53/58、RMSg 49/58、MAXg 37/58、RMSd 53/58、MAXd 55/58
- 样本：`DEC|M_plus` ΔE = 4.392e-7 vs 限 2e-7
- **而 strict recovery 因 ΔE = 3.13e-7 / 2.63e-7 / 4.344e-7 判了 5 条腿失败**

**⇒ 同一把尺子两套用法。这是"阈值执行不对称"，不是放宽。**

**R3 请求裁决：46/48 属 TightOpt，但 `a4_identity_protocol` 却全写 `PROTOCOL_CLEAN`。**

### R3-3. `DEC|M` 与 `DEC|M_tzvpd` 的几何是 **xTB 极小点**

- `geometry_start = work/pilot12/C03/xtb_M/xtbopt.xyz`（xTB 6.7.1pre，gnorm 8.85e-4）
- 目录内**无任何 DFT Opt 日志**
- 该几何进入 `production_redox` ⇒ **DEC 的 `eox_adiabatic_ev = 7.375665` 不是 DFT 绝热值**，`note` 里的「adiabatic」对 DEC 不成立

### R3-4. `n_registered` 不含 primary

- `n_unique > n_registered` 普遍存在
- **3 个位置 `n_registered=0` 却被判 `accepted/complete`**：`C08|LiM_plus`、`C16|LiM_2plus`、`C02|LiM_2plus`
- ⇒ 这些「系综」实为**单构象点估计**
- 建议：改名 `n_extra_registered`，新增 `n_pool_members`

---

## 3. 🔴 R2 独有但最重的发现

### R2-1. **72 个源文件，0 个受版本控制**

| 根 | 位置数 | 状态 |
|---|---:|---|
| `repo_root` | 59 | 在 `.gitignore:76 work/*` 下，**不入库** |
| `parent_root` | 13 | 父目录 `电解液溶剂-HB/` **根本不是 git 仓库** |

- 合计仅 **48.1 MB** → **不入库是策略选择，不是容量限制**
- R2 判定为**本项目最高风险**

**⇒ 与本会话先前独立发现的"注册表唯一源文件未跟踪"是同一缺陷的两个视角，互为佐证。**

### R2-2. A00-v1.3 的引用锚点**已实质失效**

- `work/evidence18_strict_closure_20261116_codex/` 有 **18 个文件在 2026-11-24 07:42（冻结之后）被重写**
- 含 `FINAL_VERDICT.json`（`56e42784`→`14dc460e`）、`README.md`（`795d9422`→`97419bc7`）
- ⇒ 主张矩阵 **6/26 哈希 pin 失效**（C10/C11/C12/C14/C15/C16），**A00-12 的 PASS 现已不成立**
- 该代际原始字节：**BLOCKED / 不可恢复**（`work/` 无 VCS、无备份）

**好消息：** 72 位置锚点 `EVIDENCE_MATRIX_18x4.csv` 自 11-22 起未被改；科学内核（45/2/1、72/72、27 缺口、7 HOLD、三项不可比）**逐条仍成立**。
**⇒ A00-v2 只需重取清单与锚点，不需要重做物理判断。**

### R2-3. `c21003f5` 不能当"未变更"的证据（**纠正总控自己的错误**）

- `06fca61` 与 `3a8f092` 上是 **`c454fb7b`（45/3/0）**
- HEAD `93a09e9` 把 `C04|LiM_2plus` 从 `sampling_limited/limited/n_reg=2` 改成 `in_progress/provisional/n_reg=4`
- **提交信息未提此事**
- 改写本身**有证据**（两条 EC 真腿 3853042/3885000 + AUTHORIZATION + 三表新增行），但**披露不足**

**⇒ 我在 `INITIAL_AUDIT` §3/§16 用"现值 = 现值"证明"保持冻结"是循环论证，必须纠正。**

### R2-4. 两处对总控的更正

- **「双证据根」不是 A13 首次发现**：2026-11-14 入库的 `EVIDENCE72_RECONCILED` workbook 已有 **68/72** 父目录引用；A13 是**显式化**而非纠错
- **A00 的 C26 前提已失效**：实测 53 个幻影删除（已修复、文件全在）+ 1 个真删除（现为 `R100` 重命名）

---

## 4. 🔴 R4 独有但最重的发现

### R4-1. `2.906 vs 3.851` 的不可比性**比 A13 写的更严重**

- `2.905816` = L2 系综 **12 分子** EC−PC（第 3/第 4 席）
- `3.851481` = **8 分子**方法审计 cohort 的 S2→S4 绝热位移，**最大对是 EC–DME**，**该对自身间距 37.916，比值仅 0.102**
- **关键：PC(C05) 从未进入方法审计 cohort**（8 分子 = C01,C02,C04,C08,C13,C14,C16,C17）
  ⇒ **EC–PC 那一行根本不存在 ⇒ 第三席的泛函轴位移不可估计，既不能证实也不能证伪**
- 正确算子：同层 28 对中 **0 对翻转**，|shift|/|gap| 中位 0.090 / 最大 **0.487**，0 对消耗自身间距 >50%
- **补 PC 进方法审计 = 新量化计算 = 未授权**

### R4-2. S2 bootstrap：来源聚类**不可估计**

- S2 的 10/10 是分子计数（effect_L2 9.1174–26.1058），i.i.d. 下 p = 2⁻¹⁰ = 9.77e-4
- **但来源数 = 1**（同一泛函/基组/溶剂/代码/几何协议）⇒ **source-clustered SE = NOT_ESTIMABLE**
- 层轴离散（max 6.0062、median 1.8442）**大于**分子 bootstrap SE（1.8023）⇒ 用分子区间报 S2 **会低估不确定度**
- 未发现任何报告把分子 bootstrap 明确写成"来源独立"（**风险是潜在的**）
- `acq_bootstrap_replicates = 8` 不足以支撑 2.5/97.5 分位

### R4-3. WP5：数据层干净，**命名层有实质泄漏**

- `wp5_full_target_pool_evaluated` 实测 **`false`**（逐字理由 `n_pool=11 is not the full 12-molecule cohort`）
- 数据层：`is_control_directory: true`、`knn_v1`、**32/32 `acquisition_uses_executed_model=false`**、4 模型共用同一查询序列 mismatching=0
- **但**：`wp5_formal_ab_source_consumed` = **satisfied**、实测列 `formal_rows=32` —— 它消费的正是**自声明为 control 的目录**
- `wp5_two_consecutive_points` 也写 `formal_reached=19 of 32 formal rows`
- 统计陷阱：按平均列读 `mean_O_3≥2/3 & mean_R_3≤0.10` 得 **31/32**，冻结联合规则是 **19/32**，12 个差异全在 task B
- 32 格在 `n_T=n_pool` 端点全为 `O_3=1.000/R_3=0/regret=0`（**零信息量，禁止用于比较**）

### R4-4. 7 条 HOLD 只有 **2 条是真科学卡点**

| 主张 | 状态 | 能否零计算闭合 |
|---|---|---|
| **C04** | **真卡点** | ❌ 需你裁决 |
| **C17** | **真卡点** | ❌ 需你裁决 |
| C08 | 纯账务（summary 自称 v3 却写 20 COMPLETED/4 NOT_STARTED，CSV 是 72/72；mtime 差 4.8 天） | ✅ 本轮可离线重生成 |
| C21 | `data/` 无任何 InChIKey | ✅ 可离线闭合 |
| C22 | 实测 **20/72** 空 `charge_multiplicity` | ✅ 可离线闭合 |
| C09 | 已可完整归因（0 = 两臂 σ 定义性零；2 = 全局常数 σ） | ✅ 降级为"命名哪个" |
| **C26** | **卡点条件已消失**：删除数 0、53 个幻影已清、第 54 个是 `R100` **重命名**（零字节丢失） | ✅ **建议改判 CLOSED** |

---

## 5. R1 的分层裁决（最凝练的一句判断）

| 层 | 结论 |
|---|---|
| **化学层：这 72 个物种是不是它声称的东西？** | **是。72/72 通过**（组成、电荷、多重度、NEL、原子数、重原子连接性、Li 计数全部一致；声明源哈希 72/72 匹配） |
| **记录层：档案是否忠实记录了这就是那个物种？** | **不通过（HOLD）** |

**R1 的三处必修：**
1. `C17|LiM_plus`：Li 配位数与 `li_o_ang` **对不上**（硬矛盾）
2. `EA|LiM_2plus`：声明源**不含其 G**（证据源错位）
3. 扩展系综「0/24 accepted」vs 扩展标签表 4 行 accepted（跨文档冲突）

---

## 6. 一致性与分歧

### 6.1 四方一致 PASS 的（可签字）

- **72 个位置的化学身份**（R1 逐条 72/72）
- **72 个源文件哈希**（R2 逐字节，且有第二独立编码交叉验证）
- **60/60 无虚频**（R3 按原始日志重解：`n(<0)=0`、`n_freq==3N`、每行恰 6 个零模，`flagged: 0`）
- **0.35 Å 去重规则全管线一致**（R3：6 处常数 + 断言）
- **TEGDME 431.08111 CH 精确**（R3；R4 未反对）
- **不可比操作数判定**（R4 独立复现 A13，且更严重）
- **estimator circularity 定义性零**（R4 代数证明 + 8 block 逐对复算，`max abs err = 8.882e-16 eV`）

### 6.2 分歧点（必须分开处理）

| 分歧 | R2 读法 | R3/R4 读法 | 处理 |
|---|---|---|---|
| `wp1_audit_src.txt` | "真删除，已入库" | **R4：`R100` 重命名，零字节丢失** | 采 R4（`git show --name-status` 可验证） |
| `C26` | 前提失效 | **R4：建议改判 CLOSED** | 采 R4 |
| 频率缺口位置 | `EA\|LiM_plus` | `EA\|LiM_plus`（R3）；**R1 说 `EA\|LiM_2plus`** | **已裁定，见 §6.3** |

**没有出现"多数票强行通过"的情况。分歧全部保留。**

### 6.3 🟢 频率缺口位置分歧——**已由总控实测裁定：R1 正确**

| 主张方 | 说法 |
|---|---|
| R2 / R3 | 缺口是 **`EA\|LiM_plus`** |
| **R1** | 缺口是 **`EA\|LiM_2plus`** |

**总控实测（2026-11-24）：**

| 检查 | 结果 |
|---|---|
| `work/acceptance_4new_20261117/EA_LiM_plus/` | ❌ **目录不存在** |
| `work/acceptance_4new_20261117/EA_LiM_2plus/` | ✅ 存在 |
| 其 `job.out` 的 `Final Gibbs free energy` | **−315.00882351 Eh**（与注册表**逐位相同**） |
| 其频率行数 | **45 = 3N**（EA = C4H8O2，15 原子） |
| 其负频数 | **0** |
| `job.hess` | 存在 |

**⇒ 裁定：频率缺口位置是 `EA|LiM_2plus`（R1 正确）。**
R3 的**实质**（证据指针错、job 4363501 有合规 AnFreq）**正确**，但它把位置名写成了 `EA|LiM_plus`、路径写成 `EA_LiM_plus/job.out`，而该路径不存在。

**⇒ 扩展集频率应为 24/24，不是 23/24。修指针是加强，不是放宽。**

**该更正同时确认了 R1 的 IC-3**：A13 的声明源是 Opt-only 腿（`EA_parent_opt_4359476`），不含 G；真实频率源 `4363501` 不在 A13 的 72 个哈希证据集内。**这是证据指针错误，不是证据缺失。**

---

## 7. 总控自己的错误（由审查员发现，逐条接受）

| # | 我在 INITIAL_AUDIT 写的 | 审查员指出 | 更正 |
|---|---|---|---|
| 1 | §7/§12「A03 可直接回填 `core_hours`」 | **R3**：`cost_segments()` 明文 `do not substitute zero or HPC runtime`；照做**违反冻结口径** | 撤销该动作项，改为**补 `cost_basis` 列** |
| 2 | §3/§16 用 `c21003f5` 证明"保持冻结" | **R2**：该值是**变更后**的值；`06fca61` 上是 `c454fb7b`（45/3/0） | 改为循环论证，须纠正；改写本身有据但**披露不足** |
| 3 | 「双证据根」是 A13 的发现 | **R2**：`EVIDENCE72_RECONCILED`（2026-11-14）已有 68/72 | 改为 A13 **显式化**而非首次发现 |
| 4 | 23/24 频率缺口未定位 | **R2/R3**：是 `EA\|LiM_plus`，且**实际有合规 AnFreq** | 改为「指针错误，修后 24/24」 |
| 5 | 未提及 18 个文件冻结后被重写 | **R2**：6/26 主张哈希 pin 失效 | 新增为 P0 缺陷 |

---

## 8. 合并后的 P0 / P1 / 冻结 / 需决策

### P0（零新计算，立即）

| # | 动作 | 来源 |
|---|---|---|
| 1 | **A00-v2 证据冻结**：重取清单与锚点；72 行注册表；显式处理两个证据根 | R2、总控 |
| 2 | **裁决"72 个源文件 0 个入库"**：决定搬入非忽略路径 / 加白名单 / 标 BLOCKED | R2（最高风险） |
| 3 | **修复 5 处裁定未被执行**：T1 措辞、4 处 `f_robust_inv=0` 注记、`plan_compliance` 条目改名、`physics_completion_final_report.md` 的 34/14/0 | R4 |
| 4 | **裁决扩展集标签矛盾**（4 accepted vs 0/24）前，两个数字都封存 | R1、R3 |
| 5 | **裁决 `opt_converged` 空值转真值**（R3 判定 FAIL） | R3 |
| 6 | **裁决阈值执行不对称**（58/58 用 TightOpt 却全写 PROTOCOL_CLEAN） | R3（需用户裁决） |

### P1（零新计算，可并行）

| # | 动作 |
|---|---|
| 7 | 修 `EA\|LiM_plus`（及核 `EA\|LiM_2plus`）的频率指针 → 23/24 → 24/24 |
| 8 | 修 `C17\|LiM_plus` 的 Li 配位数矛盾 |
| 9 | 补 `cost_basis` 列（**不是**回填 `core_hours`） |
| 10 | 重生成 `C08` summary；离线闭合 C21/C22；C09 命名；**C26 改判 CLOSED** |
| 11 | 文档代际重建（README / PROJECT_GUIDE / 计划.md / physics_completion_final_report） |
| 12 | `n_registered` 改名 + 新增 `n_pool_members`；位置键统一 |
| 13 | WP5 条目改名 + `acquisition_version != model_v2` 时断言禁止 `formal_*` |

### 冻结（需新授权）

- 所有新量化计算与 HPC 提交
- 补 PC 进方法审计 cohort（R4 指出这是唯一能回答"第三席"的方式，但属新计算）
- `DEC|M` 的 DFT 几何重算（R3 指出当前是 xTB 几何）

### 需用户裁决（本轮之末必答）

1. **`C04`、`C17`** 两条真科学卡点
2. **阈值执行不对称**：46/48 是 TightOpt，是接受为"pilot/legacy"还是重算？
3. **72 个源文件是否入库**（策略选择，48.1 MB）
4. **扩展集标签冲突**：4 accepted 还是 0/24？
5. **`DEC|M` 的 adiabatic 声明是否撤回**
6. Gate 1 保持 `NOT CLOSABLE` 是否接受

---

## 9. 四份报告的独立性声明

四份报告由四个**独立上下文**的子智能体分别产出，各自完整读取仓库，**未共享中间结论**。
总控只做合并与交叉标记，**未合并成单一模糊意见**，未使用多数票强行通过任何条目。

**分歧点见 §6.2，全部保留。**

`AI_REVIEW_UNANIMOUS_4_OF_4` 若被引用，仅指机器审查四方一致，**不得伪装为真实人工签名**。
