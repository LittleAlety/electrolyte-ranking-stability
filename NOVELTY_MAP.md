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
