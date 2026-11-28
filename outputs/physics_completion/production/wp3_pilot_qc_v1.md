# WP3 pilot wave A QC（4624847）

## 总判

- 腿数：4；**PASS 0 / CONVERGED_HURRAY_STRICT_TABLE_UNMET 2 / FAIL 2**
- 实测核时合计：**17.734 core-h**（收敛腿 3.642 + 失败尝试 14.092）
- **THRESHOLD_SENSITIVE：YES**（HURRAY_STRICT_UNMET 腿是否改变结论；本表按 cost 判定）
- **Tier 1 放行：NO**（等 SMD 阴离子腿重跑结果）

## 逐腿

| 腿 | Slurm | Elapsed | 核时 | 模型 | τ | ORCA/HURRAY | OPT DONE | 五项 | 未过判据（实测 vs 阈值） | 虚频 | 模式数/3N | Gibbs | 连通性 | 状态 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DMC_gas_M_opt_freq | COMPLETED | 00:16:51 | 1.123 | 5.784 | -80.6% | Y/Y | Y | 4/5 | Energy change 1.05e-06 > 2e-07 | 0 | 36/36 | Y | Y | **CONVERGED_HURRAY_STRICT_TABLE_UNMET** |
| DMC_smd_M_minus_opt_freq | COMPLETED | 01:48:01 | 7.201 | 10.580 | -31.9% | Y/N | N | 0/5 | Energy change 1.6e-06 > 2e-07; RMS gradient 2.21e-05 > 8e-06; MAX gradient 7.78e-05 > 3e-05; RMS step 0.000231 > 0.0001; MAX step 0.000779 > 0.0002 | - | 0/36 | - | Y | **FAIL** |
| DME_gas_M_opt_freq | COMPLETED | 00:37:47 | 2.519 | 5.784 | -56.4% | Y/Y | Y | 3/5 | Energy change 6.98e-06 > 2e-07; MAX step 0.000299 > 0.0002 | 0 | 48/48 | Y | Y | **CONVERGED_HURRAY_STRICT_TABLE_UNMET** |
| DME_smd_M_minus_opt_freq | COMPLETED | 01:43:22 | 6.891 | 10.580 | -34.9% | Y/N | N | 0/5 | Energy change 2.58e-06 > 2e-07; RMS gradient 5.71e-05 > 8e-06; MAX gradient 0.000232 > 3e-05; RMS step 0.0126 > 0.0001; MAX step 0.067 > 0.0002 | - | 0/48 | - | Y | **FAIL** |

## 未过项明细（不静默）

### DMC_gas_M_opt_freq（4624847_1）— CONVERGED_HURRAY_STRICT_TABLE_UNMET / HURRAY_STRICT_TABLE_UNMET

- STRICT_TABLE_UNMET: Energy change = -1.0455e-06（阈值 2e-07）
- 派生数字必须带 `strict_table_unmet` 标记；是否改变结论见 THRESHOLD_SENSITIVE

### DMC_smd_M_minus_opt_freq（4624847_2）— FAIL / HARD_QC_FAIL

- HARD: 无 OPTIMIZATION RUN DONE（Opt 未收敛）
- HARD: 撞到优化循环上限/未收敛警告
- HARD: 无 AnFreq 频率块
- HARD: 虚频数缺失
- HARD: 无热化学 Gibbs
- STRICT_TABLE_UNMET: Energy change = 1.5981e-06（阈值 2e-07）
- STRICT_TABLE_UNMET: RMS gradient = 2.21184e-05（阈值 8e-06）
- STRICT_TABLE_UNMET: MAX gradient = 7.77748e-05（阈值 3e-05）
- STRICT_TABLE_UNMET: RMS step = 0.0002314818（阈值 0.0001）
- STRICT_TABLE_UNMET: MAX step = 0.0007789216（阈值 0.0002）

### DME_gas_M_opt_freq（4624847_3）— CONVERGED_HURRAY_STRICT_TABLE_UNMET / HURRAY_STRICT_TABLE_UNMET

- STRICT_TABLE_UNMET: Energy change = -6.9833e-06（阈值 2e-07）
- STRICT_TABLE_UNMET: MAX step = 0.0002992148（阈值 0.0002）
- 派生数字必须带 `strict_table_unmet` 标记；是否改变结论见 THRESHOLD_SENSITIVE

### DME_smd_M_minus_opt_freq（4624847_4）— FAIL / HARD_QC_FAIL

- HARD: 无 OPTIMIZATION RUN DONE（Opt 未收敛）
- HARD: 撞到优化循环上限/未收敛警告
- HARD: 无 AnFreq 频率块
- HARD: 虚频数缺失
- HARD: 无热化学 Gibbs
- STRICT_TABLE_UNMET: Energy change = 2.578e-06（阈值 2e-07）
- STRICT_TABLE_UNMET: RMS gradient = 5.70771e-05（阈值 8e-06）
- STRICT_TABLE_UNMET: MAX gradient = 0.0002323909（阈值 3e-05）
- STRICT_TABLE_UNMET: RMS step = 0.0125988158（阈值 0.0001）
- STRICT_TABLE_UNMET: MAX step = 0.0669728357（阈值 0.0002）

## 口径说明

- Slurm COMPLETED / ORCA TERMINATED NORMALLY 都不等于 accepted：判据是五项几何阈值 + AnFreq 完整 + 热化学 + 连通性。
- 未收敛腿（SMD M−）的核时只代表一次失败尝试，不能当作收敛腿成本。
- Lead 2026-11-28 裁决：不改 2e-7；对 HURRAY + 硬项全过、未过项 ⊆ {Energy change, MAX step} 的腿新增条件态 CONVERGED_HURRAY_STRICT_TABLE_UNMET（reason code HURRAY_STRICT_TABLE_UNMET），可进 Tier 1 但派生数字带 strict_table_unmet 标记；若排除它们改变 cost/ranking/翻转结论，标 THRESHOLD_SENSITIVE。

