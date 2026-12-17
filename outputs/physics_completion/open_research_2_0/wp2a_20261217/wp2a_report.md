# WP2A 结果：电子结构计算层级、绝对量级与相对排序（Q1）

- 日期：2026-12-17；预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP2A_20261217.md`
- 数据：Repo B @ `617be6c`（只读）+ Repo A WP-A1 导出；零新计算
- 关键修正：`orca_r2scan3c_descriptors.csv` 的 `homo_lumo_gap_ev_v7` 是 GFN2 gap；ORCA HOMO/LUMO/gap 从已提交的 `job.out` 原始轨道块重新解析。

### 数据质量/几何阶段核对

- ORCA SP `geom.xyz` 与 B700 实际使用的 xTB 优化几何 `xtbopt.xyz` 匹配：239/239（max |Δ| = 5.00e-09 Å）。
- 解析出的 GFN2 gap（优化几何 final-singlepoint 块）与 committed `xtb_descriptors_b100.csv` 的 `homo_lumo_gap_ev` 有 239/239 不一致：committed gap 取优化前第一块（与 W21/W23 gas 值一致），而 ORCA SP 用优化几何。本 WP 统一用优化几何的 final-singlepoint 块，避免把“几何阶段差”误当“方法差”。
- 另有 8 个分子同时出现在 `w24_2`，其 ORCA gas HOMO/LUMO 与解析值一致（同一方法、同几何）。

## 0. 判定汇总

| 假设 | 判据 | 结果 | 判定 |
|---|---|---|---|
| H2A-1 | 5 量中≥4 个 ρ≥0.80 且≥3 个 MdAPE≥0.10（L0 vs L2） | 排序达标 5/5；量级达标 4/5 | **PASS** |
| H2A-2 | IP/EA 的 ρ≥0.80 且 ORCA 对实验 IP 的 MAE 小于 GFN2 | ρ(IP)=0.869，ρ(EA)=0.898；MAE ORCA=0.202，GFN2=4.722 | **PASS** |
| H2A-3 | 合法标签一致率≥0.90 且 κ≥0.60 | 一致率=0.955，κ=0.000（n=22，gas） | **FAIL** |
| H2A-4 | 偶极/极化率/gap 中≥2 个几何效应中位<方法效应中位 | 几何更小：3/3 | **PASS** |

## 1. H2A-1：GFN2 vs ORCA r2SCAN-3c（同 GFN2 几何，n=239）

| 量 | Spearman ρ | MdAPE | MedAE | 中位参考值 | 排序达标 |
|---|---:|---:|---:|---:|---|
| homo | 0.896 | 0.738 | 4.640 | -6.345 | 是 |
| lumo | 0.951 | 3.756 | 5.207 | -0.648 | 是 |
| gap | 0.971 | 0.164 | 0.838 | 5.619 | 是 |
| dipole | 0.928 | 0.183 | 0.263 | 1.736 | 是 |
| polarizability | 0.991 | 0.074 | 4.960 | 79.415 | 是 |

**secondary（描述）**：

- gap_gfn2_vs_b3lyp: ρ=0.927，MdAPE=0.347，n=235
- dipole_gfn2_vs_b3lyp: ρ=0.909，MdAPE=0.223，n=235
- dipole_b3lyp_vs_orca: ρ=0.987，MdAPE=0.074，n=235
- dipole_orca_sp_vs_opt: ρ=0.997，MdAPE=0.029，n=239
- polar_orca_sp_vs_opt: ρ=1.000，MdAPE=0.011，n=239
- gap_orca_sp_vs_opt: ρ=0.998，MdAPE=0.011，n=239

## 2. H2A-2：垂直 IP/EA（w24_2，GFN2 vs ORCA，gas）

- 有效配对数：27/28。
- IP：ρ=0.869（n=27），MedAE=4.801 eV，MdAPE=0.457。
- EA：ρ=0.898（n=27），MedAE=4.560 eV，MdAPE=1.470（参考值接近 0 时相对误差不稳定）。
- EA 符号：GFN2 正 19/27，ORCA 正 1/27，同号仅 9/27。→ 排序虽相关，**EA 的绝对符号/数值不可跨层互换**。
- 实验 IP 锚点（n=20）：ORCA MAE=0.202 eV，GFN2 MAE=4.722 eV；ρ(ORCA,exp)=0.947，ρ(GFN2,exp)=0.895。

## 3. H2A-3：态合法性跨层对照（n=22，gas）

- `legal` 一致率 0.955，Cohen κ 0.000。GFN2 合法 1/22；ORCA 合法 0/22。
- `homo_bound` 一致率 0.955，κ 0.000；`ea_positive` 一致率 0.318，κ -0.000。
- 注：预注册预期 22×2=44 行；GFN2 表无 `smd_acetonitrile`，共同介质只有 gas，故实际可检 22 行；判据未改。

## 4. H2A-4：几何效应 vs 方法效应（n=239）

| 量 | 中位|方法效应| | 中位|几何效应| | 几何更小 |
|---|---:|---:|---|
| dipole | 0.263 | 0.046 | 是 |
| polar | 4.960 | 0.891 | 是 |
| gap | 0.838 | 0.055 | 是 |

## 5. H2A-5（描述性）：Repo A 绝热 S_f vs ORCA 垂直 IP

- 重叠 18 个分子。
- S_f vs orca_ip_smd_me_cn_ev: n=18，ρ=0.948，median(S_f−other)=0.091 eV，median|差|=0.124 eV。
- S_f vs orca_ip_gas_ev: n=18，ρ=0.950，median(S_f−other)=-2.360 eV，median|差|=2.360 eV。
- 两者定义不同（绝热 Gibbs vs 垂直 dSCF），只作描述，不判定谁对。

## 6. 诚实结论

1. **排序迁移性取决于量**：需看 H2A-1 的逐量 ρ；不能笼统说“排序都可迁移”。
2. **绝对量级跨层不可互换**：只要 MdAPE≥0.10 的量存在，就不得把低层数值当高层数值。
3. **垂直 IP/EA 的层级差异尤其大**（GFN2 vs ORCA）；绝对误差与排序要分开报告。
4. **态合法性不是层级稳健的**（H2A-3 FAIL）：GFN2 与 ORCA 对 `homo_bound`/`ea_positive` 的判定差异显著；还原轴必须按层级分别报告（交给 WP2C）。
5. 未启动新计算；历史负结果不变。

