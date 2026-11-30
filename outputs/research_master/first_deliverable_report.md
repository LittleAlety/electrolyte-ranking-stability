# Step 7 — First Deliverable：研究状态报告（t32）

- 生成时间：2026-12-01（CST）
- 仓库：`E:\Claude Code\电解液溶剂-HB\电解液溶剂HB-Code`
- 分支：`codex/coverage-v4-freeze-20261107`　HEAD：**`618c904`**
- 数据来源：git（本仓库）、团队任务板（32 条任务）、`team_overview`（9 名成员）、
  `outputs/physics_completion/cost/*.csv`、`outputs/physics_completion/production/wp3_hpc_environment_report_v1.md`（t31，wp3）
- 约束遵守：**未修改任何冻结证据；未启动未经成本核算的计算**（详见 §4）

---

## 1. 执行摘要

| 项 | 状态 |
|---|---|
| 任务板 | **32 条任务：29 done / 3 in_progress / 0 pending**；in_progress = t8（WP3 生产）、t29（Step 4 对账）、t32（本报告） |
| 团队 | Lead + **8 名 Member**（wp0…wp7）；**8/8 Member 均配置 DeepSeek V4.1 Flash**（§3） |
| 仓库 | HEAD `618c904`，工作树仅 **3 条**未提交项（§2.4） |
| 交付物规模 | `outputs/physics_completion/` **447 文件 / 40.2 MB**；`outputs/physics_completion_v2/` **145 文件 / 42.6 MB**；`outputs/week39/` 4 文件 |
| 计算资源 | WHU-HPC `hpxg` 已打通（ORCA 6.1.1 / xTB 6.7.1），但 **16-CPU 在飞上限被在跑作业占满**；已记录实测核时 **≈636.7 core-h**（§4） |
| 科学闸门 | EVIDENCE_RECORD_AUDIT = **HOLD**；Gate 1 = **NOT CLOSABLE**；C26 = **CLOSED**（三项均未变） |
| 结论 | Step 1–6 已完成；Step 8 可**立即**启动无需新授权的收尾类工作（§6），算力类任务待用户裁决（§7） |

## 2. 仓库状态

### 2.1 分支与关键提交（近 12 条，`git log --pretty=%h|%ad|%s`）

| commit | 日期 | 内容 |
|---|---|---|
| `618c904` | 2026-12-01 | t31 Step 6 HPC Pilot：WHU-HPC 环境报告（wp3，`outputs/physics_completion/production/wp3_hpc_environment_report_v1.md`） |
| `5265177` | 2026-12-01 | t31：HPC 环境检查（只读调查 + 1-CPU 探针，0 core-h 消耗；`outputs/physics_completion_v2/t31_hpc_env/`） |
| `06d1397` | 2026-11-30 | t11 续算批次：DOL+/DOL2+ AnFreq 与 SL+ Opt 重启已提交（4724619–4724621） |
| `9a34263` | 2026-11-30 | t29 去冲突：交付件交还 agent7-reviewer，核验结果另存交叉核验件 |
| `f72a26d` | 2026-11-30 | t29 Step 4 对账：A 系列实为 A1–A14；C210–C218 属本仓库；1,966/5,923 无证据 |
| `7ad21cc` | 2026-11-30 | t30 follow-up：config r3 版本化 + 修 emit_wp2 的 t18-A C17 回归 + 产物重生成 |
| `8a0e6a4` | 2026-11-30 | t30：t26 F1–F10 修复（fail-closed 门、证据绑定、tier/身份、terminated 默认） |
| `40c8249` | 2026-11-30 | t27：导航审计（0 断链、0 重复；56% 快捷方式指向 git-ignored work/） |
| `ea8747f` | 2026-11-30 | t28：t24-F1 修复（PC boundary_verdict → `UNRESOLVED_METHOD_CLOSED_GEOMETRY_UNESTIMATED`） |
| `46fb677` | 2026-11-30 | t25：`physics_completion_v2` 审查报告（10 子包/132 文件；4 个真实缺口） |
| `ff7056f` | 2026-11-30 | t26：QC 三态逻辑审计（11 findings，只读） |
| `0c7a231` | 2026-11-30 | WP1 审计产物 + v2 recheck 产物 + QC 三态加固 |

### 2.2 交付物清单（`outputs/`）

| 目录 | 文件数 | 大小 | 说明 |
|---|---|---|---|
| `physics_completion/active_learning/` | 33 | 34.96 MB | WP5 不确定性/Δ-learning/主动学习 |
| `physics_completion/provenance/` | 7 | 2.03 MB | 作业级证据链（含 t30/F10 列改名） |
| `physics_completion/production/` | 51 | 0.55 MB | 生产腿、t11 Tier1 执行包、**wp3 HPC 环境报告** |
| `physics_completion/explicit_solvation/` | 99 | 0.41 MB | WP6 Tier1 包（REQUEST_ONLY） |
| `physics_completion/ensembles/` | 22 | 0.40 MB | 生产系综 |
| `physics_completion/method_audit/` | 49 | 0.28 MB | WP1 方法审计（t28 修复的 PC 边界在此） |
| `physics_completion/li_coordination/` | 36 | 0.26 MB | WP4 配位态与翻转认证 |
| `physics_completion_v2/a00_v2_recheck_*` | 49 | 38.32 MB | A00 v2 复核（两个目录） |
| `physics_completion_v2/`（其余子包） | 96 | 4.28 MB | t24–t32 审计/账本/变更控制 |
| `week39/` | 4 | 0.40 MB | WP2 自由能标签发布产物 |

### 2.3 关键证据文件（可直接引用）

- `config/qc_state_machine_v1.json`（QC 状态机，revision `2026-11-30-r3`）
- `outputs/physics_completion/cost/production_cost_ledger.csv`（60 腿逐作业核时）
- `outputs/physics_completion/cost/cost_ledger.csv`（项目级成本登记；总量行 = MISSING）
- `outputs/physics_completion/method_audit/wp1_audit_2026/`（WP1 审计 35 文件 + SHA256SUMS）
- `outputs/physics_completion/production/wp3_hpc_environment_report_v1.md`（t31，HPC 口径与实测）
- `outputs/physics_completion_v2/{wp0b_opt_qc,wp0c_dec_adiabatic,wp0d_hold_adjudication,a02_claim_reconciliation}/`
- `evidence/source_snapshots/snapshot_20261124/`（72 源文件不可变快照 + 逐文件哈希账本）

### 2.4 未提交变更（**不得擅自处理**，需属主决定）

| 状态 | 路径 | 归属 |
|---|---|---|
| ` M` | `outputs/research_master/research_plan_reconciliation_report.md` | t29（wp7-reviewer） |
| `??` | `docs/68_t24_wp1_audit_review.md` | t24/t28 评审文档（未入库） |
| `??` | `outputs/physics_completion_v2/t27_navigation_audit/_resolve.ps1` | t27（未入库辅助脚本） |

> 本报告只写 `outputs/research_master/` 下 4 个新文件，不触碰上述 3 项。

## 3. Agent Team 分工与模型核验

### 3.1 成员（`team_overview`，2026-12-01）

| 成员 | 角色 | 模型 | 状态 | 上下文占用 | 优先级 |
|---|---|---|---|---|---|
| lead | Lead | （未暴露；§1.2 豁免） | running | unknown | — |
| wp0-evidence | WP0 证据/QC | `whu/deepseek-flash` | working | 0.489 | 100 |
| wp1-method | WP1 方法审计 | `whu/deepseek-flash` | idle-ready | 0.636 (watch) | 90 |
| wp2-dataset | WP2 数据集 | `whu/deepseek-flash` | idle-ready | 0.667 (watch) | 80 |
| wp3-redox | WP3 redox 生产 | `whu/deepseek-flash` | idle-ready | 0.311 | 75 |
| wp4-coordination | WP4 Li 配位 | `whu/deepseek-flash` | idle-ready | 0.699 (watch) | 85 |
| wp5-stats | WP5 统计/ML | `whu/deepseek-flash` | idle-ready | 0.266 | 70 |
| wp6-code | 代码/测试/CI | `whu/deepseek-flash` | idle-ready | 0.035 | 60 |
| wp5-literature | 文献/外部验证 | `whu/deepseek-flash` | idle-ready | 0.085 | 55 |
| wp7-reviewer | 独立评审 | `whu/deepseek-flash` | idle-ready | 0.211 | 40 |

### 3.2 任务完成统计（任务板 t1–t32）

| owner | done | in_progress | 备注 |
|---|---|---|---|
| lead | 1 | 0 | t1 |
| wp0-evidence | 9 | 1 | t2/t3/t4/t5/t13/t18/t23/t26/t28；in_progress：t32（本单） |
| wp1-method | 3 | 0 | t6/t24/t30 |
| wp2-dataset | 6 | 0 | t7/t11/t15/t19/t20/t25 |
| wp3-redox | 2 | 1 | t16/t31；in_progress：t8（WP3 生产） |
| wp4-coordination | 3 | 0 | t9/t17/t27 |
| wp5-stats | 5 | 0 | t10/t12/t14/t21/t22 |
| wp7-reviewer | 0 | 1 | t29（Step 4 对账，进行中） |

### 3.3 模型分配合规核验

- **要求**（`plan.txt` Part 1 §1.2，L92–106）：除 Lead 外，**所有 Member 必须使用 aiclub DeepSeek V4.1 Flash**；不允许默认用 Lead 模型替代，不允许静默切换；Lead 可用当前环境主模型。
- **证据 1（名册）**：`team_overview` 的 8 名 Member **全部** `model = "whu/deepseek-flash"`；Lead 的 `model` 字段为 null（按 §1.2 豁免）。
- **证据 2（路由）**：`list_subagent_models` → provider `deepseek-account`；`list_subagent_models(provider="deepseek-account")` → **`deepseek-account/deepseek-flash — DeepSeek-V4.1-Flash`**（本 profile 唯一授权路由）。
- **结论**：**8/8 Member 合规**（同一模型 id `deepseek-flash`，展示名 DeepSeek-V4.1-Flash；名册中的 `whu/` 前缀是本部署的别名）。
- **待 Lead 确认的一点（不影响判定）**：若审计要求 provider 前缀与 aiclub 端点逐一对应，请确认 `whu/` 别名即 aiclub 通道；如需严格映射，可在名册中把 model 写成 `deepseek-account/deepseek-flash`。

## 4. 计算资源报告

### 4.1 WHU-HPC 环境（来源：t31，`wp3_hpc_environment_report_v1.md` + `t31_hpc_env/`）

| 项 | 实测 |
|---|---|
| 登录 / 分区 | `pengqihang@202.114.96.180` → `swarm02`；账号**仅授权 `hpxg`**（其余分区 "Invalid account or account/partition"） |
| `hpxg` 容量 | 25 节点 × 16 核 = **400 CPU**；单节点 90 GB（`DefMemPerCPU = MaxMemPerCPU = 5625 MB`） |
| 墙钟 | **24 h**（`MaxTime=1-00:00:00`） |
| 账号上限 | **`GrpTRES=cpu=16`**（在飞并发）、`MaxSubmit=20`；**无核时总配额（GrpTRESMins 未设）** |
| 计费 | **`Elapsed × AllocCPUS` = core-hours**；无金额计费；QoS 默认 `free` |
| 软件 | **ORCA 6.1.1**（shared，OpenMPI 4.18）、**xTB 6.7.1**（edcfbbe）；`module load openmpi/5.0` 可用；**CREST 未安装**（构象采样走 xTB 路线/备选构象） |
| 存储 | `/home` 2.5 TB，**671 GB 可用（74% 已用）**；无 `~/scratch` |
| 队列实况（2026-12-01 00:18） | 全集群 1,321 作业；hpxg 146 个；**本人 4 RUNNING（16/16 CPU）+ 4 PENDING（`QOSMaxCpuPerUserLimit`）** |

> 结论：环境**满足** pilot/Tier 1 需求，但 **16-CPU 并发上限是硬约束**；当前被 4 个在跑生产作业占满，新作业只会排队。**最大吞吐 = 16 CPU × 24 h = 384 core-h/天**（理想满负荷）。

### 4.2 已消耗核时（实测，逐项可溯源）

| 项 | core-h | 来源 |
|---|---|---|
| 60 条生产腿（含 HPC 段） | **591.8493** | `cost/production_cost_ledger.csv` 的 60 行 `core_hours` 求和 |
| WP1 方法审计（161 个本地 ORCA 作业） | **10.951** | `cost/cost_ledger.csv` 行 `method_audit_measured_core_hours` |
| 靶向第二泛函复核（24 SP） | **1.330** | `cost/cost_ledger.csv` 行 `targeted_pair_second_method_single_points_computed` |
| WP3 pilot wave A（job 4624847） | **17.73** | t31 报告 §4（实测 vs 估 32.73，−45.8%） |
| WP3 pilot wave B（job 4704463） | **1.057** | t31 报告 §4 |
| WP4 翻转认证 Wave 1（16 SP + SL motif） | **13.8094** | t17 报告（≤12 子帽，超 +15.1%，已批准补记） |
| **合计（上述可溯源项）** | **≈636.73** | 六项相加；**不是权威项目总量** |
| 失败尝试（单独登记，不计入成本模型） | 35.715 | t31 报告 §5 |
| 项目级总核时（`cpu_core_hours`） | **MISSING** | `cost/cost_ledger.csv` 第 9 行（口径：闭环前留空，不拿已跑部分冒充 headline） |
| t31 探针（2 次提交，均在启动前取消） | **0.000** | `t31_hpc_env/hpc_env_check.json`；sacct `CANCELLED, Elapsed 00:00:00` |

### 4.3 待执行任务的资源预估（估算，非承诺）

| 任务 | 预估 core-h | 依据 |
|---|---|---|
| WP6 Tier 1（8 腿，直击 2 个 provisional 翻转） | **165.16**（区间 144.51–227.09） | t11 `wp6_budget_request.json` |
| WP6 Tier 1+2（16 腿） | **345.53** | 同上 |
| WP6 全 24 腿 | **430.58**（区间 376.76–592.05） | 同上 |
| WP4 几何轴重试（MaxIter 800，单 motif） | **≈3** | t17 报告 retry_options |
| WP4 已授权总额 / 已用 | 194.8 / **13.81（7.1%）** | t17 报告 |
| WP3 生产授权（进行中） | 1177.8 | t11 报告引述的既有授权 |
| 上述“已消耗合计”再叠加 WP6 Tier1 | ≈ 801.9 | 636.73 + 165.16（不计失败账） |

## 5. 已完成 / 未完成任务清单

### 5.1 已完成（29 条）

`t1, t2, t3, t4, t5, t6, t7, t9, t10, t11, t12, t13, t14, t15, t16, t17, t18, t19, t20, t21, t22, t23, t24, t25, t26, t27, t28, t30, t31`
（按任务板顺序列出；每条均有 commit/report，状态均为 `done` 且多数已 `approvedBy=lead`）

### 5.2 进行中（3 条）

| 任务 | owner | 现状 | 依赖 / 阻塞 |
|---|---|---|---|
| **t8** WP3 生产（P1/P2 redox） | wp3-redox | 无 report 字段；HPC 上 4 个在跑作业（b761_pair, wp6_opt ×2, wp6_opt/wave）+ 4 个排队 | 受 16-CPU 在飞上限约束；作业在跑，不宜中断 |
| **t29** Step 4 研究计划对账 | wp7-reviewer | 无 report；相关提交 `f72a26d`/`9a34263` 已在 HEAD；交付件与核验件已在 `outputs/research_master/`（其中 1 个未提交修改） | 依赖 t24/t25/t26（均 done）；需 wp7 正式收口 |
| **t32** 本报告（Step 7） | wp0-evidence | 本文件 | 依赖无 |

### 5.3 阻塞任务与依赖

- **无 pending 任务**。
- 科学闸门类阻塞（制度性、非任务本身）：`EVIDENCE_RECORD_AUDIT = HOLD`；`Gate 1 = NOT CLOSABLE`；`C26 = CLOSED`（均按既有裁决保持）。
- 算力类阻塞：**16-CPU 在飞上限**；当前 4 个生产作业占满，WP6/Tier 类提交会排队（见 §4.1）。
- 环境类阻塞：**受保护 bridge 需要 PowerShell 7，本机未装**（t31 已登记；当前只能用 OpenSSH 直连，绕过策略层）。

## 6. 下一阶段（Step 8）执行计划

详见 `next_phase_plan.md`。核心判断：**可以立即启动一批“零新增算力”的收尾工作**，不必等用户授权：

1. t25 的 4 个真实缺口（a00_v2 SHA 不自洽、recheck 生成器未入库、FINAL_VERDICT 不可比算子、v2 无顶层登记）——只读核对 + 代码/文档修复。
2. t27 导航修复（56% 快捷方式指向 git-ignored `work/`；方法主线未索引）——文档/索引工作。
3. t24 剩余 F2–F8（锚点定义列、r2SCAN 归因、EA 符号、失败分类、覆盖注记）——文档/表头级修复，不动数值。
4. t29 收口协助（只读汇总 wp7 的交付件与交叉核验件差异，等 wp7 完成）。
5. 仓库卫生：3 项未提交内容按属主归属处理（本报告不碰）。

## 7. 需要用户决策的事项

| # | 事项 | 事实与建议 |
|---|---|---|
| 1 | **t29 是否等待完成** | wp7-reviewer 仍在进行中（无 report）；但 `f72a26d`/`9a34263` 的对账结论已入库。建议：**等 wp7 正式 complete 后再引用其结论**；或由 Lead 裁决是否以其交叉核验件为准 |
| 2 | **t11 Step 0（GFN2-xTB motif 筛）是否启动** | Lead 已于 2026-11-26 批准（≈0.2 core-h，本地无 HPC）。建议：**立即启动**（先回答“DME 是否把 M 挤掉”，再决定 165 core-h 的 Tier 1 设计） |
| 3 | **WP4 “16 个 S4 单点”是否授权** | **该 16 SP 已在 t17 完成**（13.8094 core-h，超 12 子帽 +15.1% 已批准补记）。当前真正的决策是：**Wave 2 几何轴重试（≈3 core-h）** 还是接受 `GEOMETRY_AXIS_UNRESOLVED` |
| 4 | **WP6 Tier 1 HPC（165.16 core-h）是否授权** | 当前**受 16-CPU 上限与在跑作业阻塞**；建议先做 Step 0，并等队列释放；授权与否需用户明确 |
| 5 | **bridge 修复（安装 PowerShell 7）** | 不修则生产提交无法经策略门控（t31 §0）；属环境/治理决策 |
| 6 | **CREST 是否安装** | 当前构象采样走 xTB 路线；若 Step 8 需要 CREST，需用户批准安装（无算力成本，仅软件） |
| 7 | **3 项未提交内容的归属** | t29 报告修改（wp7）、docs/68（t24 评审）、t27 `_resolve.ps1`；请属主各自提交或明确丢弃 |

## 8. 可审计性对照（数字 → 来源）

| 数字 | 来源 |
|---|---|
| HEAD/分支/提交列表 | `git rev-parse HEAD`、`git branch --show-current`、`git log` |
| 32/29/3 任务统计 | 任务板 `team_task_list`（本报告生成时快照） |
| 9 名成员、模型、上下文占用 | `team_overview` |
| DeepSeek-V4.1-Flash 路由 | `list_subagent_models(provider="deepseek-account")` |
| 591.8493 / 10.951 / 1.330 core-h | `outputs/physics_completion/cost/{production_cost_ledger,cost_ledger}.csv` |
| 17.73 / 1.057 / 35.715 core-h | `outputs/physics_completion/production/wp3_hpc_environment_report_v1.md` §4–§5 |
| 13.8094 / 194.8 core-h | t17 报告（任务板 report 字段） |
| 165.16 / 345.53 / 430.58 core-h | `outputs/physics_completion/explicit_solvation/wp6_budget_request.json`、t11 报告 |
| 16 CPU / 24 h / 25×16 / 671 GB | t31 报告 + `t31_hpc_env/hpc_env_check.json` |
| 447/145/4 文件与大小 | 本报告生成时对 `outputs/` 的目录统计 |
| 3 项未提交 | `git status --short` |
