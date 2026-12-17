# WP7 结果：联合 Pareto 接口准备（跨仓库）

- 日期：2026-12-17；预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP7_20261217.md`
- 数据：INNOV6 v1/v2 + WP6 交接表；零新计算
- 候选并集：**13** 个（v1 12 ∪ v2 8；v2 新增 MEIM）。所有均为已知溶剂。

## 0. 判定汇总

| 假设 | 判据 | 结果 | 判定 |
|---|---|---|---|
| H7-1 | Repo A S_f 覆盖 <5 | 3 个 | **PASS** |
| H7-2 | 加 GFN2 IP 轴后高 ε 组前沿改变（公共子集） | 纯前沿 ['DMA', 'DMF', 'DMSO'] vs GFN2 前沿 ['DMA', 'DMF', 'DMSO', 'TMP'] | **PASS** |
| H7-3 | 复现 INNOV6 v1 pareto_front 8 个 | 期望 ['DBE', 'DMA', 'DMDS', 'DMF', 'DMSO', 'G3', 'PRN', 'TEGDME']；复算 ['DBE', 'DMA', 'DMDS', 'DMF', 'DMSO', 'G3', 'PRN', 'TEGDME'] | **PASS** |
| H7-4 | 不产生加权综合分 | 违规列：无 | **PASS** |

## 1. 候选并集与覆盖

| 候选 | 角色 | ε (source) | 黏度 | 闪点 | GFN2 IP | Repo A S_f |
|---|---|---:|---:|---:|---:|---:|
| DBE | pareto_other | 3.080 (measured_De) | 0.690 | 25.000 | 13.141 | NA |
| DEGDME | diluent | 7.230 (measured_De) | 1.089 | 70.000 | 13.224 | NA |
| DMA | high_eps | 38.300 (measured_De) | 0.920 | 70.000 | 13.664 | NA |
| DMDS | pareto_other | 9.770 (measured_De) | 0.620 | 24.400 | NA | NA |
| DMF | high_eps | 38.000 (measured_De) | 0.802 | 136.000 | 14.051 | NA |
| DMI | high_eps | 37.600 (measured_De) | 2.070 | 93.000 | NA | NA |
| DMSO | high_eps | 46.500 (measured_De) | 2.470 | 85.000 | 13.736 | 6.351 |
| EEE | diluent | 5.700 (measured_De) | 1.268 | 71.111 | NA | NA |
| G3 | pareto_other | 7.500 (measured_De) | 2.058 | 231.000 | 12.838 | NA |
| MEIM | high_eps | 33.925 (CRAFT_predicted) | 1.770 | 92.200 | 13.742 | NA |
| PRN | pareto_other | 27.950 (measured_De) | 0.454 | 6.000 | 15.203 | NA |
| TEGDME | pareto_other | 7.790 (measured_De) | 3.418 | 140.600 | 12.590 | 6.580 |
| TMP | high_eps | 21.260 (measured_De) | 1.891 | 83.700 | 14.527 | 7.945 |

## 2. 分层 Pareto（无加权分数）

- **B-pure-v1**：De max、FlashPoint max、Viscosity min；复算前沿 = INNOV6 v1 的 8 个。
- **B-pure-high-eps-all**：ε max、黏度 min；高 ε 组全员：DMA, DMF, DMSO
- **B-pure-high-eps-common**（有 GFN2 IP 的 5 个公共子集）：DMA, DMF, DMSO
- **AB-GFN2-high-eps-common**（再加 GFN2 IP max）：DMA, DMF, DMSO, TMP
- **A-only-repo-a-S_f**：有 Repo A S_f 的 3 个：DMSO, TMP

## 3. 物理量边界

- Repo A `S_f`/`S_Li` 是计算绝热 Gibbs 氧化自由能；不是实验起始电位、不是真实电化学窗口。
- GFN2 `IP` 是垂直 dSCF 总能差代理；不是 Gibbs；与 S_f 不可混用。
- ε/黏度/闪点是纯组分物性；不是电解液性能；MEIM 的 ε 是 CRAFT 预测值，不是实验值。
- 所有候选都是已知溶剂；本表是接口演练，不是新候选/新电解液发现。

## 4. 诚实结论

1. Repo A 氧化自由能只覆盖 13 个 INNOV6 候选中的 3 个，A×B 的 S_f-Pareto 不具判别力（H7-1 PASS）；不能为了凑前沿把 GFN2 IP 当 S_f。
2. 加入 GFN2 IP 轴会改变高 ε 组前沿（H7-2 PASS）：说明氧化轴在接口层有意义，但它仍是 GFN2 垂直 dSCF 代理。
3. 我们的 Pareto 实现复现 INNOV6 v1 的 8 个前沿（H7-3 PASS）；没有加权综合分（H7-4 PASS）。
4. 未启动新计算；历史负结果不变。

