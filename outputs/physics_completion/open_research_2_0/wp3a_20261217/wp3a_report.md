# WP3A 结果：连续介电环境响应（Q2）

- 日期：2026-12-17；预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP3A_20261217.md`
- 数据：Repo B @ `617be6c`（只读）；零新计算
- 有效样本：free 240/246，Li 236/246（要求 gas+3 介质状态均 ok）；预计算 delta 不一致 0 处。

## 0. 判定汇总

| 假设 | 判据 | 结果 | 判定 |
|---|---|---|---|
| H3A-1 | ≥5/6 组合饱和型(Born/Onsager)中位 RMSE < 线性 ε | 达标 6/6 | **PASS** |
| H3A-2 | ≥2/3 量的最优形式在 free/Li 间不同 | 1/3 不同 | **FAIL** |
| H3A-3 | ≥1 个 free 量 gas vs water 排序改变（ρ<0.95 或 Top-10 变） | ρ=0.984, 0.993, 0.998 | **FAIL** |
| H3A-4 | ≥2/3 量 Li 的中位响应幅度 > free | 3/3 | **PASS** |
| H3A-5 | 轨道 vs 垂直 IP 响应不可互换 | ratio=32.184，ρ(r_HOMO,r_IP)=-0.291（n=239） | **PASS** |

## 1. H3A-1/2：响应形式（Born / Onsager / linear ε）

| 状态 | 量 | n | 中位 RMSE Born | Onsager | linear ε | 最优饱和形式 | 饱和<线性 |
|---|---|---:|---:|---:|---:|---|---|
| free | homo | 240 | 0.039 | 0.039 | 0.050 | born | 是 |
| free | lumo | 240 | 0.041 | 0.040 | 0.052 | onsager | 是 |
| free | gap | 240 | 0.014 | 0.014 | 0.017 | born | 是 |
| li | homo | 236 | 0.166 | 0.185 | 2.041 | born | 是 |
| li | lumo | 236 | 0.285 | 0.253 | 2.270 | onsager | 是 |
| li | gap | 236 | 0.139 | 0.133 | 0.220 | onsager | 是 |

**H3A-2 最优形式**：homo: free=born, Li=born；lumo: free=onsager, Li=onsager；gap: free=born, Li=onsager。

## 2. H3A-3：环境改变排序（gas vs water）

| 状态 | 量 | n | Spearman ρ [95% CI] | Top-10 Jaccard | Top-10 改变 |
|---|---|---:|---|---:|---|
| free | homo | 240 | 0.984 [0.974,0.990] | 1.000 | 否 |
| free | lumo | 240 | 0.993 [0.987,0.996] | 1.000 | 否 |
| free | gap | 240 | 0.998 [0.997,0.999] | 1.000 | 否 |
| li | homo | 236 | 0.847 [0.794,0.890] | 0.818 | 是 |
| li | lumo | 236 | 0.849 [0.789,0.896] | 0.667 | 是 |
| li | gap | 236 | 0.829 [0.770,0.874] | 0.818 | 是 |

## 3. H3A-4：Li 配位态 vs free 的环境敏感性

| 量 | n | 中位幅度 free | 中位幅度 Li | 差(Li−free) [95% CI] | Li 更大 |
|---|---:|---:|---:|---|---|
| homo | 234 | 0.062 | 3.225 | 3.163 [3.105,3.203] | 是 |
| lumo | 234 | 0.081 | 3.711 | 3.630 [3.603,3.664] | 是 |
| gap | 234 | 0.034 | 0.470 | 0.437 [0.383,0.491] | 是 |

## 4. H3A-5：轨道环境响应 vs 垂直 IP 响应

- n=239；median|r_HOMO|=0.070 eV，median|r_IP|=2.243 eV，比值=32.184，Spearman=-0.291。
- 这里的 IP/EA 是 GFN2 垂直 dSCF（固定几何，不是 Gibbs）；本层没有氧化还原 Gibbs 的介质响应，不能与轨道响应合并。

## 5. 家族差异（描述）

- alcohol: n=52，free HOMO 中位幅度 0.045 eV
- amide: n=3，free HOMO 中位幅度 0.022 eV
- amine: n=6，free HOMO 中位幅度 0.043 eV
- aromatic_hydrocarbon: n=29，free HOMO 中位幅度 0.041 eV
- cyclic_carbonate: n=3，free HOMO 中位幅度 0.099 eV
- ester: n=15，free HOMO 中位幅度 0.163 eV
- ether: n=31，free HOMO 中位幅度 0.078 eV
- halogenated: n=14，free HOMO 中位幅度 0.093 eV
- ionic_liquid_or_salt: n=16，free HOMO 中位幅度 0.360 eV
- linear_carbonate: n=3，free HOMO 中位幅度 0.175 eV
- nitrile: n=16，free HOMO 中位幅度 0.073 eV
- other: n=46，free HOMO 中位幅度 0.031 eV

## 6. 诚实结论

1. 饱和型（Born/Onsager）在 6/6 组合中优于线性 ε（H3A-1 PASS）；但 free 态的Born vs Onsager 差异很小（如 HOMO 均 0.039 eV），线性 ε 在 Li 态明显更差（RMSE 2.04 vs 0.166）。
2. H3A-2 FAIL：HOMO/LUMO 的较优形式在 free/Li 相同，只有 gap 不同（free born / Li onsager）；不能声称“不同电子态有各自统一的最优响应形式”。
3. H3A-3 FAIL（free 态）：gas 与 water 的 free 排序几乎不变（HOMO/LUMO/gap ρ=0.984/0.993/0.998，Top-10 全同）；但 Li 态排名明显改变（ρ≈0.83–0.85，Top-10 Jaccard 0.67–0.82）——**气相排名对 Li 态不可直接套用**。
4. H3A-4 PASS：Li 配位态的环境敏感性远大于 free（HOMO 3.225 vs 0.062 eV，LUMO 3.711 vs 0.081 eV），支持把 Li 配位当作独立环境维度。
5. H3A-5 PASS：轨道环境响应与垂直 IP 响应不可互换（median |r_IP|/|r_HOMO|=32.2，Spearman=−0.291）；**二者都不是 Gibbs 自由能**；本 WP 不给出电化学窗口或液相溶剂化自由能结论。
6. 未启动新计算；历史负结果不变。

