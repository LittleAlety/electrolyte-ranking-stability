# HYPOTHESIS REGISTER 2.2 — OPEN RESEARCH 2.2

- 日期：2026-12-17
- 基准：2.1 `0fcac62`；`HYPOTHESIS_REGISTER_2_1.md` 保留。
- 状态词：PROPOSED / EXPLORATORY / SUPPORTED_WEAK / SUPPORTED_CONDITIONAL /
  SUPPORTED_STRONG / CONTRADICTED / INCONCLUSIVE / NOT_IDENTIFIABLE / METHOD_LIMITED。

## 1. 继承的 2.1 结论（不改写）

- 2.1 的 Li 电荷态对照、Pair A/B/C、TMP 参考构象、OR-P5 功效、还原轴不可判定、
  360 身份并集、九条冻结预测全部保留。
- **2.2 WP0 更正**：2.1 中“平均截距变化导致 Pair A 响应相关下降”的表述错误；
  常数均值移动不改变 Pearson r；低相关由残差方差/协方差控制。
  该更正不改变数值/冻结预测；见 `OPEN_RESEARCH_2_1_INDEPENDENT_AUDIT.md`。

## 2. 2.2 新假设

| 编号 | 所属 | 假设 | 竞争解释 | 可证伪 | 状态 |
|---|---|---|---|---|---|
| **H2.2-1** | WP1 | Li⁺/Na⁺/阳离子的大 HOMO 环境位移主要是“共同势移”（模型内核心参考），内部轨道重排仅占小部分 | 内部电子结构重排主导（H-C/H-D） | 若 Δinternal 与 ΔHOMO 同量级（>50%） | **SUPPORTED_CONDITIONAL**（首批 ORCA；6 分子；共同势移中位 ~100%，Δinternal −0.1…−0.4 eV） |
| **H2.2-2** | WP2 | 外部 +1 点电荷（同 Li 位置）不产生真实 Li⁺ 的 ~+4 eV HOMO 响应 | 局域电场/点电荷足以解释 Li⁺ 大位移 | 点电荷与 Li⁺ 差 <0.5 eV | **SUPPORTED_WEAK/CONDITIONAL**（差值 3.0–4.4 eV；但点电荷无 SMD 空腔/反应场，非唯一归因） |
| **H2.2-3** | WP2 | Na⁺ 与 Li⁺ 的 HOMO 环境位移几乎相同 → 主项是电荷态/共同势，不是 Li 特异 | Li 特异性主导 | Na/Li 差 >1 eV | **SUPPORTED_WEAK**（water 差 −0.08…+0.20 eV；同几何同电荷） |
| **H2.2-4** | WP2 | 几何弛豫（Li⁺ 弛豫 vs 冻结）对主效应是小修正 | 几何弛豫主导 | 弛豫差 >2 eV 或改变符号 | **SUPPORTED_CONDITIONAL**（Δ +0.1…+0.69 eV；DME 最大；xTB 几何） |
| **H2.2-5** | WP1/2 | 垂直 IP 环境响应是负的（环境稳定化），与中性 HOMO 位移方向/量级不同 | 轨道响应≈IP 响应 | ΔIP 与 HOMO 位移同号同量级 | **SUPPORTED_CONDITIONAL**（新 ORCA：ΔIP −1.9…−3.0 eV；HOMO −0.45…+0.18） |
| **H2.2-6** | WP2 | 当前数据不能识别 Li 特异性配位/电荷转移项 | 已有对照已分离 | 需匹配 SMD 空腔/电子结构对照 | **NOT_IDENTIFIABLE**（B/E 空腔/电子态不匹配） |
| **H2.2-7** | WP4 | 粗 Top-k 可用充分低能构象（C1）替代完整系综（C2）；细排序仍需 C2 | 完整系综总是必要 | C1→C2 翻转 >某阈值或 Top-k 改变 | **SUPPORTED_CONDITIONAL**（Top-6 相同；C1→C2 3/66 翻转；pool_limited 未解） |
| **H2.2-8** | WP5 | diffuse/STAB/adiabatic EA 会改变还原态 legal 标签 | 现有标签稳健 | 标签不变且子集充足 | PROPOSED（未执行） |
| **H2.2-9** | WP6 | DEC LiMR+ 补全后 S2/S4 方法敏感性仍大 | 方法敏感性消失 | 需计算 | PROPOSED（未执行） |
| **H2.2-10** | WP3 | P3.1（点电荷 vs Li⁺ 差 ≥1 eV）在新 ORCA 计算上成立 | 点电荷≈Li⁺ | 差值 <1 eV | **PASS（新计算，6 分子；空腔不匹配 caveat）** |

## 3. 证据等级说明

- 新 ORCA 首批（6 分子 × 7 对照 × 2 环境 = 84 SP）是“新计算验证”，
  不是“独立分子/独立方法/独立实验验证”。
- 与 2.1 GFN2/ALPB 不混合做显著性比较；2.1 的九条冻结预测只改了 P3.1 的检验状态，
  其余仍 NOT_TESTED。
- 所有结论的适用域 = 6 分子（DMC/DME/AN/DMF/TMP/HEX）+ ORCA r2SCAN-3c + gas/SMD(water)。

## 4. WP5 小规模还原诊断（2.2 新增）

- 执行了 3 分子（DMC/AN/DME）wB97X-D4/ma-def2-TZVPP + STAB（gas 与 SMD water）。
- Gas EA：DMC −0.507、AN −0.302、DME −0.761 eV（均负）；阴离子 STAB stable，⟨S²⟩≈0.750。
- Water：DMC EA +0.741 eV；AN/DME 阴离子 SCF 失败（不填数）。
- **H2.2-8 更新**：PROPOSED → **SUPPORTED_CONDITIONAL（小规模）**：弥散基组+STAB 未改变
  gas 非束缚判断；SMD 可使 EA 转正；但 AN/DME water 失败，不能给完整标签。
- 还原轴仍 NOT established；adiabatic EA/显式溶剂 EA 仍未做；3 分子不外推。
