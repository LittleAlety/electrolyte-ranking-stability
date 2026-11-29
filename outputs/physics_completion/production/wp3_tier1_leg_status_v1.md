# WP3 Tier 1 八腿可用性清单（Lead 2026-11-30 裁决）

- 清单口径：pilot 8 腿 = 2 分子 × {气相 M Opt+AnFreq, SMD M− Opt+AnFreq, 气相 M+ 单点, 气相 M− 单点}
- 状态合计：{'UNUSABLE': 1, 'USABLE_MARKED': 3, 'USABLE_SP': 4}
- Tier 1 释放：可（排除 DME SMD M− 后）

| # | 腿 | 分子/态/介质 | 模型核时 | 状态 | 证据 | 排除/备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | DMC_gas_M_opt_freq | DMC/M/P1 | 5.784 | **USABLE_MARKED** | 4624847_1；CONVERGED_HURRAY_STRICT_TABLE_UNMET | - |
| 2 | DMC_smd_M_minus_opt_freq | DMC/M_minus/P2 | 10.580 | **USABLE_MARKED** | 4662751_1 几何（HURRAY 4/5，ΔE 2.796e-7）+ 4666761_1 频率（36=3N、0 虚频、Gibbs） | - |
| 3 | DMC_gas_M_plus_sp_at_gasM | DMC/M_plus/P1 | 0.500 | **USABLE_SP** | 4704463_1；SCF 114 圈；E=-343.4428128887；垂直 IP=+11.06 eV | - |
| 4 | DMC_gas_M_minus_sp_at_gasM | DMC/M_minus/P1 | 0.500 | **USABLE_SP** | 4704463_2；SCF 34 圈；E=-343.8057969903；垂直 EA=-1.19 eV（unbound_anion） | - |
| 5 | DME_gas_M_opt_freq | DME/M/P1 | 5.784 | **USABLE_MARKED** | 4624847_3；CONVERGED_HURRAY_STRICT_TABLE_UNMET | - |
| 6 | DME_smd_M_minus_opt_freq | DME/M_minus/P2 | 10.580 | **UNUSABLE** | 4662751_2 + 4666761_2 + 4667848（虚频 −41.02→−43.12→−42.78，位移后结构回弹 max 0.030 Å） | SADDLE_PERSISTS：SMD(acetonitrile) 下该构象空间无稳定极小点；不再重试 |
| 7 | DME_gas_M_plus_sp_at_gasM | DME/M_plus/P1 | 0.500 | **USABLE_SP** | 4704463_3；SCF 32 圈；E=-308.7414373518；垂直 IP=+9.67 eV | - |
| 8 | DME_gas_M_minus_sp_at_gasM | DME/M_minus/P1 | 0.500 | **USABLE_SP** | 4704463_4；SCF 33 圈；E=-309.0495873674；垂直 EA=-1.28 eV（unbound_anion） | 数值可用，但 DME 溶液侧 EA 随 SMD M− 无定义；决策统计需排除 |

## 决策统计排除

- `DME_smd_M_minus_opt_freq`

## 成本模型标记

- 排除腿：`DME_smd_M_minus_opt_freq`
- 已认证核时：3.642 core-h（仅通过门的腿）
- 非认证核时：35.715 core-h
- 该腿 5.840 core-h（C 档）+ 前序失败尝试只进失败账；不计入模型代价

## 注意

- wave B 的 4 条单点腿已补跑并 QC（4704463，4/4 USABLE_SP，实测 1.057 core-h）；SP 腿没有几何/频率判据，QC=正常终止+SCF 收敛+自旋合理。
- DME_gas_M_minus_sp_at_gasM 数值可用，但 DME 溶液侧 EA 已无定义；决策统计应把它与 DME SMD M− 一起排除。

