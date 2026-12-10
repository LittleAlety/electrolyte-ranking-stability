# WP2-STRICT-48 验收报告

生成时间：2026-12-10T07:53:36.863791+00:00
仓库提交：`fe2f629`

## 结论

**45/48** (未达 48/48，如实记录)；未通过门：6 项

## 验收门

| 门 | 结果 | 详情 |
|---|---|---|
| production_ensemble_rows_48 | ✅ | 48 rows (expected 48) |
| accepted_48 | ❌ | accepted=45; status counts={'accepted': 45, 'limited': 2, 'provisional': 1} |
| no_provisional | ❌ | provisional=1 |
| no_limited | ❌ | limited=2 |
| no_unresolved | ✅ | unresolved=0 |
| no_blocked | ✅ | blocked=0 |
| ensemble_gibbs_present_for_all | ✅ | 0 rows without g_ensemble_eh: [] |
| temperature_298_15 | ✅ | 0 rows off: [] |
| boltzmann_weight_sums_to_1 | ✅ | 0 states off: [] |
| protocol_single_valued | ✅ | protocols={('wB97X-D4 def2-TZVPD', '1.3')} |
| target_DMC_M_plus_resolved | ❌ | acceptance=limited coverage=review_unresolved verdict=unresolved route=unresolved_qc |
| target_DMC_LiM_2plus_resolved | ❌ | acceptance=limited coverage=review_unresolved verdict=unresolved route=unresolved_qc |
| target_EC_LiM_2plus_resolved | ❌ | acceptance=provisional coverage=review_unresolved verdict=unresolved route=unresolved_qc |
| dol_lim_2plus_still_accepted | ✅ | DOL|LiM_2plus acceptance=accepted |
| historical_failures_still_recorded | ✅ | 14 states still carry n_qc_failed>0 (history must not be cleared to manufacture 48/48) |

## 三个历史未通过状态

| 状态 | acceptance | coverage | route | verdict | review_id | n_members |
|---|---|---|---|---|---|---|
| DMC|M_plus | limited | review_unresolved | unresolved_qc | unresolved |  | 1 |
| DMC|LiM_2plus | limited | review_unresolved | unresolved_qc | unresolved |  | 1 |
| EC|LiM_2plus | provisional | review_unresolved | unresolved_qc | unresolved |  | 1 |

## 状态分布

| acceptance_status | 数量 |
|---|---|
| accepted | 45 |
| limited | 2 |
| provisional | 1 |

## 如实的边界

- 本报告只读账本，不修改任何 QC 阈值、不删除历史失败、不重算 DOL。
- 若未达 48/48，上面的结论行即为实际数值；不会向上取整。
- `S_LiR_ens` 与 t43 的 `S_LiR_single` 不可混用。
