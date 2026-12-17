# CROSS_REPO_HANDOFF_2_3 — OPEN RESEARCH 2.3

- 日期：2026-12-18；第一仓库基准 802bb9a → 2.3；第二仓库 design05 `cdf8f7e`（只读）
- 数据：2.1 360 身份并集 + 2.1/2.2 handoff + 2.3 更新。

## 1. 更新内容

- **电势参考依赖**：绝对轨道能/共同势移代理是规范依赖的；参考依赖中位 69 eV（最大 210 eV）。
  下游只能用**规范不变量**：轨道差、总能量差、密度/偶极差分；用绝对 HOMO/共同势移时必须标注
  参考定义与依赖范围。
- **匹配空腔（WP2305）**：ghost-Li 匹配空腔不改变 HOMO（≈neutral）；静态点电荷（即使空腔匹配）
  仍不能复现真实 Li⁺ 的 HOMO（因为点电荷不参与 SMD 反应场）。因此：
  Li⁺ 的 HOMO 上移主要是**带电态/连续介质溶剂化（共同势移）**；Li 特异性**不可识别**。
- **高层级（WP2309）**：DMC/DME 的 wB97X-D4/def2-TZVPD 复现共同势移主导
  （dCore 4.25/4.25，dInternal −0.41/−0.50）；非 r2SCAN-3c 伪影。
- **Na≈Li**（2.2）：同电荷离子几乎相同 → 不是 Li 特异。
- **电子态**：还原轴仍 NOT_ESTABLISHED；2.2 3 分子 diffuse+STAB 显示 gas EA 仍负、
  SMD DMC 转正、AN/DME 水相 SCF 失败。
- **DEC**：LiMR+ 是鞍点（−61.36 cm⁻¹）→ MISSING_STATE 非仅 timeout。

## 2. 第二仓库 design04/05 负结果（保留）

- design04：A0 ε MAE 12.81 vs A6 21.45（+67.5%）；A4 无显著增益；D4-G2 FAIL、D4-G5 FAIL。
- design05：pair descriptors 无独立增益（D5-G3 FAIL）；thermo NOT_IDENTIFIABLE；
  校准失败；no unified theory chain。
- 第一仓库不期待“加微观描述符就改善 ε”；若有独立增益需公平消融；若无，也应报告。

## 3. 安全子集

- L0 静态（ORCA r2SCAN-3c/GFN2）；L1 环境响应（GFN2）；L2 Li D_orb/D_IP 仅排序；
  L3 构象（12 分子）；L4 合法性/方法不确定性（不可靠标签）。
- 禁用：target_* 作特征；legality/EA 作可靠标签；D_orb/D_IP 当 Gibbs；2.2/2.3 pilot 外推 360。
- 360 = 332 neutral + 27 salt + 1 metal complex；无效 Li 60+2；tainted 1 tautomer。
