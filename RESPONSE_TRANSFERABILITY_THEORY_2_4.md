# RESPONSE_TRANSFERABILITY_THEORY_2_4 — OPEN RESEARCH 2.4 (WP2455–2464)

- 日期：2026-12-18
- 关系：2.3 的 `ΔY = aΔX + η`、`SNR = aσ(ΔX)/σ(η)`、`c = Corr(ΔX,η)` 框架保留；
  本文件只补充 2.4 的新观测量和适用域，不发明新"统一理论"。

## 1. 规范一致框架（沿用，写死）

- 目标量 Y 必须是规范不变量或明确参考约定的量：
  同 Hamiltonian 轨道差、同电荷态总能量差、偶极、极化率张量、密度差分。
- 绝对轨道能和深芯中位 ΔV_common 只是参考依赖代理；跨原子/跨离子不可直接用同一阈值
  （`CORE_REFERENCE_ANOMALY_REPORT.md`）。同元素 C1s 中位在 Li/Na 离子行上与 all-deep 中位
  差中位 0.10 eV、最大 0.33 eV——建议作为可迁移的稳健代理。
- 相关恒等式（2.3）：
  `ρ_Δ = (SNR + c) / sqrt(SNR² + 1 + 2c·SNR)`；
  均值移动不改变 Pearson；SNR/c 必须带符号；Λ = 1/SNR²。
- 2.4 的信息消融（`INFORMATION_ABLATION_RESULTS.csv`，2.2 Pair A 241 对复算）：
  - 静态描述符：|ρ| = 0.9806；响应目标：|ρ| = 0.3702；
  - 只用 SNR（c=0）：−0.5405（高估 0.17）；只用 c（SNR=0）：+0.2573（翻号）；
  - 去掉均值移动：−0.3702（不变）。
  → "响应可迁移"目前只是同一 GFN2 总体上的统计量，不是独立分子/方法验证。

## 2. 2.4 的新响应观测量：极化率张量

- 6 分子 gas/water 的 α_iso、各向异性（`POLARIZABILITY_TENSOR_PANEL.csv`）：
  α_iso gas→water 全部增大（DMC 46.80→62.59，DME 57.55→77.11，AN 26.82→35.40，
  DMF 47.51→66.25，TMP 69.06→93.30，HEX 68.75→94.92 a.u.）。
- 各向异性比：TMP 0.233→0.107、HEX 0.341→0.110（更各向同性）；AN 0.572→0.586（略增）。
- 3D 有限场（DMC, ±0.005 a.u.）α_iso 46.82 vs 解析 46.80 → 一致（0.04%）。
- 适用域：总能量二次响应在 |F|≤0.02 内残差 6.4e-6 Eh；>0.02 未测；HOMO 轨道响应未拟合。
- 迁移含义：α 是总能量二阶响应，**不是** HOMO 轨道响应；不能用 α 的大小直接预测 ΔHOMO。

## 3. 响应迁移的 2.4 冻结预测

见 `PREDICTION_REGISTER_2_4.csv`（均为未来验证冻结，不改历史阈值）：

- P2.4-1：新溶剂 gas→SMD(water) α_iso 增大 25–45%（r2SCAN-3c）。
- P2.4-2：新溶剂同几何 Li/Na/K dHOMO 极差 ≤0.3 eV，且 core/HOMO 比 >0.8。
- P2.4-3：新 `Li+·solvent·(H2O)2` cluster 的 gas→water dHOMO ≥2.5 eV 且与隐式差 ≤1.0 eV。
- P2.4-5：新分子 |F|=0.005 有限场 α_iso 与解析 Polar 差 ≤1%。
- P2.4-6：同元素 C1s 中位 vs all-deep 中位对离子行差 ≤0.5 eV、对 DMC/DME 差 ≤0.2 eV。

## 4. 适用域与不可声称

- 仅 6 分子（panel）、2 分子（高层级 Li 共同势移）、2 分子（显式 cluster）。
- 仅 r2SCAN-3c（主）+ wB97X-D4/def2-TZVPD（DMC/DME + DEC 单点）。
- 仅 gas / SMD(water)（DEC 用 SMD(acetonitrile)）。
- 不声称统一 T5 理论；不声称响应描述符可迁移到独立分子/方法；不声称 Li 特异。
- 2.1/2.2 冻结预测原样保留；2.3 的 P3.1 仍只是"新计算验证"。
