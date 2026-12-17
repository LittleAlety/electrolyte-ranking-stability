# REDUCTION_STATE_DIAGNOSTICS — OPEN RESEARCH 2.2 (WP5)

- 日期：2026-12-17
- 数据：2.1 WP6 审计、Repo B `redox_state_legality_registry`、`w24_2_orca_dft_layer`；本阶段**未执行**新 quantum 计算（本文件为诊断设计/审计）
- 状态：**还原轴仍不可判定（NOT established）**；不升级。

## 1. 现状复算（2.1）

- GFN2 legal：gas/thf/benzaldehyde/water = 52/154/154/161（n=246）。
- ORCA full 28：gas legal 0/28、SMD(MeCN) legal 4/28（pyridine、sulfur dioxide、benzene、hexafluorobenzene）。
- paired 22：gas legal 0/22、SMD legal 2/22；paired legal κ=0；EA 符号一致率 0.318。
- GFN2 EA>0 与 bound 一致率：gas 0.593、thf 0.972、benz 0.972、water 0.967。

## 2. 诊断设计（少量代表性分子，优先非 Li 电荷异常）

建议首批 8–10 个，覆盖：
- 强束缚阴离子（GFN2/ORCA 均 legal 或接近）；
- Gas unbound 但 SMD/water legal；
- 例外/异常：EA 符号冲突、anion HOMO 接近 0；
- Li 电荷异常体系（n-Hexane、Ethylcyclobutane 的 Li 态；仅作 Li 态诊断，不是还原态）。

每个分子做：
1. 原协议（r2SCAN-3c/def2-mTZVPP gas、SMD MeCN）垂直 EA。
2. 弥散基组（ma-def2-TZVPP 或 aug-cc-pVTZ）垂直 EA。
3. 波函数稳定性（STAB，Orca `%scf STABPerform true`）。
4. 长程校正/更高泛函（wB97X-D4 def2-TZVPD 或 ωB97X-D）。
5. 绝热 EA（阴离子几何弛豫）与垂直 EA 比较。
6. 气相 vs 连续介质（water/MeCN）。
7. 必要时显式第一壳层（水/DME）。
8. 自旋污染（⟨S²⟩）、电荷/自旋密度局域化、结构解离检查。

## 3. Li 电荷异常审查

- 2.1 发现 236 个三态分子中 60 个 `donor_atoms=0`、2 个 Li Mulliken 电荷≈−8
  （n-Hexane、Ethylcyclobutane；Li–C 1.15–1.18 Å）。
- Mulliken 电荷只是诊断之一，**不能作为唯一合法性判据**；需电子密度/自旋密度/键图：
  - Li 与 C 的 WBO/键级、Li 2s 占据、自旋密度；
  - 电荷分解（Mulliken vs Löwdin vs NBO/ADCH 若可得）；
  - 是否形成 Li–C 键/自由基/阴离子碎片。
- 本阶段只做审计/设计；不把 Mulliken 负电荷直接判为“物理非法”，可能是 organolithium
  化学（如 Li–C 键）而非目标 Li⁺ 给体配位。

## 4. 异常类型（2.2 版）

| 类型 | 例子/证据 | 处理 |
|---|---|---|
| 数值失败 | geom_ok=0 / SCF 不收敛 | 不算 EA 标签 |
| 方法依赖 | ORCA gas legal 0/28 vs GFN2 gas 52 | 不跨层迁移 |
| 非束缚电子 | gas bound 53/246、unbound 188 | 不能强行填 EA |
| 错误电子态 | Li donor-free/负电荷态 | QC 剔除/重分类 |
| 环境稳定态 | SMD/water legal 增加 | 记录环境，不等于本征合法 |
| 化学反应/解离 | 未评估 | 需弛豫阴离子/解离扫描 |
| 证据不足 | diffuse/STAB/adiabatic 缺失 | 保留 INCONCLUSIVE |

## 5. 结论

- 2.2 不改变 2.1 的还原轴 NOT established；本阶段为下一批小规模诊断准备。
- 未启动新还原计算（优先先用已有资源/授权判断；用户授权下可后续做 8–10 分子诊断）。
