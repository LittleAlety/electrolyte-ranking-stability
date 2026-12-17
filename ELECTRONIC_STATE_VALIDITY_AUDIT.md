# ELECTRONIC_STATE_VALIDITY_AUDIT — OPEN RESEARCH 2.1

- 日期：2026-12-17
- 范围：还原态/阴离子电子态（WP6）与 Li 配位电子态（WP3）的物理合法性审计。
- 原则：区分“数值未收敛”“方法不能可靠描述”“孤立体系非束缚”“环境稳定化”
  “化学解离/结构重排”“非目标电子态”；不以一个 legal 标志替代物理判断。
- 数据：Repo B `redox_state_legality_registry.csv`、`w24_2_orca_dft_layer.csv`、
  `w23_orbital_medium_layer.csv`、`w23_redox_dscf_layer.csv`；零新计算。

## 1. 还原/阴离子态（WP6）

### 1.1 现有标签

- GFN2 legal（gas/thf/benzaldehyde/water）：**52/154/154/161**（n=246 each）。
- ORCA full 28：gas legal **0/28**、SMD(MeCN) legal **4/28**。
- ORCA paired 22：gas legal **0/22**、SMD legal **2/22**（registry 口径）。
- 配对 legal κ=**0.000**；EA 符号一致率 **0.318**。
- GFN2 的 EA>0 与束缚态一致率：gas **0.593**、thf 0.972、benz 0.972、water 0.967
  （整体 0.877 来自 medium 平均）。
- GFN2 `geom_ok`：241/242/242/241；`bound`：53/156/155/161。

### 1.2 历史结论

**可靠还原轴未建立（NOT established）**，维持不升级。
`legal` 是“几何 ok ∧ 阴离子 HOMO≤0 ∧ EA>0”的条件标志，不是跨层/跨相可靠的电子态标签。

### 1.3 缺失证据（不同类别）

| 证据 | 状态 | 影响 |
|---|---|---|
| 弥散基组敏感性 | **MISSING_NOT_COMPUTED** | 阴离子/EA 可能被基组严重改变 |
| 波函数稳定性（STAB） | **MISSING_NOT_COMPUTED** | 可能有更低能/不稳定解 |
| 绝热 EA（含几何弛豫） | **MISSING_NOT_COMPUTED** | 垂直 dSCF 不能分离电子束缚与几何弛豫/解离 |
| 显式溶剂 EA | **MISSING_NOT_COMPUTED** | 连续介质不含阴离子第一壳层 |
| 自旋污染 / ⟨S²⟩ | **MISSING_IN_PROCESSED_TABLES** | 开壳层阴/阳离子可能自旋污染 |
| 电荷/自旋局域化 | **MISSING_IN_PROCESSED_TABLES** | 还原态可能局域/解离而非完整分子阴离子 |
| 几何/收敛结果 | **PARTIAL** | geom_ok 有失败；几何失败态不能当 EA 标签 |
| 自相互作用/长程校正 | **NOT_ASSESSED** | GFN2/ORCA 泛函差异系统改变阴离子结合 |
| 还原后反应/解离 | **NOT_ASSESSED** | 无弛豫阴离子/解离扫描 |

### 1.4 失败分类

1. 数值未收敛/几何失败：`geom_ok=0`、status/error；不等于物理不合法。
2. 方法层不能可靠描述：ORCA gas legal 0/28、paired κ=0、EA 符号一致率 0.318。
3. 孤立体系非束缚阴离子：GFN2 gas bound 53/246、legal 52、unbound 188；
   EA>0 与 bound 一致率 gas 0.593。
4. 环境稳定化：GFN2 legal 随 ε 增加 52→154→154→161；SMD ORCA legal 0→4/28；
   环境可稳定阴离子，但不自动证明电子态合法。
5. 结构重排/化学反应：未评估；需弛豫阴离子/解离扫描。
6. 自旋/电荷局域化：未审计；需 spin density/fragment 分析。

## 2. Li 配位态（WP3）

### 2.1 无效/非目标 Li 态

- 236 个同时有 neutral/cation/Li HOMO 的分子中：
  - **60 个** Li 态 `donor_atoms=0`；
  - **2 个** Li Mulliken 电荷为负且接近 −8（n-Hexane、Ethylcyclobutane；
    Li–C 距离 1.15–1.18 Å）；不是目标 Li⁺–给体配位；
  - 20 个 salt/ion pair 已从“中性单分子”主分析排除；
  - 最终中性给体有效 Li 配合物 n=**156**。
- 若不剔除无效 Li 态，Pearson 相关会从弱正翻成强负（混淆/误导）。
- 需要在 Repo B 或下游保留 QC 字段：`donor_atoms`、`li_mulliken_q`、`li_min_dist_A`、
  `li_nearest_atom`、`state_identity_status`。

### 2.2 电子态解释的边界

- 中性 HOMO 响应 −0.058 eV；M⁺（+1，无 Li）**+4.578 eV**；LiM⁺（+1）**+3.388 eV**。
- 历史 Li-vs-free 大幅差异主要是“带电态/电子态”效应；Li 特异性被 M⁺（自由基阳离子）
  与 LiM⁺（闭壳层）的电子数/自旋差异混杂，不能单独归因。
- Born 型 q=1 对 IP 可用（ratio 0.69、Spearman 0.935），但不能直接套 HOMO；
  q=1 Born 预测负移，而实测 HOMO 响应为正。
- Li 电荷/距离与 D_orb/Li 响应相关弱（|ρ| 多数 ≤0.4；距离 ~0）；简单 `li_q+li_dist`
  R² 仅 0.16–0.21，残差 family η² 0.25–0.27；家族/极化率子集更相关但受混杂。

## 3. 结论

1. **还原轴不可判定**：GFN2 legal 子集不等于跨层可靠标签；ORCA gas legal 0/28、
   paired κ=0、EA 符号一致率 0.318；缺 diffuse/STAB/adiabatic/explicit EA。
2. **Li 态需严格 QC**：60 个无给体 + 2 个负 Li 电荷态不应进入 Li 特异性统计；
   盐/离子对另作分类。
3. **电子态/电荷态效应是主响应轴**，但不是“Li 特异性”的证明；
   需要同电荷/同电子态的点电荷/Na+ 对照。
4. 任何未来升级都不得用单一 legal/status 标志替代物理合法性诊断；不得把失败态硬填为
   完整数据表。历史负结果与 NOT established 状态保留。
