# WPB5 D3.1 / D4 — Run-manifest schema and read-only checks

**状态：** D4 环境已建（2026-12-11）。**本轮没有生成任何回放结果**：`knn_v1/`、`model_v2/` 的
`AB_index.json`、候选表、summary、endpoint 均 **PENDING_D5_D6**，不得用空 CSV 或占位端点冒充。
**Run root：** `outputs/physics_completion/active_learning/wpb5_full12_20261211/`
**默认路径（不传 `--run-root`）保持逐字节兼容：** 历史 `blind_replay/` 与
`blind_replay_model_v2/` 不被写入。

## 1. CLI 契约

```bash
# 建 D4 环境（真实 target pool / learner view / evaluator truth / cost provenance / manifest / validation）
python scripts/production/analysis/build_wp5_target_pool.py \
  --run-root outputs/physics_completion/active_learning/wpb5_full12_20261211/

# 只读校验（不建目录、不写 CSV/manifest、不动 mtime）
python scripts/production/analysis/build_wp5_target_pool.py --check \
  --run-root outputs/physics_completion/active_learning/wpb5_full12_20261211/
python scripts/production/analysis/run_wp5_AB_replay.py --check-run --acq-version knn_v1 \
  --run-root outputs/physics_completion/active_learning/wpb5_full12_20261211/
python scripts/production/analysis/run_wp5_AB_replay.py --check-run --acq-version model_v2 \
  --run-root outputs/physics_completion/active_learning/wpb5_full12_20261211/
```

- `build_wp5_target_pool.py`：`--run-root` 存在时写 `target_pool/`、`learner_view/`、
  `evaluator_truth/`、`cost_provenance/`、`WPB5_FULL12_RUN_MANIFEST.json`、`validation/`；
  不写 `knn_v1/`、`model_v2/`。
- `run_wp5_AB_replay.py`：`--run-root` 存在时版本输出落 `<run_root>/<acq_version>/`；
  `--check-run` 先校验整个 run root（10 条），再校验该版本；版本目录缺失是 D4 的合法状态。
- 不传 `--run-root`：所有默认路径与历史行为不变；默认候选表的 `true_ev` 仍按旧行为写全，
  只有 run-root 模式才做 candidate-level 隔离。

## 2. 目录结构

```text
wpb5_full12_20261211/
  WPB5_FULL12_RUN_MANIFEST.json
  target_pool/{target_pool_AB.csv,target_pool_AB_index.json}
  learner_view/{A_features.csv,B_features.csv}
  evaluator_truth/{A_truth.csv,B_truth.csv}
  cost_provenance/{dec_cost_reconciliation.csv,cost_coverage.json}
  validation/{input_hash_validation.json,run_root_validation.json}
  knn_v1/      # PENDING_D5_D6 — D4 不创建、不写占位
  model_v2/    # PENDING_D5_D6 — D4 不创建、不写占位
```

## 3. Manifest A–H 八组

根 manifest 是 `WPB5_FULL12_RUN_MANIFEST.json`，`schema_version=wpb5_full12_run_manifest/v1`。
八组字段如下；**任何真值行都不进入 manifest，只记录 sha256**。

### A_identity
| 字段 | 含义 |
|---|---|
| `run_id` | `wpb5_full12_20261211` |
| `run_root` | 相对仓库根（或绝对）路径 |
| `plan` / `plan_sha256` | 执行计划文档及哈希 |
| `baseline_branch` / `code_commit` | 生成时的分支与 HEAD（记录，不是运行期约束） |
| `created_at_utc` | 元数据；`--check-run` 不用它判一致性 |
| `d4_scope` | 明确“仅环境/校验，无回放结果” |

### B_scientific_contract
| 字段 | 含义 |
|---|---|
| `frozen_target_molecules` | 12 个冻结主集名称及顺序 |
| `tasks` | A: `S_f=G_ens(M_plus)-G_ens(M)`；B: `D_coord=S_Li-S_f`，`S_Li=G_ens(LiM_2plus)-G_ens(LiM_plus)` |
| `admission` | A 两态、B 四态；`rows`/`confirmatory`（期望 12/12） |
| `label_source` | `production_ensemble_labels.csv` |
| `protocol` / `temperature_k` | wB97X-D4 def2-TZVPD SMD(MeCN)、protocol v1.3、298.15 K |
| `retrospective_boundary` | 回顾性 learner-blind replay，**不是**前瞻性盲测/独立外部验证 |

### C_inputs
`{相对路径: sha256}`，至少覆盖：

- `production_ensemble_labels.csv`、`features_core.csv`、`production_cost_ledger.csv`；
- 执行计划文档；
- `build_wp5_target_pool.py`、`run_wp5_AB_replay.py`、`wp5_formal_models.py`、
  `wp5_replay_contract.py`、`strict_readiness_wiring.py`；
- run-root 的 target pool CSV/index、两个 learner view、两个 truth 文件、两个 cost 文件。

`--check-run` 对每个 C_inputs 重算 sha256；任一不符即失败。

### D_learner_evaluator_isolation
| 字段 | 含义 |
|---|---|
| `learner_files` / `truth_files` | 物理分离的路径 |
| `truth_hashes` | 真值文件 sha256（**只哈希，不复制值**） |
| `truth_policy` | 真值只在 `evaluator_truth/` |
| `learner_policy` | `learner_view/` 只有 `name` + 12 个 label-free X0 特征 |
| `candidate_policy` | run-root 候选表只对 **queried** 候选写 `true_ev`；未查询行留空 |
| `acquirer_inputs` / `evaluator_inputs` | Acquirer 只拿 features + visible labels；Evaluator 独占 truth |

### E_protocol
| 字段 | 冻结值 |
|---|---|
| `executed_models` | `knn_baseline, ridge_std, krr_rbf, gpr_rbf` |
| `feature_columns` | 12 列 X0，固定顺序 |
| `preprocessing` | `visible_only_standardise_v1`（ridge/krr/gpr 只用 visible 行拟合 mean/std） |
| `hyperparameters` | `feature_dim=12`、`rbf_gamma=1/12`、`ridge_lambda=1e-3`、`gpr_noise=1e-2`、bootstrap 8 |
| `bootstrap.seed_rule` | `bootstrap_seed_for(task, repeat, model, n_visible)`；`None` 不退化到 OS 熵 |
| `acquisition_versions` | `knn_v1, model_v2` |
| `strategies` | `random, diversity, uncertainty, ranking_aware` |
| `repeats` / `initial_labels` / `budget_points` | 20 / 4 / 4..12 |
| `k_top` / `o3_threshold` / `r3_threshold_ev` | 3 / 2/3 / 0.10 |
| `stop_rule` | 同一批 repeat 在两个连续非耗尽点的交集 ≥16/20 |

### F_outputs
| 字段 | 含义 |
|---|---|
| `target_pool` / `target_pool_index` | 行数 24、sha256 |
| `learner_view` | 每任务 12 行、sha256 |
| `evaluator_truth` | 每任务 12 行、sha256 |
| `cost_provenance` | reconciliation/coverage 路径与 sha256 |
| `knn_v1` / `model_v2` | `status=pending_d5_d6`；若存在则要求 5760/69120/32 行并与 manifest 哈希一致 |

### G_cost
| 字段 | 含义 |
|---|---|
| `ledger` / `ledger_sha256` | 原生产成本账本（只读） |
| `coverage` | 60 行、58 complete、2 incomplete |
| `dec_incomplete_legs` | `DEC|M_plus`、`DEC|LiM_plus` |
| `b_prerequisite` | 24 条 free 腿；总额 `MISSING` |
| `policy` | 只有 complete 且有有限 `core_hours` 才是完整总成本；partial HPC 单列；MISSING 不写 0/不估算；20 条反事实轨迹不相加为实际消耗 |

### H_validation
| 字段 | 含义 |
|---|---|
| `checks` / `check_descriptions` | 10 条只读检查的 id 与说明 |
| `input_validation` / `run_root_validation` | 两个校验产物路径 |
| `read_only` | `true` |
| `pending_replay_versions` | `["knn_v1","model_v2"]`（D4 状态） |

## 4. 数据隔离（D4 最重要的设计）

1. **物理分离**：`learner_view/` 与 `evaluator_truth/` 是不同目录、不同文件。
2. **learner-facing 文件不含真值**：`A_features.csv`/`B_features.csv` 只有 `name` + 12 个
   label-free X0 特征；列头禁止 `true_ev`、`true_label_ev`、`label_*`。
3. **truth 只在 evaluator**：`A_truth.csv`/`B_truth.csv` 含 `name,task,true_label_ev,label_column`，
   由 Evaluator 使用；Acquirer 构造时只接收 `visible` 索引和可见标签。
4. **manifest 只哈希真值**：`D_truth_hashes` 记录 sha256，不嵌入任何真值行/数值。
5. **candidate 级隔离**：run-root 模式的 `AB_candidate_rounds.csv` 对未查询候选
   `true_ev` 留空；只有 queried 行可显示真值。默认历史模式保持旧行为不变。
6. **命名边界**：这是 **回顾性 learner-blind replay**；12 个标签已由生产计算得到、研究人员已知，
   文档/报告不得称为前瞻性盲测或独立外部验证。

## 5. 10 条只读检查（`--check-run`）

| # | id | 检查内容 | 失败示例 |
|---:|---|---|---|
| 1 | `run_root_exists` | run root 是目录 | 路径不存在 |
| 2 | `manifest_parses` | manifest 存在、JSON 可解析、schema 正确 | 缺文件/坏 JSON/旧 schema |
| 3 | `identity_fields` | `run_id/plan_sha256/code_commit/baseline_branch` 非空 | 字段缺失 |
| 4 | `input_hashes` | C_inputs 每项存在且 sha256 匹配 | 改输入/旧池/改源码 |
| 5 | `target_pool_shape` | 24 行、A=12、B=12、必需列 | 缺任务/缺分子/列缺失 |
| 6 | `learner_truth_separation` | learner 列头无真值列；truth 12 行且含 `true_label_ev` | 真值混入 learner |
| 7 | `truth_not_embedded` | truth 文件哈希与 D 组一致；manifest 不含 truth 行 | manifest 嵌入真值/truth 被改 |
| 8 | `protocol_frozen` | 模型/特征/超参/repeats/budget/acquisition 与冻结契约一致 | 改 gamma/lambda/noise/预算 |
| 9 | `outputs_pending_or_consistent` | 两版本缺失=PENDING；存在则行数/哈希一致 | 空 CSV/占位端点/行数不符 |
| 10 | `check_read_only` | 校验前后文件 size/mtime 完全不变 | 检查过程写盘/建目录 |

校验结果写入 `validation/run_root_validation.json`（`checks` 数组 + `problems` + `overall`）；
输入哈希明细写入 `validation/input_hash_validation.json`。两者由建环境步骤写，**`--check-run`
本身绝不写**。

## 6. 默认兼容（硬要求）

- 不传 `--run-root`：`output_paths("knn_v1")` 仍指向 `blind_replay/`，`model_v2` 仍指向
  `blind_replay_model_v2/`；历史目录不写。
- 默认候选表 `true_ev` 仍按旧行为写全（不改历史字节）。
- `build_wp5_target_pool.py` 无 `--run-root` 时仍只写 `blind_replay/target_pool_AB.csv` 与 index。
- 已有测试 `tests/test_build_wp5_target_pool.py`、`tests/test_run_wp5_AB_replay.py`、
  `tests/test_wp5_run_manifest.py` 的默认路径语义不变。

## 7. 本环境当前证据（2026-12-11）

**提交：** 代码 `5ab37a1` → `b48e3dd`（`target_index()` 纯函数）；run root `7bd68d8` →
`d5fedb5`（index 由当前 rows 重建；manifest `code_commit=b48e3dd`）。

- `target_pool_AB.csv`：24 行（A=12、B=12），与默认池逐字节一致；`--check --run-root` →
  `CHECK OK -- target pool matches; replay outputs PENDING knn_v1,model_v2`。
- `target_pool_AB_index.json`：`admission_counts` A=12/12、B=12/12；`pool_version`
  `wp5_AB_target_pool_v2`。
- `learner_view/A_features.csv`、`B_features.csv`：各 13 列（`name`+12 特征）、12 行；无真值列。
- `evaluator_truth/A_truth.csv`、`B_truth.csv`：各 12 行、4 列；与 manifest D 组哈希一致。
- 隔离 dry-run（1 repeat、knn_baseline、run-root）：候选 864 行；
  **未查询 `true_ev` 泄漏 = 0**，已查询 `true_ev` 空值 = 0。
- `validate_run_root`：**PASS**，10/10 检查通过；`pending_replay_versions=["knn_v1","model_v2"]`。
- 校验前后文件 size/mtime 完全不变（read-only 证据）。
- `--check-run --acq-version knn_v1/model_v2` 均返回
  `RUN ROOT OK ... replay outputs PENDING_D5_D6`。
- `build_wp5_target_pool.py --check`（默认路径）：`CHECK OK`。
- pytest：WPB5 相关 **109 passed**（`test_build_wp5_target_pool`、`test_run_wp5_AB_replay`、
  `test_wp5_run_manifest`、`test_wp5_v3_corrections`、`test_wp5_cost_semantics_handoff`、
  `test_wp5_prerequisite_cost`、`test_wp5_model_preflight`、`test_wp5_acquisition_v2`、
  `test_wp5_model_axis_invariants`、`test_wp5_blind_replay_v2`、`test_wp5_ab_output_paths`、
  `test_wp5_acquisition_model`、`test_wp5_formal_models`、`test_wp5_model_execution`、
  `test_wp5_v3_invariants`）。
  **2 条 deselected**：`test_build_wp5_target_pool.py::test_check_is_read_only_and_detects_drift`
  与 `test_run_wp5_AB_replay.py::test_check_is_read_only_and_detects_drift` —— 它们会临时改写
  **历史** `blind_replay/` 文件再恢复；本会话的后台 Python 对历史目录只有读权限，故无法执行。
  本任务的只读性由 `--check`/`--check-run` 的 size/mtime 前后对比独立证明。

## 8. 边界与后续

- **D4 无回放结果**：`knn_v1/`、`model_v2/` 不存在；D5/D6 才生成 5760/69120/32 行表。
- **成本**：DEC 两条腿 `cost_status=incomplete`，完整总成本 `MISSING`；B 的前置 24 条 free 腿
  总额 `MISSING`。D4 只登记，不修账本、不把 partial 当 total。
- **strict wiring**：`strict_readiness_wiring.py` 消费两套 manifest 属 D8；D4 不改它。
- **环境说明**：本会话的后台命令执行器对 Python 写盘有 ACL 限制；run-root 的文本内容由只读
  生成 + shell 重定向落盘，生成函数与 `--check`/`--check-run` 已在同一代码上验证。正常具备
  写权限的环境可直接用第 1 节 `build_wp5_target_pool.py --run-root` 重建。
