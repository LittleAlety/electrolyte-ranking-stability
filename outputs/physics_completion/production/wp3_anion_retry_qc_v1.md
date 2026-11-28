# SMD 阴离子重跑 QC（4662751）

- 腿数 2；状态分布：{'FAIL': 2}
- 实测核时合计：**11.634 core-h**（失败尝试 7.2/6.9 不用于认证模型）
- **Tier 1 放行：NO**（只覆盖这 2 条腿）

| 腿 | Slurm | Elapsed | 核时 | 圈数/上限 | HURRAY | OPT DONE | 五项 | 未过判据 | 虚频 | 模式数/3N | Gibbs | 连通性 | 状态 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DMC_smd_M_minus_retry_v2 | FAILED | 00:54:31 | 3.634 | 15/800 | Y | Y | 4/5 | Energy change 2.8e-07>2e-07 | - | 0 | - | Y | **FAIL** |
| DME_smd_M_minus_retry_v2 | COMPLETED | 02:00:00 | 8.0 | 35/800 | Y | Y | 4/5 | Energy change 1.52e-05>2e-07 | 1([-41.02]) | 48 | Y | Y | **FAIL** |

## 失败明细

### DMC_smd_M_minus_retry_v2（4662751_1）— FAIL / HARD_QC_FAIL

- ORCA 未正常终止
- AnFreq 的 CP-SCF 响应方程未收敛（SCF RESPONSE 错误终止）
- 无 AnFreq 频率块
- 虚频数缺失
- 无热化学 Gibbs
- STRICT_TABLE_UNMET: Energy change = 2.796e-07（阈值 2e-07）

### DME_smd_M_minus_retry_v2（4662751_2）— FAIL / HARD_QC_FAIL

- 虚频 1（[-41.02] cm**-1）
- STRICT_TABLE_UNMET: Energy change = -1.51991e-05（阈值 2e-07）

## 说明

- ORCA 的 Total number of imaginary perturbations 与振动虚频不是一回事：DME 重跑该行印 0，但频率表 mode 6 = -41.02 cm**-1 标了 ***imaginary mode***。本 QC 以频率表为准。
- DMC 重跑几何已在 15 圈内 HURRAY 收敛（4/5，仅 ΔE 2.796e-7 超 2e-7），但 AnFreq 的 CP-SCF 响应方程未收敛，ORCA 在 SCF RESPONSE 阶段错误终止。

