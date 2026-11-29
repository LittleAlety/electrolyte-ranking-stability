# WP3 Tier 1 八腿可用性清单（Lead 2026-11-30 裁决）

- 清单口径：pilot 8 腿 = 2 分子 × {气相 M Opt+AnFreq, SMD M− Opt+AnFreq, 气相 M+ 单点, 气相 M− 单点}
- 状态合计：{'NOT_RUN': 4, 'UNUSABLE': 1, 'USABLE_MARKED': 3}
- Tier 1 释放：可（排除 DME SMD M− 后）

| # | 腿 | 分子/态/介质 | 模型核时 | 状态 | 证据 | 排除/备注 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | DMC_gas_M_opt_freq | DMC/M/P1 | 5.784 | **USABLE_MARKED** | 4624847_1；CONVERGED_HURRAY_STRICT_TABLE_UNMET | - |
| 2 | DMC_smd_M_minus_opt_freq | DMC/M_minus/P2 | 10.580 | **USABLE_MARKED** | 4662751_1 几何（HURRAY 4/5，ΔE 2.796e-7）+ 4666761_1 频率（36=3N、0 虚频、Gibbs） | - |
| 3 | DMC_gas_M_plus_sp_at_gasM | DMC/M_plus/P1 | 0.500 | **NOT_RUN** | 无 job.out（wave B 从未提交，目录为空） | - |
| 4 | DMC_gas_M_minus_sp_at_gasM | DMC/M_minus/P1 | 0.500 | **NOT_RUN** | 无 job.out（wave B 从未提交，目录为空） | - |
| 5 | DME_gas_M_opt_freq | DME/M/P1 | 5.784 | **USABLE_MARKED** | 4624847_3；CONVERGED_HURRAY_STRICT_TABLE_UNMET | - |
| 6 | DME_smd_M_minus_opt_freq | DME/M_minus/P2 | 10.580 | **UNUSABLE** | 4662751_2 + 4666761_2 + 4667848（虚频 −41.02→−43.12→−42.78，位移后结构回弹 max 0.030 Å） | SADDLE_PERSISTS：SMD(acetonitrile) 下该构象空间无稳定极小点；不再重试 |
| 7 | DME_gas_M_plus_sp_at_gasM | DME/M_plus/P1 | 0.500 | **NOT_RUN** | 无 job.out（wave B 从未提交，目录为空） | - |
| 8 | DME_gas_M_minus_sp_at_gasM | DME/M_minus/P1 | 0.500 | **NOT_RUN** | 无 job.out（wave B 从未提交，目录为空） | - |

## 决策统计排除

- `DME_smd_M_minus_opt_freq`

## 成本模型标记

- 排除腿：`DME_smd_M_minus_opt_freq`
- 已认证核时：3.642 core-h（仅通过门的腿）
- 非认证核时：35.715 core-h
- 该腿 5.840 core-h（C 档）+ 前序失败尝试只进失败账；不计入模型代价

## 注意

- wave B 的 4 条单点腿从未提交：在本清单里是 NOT_RUN，不能算「可用」；跑完并 QC 后才能转 USABLE。
- DME 阴离子支路（DME_gas_M_minus_sp_at_gasM）是否随 DME SMD M− 一并失效，需要 Lead 明确：气相垂直电子亲和仍可算，但溶液侧 EA 对 DME 已无定义。
- 「另一条待定」按实测最可能是 DME_gas_M_minus_sp_at_gasM（DME 阴离子支路）。

