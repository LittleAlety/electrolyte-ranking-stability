# NOVELTY MAP — OPEN RESEARCH 阶段（Repo A，2026-12-17）

证据等级：文献信息来自出版社页面摘要与检索片段；未逐篇核对正文/补充材料。
标“未核实”的条目需在获得全文后更新。**不得把本表当作已核实的正式竞争基线**。

## 1. 竞争研究

| # | 研究 | DOI/出处 | 数据/对象 | 预测目标 | 方法 | 独立验证 | 候选/实验 |
|---|---|---|---|---|---|---|---|
| 1 | Yang et al., Data–Knowledge-Dual-Driven Electrolyte Design for Fast-Charging LIBs (2025) | 10.1002/anie.202505212 | 高温快充电解液；高通量计算+ML+实验 | 配方/溶剂筛选 | 知识规则 + ML + 高通量 | 电池实验 | 筛出 ethyl trimethylacetate 等，有电池验证 |
| 2 | Gao et al., Knowledge–Data Dual-Driven Framework for Molecular Properties of Battery Electrolytes (2025) | 10.1002/anie.202416506 | 电解液分子 | 熔点/沸点/闪点等 | KPI 知识–数据双驱动 | 未核实 | 无（分子性质预测） |
| 3 | Luo et al., PINN + symbolic regression for dielectric constants (2025) | 10.1016/j.molliq.2024.126544 | 有机液体与水混合物 | 介电常数 | PINN + 符号回归 | 未核实 | 无 |
| 4 | CRAFT-ε (2026) | arXiv:2610.28850 | 1,393 种纯有机液体 | 静态相对介电常数 | 构象系综 + 原子/片段偶极理论（结构→ε） | 5-fold CV AAD 2.40, R² 0.93 | 无；发布 Python 包 |
| 5 | Xie & Araque, Accelerated Screening of Electrolyte Solvents for High Safety Batteries Using ML (2026) | 10.1021/acs.jpcb.5c07717 | DIPPR 801 | 闪点/熔点/介电常数/黏度 | 图神经网络 | 未核实 | 两路筛选（Mcule/GDB-13），阈值 ε≥7 |
| 6 | Yang et al., A Unified Predictive and Generative Solution for Liquid Electrolyte Formulation (2026) | 10.1038/s42256-025-01173-w | 计算+实验文献 + MD | 离子电导率、溶剂化结构 | 前向预测 + 反向生成（分子混合物） | 实验验证 | 3 个电解质，实验确认 |

## 2. 与本仓库 OPEN RESEARCH 四个问题的关系

| 我们的问题 | 已有研究做了什么 | 仍缺什么（我们的机会） |
|---|---|---|
| Q1 环境诱导电子结构变化的可迁移规律 | 多数工作直接预测性质；少数（CRAFT-ε）做构象/片段分解 | **Li⁺ 配位诱导的氧化响应分解（电子/热/系综项）**与“哪一项可迁移”没有被系统研究 |
| Q2 配位诱导氧化响应的独立物理量预测 | H701 已 FAIL（描述符不够）；文献少用热力学循环分解 | 用**热力学循环**（Li⁺ 结合能差）而非描述符；且必须区分“恒等式导出”与“独立预测” |
| Q3 计算量/物理信息充分性/决策风险的关系 | 有 uncertainty-aware 筛选、主动学习（含本仓库 WPB5 负结果） | **充分性分级（L0–L4）**与固定覆盖率风险—覆盖率曲线在“同一数据预算”下的系统比较 |
| Q4 微观结果 → 液相物性（Repo B） | Repo B 已有 g_eff 反演、CRAFT-ε、混合规则 | **跨仓库标准化交接**：状态/方法/单位/适用边界/质量标志；避免把气相量当液相量 |

## 3. 我们的差异化命题（每个都必须可证伪）

| 编号 | 命题 | 为什么现有方法不能直接回答 | 需要什么独立证据 | 什么会推翻它 |
|---|---|---|---|---|
| **OR-P1** | `D_coord` 的电子项可由 Li⁺ 结合能差（中性 vs 阳离子）这一独立热力学循环量预测；而 `D_thermal`/`D_ens` 不由电子结构控制 | 现有描述符路线（H701）失败；CRAFT-ε 不处理 Li 配位 | 匹配分子对/同系物的 LOFO；扩展集补系综 | 若 Li 结合能差与 D_coord 只是恒等式（代数耦合）→ 命题不成立 |
| **OR-P2** | `D_ens`（构象系综项）由分子柔性（可旋转键/构象数）控制，而非电子结构 | WPB7 未分项（且 D_ens 此前误报 0） | 主集 12 的 D_ens vs 柔性；扩展补系综 | 无相关 → 不成立 |
| **OR-P3** | 方法带（functional effect）与 `D_coord` 大小独立 | 此前把方法带当统一误差 | 8 分子的 band vs D_coord | 强相关 → 命题不成立 |
| **OR-P4** | 物理信息充分性分级（L0–L4）在固定覆盖率下能降低独立测试误差 | 现有工作多报总体 MAE | Repo B 的独立外部集 | 不降低 → 不成立 |

## 4. 待补的文献核验

- [ ] 获取 #1/#2/#5 补充材料，核对数据规模与独立验证方式（ACS/Wiley 403）。
- [ ] 获取 CRAFT-ε 全文/训练集清单（arXiv:2610.28850），核对与我们 23 分子的重叠。
- [ ] 电子结构响应/溶剂化热力学/电化学稳定性/局域环境描述符/不确定性筛选的最新综述。
- [ ] #6 的 3 个电解质候选做结构/配方查重。

## 5. 2026-12-17 WP-A5 追加（**必须承认的重叠**）

### 5.1 与本仓库命题直接重叠的两篇

| # | 研究 | DOI | 做了什么 | 重叠 |
|---|---|---|---|---|
| 7 | Holoubek et al., *Incorporating Solvation Effects in Oxidative Stability Predictions of Battery Electrolytes*, J. Phys. Chem. Lett. **2025**, 16, 11398–11404 | [10.1021/acs.jpclett.5c02984](https://doi.org/10.1021/acs.jpclett.5c02984) | MD 采样局域溶剂化环境 + 显式垂直 IP；明确批评“孤立分子 HOMO/LUMO 忽略多体溶剂化与界面” | **配位诱导氧化响应已被研究** |
| 8 | Sagireddy et al., *Integrated ML–MD framework for electrolyte property prediction*, EES Batteries **2026**, 2, 934–946 | [10.1039/D6EB00024J](https://doi.org/10.1039/D6EB00024J) | POS-EGNN 预测 HOMO/LUMO/gap；溶剂化构型系综；**量化配位使 HOMO/LUMO 位移 2–3 eV**，扩展/去溶剂化再调制至 3 eV；12 体系 | **配位位移的大小已有人给出**（轨道能口径） |

**结论：不得声称“首次发现配位改变氧化响应”或“首次做溶剂化系综的配位位移”。**

### 5.2 但物理量不同（我们的立足点）

| 项 | #7 / #8 | 本仓库 |
|---|---|---|
| 量 | 垂直 IP / **HOMO–LUMO 能级** | **Gibbs 自由能差** `S_f`/`S_Li`/`D_coord` |
| 是否热力学电位 | 轨道能 ≠ 电位（见 #9） | 是（含 qRRHO 热化学） |
| 系综 | MD 溶剂化构型 | **构象系综**（显式 3–6 成员）+ `D_ens` |
| 分解 | 单一量 | `D_coord = D_elec + D_thermal`（闭合 0）+ `D_ens` |
| 决策层 | 无 | 区间排序 / 认证-未认证 / 稳健翻转 |

**#9 Peljo & Girault**, *Electrochemical potential window of battery electrolytes: the HOMO–LUMO misconception*, Energy Environ. Sci. **2018**, 11, 2306–2309（[10.1039/c8ee01286e](https://doi.org/10.1039/c8ee01286e)）：
轨道能**不等于**氧化还原电位，电位直接对应 **Gibbs 自由能差**。→ 我们选 G 是正确物理量；
#7/#8 的“2–3 eV”是**轨道能位移**，与我们的 `D_coord`（0.06–1.79 eV）**不是同一个量**。

### 5.3 探索性量化（OR-P5，n=23，先算后写，EXPLORATORY）

| 口径 | 均值 (eV) | 比值 | 相关 |
|---|---:|---:|---:|
| `D_G`（自由能） | 0.643 | — | — |
| `D_orb`（Koopmans HOMO） | 0.880 | **1.37** | **r = 0.382** |

- **符号冲突 1 例（PS）**：自由能 −0.099 vs 轨道 +0.939。
- 另变体（阳离子对 HOMO 差）与 D_G 相关 −0.026（无意义）。
- → 轨道口径既偏大又与自由能排序不一致；**用 HOMO 筛选会改变决策**。
- 详见 `docs/OPEN_RESEARCH_ORP5_EXPLORATORY_20261217.md`。

### 5.4 修正后的差异化命题

| 编号 | 命题 | 与 #7/#8 的区别 | 独立证据 | 推翻条件 |
|---|---|---|---|---|
| **OR-P5** | 配位诱导氧化响应的正确量是 **Gibbs 自由能差**；轨道能位移会系统性高估（探索性：+37%、r=0.38） | 我们同时有 G 与轨道能，可直接量化口径差异 | 独立分子集上复现 r<0.6 且比值>1.15 | 若线性且比值≈1 |
| **OR-P6** | 配位位移可分解为电子 + 热 + 系综三项，量级相当 | #7/#8 只报单量 | 主集 12 已有三项 | 若某项恒可忽略 |
| **OR-P6 结果**（2026-12-17） | **FAIL**：“三项量级相当”被否定（仅 2/12 两项均 ≥10%，中位占比 电子 1.114 / 热 0.117 / 系综 0.032）；但电子单列 Top-6 不等价（ρ=0.902，TMP/SL 互换）→ “不可只报电子项”在 Top-6 成立 | 文献只报单量 | 见 `docs/OPEN_RESEARCH_ORP6_RESULT_20261217.md` | 已检；不改判据 |

### 5.5 其它 2025–2026 研究

| # | 研究 | 说明 |
|---|---|---|
| 10 | Ai & Lu, *Coordination chemistry in advanced redox-active electrolyte designs*, Nat. Rev. Mater. 2025 | 晶体场框架；配体性质/配体场/**熵**影响氧化还原电位 → 支持“熵/系综项重要” |
| 11 | Kumar et al., *Electrolytomics*, Chem. Mater. 2025, 37, 2720 | 电解液大数据整合 |
| 12 | *Active learning accelerates electrolyte solvent screening for anode-free Li metal*, Nat. Commun. 2025 | 序贯贝叶斯 + 模型平均；真实电池容量保持率为目标 |
| 13 | *Deep active learning and knowledge transfer*, Nat. Commun. 2026 | 提到异构不确定性建模 |
| 14 | 非氟弱配位溶剂设计, Angew 2025 | DFT 电荷/轨道布居解释 DME 强配位下氧化稳定性 |

### 5.6 必写的限制

1. 不得声称“首次”研究配位诱导氧化响应（#7/#8 已做）。
2. 与 #7/#8 的数值不可直接比较（自由能 vs 轨道能）。
3. 我们**没有** MD 显式溶剂化；只有 SMD 连续介质 + **构象**系综（不是溶剂化构型系综）。
4. 文献核验为摘要级；ACS/Wiley 全文 403。
