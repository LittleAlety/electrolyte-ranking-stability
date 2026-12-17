# WP5 结果：OR-P5 统计功效与独立确认设计（设计，非确认）

- 日期：2026-12-17；协议：`docs/OPEN_RESEARCH_2_1_PREREG_WP5_20261217.md`
- 数据：OR-P5 探索性 n=23；零新计算；OR-P5 仍 **EXPLORATORY**。

## 0. 结论（设计）

- 历史效应量：Pearson r=**0.382**（bootstrap 95% [0.042, 0.720]）；Spearman=0.535；mean ratio=1.369。
- E1（H0:ρ=0，双侧 α=0.05，80% 功效）约需 **n≈51.5**。
- E2（H0:ρ≥0.6 vs ρ<0.6，单侧 α=0.05，80% 功效）约需 **n≈76.1**。
- 因此历史“52 个分子”只适用于 E1 的显著性检验，不能回答“r 是否低于 0.6”。
- E4 联合判定（E2 显著 + ratio-of-means 点估计 >1.15）的 80% 功效约需 **n≈80**（点判据，宽松）。
- 若要求 mean ratio 的 95% CI 下限 >1.15（更严格联合判据），80% 功效约需 **n≈105**（在本次模拟假设下）。

## 1. 效应量不确定性

| 统计量 | 点估计 | bootstrap 95% CI |
|---|---:|---:|
| pearson | 0.382 | [0.042, 0.720] |
| spearman | 0.535 | [0.140, 0.812] |
| ratio_of_means | 1.369 | [1.112, 1.728] |
| mean_abs_diff | 0.343 | [0.243, 0.460] |
| mean_diff_orb_minus_G | 0.237 | [0.084, 0.385] |
| ols_slope_orb_on_G | 0.259 | [0.031, 0.726] |
| median_per_molecule_ratio | 1.284 | [1.176, 1.438] |

- 主集 12 / 扩展 11 / 排除 PS 的 r 分别为 0.133 / 0.594 / 0.445；说明效应量对样本组成敏感。
- leave-one-out Pearson 范围 [0.314, 0.491]；不能把 0.382 当成精确已知常数。

## 2. 比值稳定性

- 逐分子 ratio 范围 [-9.51, 8.90]；median=1.28，ratio-of-means=1.369。
- |D_G|<0.1 有 2 个、|D_G|<0.2 有 2 个；分母接近零使逐分子比值不稳定。
- 推荐：正式判据使用 mean difference / OLS slope / ratio-of-means 并报告 bootstrap CI；不要用逐分子 ratio 的均值作为可迁移性判据。

## 3. 功效曲线

| n | E1 (ρ≠0) | E2 (ρ<0.6) | ratio>1.15 | 联合(点) | 联合(CI 下限) |
|---:|---:|---:|---:|---:|---:|
| 30 | 0.551 | 0.448 | 0.967 | 0.435 | 0.117 |
| 52 | 0.810 | 0.645 | 0.993 | 0.641 | 0.355 |
| 60 | 0.862 | 0.705 | 0.996 | 0.702 | 0.452 |
| 77 | 0.940 | 0.785 | 1.000 | 0.785 | 0.598 |
| 90 | 0.969 | 0.846 | 1.000 | 0.846 | 0.728 |
| 100 | 0.977 | 0.881 | 0.999 | 0.880 | 0.772 |
| 120 | 0.993 | 0.930 | 1.000 | 0.930 | 0.877 |
| 150 | 0.998 | 0.974 | 1.000 | 0.974 | 0.957 |

## 4. 家族依赖、缺失与失败

- 23 个分子来自 11 个家族（每家族 1–4）；平均簇大小 2.09；ICC 0/0.1/0.2/0.3 的 E2 功效见 `wp5_summary.json`。
- MCAR 5/10/20% 与信息性缺失（剔除低 D_G）的模拟结果见 summary；信息性缺失会改变 r，不能把缺失当作随机。
- 样本选择策略必须预先固定：按家族分层可改善覆盖，但不能消除簇相关；发现集 23 与确认集必须分子级分离。

## 5. 方案与成本

| 方案 | n | state-conformer legs | E1 功效 | E2 功效 | 联合(CI) | 能回答/不能回答 |
|---|---:|---:|---:|---:|---:|---|
| pilot_2_single | 2 | 8 | 0.000 | 0.000 | 0.000 | pilot/feasibility only / independent confirmation of OR-P5 |
| diagnostic_12_single | 12 | 48 | 0.234 | 0.204 | 0.011 | pilot/feasibility only / independent confirmation of OR-P5 |
| medium_24_single | 24 | 96 | 0.473 | 0.356 | 0.061 | pilot/feasibility only / independent confirmation of OR-P5 |
| full_77_single | 77 | 308 | 0.929 | 0.784 | 0.597 | E1/E2/joint design questions with stated assumptions / requires independent confirmation sample and protocol audit |
| full_77_plus_12_ensemble | 77 | 341 | 0.937 | 0.788 | 0.602 | E1/E2/joint design questions with stated assumptions / requires independent confirmation sample and protocol audit |
| full_77_all_ensemble_proxy | 77 | 520 | 0.941 | 0.790 | 0.612 | E1/E2/joint design questions with stated assumptions / requires independent confirmation sample and protocol audit |

- 历史主集 12 的实际严格系综状态-构象腿数为 **81**；成本以 leg 计，**CPU-core-hours 在历史台账中不可得**（docs/44），必须由 pilot 实测后再外推，不能伪造。
- 小规模诊断 12 只能做可行性/效应量估计，不能当正式确认；完整确认建议 ≥77 独立样本（E2），若要用更严格的联合 CI 判据则需更多（见 summary）。
- 候选池 198 的身份构成与家族分布见 summary：{'neutral': 177, 'salt_or_ion_pair': 21}；确认前需去盐/金属配合物并按家族分层。
- **关键样本缺口**：候选池 198 来自 W21-227（已去 A23），其中中性 177 个，但几乎不含 A23 的碳酸酯家族（A23 的碳酸酯已全部在发现集）；直接用它做确认会混入“跨家族迁移”而非“同族确认”。我们从外部 Batt/RX 找到 **552** 个新的中性单分子有机碳酸酯（{'RX-392': 3, 'Batt-P30K': 549}）作为未来同族确认的候选；它们目前没有 Li 态 Gibbs，需新计算。

## 6. 诚实结论

1. 52 个样本只回答“r 是否显著存在”（E1），不回答“r<0.6”或“轨道高估>15%”。
2. 若以 E2 为目标，需约 77 独立样本；联合判据需要更多，且依赖缺失/家族依赖。
3. 逐分子比值不稳定；正式分析应使用稳健量并预先冻结。
4. 本 WP 不启动新计算；不把模拟概率当实验结果；OR-P5 仍 EXPLORATORY。

