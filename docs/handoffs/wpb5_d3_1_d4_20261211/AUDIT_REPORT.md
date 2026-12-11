# WPB5 D3.1 + D4 独立审计报告（Member C / t47）

- 审计对象：Member A 的 DEC 成本取证（t45）、Member B 的 D4 run root（t46）
- 分支：`codex/wpb5-d3-1-d4-20261211`；审计起于 HEAD = `d5f6739`，审计期间 B 又推进一个提交，
  结束时 HEAD = `0a45075`（`D4: bind WP2-STRICT-48 baseline into the run manifest`）——
  **我在两个 HEAD 上都复跑过关键检查**，下文相关处标明。
- 审计员：Member C（独立于 A、B 的自我陈述）
- 铁律遵守：**未修改任何生产代码、未修改任何历史产物、未降低任何断言标准**
- 全文每个数字都可复跑：`python docs/handoffs/wpb5_d3_1_d4_20261211/run_audit.py`
  （原始输出落盘于 `AUDIT_EVIDENCE.json`，12 个探针全部 rc=0）

---

## 0. 结论速览

| 问题 | 结论 |
|---|---|
| 基线（102 项 D0–D3 测试）是否绿 | **绿**：`102 passed`（系统 python 3.10.11，27.8 s） |
| 历史产物是否被改 | **字节未被改**：32 个文件 sha256 全等，且与 HEAD blob 逐字节一致、0 个未跟踪文件；但**有 2 个文件 mtime 被现有测试套件刷过**（见 F-A3） |
| A 的成本结论是否可信 | **可信，且比它在 `eb29f0d` 的上一版更诚实**；但 A 的交付物有 **2 处 schema 级缺陷**（F-A1、F-A2）和 **1 处未落地的 Lead 裁决**（F-A4） |
| B 的 manifest 是否可复算 | **可复算**：19/19 哈希独立复算全中；`code_commit` 与其 pin 的 5 个脚本 blob **一致**（不矛盾）；但 manifest **不是字节可复现的**（F-B1），校验是**黑名单/元数据级**的（F-B2、F-B3），且新提交加入的 2 个哈希**根本没被校验**（F-B5） |
| 反例测试 | 新增 `tests/test_wpb5_d4_audit_counterexamples.py` **21 条全绿**，覆盖要求的 6 类；与 102 条合并跑 **123 passed** |
| 审计产物本身 | 被 B 的提交 `0a45075` **顺带带入版本库**（声明 3 路径、实际 16 路径，13 个"外来"是我的审计文件）——同 f2cd883 形态，未污染生产产物，见 F-ENV1 |

**给裁决用的一句话**：A 的六个 `TotalCPU/3600` 数、`CPUTimeRAW` 拒绝理由、`ORCA wall×4` 记账约定、以及"成本来自 NumFreq 3657089、科学值来自 AnFreq 3713652"这个归因分裂，我逐条独立复算，**全部成立**。真正的问题不在 A 的物理，而在 A 的**表格语义**（`source_hash` 与 `evidence_path` 不同源）和 B 的**校验强度**（黑名单 + 只比 size/mtime）。

---

## 1. 已独立验证（VERIFIED）

每条都给出可复跑命令；数字均为我在本机重算，不是引用 A/B 的文字。

### 1.1 不变量基线（历史产物未改）

- 基线文件：`BASELINE_IMMUTABILITY.json`（32 个文件，含 `sha256` + `size` + `mtime_ns`）
- 复跑：`python docs/handoffs/wpb5_d3_1_d4_20261211/build_baseline_immutability.py --verify`

```
pinned_files          32
current_files         32
added                 []
removed               []
sha256_changed        []
size_changed          []
mtime_changed_only    [blind_replay/AB_round_summary.csv, blind_replay/target_pool_AB.csv]
bytes_unchanged       true
```

- **git 级独立旁证**（这是覆盖 A/B 工作窗口的真正证据）：`_probe_git_immutability.py`
  ```
  tracked files in baseline scope: 32
  differing from HEAD: 0
  untracked files in baseline scope: []
  ```
  且 `git log e0734aa..HEAD -- <五个基线路径>` **输出为空**——D3.1/D4 的 13 个提交没有任何一个碰过历史产物。

> **必须如实披露的局限（F-A3 的前半）**：我的基线是 **16:20:22** 抓的，而 A 的交付物 14:51–14:53、B 的 run root 14:27–14:29 就已经落盘。因此"基线"本身**不能**证明"在 A/B 动手之前就没变"；能证明这一点的只有上面的 git blob 对比（工作树 == HEAD blob，0 未跟踪，0 提交触及）。两者合起来才闭合，**单靠基线文件不足以宣称"改动前一致"**。这一点我不掩饰。
>
> 另外，`mtime_changed_only` 里的两个文件是**我自己复跑 102 项测试时**被 `test_run_wp5_AB_replay.py:134-139` / `test_build_wp5_target_pool.py:137-139` 的 tamper-restore 逻辑刷的（见 F-A3）；字节用 sha256 复核仍完全一致。

### 1.2 D0–D3 的 102 项测试

```
python -m pytest -q -p no:cacheprovider \
  tests/test_build_wp5_target_pool.py tests/test_wp5_model_preflight.py \
  tests/test_wp5_formal_models.py tests/test_wp5_acquisition_v2.py \
  tests/test_wp5_acquisition_model.py tests/test_wp5_model_execution.py \
  tests/test_wp5_model_axis_invariants.py tests/test_wp5_cost_semantics_handoff.py \
  tests/test_wp5_prerequisite_cost.py tests/test_wp5_v3_corrections.py \
  tests/test_run_wp5_AB_replay.py tests/test_wp5_blind_replay_v2.py \
  tests/test_wp5_run_manifest.py tests/test_d7_consumer_guard.py
→ 102 passed in 27.77s
```
注意：`.venv/Scripts/python.exe` 缺 scipy/yaml，必须用系统 python（我确认过 3.10.11 + scipy 1.15.3 + PyYAML 6.0.3）。

### 1.3 A 的成本证据（逐条复算，`audit_probes.py cost`）

**(a) 15 列齐全**：`row_count=12`，`column_count=15`，`columns_ok=true`，无缺列无多列。

**(b) `core_hours = TotalCPU/3600` 的六个数，全部精确成立**

| job | TotalCPU(s) | 我算 TotalCPU/3600 | A 表值 | 一致 |
|---|---:|---:|---:|---|
| 3650157_0 | 8 271 | 2.297500 | 2.297500 | ✔ |
| 3650157_1 | 24 595 | 6.831944 | 6.831944 | ✔ |
| 3657089_0 | 60 895 | 16.915278 | 16.915278 | ✔ |
| 3657089_1 | 61 819 | 17.171944 | 17.171944 | ✔ |
| 3713652_12 | 6 463 | 1.795278 | 1.795278 | ✔ |
| 3713652_13 | 5 242 | 1.456111 | 1.456111 | ✔ |

我还把 `dec_cost_sacct_readonly.txt` 里的 `h:mm:ss` 独立解析成秒再算一遍，与 CSV 的 `total_cpu` **逐位相同**（6/6）。

**(c) `CPUTimeRAW = Elapsed × AllocCPUS`（Lead 指定的 3 行）**

| job | Elapsed | AllocCPUS | 乘积 | sacct CPUTimeRAW | 一致 |
|---|---:|---:|---:|---:|---|
| 3657089_0 | 15 492 | 4 | 61 968 | 61 968 | ✔ |
| 3657089_1 | 15 709 | 4 | 62 836 | 62 836 | ✔ |
| 3713652_12 | 1 639 | 4 | 6 556 | 6 556 | ✔ |

⇒ A 拒绝 `CPUTimeRAW` 的理由**成立**：它恒等于 `Elapsed×AllocCPUS`，正是铁律禁止的冒充。

**(d) 账本 `hpc_core_hours` 不是实测 CPU**

| 腿 | cores | hpc_wall_sec | wall×cores/3600 | 账本 hpc_core_hours | 与 TotalCPU 口径差 |
|---|---:|---:|---:|---:|---|
| M_plus | 4 | 15 490.564 | **17.211738** | **17.211738** | +1.753% |
| LiM_plus | 4 | 15 707.493 | **17.452770** | **17.452770** | +1.635% |

⇒ A 的 §3.2 说法**逐位成立**（它写 1.75% / 1.64%，我算 1.753% / 1.635%）。

**(e) 本地段证据（`_probe_local_logs.py`，A 最核心的新发现）**

| 项 | A 声称 | 我实测 | 一致 |
|---|---|---|---|
| M_plus stdout sha256 | `d74c8905…f46a` | `d74c8905…f46a` | ✔ |
| M_plus 行数/字节 | 29 922 / 1 582 433 | 29 922 / 1 582 433 | ✔ |
| LiM_plus sha256 | `32333887…4e64c` | `32333887…4e64c` | ✔ |
| LiM_plus 行数/字节 | 26 146 / 1 401 113 | 26 146 / 1 401 113 | ✔ |
| `TOTAL RUN TIME` 命中 | 0 / 0 | 0 / 0 | ✔ |
| `CPU time` 命中 | 0 / 0 | 0 / 0 | ✔ |
| Opt 圈数 / HURRAY | 38、34 / 各有 1 | 38、34 / 各 1 | ✔ |
| 逐圈计时条数 | 37 / 33 | 37 / 33 | ✔ |
| 逐圈合计 | 21 888.195 / 6 714.771 s | 21 888.195 / 6 714.771 | ✔ |
| median / min / max | 208.300 / 123.134 / **12 984.900**；205.818 / 122.621 / 266.254 | 完全相同 | ✔ |
| 剔除 2 个离群后 | 35 圈 7 263.596 s | 35 圈 7 263.596 | ✔ |
| 中断位置 | 94 (of 102)、67 (of 108) | 末行正是这两句 | ✔ |
| `Number of displacements` | `108 - 6`、`114 - 6` | 完全相同 | ✔ |
| 输入行 | `! wB97X-D4 def2-TZVPD Opt NumFreq SMD(acetonitrile) TightOpt TightSCF SlowConv` | 逐字相同（M_plus `xyzfile 1 2`、LiM_plus `1 1`） | ✔ |
| `%pal nprocs 4` | 4 线程 | 命中 1 次，nprocs 4 | ✔ |

⇒ **A 关于"本地 Opt 收敛、NumFreq 被杀、无合规成本数"的整条论证成立**，`MISSING` 判定正确，且它明确拒绝用逐圈墙钟求和（7263.596 s 只作为"存在过计算"的诊断）。

**(f) 归因分裂（A 的第二个实质发现，我独立复算）**

| 判据 | NumFreq 3657089 | AnFreq 3713652 | 已安装/账本值 | 指向 |
|---|---|---|---|---|
| canonical job.log sha | hpc.out `39b597de` | `b09cf22c` / `3c85273a` | `b09cf22c` / `3c85273a` | **AnFreq** |
| .hess sha | `df7815a0` / `1b201a94` | `9867604a` / `ba88b466` | `9867604a` / `ba88b466` | **AnFreq** |
| lowest_freq_cm1 | **71.42 / 39.45** | **61.38 / 57.67** | 61.38 / 57.67 | **AnFreq** |
| `anfreq_log` 字段 | — | `hpc_runs/DEC_*/job.log` | 同 | **AnFreq** |
| 账本 hpc_wall_sec | **15 490.564 / 15 707.493** | 1 637.034 / 1 329.291 | 15 490.564 / 15 707.493 | **NumFreq** |

赔率我复算：15 490.564/1 637.034 = **9.4626×**，15 707.493/1 329.291 = **11.8164×**——与 A 的 9.46× / 11.82× 一致。
⇒ **"成本列的 run 与科学列的 run 不是同一次执行"这一结论成立**，这是本轮最有价值的发现。

**(g) A 自己的 pin 文件 vs 真实文件**：`_probe_pins.py` 校验 `dec_cost_sha256sums.txt` 的 **27 条 pin，0 mismatch**（含 oracle 日志、`.opt`、`.hess`、`.json`、tar、3 个交付物）。

**(h) 结论一致性**：`local_segment_*=MISSING`、`overall_leg_*=PARTIAL`、账本 `cost_status=incomplete`、`wall_sec`/`core_hours` 保持空白——四处互相一致，**没有出现 0、也没有出现 HPC 运行时冒充总量**。`forbidden_substitutions` 列的 6 条禁令我已逐条核对，A 一条都没用。

### 1.4 B 的 manifest 与只读性（`audit_probes.py manifest|readonly|isolation`）

**(a) 19 个哈希独立复算**：`c_inputs_count=17`（全部存在、全部匹配）+ `truth_hashes` 2 条（全匹配）= **19/19 匹配**，与 Lead 自算一致。每个 `C_inputs` 值都是合法 64 位十六进制（`every_input_has_sha256=true`），**不是只有文件名**。

**(b) `code_commit` 是否与 HEAD 矛盾——不矛盾，且可复算**：`_probe_code_commit.py`
```
code_commit = b48e3dd
scripts pinned: 5
all declared hashes reproduce at code_commit: True
code_commit blobs identical to HEAD worktree: True
```
`b48e3dd` 存在、是 HEAD 祖先，审计结束时（HEAD=`0a45075`）其后有 **3** 个提交（`d5fedb5`、`eb29f0d`、`d5f6739`、`0a45075`）；这几个提交**没有改 manifest 里 pin 的 5 个脚本**（`_probe_code_commit.py` 在 `d5f6739` 与 `0a45075` 两个 HEAD 上都是 `all declared hashes reproduce at code_commit: True`）。所以 B 写 `b48e3dd` 是**"生成 manifest 时的代码版本"**，不是"当前 HEAD"，**字段语义正确、无矛盾**。它的 `created_at_utc` 是 `06:29:14Z`，与 `d5fedb5`（14:29:22 +08:00 = 06:29:22Z）对得上。

**(c) `--check-run` 只读性，独立复现**
```
run_wp5_AB_replay.py --check-run --acq-version knn_v1 --run-root <RUN_ROOT>
→ rc=0  "RUN ROOT OK -- ...; replay outputs PENDING_D5_D6 (knn_v1)"
   files 11 → 11，added=[] removed=[] changed=[]，read_only_confirmed=true
```
我比对的是 **sha256 + size + mtime_ns + 文件数**四项，比只比 bytes 更严。

**(d) 数据隔离**
```
learner_view/A_features.csv 列 = name + 12 个 label-free 特征（mw…aux_alpha_bohr3）
learner_banned_column_hits = []      learner_is_label_free = true
evaluator_truth/A_truth.csv 列 = name, task, true_label_ev, label_column（12 行）
physically_separate_dirs = true
```
⇒ **`learner_view/A_features.csv` 不含 `true_ev` / `true_label_ev`，只有 name + 12 特征**，与 Lead 的要求一致；真值只在 `evaluator_truth/`。

**(e) Acquirer 结构上拿不到完整真值**：`Acquirer._assert_blind()` 只在构造时校验 `len(y_vis)==len(visible)` 且拒绝含 `y_all`/`labels_all` 的属性名；我加了反向测试（见 §3 第 4 类）证明"塞入 `y_all`"和"少给一个 visible 标签"都会 assert 失败。

**(f) 另一个正面证据**：`build_wp5_target_pool.py --check --run-root …` → `CHECK OK -- target pool matches; replay outputs PENDING knn_v1,model_v2`，rc=0，且前后快照不变。

---

## 2. 发现的问题（file + line + 复现）

以下按严重度排序。我**没有**改任何一处，只报告。

### F-A1（MEDIUM，A）`dec_cost_reconciliation.csv` 有两行 `source_hash` 不是 `evidence_path` 的哈希

- 位置：`docs/handoffs/wpb5_d3_1_d4_20261211/dec_cost_reconciliation.csv` **第 6 行**（M_plus `hpc_anfreq_3713652_accepted_science`）与 **第 12 行**（LiM_plus 同一 stage）。
- 现象：这两行 `evidence_path = work/hpc_anfreq_cohort_20261016/hpc_runs/DEC_*/job.log`，但 `source_hash` 填的是 **`.hess`** 的哈希：
  - 第 6 行 `9867604a…` 实际属于 `work/wp2prod/DEC/M_plus/DEC_M_plus.hess`（134 751 B）
  - 第 12 行 `ba88b466…` 实际属于 `work/wp2prod/DEC/LiM_plus/DEC_LiM_plus.hess`（149 747 B）
  - 而 `job.log` 的真实哈希是 `b09cf22c…` / `3c85273a…`

复现：
```
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py cost
→ 12 行里 10 行 sha_match=true，2 行 sha_match=false：
   hpc_anfreq_3713652_accepted_science (M_plus)   declared 9867604a…  actual b09cf22c…
   hpc_anfreq_3713652_accepted_science (LiM_plus) declared ba88b466…  actual 3c85273a…
```
- 影响：**不是造假**——两个哈希都真实存在且都指向同一次 AnFreq 执行的产物（日志与 Hessian），A 的 `dec_cost_evidence_index.json` 里也确实分列了 `job.log` 与 `job.hess` 两条记录（各自哈希正确）。问题是**同一行的 `evidence_path` 与 `source_hash` 不同源**，下游若按"路径→哈希"校验会得到 2/12 失败。t47 的验收要求是"逐行验 evidence_path 真实存在且 sha256 匹配"，按**字面**标准这 2 行不过。
- 建议（一行修）：把这两行 `evidence_path` 改成对应的 `.hess`，或把 `source_hash` 改成 `job.log` 的哈希并另加 `hess_sha256` 字段。

### F-A2（LOW-MEDIUM，A）同名文件两种 schema，字段名撞车

- `docs/handoffs/.../dec_cost_reconciliation.csv`（A，**15 列 / 12 行**）与
  `outputs/.../wpb5_full12_20261211/cost_provenance/dec_cost_reconciliation.csv`（B，**8 列 / 2 行**）
- B 这份是 `build_wp5_target_pool.py:431 write_cost_provenance()` 生成的摘要，语义是"每腿一行、HPC 部分单列"；A 那份是"每腿 6 段"的取证表。两者**同名不同义**，且 B 那份被写进 manifest 的 `F_outputs.cost_provenance.reconciliation`（`WPB5_FULL12_RUN_MANIFEST.json:75,194`）。
- 影响：任何人 `grep dec_cost_reconciliation.csv` 都可能读错文件；B 的 8 列表**不含** `evidence_path`/`source_hash`，因此它本身**无法自证**，只能靠 A 的 15 列表。建议 B 那份改名 `dec_cost_coverage_rows.csv`。

### F-A3（LOW，环境）现有测试套件会刷历史产物的 mtime

- `tests/test_run_wp5_AB_replay.py:134-139` 对 **`blind_replay/AB_round_summary.csv`** 做 `write_bytes(before+b"tampered\n")` → `--check` → `finally: write_bytes(before)`；
- `tests/test_build_wp5_target_pool.py:137-139` 对 **`blind_replay/target_pool_AB.csv`** 做同样的事。
- 后果：**字节完全复原（sha256 全等，我验证过 4 个 AB 表）**，但 `mtime_ns` 被改动。我的基线校验因此报 `mtime_changed_only = [AB_round_summary.csv, target_pool_AB.csv]`。
- 判定：**不构成"历史产物被改"**（内容是逐字节相同的，git status 也是干净），但它使"只读"在**元数据层面**不成立，也说明"用 mtime 判只读"的检查（B 的 `_snapshot`，见 F-B3）会被自家测试误伤。建议这两个测试改为在 `tmp_path` 副本上做。

### F-B1（MEDIUM，B）`code_commit` 与其 pin 的脚本一致，但 manifest **不是字节可复现的**

- `scripts/production/analysis/build_wp5_target_pool.py:291,541`：`"generated_at_utc"` / `"created_at_utc"` 用 `datetime.now()` 写死进产物。
- 复现：`git show b48e3dd:.../WPB5_FULL12_RUN_MANIFEST.json` 与当前文件对比：
  ```
  old created_at 2026-12-11T06:27:46.422643Z   (manifest sha 5d15a32e…)
  cur created_at 2026-12-11T06:29:14.487477Z   (manifest sha d283939a…)
  A_identity differing keys: ['code_commit', 'created_at_utc']
  ```
- 影响：**任何人重跑生成器都得不到同一个 manifest 哈希**，于是"复算 manifest"只能复算 `C_inputs` 里的 19 个哈希，不能复算 manifest 自身。这是可复现性的真实缺口（不是错误，但必须在验收里写明）。建议把 `created_at_utc` 改为从环境变量/固定输入注入。

### F-B2（MEDIUM，B）`learner_truth_separation` 是**黑名单**，改个列名就能泄漏真值

- 位置：`scripts/production/analysis/build_wp5_target_pool.py:717-721`
  ```python
  forbidden = {c for c in header
               if c in ("true_ev", "true_label_ev", "label_S_f_ev",
                        "label_D_coord_ev", "label_S_Li_ev")}
  ```
- 我用探针把真值以列名 **`y_ev`** 写进 `learner_view/A_features.csv`（12 行全部填入真实 `true_label_ev`），再跑 `validate_run_root()`：
  ```
  python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_separation_gap.py
  → attack1 (col named 'y_ev'):
     overall: PASS | learner_truth_separation ok: True | detail: learner_bad=[] truth_ok=True
  ```
- 影响：D4 的"数据隔离"目前是**命名约定**，不是**结构约束**。当前 12 个特征名是固定的，因此**现状没有泄漏**；但这条检查挡不住一次改名/加列。建议改为**白名单**（`header == ['name'] + FEATURE_COLUMNS`，即 B 自己 `_pool()` 在 `run_wp5_AB_replay.py:174-177` 已经做的 12 列强校验），或直接比对 learner 的 sha256 是否等于 `_feature_rows()` 的重算结果。

### F-B3（MEDIUM，B）`check_read_only` 只比 `size + mtime_ns`，同尺寸改写可绕过

- 位置：`scripts/production/analysis/build_wp5_target_pool.py:648-654`（`_snapshot`）与 `:780-781`
- 复现：写入 `AAAA` → 记录快照 → 改写为 `BBBB`（同尺寸）→ 用 `os.utime` 复原 mtime → 快照比较：
  ```
  attack2 (same-size write + restored mtime):
     snapshot equal: True -> blindness: True
  ```
- 影响：`check_read_only` 能证明"没新增/没删除/没改大小/没改 mtime"，**不能**证明"内容没变"。建议 `_snapshot` 加 `_sha256(p)`（我自己的只读探针就是四项全比）。

### F-B4（LOW，B）`learner_view` 的行数/分子集未与 pool 对账

- `validate_run_root` 只检查 truth 侧 `len(rows)==12`（`:726`），learner 侧只查表头黑名单（`:717`），**没有**校验 learner 的 12 个 `name` 是否等于 pool 的 12 个 target（`target_pool_shape` 只查 pool）。
- 现状是巧合成立（A/B 各 12 行，我核过 `learner rows=12 / pool rows=12`），但少一个分子或错序不会被发现。建议补 `set(learner.name) == set(pool[task].name)`。

### F-B5（MEDIUM，B，新提交 `0a45075` 引入）新增的 `wp2_strict48_baseline` 哈希**不受任何校验保护**

- 位置：`outputs/.../wpb5_full12_20261211/WPB5_FULL12_RUN_MANIFEST.json:56-67`（`B_scientific_contract.wp2_strict48_baseline`，由 `0a45075 "D4: bind WP2-STRICT-48 baseline into the run manifest"` 加入）
- 该块声明了 `acceptance_report_sha256` 与 `acceptance_gates_sha256` 两个哈希，但这两个路径**不在 `C_inputs` 里**（我核过：`report in C_inputs: False`，`gates in C_inputs: False`，`C_inputs` 仍是 17 条）。
- 而 `validate_run_root` 的 `input_hashes` 检查**只遍历 `C_inputs`**（`build_wp5_target_pool.py:686-693`），因此这两个哈希是**装饰性的**。
- 复现（`_probe_extra_pins.py`）：把两个哈希都改成 `0`×64，run root 仍然 `PASS`：
  ```
  baseline overall: PASS
  after zeroing BOTH strict48 hashes:
     overall: PASS
     problems: []
     -> validator is blind to them: True
  ```
- 现状说明（对 B 公平）：我**独立复算过这两份文件的真实哈希**，与 manifest 声明**完全一致**（`8594c5b1…`、`29df8621…`），所以**当前没有错误**；问题在于"写进 manifest 的承诺无法被 manifest 自己的校验器验证"。
- 建议：把这两条加进 `C_inputs`，或让 `validate_run_root` 递归收集任意 `*_sha256` 字段配对校验。

### F-ENV1（MEDIUM，流程/协作）我的审计产物被 B 的提交 `0a45075` 顺带带进版本库

- 现象：`0a45075 "D4: bind WP2-STRICT-48 baseline into the run manifest (D4-04 closed)"` 的声明范围是
  `wpb5_full12_20261211/` 下的 manifest 与两个 validation JSON（3 个路径），但该提交实际含 **16 个路径**，
  多出的 **13 个全是我的审计产物**：`AUDIT_EVIDENCE.json`、`BASELINE_IMMUTABILITY.json`、
  9 个 `_probe_*.py` / `audit_probes.py` / `run_audit.py` / `build_baseline_immutability.py`、
  以及 `tests/test_wpb5_d4_audit_counterexamples.py`。
- 复现（t16 建的工具，正是为这种事准备的）：
  ```
  python scripts/production/validation/check_commit_scope.py --commit 0a45075 \
      --allow d4=outputs/physics_completion/active_learning/wpb5_full12_20261211
  → commit 0a45075: 16 paths (unclassified=13, wp5_ml=3)
    FOREIGN [unclassified] docs/handoffs/.../AUDIT_EVIDENCE.json   (×13)
    VERDICT: FOREIGN=13 (paths outside the declared scope)   rc=1
  ```
- 判定：这是 **f2cd883 事故的同形态复发**（不带路径的 `git commit` 带走整个共享索引），
  只是这次带走的是**审计侧**的文件，不是别人的生产文件——**没有污染任何生产产物，也没有篡改内容**
  （被带入的都是当时磁盘上的真实文件）。
- 但有两个真实后果：
  1. 我的 `AUDIT_EVIDENCE.json` 在后续我自己重跑探针后，变成 `M`（工作树与 `0a45075` 里的版本不同）——
     也就是说**版本库里存着一份"审计中途快照"**，与最终报告的数字**不完全同步**。以最终报告 + 重跑为准。
  2. 提交范围不可再从事后 `git show --stat` 里读出"作者意图"，需依赖 `check_commit_scope`。
- 建议：下一次提交前跑 `check_commit_scope --staged`；审计产物由审计员自己按路径提交。

### F-A4（MEDIUM，流程）Lead 裁决的 caveat **尚未落地**，且 A 的交付物里没有记录裁决

- Lead 裁决要求 `cost_scope` 写 `"superseded-attempt charge: … Do not present it as the cost of the accepted evidence."`
- 实测：`production_cost_ledger.csv` 的 C03 两行 `cost_scope` 仍是原文
  > `HPC segment only; interrupted local Opt/NumFreq runtime unknown. Total wall_sec intentionally blank; do not substitute zero or HPC runtime.`
- 且 A 的 `dec_cost_evidence_index.json` 里 `attribution_split.decision` 仍写
  > `"NOT made by this forensics. Escalated to Lead."`
  ——**裁决已经做出，但 A 的产物停在"待裁决"状态**。
- 判定：**不改账本是正确的**（铁律），但"裁决已下、产物未反映"是一个真实的交付缺口。建议 A 在 `dec_cost_reconciliation.csv` 的 `audit_note` 或 index 的 `attribution_split` 里补一条 `lead_ruling: option_a + required caveat`，并在 §6 建议里把 caveat 原文钉住；账本 `cost_scope` 的改动单独走变更控制。

### F-A5（信息）历史 `AB_round_summary.csv` 里仍有一个**当前代码拒绝产生**的成本数

这是本轮我发现的、最值得 Lead 注意的一条"自相印证"：

- `blind_replay/AB_round_summary.csv` 的 task B 行，`prerequisite_core_hours` 恒为 **`244.440`**（2 240 行，第 642 行起）。
- 我用**旧口径**（`core_hours` 空则回退 `hpc_core_hours`）独立重算 12×(M_tzvpd+M_plus)：得到 **244.440**；用**严格口径**（只认 `cost_status=complete` 且 `core_hours` 非空）重算：**有腿不完整 ⇒ None**。
- 244.440 − 227.229 = **17.211**，正好是 DEC `M_plus` 的 `hpc_core_hours`（17.211738）——**证明这张历史表就是旧 fallback 算出来的**。
- 而修复后的 `run_wp5_AB_replay.py:204-234 _leg_cost()` + `:237-268 prerequisite_cost()` 现在返回 `(24, None)`，`replay_one` 生成 `prerequisite_core_hours=''`、`prerequisite_status='MISSING'`（我实跑 `replay_one('B','random',0)` 确认：`{'24'} / {''} / {'MISSING'}`）。
- `--check` 也如实报漂移：`CHECK FAILED -- AB_candidate_rounds.csv drifted`（rc=1）。

**判定**：这**不是** B 的错，也不是 D0–D3 的错（修复在 `e0734aa`，历史表在 `3a8f092`，2026-10-28，早于修复）。但它意味着两件事，请 Lead 明确：
1. `tests/test_wp5_cost_semantics_handoff.py:123`（`assert len(b_pre)==1 and float(b_pre.pop())>0`）**之所以通过，是因为它读的是这张未重算的历史表**；一旦 D5/D6 用修复后的代码重出表，`prerequisite_core_hours` 会变成空串，`float("")` 会**抛 ValueError**，这条测试就会红。届时需要同步改测试（改成"要么有数、要么 MISSING 且值为空"）。
2. 任何引用 `244.440` 作为"B 前置成本"的下游，都在引用一个**当前代码认为不可追溯**的数。这与 §G_cost 的 `b_prerequisite.total_core_hours = MISSING` **直接冲突**（`WPB5_FULL12_RUN_MANIFEST.json:233-237`）。建议在 D5 重出表前，明确"历史 244.440 是旧口径留痕、不得用于节省量计算"。

---

## 3. 新增反例测试（`tests/test_wpb5_d4_audit_counterexamples.py`，21 条全绿）

覆盖要求的 6 类，每条都**真的去构造反例**，不是复述 A/B 的说法：

| 类 | 测试 | 反例构造方式 |
|---|---|---|
| **1 历史产物隔离** | `test_new_run_root_never_resolves_onto_the_historical_directories`、`test_historical_tables_are_byte_identical_to_the_committed_blobs` | 断言 `output_paths(v, RUN_ROOT).dir` 既不等于也不包含 `blind_replay/`、`blind_replay_model_v2/` 于其祖先链；并把 3 个 AB 表与 `HEAD:...` blob 逐字节比对 |
| **2 Manifest** | `test_a_changed_input_makes_the_check_fail`、`test_a_hash_mismatch_in_the_manifest_fails`、`test_a_missing_model_field_fails`（3 参数）、`test_check_run_reports_failure_on_a_drifted_version_protocol` | 在**私有副本**上：改被 pin 文件字节 / 把哈希改成 `0`×64 / 删 `E_protocol`、`executed_models`、`hyperparameters` / 伪造协议漂移的版本 index → 全部必须 `FAIL` |
| **3 只读** | `test_check_is_read_only_and_byte_identical`、`test_check_run_is_read_only_on_a_private_copy`、`test_pool_check_is_read_only_on_a_private_copy` | 比对 **file 数 + 每文件 (size, mtime_ns, sha256)** 三元组，前后全等 |
| **4 数据隔离** | `test_learner_view_carries_no_truth_column`、`test_truth_lives_only_in_evaluator_truth`、`test_the_acquirer_cannot_hold_the_full_label_vector`、`test_unqueried_candidates_carry_no_truth_value` | 表头白名单（13 列）；truth 12 行非空；塞 `y_all` 与截断 `y_vis` 都必须 assert 失败；**实跑 `replay_one(isolate_truth=True)`** 断言 `queried=0` 的行 `true_ev` 全为空，且 `isolate_truth=False` 的对照组确实非空 |
| **5 成本传播** | `test_dec_incomplete_keeps_the_prerequisite_total_missing`、`test_hpc_partial_stays_in_its_own_field`、`test_task_a_has_no_prerequisite`、`test_a_complete_ledger_still_yields_a_number` | `(24, None)` 必须同时成立；`complete_total_core_hours` 必须为空、`known_hpc_partial_core_hours` 必须有值；**对照组**：把账本改成全 complete 后必须给出正数（防止"永远 None 也通过"） |
| **6 版本隔离** | `test_the_two_versions_have_distinct_manifests_but_one_pool`、`test_unknown_acquisition_version_is_refused` | knn_v1/model_v2 的 `acquisition_version` 不同、**target_pool 哈希相同**、输出目录互不包含；`model_v3` 必须 `ValueError` |

运行（系统 python）：
```
python -m pytest -q -p no:cacheprovider tests/test_wpb5_d4_audit_counterexamples.py
→ 21 passed
```
与既有 102 条合并：**123 passed**（无相互污染）。

---

## 4. 未验证（UNVERIFIED）——如实标注，不写 PASS

| 项 | 为什么没做 | 影响 |
|---|---|---|
| **UNVERIFIED** 亲自 ssh 复跑 `sacct` | 只读权限在 A 手里；我用的是 A 的 `dec_cost_sacct_readonly.txt`，**但对它的内部算术做了独立复算**（h:mm:ss→s、TotalCPU/3600、CPUTimeRAW 恒等式全部自洽） | 若 A 的捕获本身被篡改，我查不出来；但 6 个数的算术一致性 + 与 ORCA `TOTAL RUN TIME` 交叉验证（15 490.564 / 15 707.493 / 1 637.034 / 1 329.291 全部对上）使伪造概率低 |
| **UNVERIFIED** 重跑 D5/D6 的 A/B replay 重出 `AB_*` 四表 | 属 D5/D6 范围，单次 20 repeats × 4 模型 × 4 baseline 计算量大；且会改写历史目录 | 因此 F-A5（历史表仍是旧口径）只是**用算术反推**证明，没有"新表长什么样"的实测 |
| **UNVERIFIED** `strict48_v2` 的 48/48 验收门**内容**正确性 | manifest 新增块（`:56-67`）引用的两份文件哈希我**已独立复核匹配**（`8594c5b1…`、`29df8621…`），commit `ffb84dd` 存在；但**校验器不校验它们**（见 F-B5） | 我没有审阅 gates 的判据本身、也没有验证 48/48 的物理正确性 |
| **UNVERIFIED** `blind_replay_model_v2` 的 4 个产物是否与 knn_v1 在数值上可比 | 需重跑 | 我只验证了"目录独立、manifest 不同、共享同一 pool 哈希"（版本隔离），**没有**验证两者数值差异的解释 |
| **UNVERIFIED** 现有 102 条测试在**干净 clone**（无 `work/`）下的行为 | 本机有 12 GB `work/`；`test_wp5_cost_semantics_handoff.py:30-35` 有 `skip` 保护 | 干净 clone 上这条会 skip 而非 fail，属已知设计，但我没实测 |

---

## 5. 复跑清单（一条命令拿全部证据）

```bash
cd 电解液溶剂HB-Code

# 0) 基线（若 BASELINE_IMMUTABILITY.json 不存在才 build；否则只 verify）
python docs/handoffs/wpb5_d3_1_d4_20261211/build_baseline_immutability.py --verify

# 1) 102 项基线
python -m pytest -q -p no:cacheprovider tests/test_build_wp5_target_pool.py \
  tests/test_wp5_model_preflight.py tests/test_wp5_formal_models.py \
  tests/test_wp5_acquisition_v2.py tests/test_wp5_acquisition_model.py \
  tests/test_wp5_model_execution.py tests/test_wp5_model_axis_invariants.py \
  tests/test_wp5_cost_semantics_handoff.py tests/test_wp5_prerequisite_cost.py \
  tests/test_wp5_v3_corrections.py tests/test_run_wp5_AB_replay.py \
  tests/test_wp5_blind_replay_v2.py tests/test_wp5_run_manifest.py \
  tests/test_d7_consumer_guard.py

# 2) 21 条新反例
python -m pytest -q -p no:cacheprovider tests/test_wpb5_d4_audit_counterexamples.py

# 3) 全部独立探针（12 个，落盘 AUDIT_EVIDENCE.json）
python docs/handoffs/wpb5_d3_1_d4_20261211/run_audit.py
```

单点复跑：
```
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py cost
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py manifest
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py readonly
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py isolation
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py baseline-verify
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_code_commit.py
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_separation_gap.py   # F-B2/F-B3 的反例
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_pins.py             # A 的 27 条 pin
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_extra_pins.py        # F-B5 的反例
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_git_immutability.py # 32 文件 vs HEAD blob
```

---

## 6. 审计产物清单

| 文件 | 说明 |
|---|---|
| `AUDIT_REPORT.md` | 本报告（总报告：基线 + A + B + 反例测试 + 未验证项） |
| `AUDIT_A_COST.md` | **A 部分独立成篇**：DEC 成本取证的逐条复核（六个数 / CPUTimeRAW / 记账约定 / 本地段 / 归因分裂 / F-A1·A2·A4·A5） |
| `AUDIT_B_MANIFEST.md` | **B 部分独立成篇**：manifest 与只读性（19 哈希 / code_commit / check-run 只读 / 数据隔离 / F-B1…B5 / F-ENV1） |
| `AUDIT_EVIDENCE.json` | 12 个探针的原始 JSON 输出（每条结论的数字来源） |
| `BASELINE_IMMUTABILITY.json` | 32 个历史产物的 sha256 + size + mtime_ns 基线 |
| `build_baseline_immutability.py` | 基线生成/校验（`--verify`） |
| `audit_probes.py` | cost / manifest / readonly / isolation / baseline-verify 五个探针 |
| `run_audit.py` | 一次跑完 12 个探针并落盘 `AUDIT_EVIDENCE.json` |
| `_probe_code_commit.py` | `code_commit` 与其 pin 的脚本 blob 一致性 |
| `_probe_local_logs.py` | 本地 DEC stdout 的逐圈计时/收敛/中断复算 |
| `_probe_input_line.py` | 本地日志的 `INPUT FILE` / `%pal` 取证 |
| `_probe_pins.py` | A 的 `dec_cost_sha256sums.txt` 27 条 pin 校验 |
| `_probe_separation_gap.py` | F-B2（黑名单）与 F-B3（只比 size/mtime）的攻击复现 |
| `_probe_extra_pins.py` | F-B5（新增 `wp2_strict48_baseline` 哈希不被校验）的攻击复现 |
| `_probe_git_immutability.py` | 32 个基线文件 vs `HEAD` blob 逐字节比对 |
| `tests/test_wpb5_d4_audit_counterexamples.py` | 21 条反例测试（6 类） |

*审计时间 2026-12-11 14:22–16:40（+08:00）。只读审计：未改生产代码、未改历史产物、未提交任何计算。*
