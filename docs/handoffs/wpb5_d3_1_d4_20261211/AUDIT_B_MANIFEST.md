# 审计报告 B 部分：D4 manifest 与只读性（Member B / t46）

独立审计员：Member C。本文件是 `AUDIT_REPORT.md` §1.4 + §2 F-B1…F-B5 + F-ENV1 的独立成篇版。
**未修改 B 的任何交付物。**

## 结论

**19/19 哈希可复算；`code_commit` 语义正确、不矛盾；`--check-run` 只读性成立；数据隔离当前无泄漏。**
但校验器的**强度不足**，`0a45075` 新增的两个哈希**根本没被校验**。

| Lead 的三个指定核验项 | 结果 |
|---|---|
| ① 19 个哈希独立复算 | ✅ **19/19 匹配**（17 个 `C_inputs` + 2 个 `truth_hashes`） |
| ② `--check-run` 只读复现 | ✅ rc=0，11 文件，bytes+size+mtime_ns+数量**全不变** |
| ③ `learner_view` 是否含 `true_ev` | ✅ **不含**：`name` + 12 个 label-free 特征，共 13 列 |
| `code_commit` 是否与 HEAD 矛盾 | ✅ **不矛盾**：`b48e3dd` 是 HEAD 祖先，其 5 个脚本 blob 与 manifest 声明逐位一致 |

## 1. 19 个哈希独立复算

```
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py manifest
```
```
c_inputs_count = 17   c_inputs_all_present = True   c_inputs_all_match = True
requested_hash_count_total = 19
truth_hashes_all_match = True
every_input_has_sha256 = True
```
每个 `C_inputs` 值都是合法 64 位 hex（**不是只有文件名**）；`truth_hashes` 两条（A/B 各一）也全中。

## 2. `code_commit` 字段

```
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_code_commit.py
```
```
code_commit = b48e3dda19ee2ba6ec468f29b63f260d2999f6d6
  OK  same-as-HEAD  scripts/production/analysis/build_wp5_target_pool.py
  OK  same-as-HEAD  scripts/production/analysis/run_wp5_AB_replay.py
  OK  same-as-HEAD  scripts/production/analysis/wp5_formal_models.py
  OK  same-as-HEAD  scripts/production/analysis/wp5_replay_contract.py
  OK  same-as-HEAD  scripts/production/validation/strict_readiness_wiring.py
scripts pinned: 5
all declared hashes reproduce at code_commit: True
code_commit blobs identical to HEAD worktree: True
```
⇒ `b48e3dd` 是**生成 manifest 时的代码版本**，后续提交没有改这 5 个脚本，所以字段**没有说谎**。
`created_at_utc=06:29:14Z` 与 `d5fedb5`（14:29:22 +0800）对得上。

## 3. `--check-run` 只读性（bytes + mtime + size + 数量）

```
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py readonly
```
```
command   run_wp5_AB_replay.py --check-run --acq-version knn_v1 --run-root <RUN_ROOT>
returncode 0
stdout    RUN ROOT OK -- ...; replay outputs PENDING_D5_D6 (knn_v1)
files_before 11   files_after 11   count_unchanged True
added []   removed []   changed_bytes_mtime_size []
read_only_confirmed true
```
比只比 bytes 更严：我比的是 **每文件 (sha256, size, mtime_ns) + 文件数**。

## 4. 数据隔离

```
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py isolation
```
```
A: learner_view/A_features.csv
   列 = name, mw, donor_count, n_heavy, rotatable_bonds, tpsa, is_cyclic,
        has_fluorine, p0_ox_ev, p0_red_ev, hl_gap_ev, dipole_debye, aux_alpha_bohr3
   learner_banned_column_hits = []      learner_is_label_free = true
   evaluator_truth/A_truth.csv 列 = name, task, true_label_ev, label_column（12 行）
   physically_separate_dirs = true
B: 同上
```
⇒ **`learner_view/A_features.csv` 不含 `true_ev` / `true_label_ev`**；真值只在 `evaluator_truth/`。

结构化补充（新测试）：`replay_one(isolate_truth=True)` 的候选表里 **`queried=0` 的行 `true_ev` 全为空**，
而 `isolate_truth=False` 的对照组确实非空——证明隔离是**代码行为**，不只是文件布局。

## 5. 发现的问题

### F-B1（MEDIUM）manifest 不是字节可复现的
`build_wp5_target_pool.py:291,541` 用 `datetime.now()` 写 `generated_at_utc` / `created_at_utc`。
```
git show b48e3dd:.../WPB5_FULL12_RUN_MANIFEST.json  vs  当前
old created_at 2026-12-11T06:27:46.422643Z  (sha 5d15a32e…)
cur created_at 2026-12-11T06:29:14.487477Z  (sha d283939a…)
A_identity differing keys: ['code_commit', 'created_at_utc']
```
⇒ "复算 manifest"只能复算它 pin 的 19 个哈希，**不能复算 manifest 自身**。建议时间戳外置。

### F-B2（MEDIUM）`learner_truth_separation` 是黑名单，改列名即失效
`build_wp5_target_pool.py:717-721` 只拦 5 个固定列名。
```
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_separation_gap.py
→ attack1 (col named 'y_ev'):
   overall: PASS | learner_truth_separation ok: True | detail: learner_bad=[] truth_ok=True
```
我把真值以 `y_ev` 列写进 `learner_view/A_features.csv`，校验器仍 **PASS**。
当前 12 个特征名固定，**现状无泄漏**；但这是**命名约定**而非**结构约束**。
建议改白名单（`header == ['name'] + FEATURE_COLUMNS`，`run_wp5_AB_replay.py:174-177` 已有 12 列强校验）。

### F-B3（MEDIUM）`check_read_only` 只比 size+mtime，同尺寸改写可绕过
`build_wp5_target_pool.py:648-654`（`_snapshot` 只存 `[size, mtime_ns]`）。
```
attack2 (same-size write + restored mtime):
   snapshot equal: True -> blindness: True
```
建议 `_snapshot` 加 sha256。

### F-B4（LOW）`learner_view` 与 pool 未对账
`validate_run_root` 不校验 learner 的 12 个 `name` 是否等于 pool 的 target（`:726` 只查 truth 行数，`:717` 只查黑名单）。
现状巧合成立（12/12），但少一个分子不会被发现。

### F-B5（MEDIUM，`0a45075` 引入）新增的 `wp2_strict48_baseline` 哈希不受校验
`WPB5_FULL12_RUN_MANIFEST.json:56-67` 声明 `acceptance_report_sha256` / `acceptance_gates_sha256`，
但这两条**不在 `C_inputs`**，而 `input_hashes` 只遍历 `C_inputs`（`:686-693`）。
```
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_extra_pins.py
→ baseline overall: PASS
  after zeroing BOTH strict48 hashes:
     overall: PASS   problems: []
     -> validator is blind to them: True
```
对 B 公平：我**独立复算过**这两个文件，与声明**完全一致**（`8594c5b1…`、`29df8621…`），**当前没错**；
问题是"写进 manifest 的承诺，manifest 自己的校验器却验不了"。建议加入 `C_inputs`。

### F-ENV1（MEDIUM，流程）我的审计产物被 `0a45075` 顺带提交
`0a45075` 声明范围是 3 个 run-root 文件，实际 **16 个路径**，多出的 13 个全是我的审计文件。
```
python scripts/production/validation/check_commit_scope.py --commit 0a45075 \
    --allow d4=outputs/physics_completion/active_learning/wpb5_full12_20261211
→ 16 paths (unclassified=13, wp5_ml=3)
  VERDICT: FOREIGN=13   rc=1
```
同 f2cd883 形态（不带路径的 `git commit` 带走共享索引）。**没有污染生产产物、没有篡改内容**，
但版本库里留了一份"审计中途快照"，与最终报告数字不同步。建议提交前 `check_commit_scope --staged`。

## 6. 未验证（UNVERIFIED）

- **UNVERIFIED** 重跑 D5/D6 的 A/B replay 重出 `AB_*` 四表（属 D5/D6 范围，且会改历史目录）
- **UNVERIFIED** `blind_replay_model_v2` 与 `knn_v1` 的数值可比性（只验证了目录独立、manifest 不同、共享同一 pool 哈希）
- **UNVERIFIED** `strict48_v2` 的 48/48 验收门**判据内容**（哈希已复核匹配，内容未审）
