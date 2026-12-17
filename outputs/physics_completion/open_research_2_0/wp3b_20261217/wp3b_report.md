# WP3B 结果：Li⁺ 配位响应与独立同层检验（Q2）

- 日期：2026-12-17；预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP3B_20261217.md`
- 数据：Repo A WP-A1 23 分子 + Repo B @ `617be6c` 246 分子；零新计算
- 样本：W21-246；独立集 = 排除 Repo A 23 重合后的 **227** 分子。

## 0. 判定汇总

| 假设 | 判据 | 结果 | 判定 |
|---|---|---|---|
| H3B-1 | gas 独立 227：ρ≥0.90 且 median|D_orb−D_IP|<0.5 eV | ρ=0.932，median 差=0.234 eV | **PASS** |
| H3B-2 | ≥3/4 介质满足 H3B-1 判据 | 4/4 | **PASS** |
| H3B-3 | 23 分子闭合 <1e-5 eV 且 D_coord>0 ≥20/23 | max 残差=0.000001 eV；正号 22/23 | **PASS** |
| H3B-4 | OR-P5 独立自由能确认 | 246 样本无 Gibbs → **NOT_TESTED** | — |

## 1. 同层 orbital vs dSCF IP（独立 227）

| 介质 | n | ρ | median\|D_orb−D_IP\| (eV) | mean D_orb | mean D_IP | 符号冲突 |
|---|---:|---:|---:|---:|---:|---:|
| gas | 198 | 0.932 | 0.234 | 4.044 | 3.944 | 0 |
| thf | 198 | 0.904 | 0.141 | 1.061 | 0.982 | 0 |
| benzaldehyde | 198 | 0.928 | 0.160 | 1.068 | 0.975 | 0 |
| water | 200 | 0.915 | 0.118 | 0.571 | 0.484 | 11 |

全 246（次要）：
- gas: n=217，ρ=0.927，median 差=0.227 eV
- thf: n=217，ρ=0.901，median 差=0.138 eV
- benzaldehyde: n=217，ρ=0.926，median 差=0.156 eV
- water: n=219，ρ=0.912，median 差=0.106 eV

## 2. Repo A 热力学闭合与 D_coord

- 23 分子最大闭合残差 0.000001 eV；D_coord>0 22/23；中位 0.591 eV，范围 -0.099 – 1.791 eV。
- 闭合是精确恒等式（`D_coord = D_elec + D_thermal − D_ens`），不是预测发现。

## 3. 与 OR-P5 的关系（必须诚实）

- OR-P5（n=23，自由能 vs 轨道）仍为 EXPLORATORY：r=0.382、比值 1.37。
- 本 WP 在 227 个独立分子上做的是 **GFN2 同层** 的 orbital vs 垂直 dSCF IP：结果见上表，且它不是 Gibbs 自由能。
- 因此 **OR-P5 的自由能 vs 轨道关系没有被独立确认**；只能说同层 orbital 与 dSCF IP 的差异/一致性。把 `D_IP` 当 `D_coord` 或把轨道当自由能都是错误的。

## 4. 结论

1. 同层 GFN2 下，Li 配位引起的轨道位移与垂直 dSCF IP 位移高度一致（若 H3B-1/2 PASS）；这说明 OR-P5 的差异不能简单归因于“轨道 vs IP 定义”，还涉及 Gibbs/热修正/方法/相。
2. 但这不是自由能确认：OR-P5 仍待独立自由能样本；本 WP 不把结论外推到 Gibbs 或窗口。
3. Repo A 的 D_coord 恒等式闭合、且 Li 配位使 D_coord 为正（23 中 22）；这是精确关系/符号事实。
4. 未启动新计算；历史负结果不变。

