# SMD 阴离子两腿诊断方案 v1（只诊断，不跑新算）

日期：2026-11-28（Lead 批准前不提交任何作业）
对象：job 4662751 的两条失败腿
- `DMC_smd_M_minus_retry_v2`（4662751_1）：几何 15 圈 HURRAY、4/5（仅 ΔE 2.796e-7 > 2e-7），
  **AnFreq 的 CP-SCF 响应方程不收敛**，ORCA 在 SCF RESPONSE 阶段错误终止；3.634 core-h。
- `DME_smd_M_minus_retry_v2`（4662751_2）：几何 35 圈 HURRAY、4/5（ΔE −1.52e-5），
  AnFreq 完整（48=3N 模式）但出现 **1 条 −41.02 cm⁻¹ 虚频**；8.000 core-h。

纪律：这两条是**失败尝试**，核时进「失败尝试」账（14.092 + 11.634 core-h），**不得**用于认证成本模型；
只有 PASS 或 CONVERGED_HURRAY_STRICT_TABLE_UNMET（且硬项全过）的腿才算模型代价。

## 1. DME −41 cm⁻¹ 的性质诊断

已读证据（零新增计算）：
- 频率表：mode 6 = **−41.02 cm⁻¹**（mode 7 起 87.78 / 114.28 / 190.71…，gap 很大）；
- 模式向量（`NORMAL MODES` 块）：分布式，最大位移在 atom 13/14（|d|≈0.58/0.56），次为 5/6/9
  —— 与 **端基甲基/终端扭转**的软模特征一致（DME 16 原子）；
- SCF 已很紧：最后一圈 `Last Energy change ≈ -7.95e-10`（容差 1e-8），所以**不太可能是 SCF 噪声**；
- 输入是 `TightSCF`；AnFreq 解析 Hessian + SMD + 弥散基，数值 Hessian 噪声在软模上常见。

诊断步骤（同一几何，不改结构）：

| 编号 | 设置 | 判据 | 预估（4 核） |
|---|---|---|---|
| **DME-D1** | `! VeryTightSCF AnFreq`，从 `job.gbw` + `job.xyz` 重启（同几何） | 虚频消失或漂移 > 5 cm⁻¹ ⇒ 数值/SCF 敏感 | **0.6–1.0 core-h** |
| **DME-D2** | `! VeryTightSCF NumFreq`（同几何；NumFreq 是冻结协议里保留的 Hessian 方法敏感性诊断） | 漂移 ⇒ 数值 Hessian 噪声；稳定在 −41±2 ⇒ 真鞍点 | **9–13 core-h** |
| 若真鞍点 | 沿 mode 6 位移后重优化 + AnFreq（复用 `scripts/production/jobs/reopt_saddle.py` 的模式位移逻辑） | 新极小须五项 + 0 虚频 | **6–8 core-h/次，预算 2 次 = 12–16** |

## 2. DMC CP-SCF 崩溃的处置

已读证据（零新增计算）：
- 几何已在 15 圈 HURRAY（4/5，仅 ΔE 2.796e-7 超 2e-7）；`job.gbw`/`job.xyz`/`job.engrad` 都已保存；
- 失败在 AnFreq 的响应方程：CP-SCF 迭代 117–127 的 `||err||_max` 在 3.5e-3…1.8e-1 之间来回振荡，
  127 次后报 `SHARK/CP-SCF Solver ... did not converge`；不是 SCF 本身的问题。

候选与推荐：

| 编号 | 设置 | 评价 | 预估（4 核） |
|---|---|---|---|
| **DMC-D1** | 从 `job.gbw` + 末几何重启 `AnFreq`，`! VeryTightSCF` + `%scf MaxIter 500` | 最便宜；CP-SCF 的收敛性可能依赖初猜/轨道，值得先试 | **0.6–1.2 core-h** |
| **DMC-D2** | `! VeryTightSCF NumFreq`（同几何；不需要 CP-SCF，只用梯度） | 已知可行的兜底；NumFreq 是冻结协议保留的 Hessian 敏感性诊断 | **6–8 core-h** |
| 不推荐 | `! RIJCOSX def2/J` | **改变方法**（RI 近似），破坏与冻结生产腿的同方法配对；若要用必须作为新设定登记且不得混池 | — |

## 3. 成本汇总（按 4 核；失败尝试不计入模型）

| 档 | 内容 | 预估核时 |
|---|---|---|
| **A（先做）** | DMC-D1 + DME-D1（各 1 条 AnFreq 重启/重算） | **1.2–2.2** |
| **B（A 不够才做）** | DME-D2 NumFreq（9–13）+ DMC-D2 NumFreq（6–8） | **15–21** |
| **C（仅当确认真鞍点）** | DME 模式位移 + 重优化 + AnFreq ×1–2 次 | **12–16** |
| 最坏合计 | A+B+C | **28–39** |

参照：DME 的 AnFreq 解析 Hessian 实测约 8.5 min（`Property calculations 509 s`），
每圈 Opt（SCF+梯度）约 2.4 min；NumFreq 需要 6N 个位移梯度（DME 96、DMC 72）。

## 4. 需要 Lead 批的三件事

1. 是否批准 **A 档**（约 1.2–2.2 core-h）先跑，按结果再决定 B；
2. 若 A 的结果是「漂移/消失」（数值噪声），DME 是否直接以 VeryTightSCF+AnFreq 结果作为该腿频率证据
   （需要一条口径登记：SCF 档从 TightSCF 升到 VeryTightSCF 是否算协议内技术重试）；
3. 若 A 的结果是「真鞍点」，批准 C 档的模式位移重优化预算（12–16 core-h）。
