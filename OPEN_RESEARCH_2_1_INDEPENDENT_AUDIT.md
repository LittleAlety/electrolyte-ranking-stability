# OPEN RESEARCH 2.1 独立复审（OPEN RESEARCH 2.2 / WP0）

- 日期：2026-12-17
- 基准：OPEN RESEARCH 2.1 最终提交 `0fcac62`；复审零新计算
- 审计脚本：`scripts/production/analysis/build_open_research_2_2_wp0_audit.py`
- 审计输出：`outputs/physics_completion/open_research_2_2/wp0_20261217/`
- 原则：不修改 2.1 冻结结论；对错误解释单独更正；不把历史数据再分析冒充独立验证。

## 0. 复审结论（先写死）

1. **Pair A 的“平均截距变化导致相关性下降”解释是错误的，必须更正。**
   常数截距/均值变化**不会改变 Pearson 相关系数**。Pair A 的响应相关低是因为
   **差分残差的方差与协方差**大，以及负斜率与正 `rδ` 的组合；均值移动只是绝对偏差，
   不是相关系数下降的原因。详见 §2。
2. **M⁺ 与 LiM⁺ 不是同一电子态**：M⁺ 是开壳层双峰（SOMO，unpaired=1），LiM⁺ 是
   中性分子 + Li⁺（charge +1，无 unpaired）的闭壳层体系。因此“Li-vs-free 52×”
   不能被解释为纯 Li 特异性；2.1 的“主要是带电态”方向成立，但需要同电子态对照。
3. **Pair A 的静态相关/响应相关数值可复算**：静态 Pearson −0.981、响应 −0.370；
   中心化后响应相关不变（−0.370）；残差协方差置零时响应相关为 −0.540，
   这是“低相关”的更准确分解。
4. TMP 参考选择结论、OR-P5 功效数字、还原轴 NOT established、360 身份并集、
   九条冻结预测均可复算且未被改写。
5. 本次复审不产生新的确认；2.1 的所有限制仍有效。

## 1. 电子态与轨道定义（重点审计）

来源：Repo B `probes/w23_redox_dscf.py` 与 `probes/w23_orbital_medium.py`
（只读 `617be6c` / 更新 `0e048bc`，两者该定义一致）：

- **M（neutral）**：charge 0，unpaired 0，闭壳层 HOMO。
- **M⁺（cation）**：charge +1，unpaired 1，开壳层**自由基阳离子**；
  `cation_homo_eV` 实际是 **α-SOMO**，不是闭壳层 HOMO。
- **LiM⁺**：neutral + Li⁺，charge +1；Li arm 没有设置 unpaired，闭壳层 HOMO
  （对闭壳层中性母体）。
- 因此 2.1 WP3 的 `cation` vs `LiM⁺` 是**电荷匹配但电子数/自旋不匹配**的对照；
  2.1 已明确此限制，复审确认该限制是实质性的，不是措辞问题。
- 环境参考：`w23` 用 xTB/ALPB 固定介质；`w23_redox` 用 xTB/ALPB 垂直 dSCF；
  轨道能量是模型内的轨道能，**没有做绝对电势零点对齐**。跨环境、跨电荷态的
  轨道能绝对位置不能直接解释为真实静电势；同态内环境差异可作为响应量，
  但“共同势移 vs 内部重排”需要 WP1 的明确参考方案。
- 建议后续：M⁺ 层改称 SOMO；LiM⁺ 与 M⁺ 的对照明确标为“charge-matched,
  electronic-state-mismatched”；不要用单一 HOMO 标签混合二者。

## 2. Pair A 更正：均值截距不是相关性下降的原因

数据：W21-246 free HOMO vs vertical dSCF IP，gas→water（n=241）。
`Y=aX+b+δ`；`ΔY=aΔX+Δδ`。

### 2.1 重算结果

| 量 | 值 |
|---|---:|
| 静态 Pearson r(HOMO, IP) | **−0.9806** |
| 静态 Spearman | −0.8444 |
| 响应 Pearson r(ΔX,ΔY) | **−0.3702** |
| 响应 Spearman | −0.2939 |
| 中心化 ΔY（减均值）后 Pearson | **−0.3702**（不变） |
| mean(ΔX) | −0.0295 eV |
| mean(ΔY) | −2.2515 eV |
| mean(Δδ) | −2.2824 eV |
| sd(ΔX) | 0.1877 eV |
| sd(ΔY) | 0.3178 eV |
| sd(Δδ) | 0.3055 eV |
| 静态斜率 a | −1.0457 |
| signed SNR = a·sd(ΔX)/sd(Δδ) | **−0.6424** |
| rδ = Corr(ΔX,Δδ) | **+0.2573** |
| 公式预测 ρ | −0.3702（与观测一致） |

### 2.2 协方差/方差分解

- `Cov(ΔX,ΔY) = a Var(ΔX) + Cov(ΔX,Δδ)`
  = **−0.03683 + 0.01475 = −0.02208**。
- `Var(ΔY) = a²Var(ΔX) + Var(Δδ) + 2aCov(ΔX,Δδ)`
  = **0.03851 + 0.09332 − 0.03085 = 0.10098**。
- 若残差方差为 0 → ρ=−1（完全由 aΔX 决定）。
- 若残差-响应协方差为 0（仅保留残差方差）→ ρ=−0.540；
  观测 −0.370 是因为正 rδ 与负 a 的组合进一步削弱负相关。
- **常数均值移动**：mean(ΔY)=−2.25 eV、mean(Δδ)=−2.28 eV 很大，但
  centering 后 Pearson 完全不变（−0.3702→−0.3702）。它影响**绝对预测偏差/截距**，
  不影响相关。2.1 报告/文档中“环境改变截距/平均残差导致相关性下降”的表述必须更正为：
  **响应相关低由 sd(Δδ)、Cov(ΔX,Δδ) 与 a 控制；均值移动只导致系统偏置。**
- 结论：仍支持“SNR/残差协方差控制差分可迁移”，但应去掉“平均截距导致相关下降”的
  错误因果解释。该错误不影响静态/响应数值本身，也不改变 2.1 冻结预测。

## 3. 构象与 TMP 审计

- 复审 `wp4`：
  - `D_primary` 与历史 single 最大残差 **4.67e-7 eV**；
  - `D_ensemble` 与历史 D_coord 最大残差 **4.77e-7 eV**；
  - `−C_total_D` 与历史 D_ens 最大残差 **4.67e-7 eV**；
  - TMP `C_ref_D=+0.2529 eV`、`C_stat_D=−0.0107 eV`、`C_total_D=+0.2422 eV`、
    历史 `D_ens=−0.2422 eV`。
- 符号定义：`C_reference=G_min−G_primary`、`C_statistical=G_ensemble−G_min`；
  历史 `D_ens=D_primary−D_ensemble=−C_total_D`。复审确认符号一致。
- 限制：多数状态 `pool_limited`；**“真实统计贡献普遍较小”只能在已注册构象池内成立**，
  不能外推为完整构象空间；2.1 文档已保留该限制，复审再次强调。

## 4. OR-P5 功效审计

- 复算 n=23：Pearson 0.38155、Spearman 0.53458、ratio-of-means 1.36921、
  mean abs diff 0.34278。
- 复算 E1/E2：E1 n≈51.47、E2 n≈76.14；与 2.1 一致。
- 逐分子 ratio 范围 [−9.51, 8.90]；均值/中位数不稳定，复算确认。
- 2.1 的“52 只回答 E1、E2 需约 77”的结论成立；联合判据 80/105 为模拟近似，
  不是精确解析值；2.1 已标注近似，复审保留该限定。
- 九条冻结预测：仍为 `FROZEN_FOR_FUTURE_VALIDATION`；未修改方向/门槛。

## 5. 还原态与 Li 数据质量审计

- 还原轴：GFN2 legal 52/154/154/161；ORCA full gas legal 0/28、SMD legal 4/28；
  paired 22 gas 0/22、SMD 2/22；paired legal κ=0；EA 符号一致率 0.318。
  复算与 2.1 一致；**NOT established** 保持。
- Li 数据：236 个三态分子中 60 个 `donor_atoms=0`、2 个 Li Mulliken 电荷≈−8；
  最终中性给体有效 n=156。复审确认这些是**非目标 Li 态**，不是简单数值噪声。
- Mulliken 电荷只能作为诊断之一，不能作为合法性唯一判据；2.1 已用 donor_atoms+L
  q 等过滤，但更严格合法性仍需电子密度/键图/自旋分析。
- 2.1 的“Li 52× 主要是带电态”方向成立，但必须同时保留“M⁺ 自由基 vs LiM⁺ 闭壳层”
  的电子态混杂限制；不能把 WP3 的电荷态对照当作 Li 特异性已分离。

## 6. 身份并集审计

- CORE239 ∩ W21 = 125；并集 360；360/360 InChIKey 验证；
  27 salt/ion pair + 1 neutral metal complex；4 name synonym + 1 tautomer；
  复审与 2.1 一致。
- 360 不是同质中性溶剂总体；下游必须按 salt/complex 分层。

## 7. 复审行动项

1. 在 2.2 及后续文档中，**删除/更正**“平均截距变化导致响应相关性下降”的表述；
   改用 §2 的方差/协方差分解。2.1 原文件保留为历史版本；本审计为更正依据。
2. 将 M⁺ 的“HOMO”统一改称 **SOMO**；明确 M⁺/LiM⁺ 电子态不匹配。
3. 后续 WP2/WP3 需要：
   - 同电子态/同电荷的点电荷/Na⁺/冻结几何对照；
   - ORCA 同集 cation/Li SOMO/HOMO vs IP；
   - 用电子密度/自旋密度而非仅 Mulliken 电荷判断 Li 态合法性。
4. 构象结论必须按 WP4 的“池内”限定表述；不得宣称完整系综统计普遍很小。
5. 冻结预测不修改；新预测另立版本。
