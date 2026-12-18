# CROSS_REPO_HANDOFF_2_4 — OPEN RESEARCH 2.4

- 日期：2026-12-18；第一仓库基准 e245f91 → 2.4；第二仓库 design05 `cdf8f7e`（只读；design06 未读取，fetch 失败）
- 数据：2.1 360 身份并集 + 2.2/2.3 handoff + 2.4 更新。

## 1. 2.4 更新

- **规范一致性（重要）**：
  - 绝对轨道能/深芯中位 ΔV_common 是参考依赖代理；2.4 诊断出 69–210 eV 异常来自参考定义混用
    （Na 1s、TMP P 1s），不是 bug。
  - 可跨分子/跨方法传递的量：同 Hamiltonian 轨道差、同电荷态总能量差、偶极、极化率张量、
    密度差分；同元素 C1s 中位在 Li/Na 离子行上与 all-deep 差中位 0.10 eV、最大 0.33 eV。
- **离子特异性**：
  - K⁺ 同几何/同位置（DMC/DME）：dHOMO 3.724/3.572 eV，与 Li（3.838/3.739）、Na（3.755/3.653）
    相差 ≤0.17 eV → 仍非 Li 特异。
  - 显式第一壳层 cluster（Li⁺·DMC/DME·(H₂O)₂）：gas→water dHOMO 3.386/3.757 eV、dCore 4.095/3.996 eV
    → 显式壳层没有消除连续介质共同势移。
  - Li 特异性仍 **NOT_IDENTIFIABLE**；ORCA 点电荷不参与 SMD 反应场（关键缺失能力）。
- **极化率张量**：6 分子 gas/water 的 α_iso/各向异性（`POLARIZABILITY_TENSOR_PANEL.csv`）；
  DMC 三维有限场与解析 Polar 一致（α_iso 46.82 vs 46.80）。α 是总能量响应，不是 HOMO 响应。
- **DEC**：LiMR+ 仍是鞍点（−61.36 cm⁻¹）；2.4 做了最小 downhill 搜索（WP2446）：
  结果见 `DEC_MINIMUM_SEARCH_REPORT_2_4.md`；在 wB97X-D4/def2-TZVPD Opt+AnFreq 完成前，
  C2 仍 PROVISIONAL、DEC 仍 MISSING_STATE。
- **AN/DME 水相阴离子**：2.2 的"water"输入实际缺 SMD(water)；2.4 用正确 SMD(water)+STAB 重试
  （WP2450）：DMC 收敛（EA +0.741 eV），AN SCF 收敛但波函数不稳定（STAB 失败），DME 结果见报告。
  还原轴仍 NOT_ESTABLISHED。
- **冻结预测**：P2.2-1（匹配空腔点电荷在 1.0 eV 内复现 Li⁺ HOMO）**FAIL**（2.3 ghost_pc 仍低
  2.96–5.63 eV）；P2.2-2（wB97X 共同势移占比 >80%）**PASS**（DMC/DME）；其余 12 条仍 NOT_TESTED。
  P3.1 仍只算"新计算验证"。

## 2. 第二仓库负结果（保留，不改）

- design04：A0 ε MAE 12.81 vs A6 21.45（+67.5%）；A4 无显著增益；D4-G2/G5 FAIL。
- design05：pair descriptors 无独立增益（D5-G3 FAIL）；thermo NOT_IDENTIFIABLE；校准失败。
- 第一仓库不期待"加微观描述符就改善 ε"；需要公平消融，无增益也如实报告。

## 3. 安全子集（不变）

- L0 静态（ORCA r2SCAN-3c/GFN2）；L1 环境响应（GFN2）；L2 Li D_orb/D_IP 仅排序；
  L3 构象（12 分子）；L4 合法性/方法不确定性（不可靠标签）。
- 禁用：target_* 作特征；legality/EA 作可靠标签；D_orb/D_IP 当 Gibbs；pilot 外推 360。

## 4. 下游可用的 2.4 预测

见 `PREDICTION_REGISTER_2_4.csv`（P2.4-1..6）：α 迁移、Li/Na/K 迁移、显式壳层持续性、
同元素 C1s 迁移、有限场一致性；全部为**未来独立验证**冻结，不把 2.4 已算数据当验证。
