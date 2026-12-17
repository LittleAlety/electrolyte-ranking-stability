# RESPONSE_TRANSFERABILITY_THEORY — OPEN RESEARCH 2.2 (WP3)

- 日期：2026-12-17
- 基准：2.1 的 SNR/残差框架；本阶段用 NEW ORCA 对照做独立检验（首批 6 分子）
- 重要更正：见 `OPEN_RESEARCH_2_1_INDEPENDENT_AUDIT.md` §2。
  **常数截距/平均残差变化不改变 Pearson 相关系数**；均值移动是绝对偏置，不是相关下降原因。

## 1. 一般响应模型（统计恒等式，不是物理定律）

对两个同总体、同方法、同态定义的物理量 \(X,Y\)：

\[
Y_i = aX_i + b + \delta_i,\qquad
\Delta Y_i = a\Delta X_i + \eta_i
\]

其中 \(\eta_i=\Delta\delta_i\)。记 \(\Delta X=\Delta X_i\)：

\[
\mathrm{Cov}(\Delta X,\Delta Y)=a\,\mathrm{Var}(\Delta X)+\mathrm{Cov}(\Delta X,\eta)
\]

\[
\mathrm{Var}(\Delta Y)=a^2\mathrm{Var}(\Delta X)+\mathrm{Var}(\eta)
+2a\,\mathrm{Cov}(\Delta X,\eta)
\]

定义**带符号响应信噪比**与残差-响应相关：

\[
\mathrm{SNR}=\frac{a\,\sigma(\Delta X)}{\sigma(\eta)},\qquad
r_\eta=\mathrm{Corr}(\Delta X,\eta)
\]

则

\[
\rho_\Delta
=\frac{\mathrm{SNR}+r_\eta}
{\sqrt{\mathrm{SNR}^2+1+2r_\eta\,\mathrm{SNR}}}.
\]

- 若 \(a>0\)、\(r_\eta=0\)：\(\rho_\Delta=1/\sqrt{1+\Lambda}\)，其中
  \(\Lambda=\mathrm{Var}(\eta)/(a^2\mathrm{Var}(\Delta X))\)。
- 若 \(a<0\) 或 \(r_\eta\neq0\)：必须用完整式；不能只报 \(1/\sqrt{1+\Lambda}\)。
- 这些是代数恒等式；**不宣称为原创物理理论**。真正的科学问题是：
  能否用**独立、低成本、物理意义明确的变量**预测 \(\eta\) 的方差、协方差或迁移边界。

## 2. Pair A 的更正与分解

Pair A：free HOMO vs vertical dSCF IP，gas→water，n=241。复算：

- 静态 Pearson **−0.9806**（Spearman −0.8444）；
- 响应 Pearson **−0.3702**（Spearman −0.2939）；
- 中心化 `ΔY` 后 Pearson 仍 **−0.3702**（常数均值移动无影响）；
- `mean(ΔY)=−2.2515 eV`、`mean(Δη)=−2.2824 eV`；这是绝对偏置，不是相关下降原因；
- `sd(ΔX)=0.1877`、`sd(Δη)=0.3055`、`a=−1.0457`、`SNR=−0.6424`、`rη=+0.2573`；
- `Cov(ΔX,ΔY)=aVar(ΔX)+Cov(ΔX,Δη) = −0.03683 + 0.01475 = −0.02208`；
- `Var(ΔY)=0.10098 = 0.03851 + 0.09332 − 0.03085`；
- 若 `Var(η)=0` → ρ=−1；若 `Cov(ΔX,η)=0` → ρ=−0.540；
  观测 −0.370 来自负 a、较大 Var(η) 与正 rη 的组合。
- 结论：**低响应相关由残差方差/协方差与斜率控制；不是均值截距**。
  2.1 文档中相关表述已被审计更正；数值结论不变，冻结预测不变。

## 3. 物理预测变量（待检验）

候选独立预测变量（均在看到真实响应误差前定义）：

| 变量 | 物理含义 | 预期方向 | 低成本来源 |
|---|---|---|---|
| 电荷态 | neutral / radical cation / Li+ / Na+ / point charge | 带电态响应更大；Li 特异性部分受电子态混杂 | 现有 W21 或少量 ORCA |
| 局域电场/距离 | 点电荷/Li/Na 距离与电荷 | 场强越大，响应/极化越大 | 新 ORCA 点电荷距离扫描 |
| 极化率 α | 电子软度 | α 越大，诱导响应越大，但 O_orb 可能更小 | GFN2/ORCA |
| 分子尺寸/体积 | 空间范围/去局域化 | 尺寸越大，响应/极化越大 | 分子量/构象/体积 |
| 轨道局域性 | 轨道空间分布/给体局域 | 局域轨道响应与离域轨道不同 | 轨道组成/密度 |
| 电子密度响应 | 偶极/电荷/自旋密度变化 | 直接控制内部重排 | 新 ORCA 密度/偶极 |
| 构象重分布 | 系综统计/参考选择 | 参考选择是一阶误差源 | WP4 |
| 方法敏感性 | S2/S4、GFN2/ORCA | 方法误差可超过目标效应 | 2.1 method audit |

**禁止循环**：不能用待预测的 \(\eta\)、响应误差或同一环境响应去构造“预测描述符”；
预测变量必须来自不同方法/不同条件/独立信息。

## 4. 2.2 的独立检验设计（首批 ORCA）

对照（A–H）：
- A 中性；B +1 点电荷；E 冻结 Li⁺；F 弛豫 Li⁺；D 冻结 Na⁺；G 自由基阳离子；
  H 远距离点电荷（3.8 Å）。
- 环境：gas、SMD(water)；方法：ORCA r2SCAN-3c；分子：DMC/DME/AN/DMF/TMP/n-Hexane。
- 预测：
  - P2.1A（历史冻结）：低 SNR/低 rη 配对 → 静态高/响应低；首批用 ORCA 新计算检验
    电荷态/点电荷响应的层级与方向。
  - P3.1/P3.3：点电荷/Na⁺ 与真实 Li⁺ 的差异；若点电荷接近 Li⁺，则 Li 特异性主要是
    静电场/电荷态；若差异大，则 Li 电子/Pauli/电荷转移不可忽略。
  - P3.4：剔除无效 Li 态后，Li 电荷/距离与响应仍弱相关（已有 W21 审计；新 ORCA 可
    进一步检验 SOMO/HOMO 与电荷）。
- 注意：M⁺ 是开壳层 SOMO（α）；Li⁺/Na⁺/中性为闭壳层 HOMO。比较的是“电荷态”，
  不是同一电子态；不能把差异唯一归因于 Li 特异性。
- 点电荷/Na⁺ 与真实 Li⁺ 的连续介质空腔/反应场/电子态不匹配；只能做受控对照，
  不能直接做“唯一物理贡献”的减法。

## 5. 首批 ORCA 结果的独立检验（待写入）

- 运行中：`work/or_2_2/batch1/`；原始输出保留。
- 待完成：生成 `CHARGE_FIELD_COORDINATION_DECOMPOSITION.md` 与
  `INDEPENDENT_PREDICTION_RESULTS.csv`。
- 检验结果出来前，不修改 2.1 的九条冻结预测方向/门槛；若发现原预测定义错误，
  保留原版本并登记新版本及原因。

## 6. 现有证据与未解决

- 2.1 内部：Pair A 静态高/响应低；Pair C 静态高/响应高；Pair B 中间；均为同平台，
  不是独立验证。
- 3 个竞争解释仍需新计算区分：
  1. 净电荷/反应场主导（H-A）；
  2. 局域电场主导（H-B）；
  3. 诱导极化（H-C）；
  4. Li 特异性配位/电荷转移（H-D）；
  5. 几何弛豫（H-E）；
  6. 多机制耦合（H-F）。
- 首批 ORCA 对照是“新计算验证”，不是“独立分子/方法/实验验证”；证据等级分开记录。
