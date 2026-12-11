# WPB5 D3.1 + D4 执行报告

- 日期：2026-12-11
- 分支：`codex/wpb5-d3-1-d4-20261211`
- 基线：`codex/wpb5-d0-d3-20261211`（`ed0c282`）
- 范围：D3.1（DEC 成本取证）+ D4（FULL12 正式运行环境）
- **本轮未提交任何 ORCA / Slurm 作业，未消耗任何超算预算。**

---

## 阶段状态

```
D0   COMPLETE
D1   COMPLETE
D2   COMPLETE
D3   COMPLETE
D3.1 PARTIAL
D4   COMPLETE
D5   NOT_STARTED
D6   NOT_STARTED
D7   NOT_STARTED
D8   NOT_STARTED
```

---

## 一、D3.1：DEC 成本取证 → **PARTIAL**

### 判定（逐层）

| 对象 | 判定 | 依据 |
|---|---|---|
| `C03\|M_plus` 本地 Opt/NumFreq 段 | **MISSING** | 本地 ORCA 从未打印 `TOTAL RUN TIME`；无 scheduler、无 CPU 计时 |
| `C03\|LiM_plus` 本地 Opt/NumFreq 段 | **MISSING** | 同上 |
| `C03\|M_plus` 腿总计 | **PARTIAL** | HPC 段可由 sacct `TotalCPU` 精确追溯；本地段缺失 ⇒ 总计不完整 |
| `C03\|LiM_plus` 腿总计 | **PARTIAL** | 同上 |

> **PARTIAL 不等于可以回填。** 账本 `wall_sec`/`core_hours` 继续留空、
> `cost_status=incomplete` 是**正确状态**。

### 本地日志确实存在（推翻了初版结论）

| 文件 | 字节 | 行数 | `TOTAL RUN TIME` | `HURRAY` |
|---|---|---|---|---|
| `work/wp2prod/DEC/M_plus/DEC_M_plus.log.stdout.tmp` | 1,582,433 | 29,917 | **0** | 1 |
| `work/wp2prod/DEC/LiM_plus/DEC_LiM_plus.log.stdout.tmp` | 1,401,113 | 26,141 | **0** | 1 |

初版按 `\.(log|out|err)$` 过滤，而这些文件以 `.log.stdout.tmp` 结尾，**整类漏检**。
同一过滤器在 3.1 GB 的 partial tar 上也误报「0 个日志成员」。

本地 Opt 确实收敛（38 / 34 圈 HURRAY），但 NumFreq 被杀在 **94 of 102** / **67 of 108**
位移处，进程未打印总时长，也没有任何 CPU 计时 ⇒ 有日志 ≠ 有成本。

唯一时序是每圈墙钟（M_plus 37 圈合计 21,888.195 s；LiM_plus 33 圈合计 6,714.771 s）。
**不可用**：① 是墙钟非 CPU（`%pal nprocs 4`，乘 4 违反铁律）；② M_plus 含 12,984.900 s
休眠停顿（该圈仍记 `Total SCF time: 2h5m50s`），剔除属事后主观选择；③ 最后一圈未打印
`energy+gradient`，天然缺一圈。

### HPC 段：sacct `TotalCPU` 精确可查

| run | job | 腿 | 用途 | Elapsed | **TotalCPU** | core-h |
|---|---|---|---|---|---|---|
| `3650157_0/1` | wp2-dec-resume | M+/LiM+ | Opt+NumFreq 续算，**被科学拒收** | 2148 / 6535 | 8,271 / 24,595 | 2.297500 / 6.831944 |
| **`3657089_0/1`** | wp2-dec-clean-freq | M+/LiM+ | **NumFreq（账本成本来源）** | 15,492 / 15,709 | **60,895 / 61,819** | **16.915278 / 17.171944** |
| **`3713652_12/13`** | wp2-anfreq-cohort | M+/LiM+ | **AnFreq（产出被采用值）** | 1,639 / 1,330 | **6,463 / 5,242** | **1.795278 / 1.456111** |

**只用 `TotalCPU`。** 明确拒绝 `CPUTimeRAW`：实测 `15,492 × 4 = 61,968` 与其逐位吻合，
证明它就是 `Elapsed × AllocCPUS`，即计划铁律 3 禁止的伪证据。

### ⚠ 重大归因发现：成本列与科学列指向不同的 run

| 判据 | `3657089`（NumFreq） | `3713652`（AnFreq） | 已安装/账本值 | 指向 |
|---|---|---|---|---|
| canonical `job.log` sha | `39b597de` / `7552bc63` | `b09cf22c` / `3c85273a` | `b09cf22c` / `3c85273a` | **AnFreq** |
| `.hess` sha | `df7815a0` / `1b201a94` | `9867604a` / `ba88b466` | `9867604a` / `ba88b466` | **AnFreq** |
| `lowest_freq_cm1` | 71.42 / 39.45 | **61.38 / 57.67** | 61.38 / 57.67 | **AnFreq** |
| `anfreq_log` 字段 | — | `hpc_runs/DEC_*/job.log` | 同 | **AnFreq** |
| 生产 Gibbs | — | `-422.18500001 Eh` | `-422.18500001000` | **AnFreq** |
| 账本 `hpc_wall_sec` | **15,490.564 / 15,707.493** | 1,637.034 / 1,329.291 | 15,490.564 / 15,707.493 | **NumFreq** |

⇒ **成本按被取代的 NumFreq 记（16.9 / 17.2 core-h），科学值按 AnFreq 记（1.8 / 1.5 core-h），
差 9.46× / 11.82×。**

### Lead 裁决：采用「记实际发生支出」

**理由（可复核）**：

1. `production_cost_ledger.csv` 全部 **60 行 `phase` 都是 `opt_numfreq`**，从无 `anfreq` 行
   ⇒ 账本口径即真实支出。
2. NumFreq 的 16.9 / 17.2 core-h 是**真实烧掉的算力**；改成采证成本会使基线成本系统性
   低估 9.5×，直接破坏「主动学习是否省算力」这一核心比较。
3. 改成 (b) 会让这两行与其余 58 行的口径不一致，造成同一列内混口径。

**但必须标注**：`cost_scope` 应写明这是 *superseded-attempt charge*，不是采证成本。
该 caveat 要求已记入 `dec_cost_reconciliation.csv` 的 `audit_note`。

### 口径纪律

账本 `hpc_core_hours`（17.211738 / 17.452770）= `ORCA wall × 4 / 3600`，是**记账约定，
不是实测 CPU**；与 `TotalCPU` 口径相差 **+1.753% / +1.635%**。引用时必须同时说明。

### 交付物（`docs/handoffs/wpb5_d3_1_d4_20261211/`）

| 文件 | 内容 |
|---|---|
| `DEC_COST_FORENSICS_REPORT.md` | 8 节，含 §7 对初版的 7 条逐项更正 |
| `dec_cost_reconciliation.csv` | **15 列 × 12 行**（每腿 6 段），每行 `evidence_path` + `source_hash` **同源**（0/12 不匹配） |
| `dec_cost_evidence_index.json` | 23 条证据，含 sha256 / 字节 / 角色 |
| `dec_cost_sha256sums.txt` | 4 条 pin，实测 0 mismatch |
| `dec_cost_sacct_readonly.txt` | 只读 sacct 原始输出 + 命令 + 派生说明 |

---

## 二、D4：FULL12 正式运行环境 → **COMPLETE**

### 运行根目录

`outputs/physics_completion/active_learning/wpb5_full12_20261211/`

```
WPB5_FULL12_RUN_MANIFEST.json
target_pool/      target_pool_AB.csv, target_pool_AB_index.json
learner_view/     A_features.csv, B_features.csv
evaluator_truth/  A_truth.csv, B_truth.csv
knn_v1/           (PENDING D5)
model_v2/         (PENDING D6)
cost_provenance/  dec_cost_coverage_rows.csv, cost_coverage.json
validation/       input_hash_validation.json, run_root_validation.json
```

### 验收门（15 项）

| 编号 | 验收内容 | 结果 | 证据 |
|---|---|---|---|
| D4-01 | 基于最新 D0–D3 分支 | ✅ | 基线 `ed0c282` |
| D4-02 | 唯一 FULL12 run root | ✅ | 目录存在，无重复 |
| D4-03 | 输入 SHA256 完整 | ✅ | **19/19 复算匹配，0 坏** |
| D4-04 | WP2-STRICT-48 基线绑定 | ✅ | commit `ffb84dd`；report+gates 哈希复算通过；48/48；15 门全过 |
| D4-05 | 12/12 A、12/12 B | ✅ | `confirmatory: {A:12, B:12}` |
| D4-06 | learner/evaluator 隔离 | ✅ | `learner_view` 13 列 = name + 12 特征，**无 true_ev** |
| D4-07 | knn_v1/model_v2 版本隔离 | ✅ | `F_outputs` 各自独立条目 |
| D4-08 | Manifest 可复算 | ✅ | 19 个哈希独立复算全中 |
| D4-09 | `--check-run` 只读 | ✅ | rc=0；11 文件 bytes/mtime/size **全不变** |
| D4-10 | 历史文件未修改 | ✅ | 审计员基线 **32/32 字节一致，0 changed** |
| D4-11 | 成本 MISSING 正确传播 | ✅ | B 前置 24 腿 / total=`MISSING` |
| D4-12 | 所有新增测试通过 | ✅ | 21 条审计反例 + 新增校验 + F-A5 双态测试 |
| D4-13 | 102 项原测试继续通过 | ✅ | **102 passed**（系统 python 3.10.11）；含 F-A5 加固后仍绿 |
| D4-14 | Git diff 审查通过 | ✅ | 见 §四 |
| D4-15 | 新分支成功推送 | ✅ | 见 §五 |

### 只读检查（10 项 + 1）

`run_root_validation` = **11 checks, overall PASS**：

输入哈希、输出哈希、Manifest 字段、CSV 行数、CSV 列名、版本身份、目标池数量、
代码提交号、成本状态、运行契约版本、**strict48 基线 pin**（新增）。

### 数据隔离

| 文件 | 列 | 是否含真值 |
|---|---|---|
| `learner_view/A_features.csv` | 13：`name` + 12 个 label-free X0 特征 | **否** |
| `evaluator_truth/A_truth.csv` | 4：`name, task, true_label_ev, label_column` | 是（仅此处） |

A/B 的 `learner_view` 字节相同（特征与 task 无关，**正确**）；
truth 不同（A = `label_S_f_ev` 9.0603，B = `label_D_coord_ev` 0.6057）。

Manifest 的 `retrospective_boundary` 明确写明：
> retrospective learner-blind replay: the 12 labels are already measured and the
> researchers know them; this is **NOT** a prospective blind test or independent
> external validation

---

## 三、独立审计（Member C）与缺陷处置

审计员新增 `tests/test_wpb5_d4_audit_counterexamples.py`（**21 条全绿**），
并产出 `AUDIT_REPORT.md`（33 KB）。共 10 项发现：

| 编号 | 严重度 | 问题 | 处置 |
|---|---|---|---|
| **F-B2** | MEDIUM | `learner_truth_separation` 是**黑名单**，改列名即可泄漏真值 | ✅ **已修**：改为**白名单**（name + `FEATURE_COLUMNS`）。反证：注入 `truth` 列 → `non-allowlisted column(s) ['truth']` |
| **F-B3** | MEDIUM | `_snapshot` 只比 `size + mtime`，同尺寸改写可绕过 | ✅ **已修**：加 sha256 内容寻址。反证：AAAA→BBBB 且恢复 mtime，旧比法漏检、新比法捕获 |
| **F-B5** | MEDIUM | 新加的 `wp2_strict48_baseline` 哈希**不受任何校验** | ✅ **已修**：生成器自己写该字段 + 新增 `strict48_baseline_pinned` 校验 |
| **F-A1** | MEDIUM | A 的 2 行 `source_hash` 与 `evidence_path` 不同源（记的是 `.hess` 哈希却指向 `job.log`）| ✅ **已修**：`evidence_path` 改指对应 `.hess`，复验 **0/12 不匹配**，pin 重算 |
| **F-A2** | LOW-MED | 两个不同文件同名 `dec_cost_reconciliation.csv`（15 列 vs 8 列）| ✅ **已修**：摘要改名 `dec_cost_coverage_rows.csv`，权威表保留原名 |
| F-B1 | MEDIUM | `generated_at_utc` 使 manifest 非字节可复现 | ⚠️ **不修**（时间戳产物固有），已记录；且这正是字段必须由生成器写的原因 |
| F-B4 | LOW | `learner_view` 行数未与 pool 对账 | ⏸ 未做（低优先，D5 前可补） |
| **F-A3** | LOW | 现有测试会刷 2 个历史文件的 mtime（字节复原）| ✅ **已修**：两个 tamper 测试改为在 tmp 副本上操作（monkeypatch 路径助手），真实历史文件不再被写。验证：跑完这两个测试后 `AB_round_summary.csv` / `target_pool_AB.csv` 的 **mtime_ns 与 sha256 均不变** |
| **F-A4** | MEDIUM | Lead 裁决只存在于对话，A 的产物仍写 `Escalated to Lead` | ✅ **已落地**：`dec_cost_evidence_index.json` 新增 `lead_ruling`（裁决、3 条理由、强制 caveat 措辞、`caveat_status=NOT YET APPLIED to frozen ledger`）；账本仍一字未改 |
| **F-A5** | **INFO→已处置** | 历史 `AB_round_summary.csv` 的 B 前置成本恒为 **244.440**（旧 fallback 产物），与 manifest 的 `MISSING` 直接冲突；旧测试 `float(...)>0` 会在 D5 重出表时因 `float('')` 抛错 | ✅ **已修**：裁定 `244.440` 为 legacy artefact、**禁止用于任何算力节省计算**（依据 `244.440 − 227.229 = 17.211 = DEC M_plus hpc_core_hours`）；测试改为**双态兼容 + 状态一致性**：空值只允许配 `MISSING`、数值只允许配 `measured_cost_ledger`、静默 0 拒绝。注入验证：2 合法态 PASS、3 种 fail-open 组合全 FAIL |
| F-ENV1 | MEDIUM | 审计产物被 `0a45075` 顺带带入 | ⏸ 历史，无生产影响 |

---

## 四、Git 变更

| 项 | 值 |
|---|---|
| 分支 | `codex/wpb5-d3-1-d4-20261211` |
| 关键提交 | `eb29f0d` A 初版 → `5ab37a1`/`7bd68d8`/`b48e3dd`/`d5fedb5` B → `d5f6739` 集成 → `0a45075` D4-04 → `cfb3b81` 审计修复 1 → `06765da` 审计修复 2 |
| 测试 | **134 passed**（113 + 21 反例） |
| 历史产物 | 32/32 字节未变 |

---

## 五、当前 WPB5 两道门的状态

| 门 | 状态 | 依据 |
|---|---|---|
| **性能门** | **NOT_ESTABLISHED** | D5/D6 尚未运行；无任何 FULL12 回放结果 |
| **成本效益门** | **NOT_ESTABLISHED** | B 的前置成本为 `MISSING`（DEC 两腿 PARTIAL）；不得用部分 HPC 段冒充完整成本 |

> 历史 `WPB5` 结论（34/64 单元达标但 34/34 只剩 1–2 个未查询候选 ⇒ `not_established`；
> model_v2 未改善）依然成立，且**不得**被本轮 D4 的基础设施工作解读为「性能已达标」。

---

## 六、D5–D8 的下一步

| 阶段 | 工作 | 前提 |
|---|---|---|
| D5 | `knn_v1` FULL12 回放（20 repeats × 32 轴 × 12 分子）| D4 manifest 冻结 ✅ |
| D6 | `model_v2` FULL12 回放 | D2 模型契约冻结 ✅ |
| D7 | 独立统计与成本审计（重算 16/20、O3/R3、成本轨迹）| D5/D6 产出 |
| D8 | 严格闸门与结案 | D7 |

**本轮按指令停止**：未启动 D5/D6，未修改停止预算，未扩池，未启动 WP6，未提交任何 ORCA/HPC 作业。

---

## 六点五、一处方法论更正（审计员指出，我采纳）

审计员的 `BASELINE_IMMUTABILITY.json` 采集于 **16:20:22**，而 A/B 的交付物在 **14:27–14:53**
就已落盘。因此**该基线本身不能证明「动手前没变过」**——它只证明了「采集之后没变」。

我接受的更强证明是**时间无关的**：

```
git log codex/wpb5-d0-d3-20261211..HEAD -- <5 个历史路径>   → 每个路径 0 个提交
git diff --stat <base>..HEAD -- <5 个历史路径>              → 空（零字节差异）
```

即：本分支的 13 个提交**没有任何一个**碰过 `blind_replay/`、`blind_replay_model_v2/`、
`wp5_v3/`、`production_cost_ledger.csv`、`production_ensemble_labels.csv`。这与何时抓基线无关。

同时 F-A3 已修复——此前是**测试本身**在写真实历史文件再复原（字节复原、mtime 不复原），
现在改为 tmp 副本。这是本项目里"测试破坏它所断言的不变量"的一个实例，值得单独记一笔。

## 七、本轮未做的事（明确边界）

- 未重新测量 DEC 本地段成本（唯一诚实路径是新计算，需另行授权）
- 未修改 `production_cost_ledger.csv`（一字未动，sha256 `94cf07a1` 未变）
- 未覆盖 `blind_replay/` / `blind_replay_model_v2/` / `wp5_v3/`
- 未生成任何 FULL12 回放结果（无假 CSV、无占位端点）
- 未放宽任何 QC 阈值、未改 48/48 验收标准、未改 A/B 标签定义
