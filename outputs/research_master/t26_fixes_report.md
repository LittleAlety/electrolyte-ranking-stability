# t30 — Step 5 Prioritized Execution：t26 QC findings 修复报告

**日期：** 2026-11-30 · **范围：** plan.txt Step 5（优先完成 t26 审计发现的 QC 修复）
**约束：** 不改冻结表、不追溯改写既有 label；F6 属口径变更（Lead t30 已授权）。

## 1. 修复清单

| ID | 级别 | 修复 | 测试 | 状态 |
|---|---|---|---|---|
| F1 | HIGH | `coerce_status("pass")` 不再升级：legacy 声称词 `true`/`pass` ⇒ `UNKNOWN`，`false`/`fail` ⇒ `FAIL`；新增 `legacy_status()` 与 `qc_fields` 的 legacy 分支 | `test_legacy_pass_word_is_never_upgraded`、`test_qc_fields_never_upgrades_a_legacy_true_claim` | ✅ |
| F2 | HIGH | `build_wp2_closure` 产出门要求 `imaginary_modes == "0"`（空串不再当 0）；detail 区分 missing / non_zero | `test_closure_gate_rejects_empty_set_empty_imaginary_and_unfrozen_tier` | ✅ |
| F4 | HIGH | 两个验收门都加非空守卫：`bool(produced_rows)` / `len(all_production) > 0`；`all([])==True` 不再真空通过 | 同上 + `test_emit_checks_guard_empty_set_and_require_frozen_tier` | ✅ |
| F5 | MEDIUM | 第四态 `evaluate_hurray_strict_table` 新增 `orca_terminated_normally`/`scf_converged`：缺失 ⇒ `UNKNOWN/HURRAY_FIELDS_MISSING`；False ⇒ `FAIL/HURRAY_ABNORMAL_TERMINATION` 或 `HURRAY_SCF_NOT_CONVERGED` | `test_hurray_leg_with_abnormal_termination_is_fail`、`..._unconverged_scf_is_fail`、`..._missing_termination_or_scf_is_unknown` | ✅ |
| F6 | MEDIUM | 验收门加入冻结协议层级与身份正确性：closure `produced_qc_ok` 要求 `protocol_tier(level)=="FROZEN_STANDARD"`；`li_identity_ok` 要求 `identity_label∈{bound,dissociated}` 且与 Li-O 距离一致；emit 新增 `wp2_production_legs_use_frozen_protocol_tier` | `test_closure_gate_..._unfrozen_tier`、`test_closure_li_identity_requires_label_and_distance_consistency`、`test_emit_checks_guard_empty_set_and_require_frozen_tier` | ✅（口径变更） |
| F7 | MEDIUM | 显式 `PASS` 必须绑定 `opt_converged_log_path` / `opt_converged_log_sha256` / `opt_converged_marker`，否则降级 `UNKNOWN/EVIDENCE_MISSING` | `test_explicit_pass_requires_evidence`、`test_qc_fields_prefers_an_explicit_tristate` | ✅ |
| F3 | LOW | `wp2_progress._frozen_accepted` 不再 `row.get("terminated","true")`；terminated 缺键/空 ⇒ 不通过，必须显式 `"true"` | `test_frozen_accepted_requires_explicit_terminated` | ✅ |
| F8 | LOW | `classify_segments` 改为 **FAIL 优先**：后段 FAIL 不被前段 PASS 掩盖 | `test_segment_failure_is_not_masked_by_earlier_pass` | ✅ |
| F9 | LOW | `is_pass` 与 `coerce_status` 共用 `canonical_status`：只容忍首尾空白、不做大小写折叠；`"PASS "` 两者一致，`"pass"` 两者都拒绝 | `test_is_pass_and_coerce_status_agree_on_whitespace` | ✅ |
| F10 | LOW | `build_compute_provenance` 列 `qc_accepted` → `qc_accepted_historical`，新增 `qc_accepted_basis`（历史读、非验收门） | `test_leg_reconciliation.py` 兼容改列 | ✅ |

## 2. 修改文件

- `scripts/production/validation/opt_converged_qc.py`（F1/F5/F7/F8/F9 + 新增 `canonical_status`/`legacy_status`/`has_pass_evidence`/`PASS_EVIDENCE_KEYS`/两个 HURRAY reason code）
- `scripts/production/analysis/build_wp2_closure.py`（F2/F4/F6：`produced_qc_ok`/`li_identity_ok`，门加 frozen tier + identity）
- `scripts/production/ingest/emit_wp2.py`（F4/F6：非空守卫 + `wp2_production_legs_use_frozen_protocol_tier`；import `protocol_tier`）
- `scripts/production/validation/wp2_progress.py`（F3：terminated 缺键不通过）
- `scripts/production/analysis/build_compute_provenance.py`（F10：列名 + basis）
- `scripts/build_physics_completion_batch.py`（由 `emit_wp2.py` 按其 idempotent 工作流重生成，含新 block；**未改 production_qc/ledger**）
- 测试：`tests/test_opt_converged_tristate.py`、`tests/test_wp0b2_tristate_consumers.py`、`tests/test_leg_reconciliation.py`（新增 13 条、更新 4 条）

## 3. 验证

- 目标回归：`tests/test_opt_converged_tristate.py` + `test_wp0b2_tristate_consumers.py` + `test_leg_reconciliation.py` → **85 passed，exit 0**。
- 扩展回归（含 `test_wp2_progress`/`wp2_closure`/`physics_completion_batch`/`baseline_provenance`/`cost_scope_plumbing`/`wp2_cost_semantics`）→ 仅以下 2 条失败，均为**环境/既有漂移**，非本次代码：
  1. `test_generator_check_pairing::test_emit_wp2_is_idempotent`：测试子进程写 `scripts/build_physics_completion_batch.py.bak-wp2` 被文件权限拒绝（`PermissionError`）；**手工同命令连跑两次 hash 相同（230b09d9…）→ 幂等性成立**，失败是子进程写盘权限，不是代码。
  2. `test_every_artifact_is_byte_reproducible`：`outputs/week39/wp2_free_energy_labels.json` 既有数据漂移（`1` vs `2`），与 F1–F10 无关。
  3. `test_generator_check_pairing::test_the_generator_still_reproduces_the_batches`：generator `--check` 报 7 个既有差异（production_qc/ledger、docs/60、week39 产物），且 `.venv` 无 scipy；**重生成会改写正式生产表（t3/t14 明确需授权）**，故不在此任务内强行重生成。
- 冻结表 / 既有 label：`git status` 无 `config/`、无 `outputs/physics_completion/free_states/production_qc.csv`/`production_ledger.csv` 改动；未追溯改写既有 label。

## 4. 已知边界 / 后续

1. **F5 口径**：第四态现在缺 termination/SCF 字段即 `UNKNOWN`（fail-closed）；WP3 pilot 4 条腿已带这两个字段，2 条 `CONVERGED_HURRAY_STRICT_TABLE_UNMET` 仍复现（terminated/scf 均 True），不受影响。
2. **F7 证据键**：生产端若写显式 `PASS`，必须同时写三项证据；否则 `qc_fields` 降级 `UNKNOWN/EVIDENCE_MISSING`。这是**新契约**，生产写入端需跟进。
3. **F3 迁移**：本轮只把读端改成"缺 terminated 不通过"；`terminated_field_plan` 的 shadow-judgment 迁移（从 canonical log 判 terminated_status）仍待 t14 计划执行，未在本任务伪造。
4. **F6 影响**：58 条 `TightOpt` 腿的 `wp2_production_legs_use_frozen_protocol_tier` 会为 false（预期）；若重生成 acceptance 表，需把该 check 加入 `KNOWN_NOT_VERIFIED_CHECKS` 白名单（当前 `test_all_acceptance_rows_pass` 读旧产物，未受影响）。
5. **不重生成正式生产表**：`production_qc.csv`/`production_ledger.csv` 的 7 文件漂移不在本任务授权内，未动。
