# RESPONSE_TRANSFERABILITY_THEORY_2_3 — OPEN RESEARCH 2.3 (WP2315–2318)

- 日期：2026-12-18
- 关系：`ΔY = aΔX + η`；`Y = aX + b + δ`；`η = Δδ`
- 重要：统计恒等式**不是原创物理理论**；本文件只建立可检验的控制量。

## 1. 一般表达式

\[
\mathrm{Cov}(\Delta X,\Delta Y)=a\mathrm{Var}(\Delta X)+\mathrm{Cov}(\Delta X,\eta)
\]
\[
\mathrm{Var}(\Delta Y)=a^2\mathrm{Var}(\Delta X)+\mathrm{Var}(\eta)+2a\mathrm{Cov}(\Delta X,\eta)
\]
令 \(\mathrm{SNR}=a\sigma(\Delta X)/\sigma(\eta)\)、\(c=\mathrm{Corr}(\Delta X,\eta)\)：
\[
\rho_\Delta=\frac{\mathrm{SNR}+c}{\sqrt{\mathrm{SNR}^2+1+2c\,\mathrm{SNR}}}
\]
正斜率、c=0 时 \(\rho_\Delta=1/\sqrt{1+\Lambda}\)，\(\Lambda=\mathrm{Var}(\eta)/(a^2\mathrm{Var}(\Delta X))\)；
负斜率或 c≠0 必须用完整式。

## 2. 边界行为（WP2316）

- Λ→0（信号主导）：ρ→1（a>0）；a<0 时 ρ→−1。
- Λ→∞（残差主导）：ρ→0。
- c→+1（残差与响应同向共变）：若 SNR<0（a<0）则 rho 可被进一步拉低；若 a>0 则分母…需数值看。
- c→−1：亦然。
- 响应信号趋近零（aσ(ΔX)→0）：SNR→0，ρ→c（可能 ±1）→ 低信号时相关性不可靠。
- 斜率 a 接近 0：ρ 由 c 决定，不能用 ρ 推断“可迁移”。
- 方差退化（Var(ΔX)=0）：公式分母 0，需报告 N/A。
- **均值移动不改变 ρ**：`ΔY → ΔY+k` 常数 k 不改变 Pearson/Spearman；只影响绝对偏差。
- **正负斜率**必须用带符号 SNR，不能只报 |SNR|。

## 3. 2.2/2.1 数值（复算）

- Pair A：静态 −0.9806，响应 −0.3702，SNR −0.6424，c=+0.2573，Λ = 1/SNR² = **2.424**；
  完整式预测 −0.3702。
- Pair C：SNR=2.678，c=−0.205，静态 0.947、响应 0.930。
- Pair B：SNR=0.988，c=−0.655，静态 0.810、响应 0.404。
- 注意：这三对是同一 GFN2 总体，不是独立验证。

## 4. 事前的物理预测变量（WP2317，禁止循环）

候选（必须在看到真实响应误差前定义，且与响应不同源）：
- 量化的电荷态/是否带电（+1 vs 0）；
- 局域电场（从 2.3 距离扫描 / 点电荷场）；
- 极化率 α（GFN2/ORCA 已有）；
- 分子尺寸/体积；
- 轨道局域性（交叠/组成）；
- 几何响应/构象灵活性（rotatable bonds/donor count）；
- 方法间差异（GFN2 vs ORCA：已有 CORE239 同几何静态差）。
- **禁止**：用真实响应 ΔY 或误差 η 反向构造“预测特征”。
- 样本量：2.1 23 + 2.2 6 太少；不训练复杂模型。目前只做单变量/保守基线。

## 5. 冻结预测管理（WP2318）

- 2.1 9 条 + 2.2 6 条 = 15 条；原文/状态保留（`INDEPENDENT_PREDICTION_RESULTS.csv`
  与 `INDEPENDENT_PREDICTION_REGISTER_2_2.csv`）。
- 状态：
  - P3.1：PASS（新计算验证；非独立分子/方法；2.3 说明只能证明“点电荷模型≠真实离子”）
  - P2.1A/B、P3.4、P4.1/2、P5.1、P6.1、P7.1：NOT_TESTED
  - 2.2 的 P2.2-1..6：FROZEN 未验证
- 优先级：P3.1 已过；下一优先 P6.1（diffuse/STAB 已部分有）、P7.1（DEC）、P2.2-1
  （匹配空腔——2.3 WP2305 部分检验但点电荷仍无反应场）、P2.2-3（C3）、P2.2-5。
- **不得修改历史预测方向/门槛**；若定义问题，保留原版另立新版。
