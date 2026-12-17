# WP3 结果：净电荷、极化与 Li 配位响应的物理起源（零新计算）

- 日期：2026-12-17；数据：W21-246 GFN2/ALPB + CORE239 + Repo A 23；零新计算
- 不把历史“Li-vs-free 幅度比”直接解释为 Li+ 特异性配位；先做电荷态对照与基线。

## 0. 电荷态对照（gas→water HOMO 响应）

| 态 | n | mean (eV) | median (eV) | sd |
|---|---:|---:|---:|---:|
| neutral | 156 | -0.058 | -0.042 | 0.150 |
| cation_M_plus | 156 | 4.578 | 4.528 | 0.598 |
| LiM_plus | 156 | 3.388 | 3.455 | 0.549 |

- 有效中性给体 Li 配合物 n=156；中性 HOMO 响应近 0，M+（无 Li，+1）平均 +4.578 eV，LiM+（+1）平均 +3.388 eV。
- M+ 与 LiM+ 的响应相关：Pearson 0.756、Spearman 0.699；median Li/M+ ratio=0.747。
- **解释**：历史约 52 倍 Li-vs-free 幅度，主要反映“带电态 vs 中性态”的差异；Li 配位确有额外差异（LiM+ 约 0.74×M+，相关 0.76），但本对照中 M+ 是自由基阳离子、LiM+ 是闭壳层，电子态不同，不能单独分离 Li 特异性。需要第二阶段同电荷/同电子态对照。

## 1. Li 本地描述符（n=176 中性给体有效配合物）

| target | predictor | n | Spearman | Pearson |
|---|---|---:|---:|---:|
| D_orb_gas_ev | li_mulliken_q | 156 | 0.272 | 0.380 |
| D_orb_gas_ev | li_min_dist_A | 156 | -0.120 | 0.013 |
| D_orb_gas_ev | polarizability_au | 69 | -0.468 | -0.511 |
| D_orb_gas_ev | dipole_D | 88 | -0.061 | -0.147 |
| D_orb_gas_ev | donor_atoms | 156 | -0.378 | -0.367 |
| li_resp_ev | li_mulliken_q | 156 | 0.322 | 0.438 |
| li_resp_ev | li_min_dist_A | 156 | -0.059 | -0.005 |
| li_resp_ev | polarizability_au | 69 | -0.626 | -0.658 |
| li_resp_ev | dipole_D | 88 | -0.152 | -0.239 |
| li_resp_ev | donor_atoms | 156 | -0.323 | -0.380 |

- Li Mulliken 电荷、Li–给体距离与 D_orb/Li 响应的相关弱（|ρ|≤0.2）；极化率子集（n=69）呈负相关（D_orb −0.47、Li 响应 −0.63）——分子极化/电子软度而非简单 Li 电荷/距离更相关。
- 这些是描述性相关；Mulliken 电荷/距离依赖方法，极化率子集与家族/尺寸混淆，不能解释为因果或“特异配位能”。
- 家族/最近给体原子 η² 见 `wp3_li_group_eta2.csv`；在 `li_q+li_dist` 基线后的残差仍具家族结构（见 `wp3_li_models.csv`），说明简单局域电荷/距离基线不足。

## 2. 数据质量与合法性

- 在 236 个同时有 neutral/cation/Li HOMO 的分子中，60 个 Li 态无给体原子（donor_atoms=0）、2 个 Li Mulliken 电荷为负、0 个 Li 电荷缺失。
- 例如 n-Hexane、Ethylcyclobutane 的 Li Mulliken 电荷约 −8，Li–C 距离 1.15–1.18 Å，是自由基/非给体 Li 态，不是目标 Li+ 配位；若混入 Pearson 会把 D_orb 相关从弱正翻成强负。
- 因此 Li 特异性分析只保留：中性单分子、donor_atoms>0、Li Mulliken 电荷非负且存在；盐/离子对另作分类，不混入。

## 3. Born 型电荷稳定化基线

- 子集 n=106（CORE239 中 GFN2 极化率可得且 w23 有 IP）；R_eff=alpha^(1/3)（bohr）作为有效半径代理。
- 观测 ΔIP(water−gas) mean=-2.262 eV；Born q=+1 基线 mean=-3.280 eV；比值 0.690；Spearman=0.935、Pearson=0.956。
- Born 型基线可解释 IP/总电荷稳定化的排序和量级（比值 ~0.69），但不能直接用于 HOMO：q=+1 基线预测负移 ~−3.3 eV，而观测到的 cation/LiM+ HOMO 响应为正（mean 4.50/3.58 eV）。
- 因此：**Born 模型是电荷稳定化基线，不是 HOMO 轨道能位移模型**；必须从总能量/热力学量出发，不能未经推导套到轨道能。

## 4. Repo A 23 分子描述符（探索性）

- n=23；Li_charge 仅部分分子有值（见 CSV）；D_coord/D_orb 与 Li 电荷、距离、给体数、极化率、偶极的 Spearman 见 `wp3_repo_a_correlations.csv`。
- 这些相关弱且样本小，仅作假设生成，不作为机制确认。

## 5. 第二阶段：最小区分性计算设计（不执行）

1. **同电荷/同电子态对照**：中性分子 + 外部 +1 点电荷（无 Li 基函数/电子）放在 Li 位置；与真实 LiM+（同一几何）比较。再与 M+（自由基阳离子）比较，分离“净电荷/静电场”和“Li 的电子/Pauli/电荷转移”。
2. **冻结几何 vs 弛豫几何**：同一 Li 位置下冻结 vs 优化，分离几何重排贡献。
3. **Li 距离扫描**：Li+ 沿给体轴 r±0.3/0.6 Å；区分局域场/极化 vs 成键/电荷转移。
4. **外部点电荷 vs Li+**：同位置同电荷，点电荷无电子；若 HOMO 响应差异大，说明 Li 的电子结构/Pauli 不可忽略。
5. **介质扫描**：ε=1/7.58/18/80.4 与显式第一壳层；区分连续介质与显式作用。
6. 每个对照必须报告：改变了哪些变量、仍有哪些混杂（电子数/自旋/几何/电荷转移）；不得把回归残差自动解释为特异配位能。

