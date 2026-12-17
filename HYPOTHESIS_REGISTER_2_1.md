# HYPOTHESIS REGISTER 2.1 — OPEN RESEARCH 2.1

- 版本：2026-12-17（启动）
- 历史基准：Repo A `3d27995`；`HYPOTHESIS_REGISTER_2_0.md` 与更早登记全部保留。
- 状态：PROPOSED / EXPLORATORY / SUPPORTED_WEAK / SUPPORTED_CONDITIONAL /
  SUPPORTED_STRONG / CONTRADICTED / INCONCLUSIVE / NOT_IDENTIFIABLE / METHOD_LIMITED。
- 规则：新假设必须给物理动机、数学表达、竞争解释、可证伪条件、独立验证方案；
  修改假设保留历史版本；不把统计不显著等同于理论被否定；不把探索性发现当确认。

## 0. 继承的历史判定（不改写）

- STRICT-48 保留；H701–H703 **FAIL**；T6 不启动；Gate 1 **NOT_PASSED**；
  OR-P2 **FAIL**；OR-P6 **FAIL**；OR-P5 **EXPLORATORY / 未独立确认**；
  还原轴 **不可判定**；显式 C2 **PROVISIONAL**；A23 不代表大空间。

## 1. 候选假设（初始登记；状态在证据后更新）

### WP2 — 静态量 vs 差分响应量

| 编号 | 假设 | 数学/物理 | 竞争解释 | 可证伪 | 状态 |
|---|---|---|---|---|---|
| **H2.1-1** | 对任意分子集合，响应协方差可由信号项与残余项分解 | `Cov(ΔX,ΔY)=a Var(ΔX)+Cov(ΔX,Δδ)`；`ΔY=aΔX+Δδ` | 单纯测量噪声；非线性映射 | 若分解恒等式不成立（代数错误） | 待检验（恒等式核对） |
| **H2.1-2** | 差分响应的可迁移性由响应信噪比控制 | `SNR=σ(aΔX)/σ(Δδ)` 越高，跨方法/环境排序相关越高 | 残差协方差主导；家族效应 | SNR 与迁移相关无正关系 | PROPOSED |
| **H2.1-3** | 静态映射可迁移到差分响应当且仅当环境变化不改变残差方向/协方差 | 比较不同环境的 `Cov(Δδ_env1,Δδ_env2)` 与系数 `a_env` | 方法偏差/状态切换 | 残差协方差低但仍可迁移（或反之） | PROPOSED |
| **H2.1-4** | 简单线性映射不足以解释环境响应差异；需要状态/环境依赖的 `a(E)` 或分层模型 | 按环境/状态估计 `a`；比较线性 vs 分层 | 线性足够；过拟合 | 线性在留出环境/分子上不劣于分层 | PROPOSED |

### WP3 — 净电荷、极化、Li⁺ 配位起源

| 编号 | 假设 | 数学/物理 | 竞争解释 | 可证伪 | 状态 |
|---|---|---|---|---|---|
| **H2.1-5** | Li 配位响应幅度差异不能仅由总电荷/Born 型稳定化解释 | 比较同总电荷/不同配位、free/Li、不同介质；Born 基线残差 | Li⁺ 特异性配位；局域电场；极化 | 电荷基线解释主要方差，剩余无结构 | PROPOSED |
| **H2.1-6** | 扣除电荷基线后的剩余响应具有家族/配位结构规律 | 残差 vs 家族、给体类型、Li–供体距离、极化率 | 纯随机/方法噪声 | 残差与结构无稳定关系 | PROPOSED |
| **H2.1-7** | 显式第一/第二壳层存在非加和耦合 | `Δ_AB ≠ Δ_A+Δ_B`；相同参考态/热力学循环 | 加和足够；参考态不一致 | 在一致循环下加和成立 | PROPOSED |

### WP4 — 参考构象 vs 系综统计

| 编号 | 假设 | 数学/物理 | 竞争解释 | 可证伪 | 状态 |
|---|---|---|---|---|---|
| **H2.1-8** | TMP 的 D_ens 主要由参考构象选择贡献 `C_reference=G_min−G_primary` 驱动，而非真实统计 `C_statistical` | 逐状态分解 `C_total=C_ref+C_stat`；权重/能量 | 真正构象统计主导；primary 定义错误 | `C_statistical` 在 TMP 中占主导 | PROPOSED |
| **H2.1-9** | 系综统计贡献与有效构象数/构象熵有可预测关系 | `C_stat ~ -RT ln Q`；n_eff；与化学结构描述符 | 关系弱/仅由能量范围控制 | 相关性弱或无 | PROPOSED |

### WP5 — OR-P5 功效与确认设计

| 编号 | 假设 | 数学/物理 | 竞争解释 | 可证伪 | 状态 |
|---|---|---|---|---|---|
| **H2.1-10** | OR-P5 的效应量估计（r=0.382）不确定性大，且 52 样本只适用于检验 r=0；若检验 r<0.6（单侧）约需 77 样本 | Fisher z / 功效模拟；Pearson vs Spearman；家族依赖 | 效应量本身不稳定；联合判据更复杂 | 模拟显示样本量需求与规划一致 | PROPOSED（设计） |

### WP6 — 还原态合法性

| 编号 | 假设 | 数学/物理 | 竞争解释 | 可证伪 | 状态 |
|---|---|---|---|---|---|
| **H2.1-11** | 增加弥散基组与波函数稳定性检查会改变还原态合法性标签，ORCA 层当前 legal 子集不足以支撑还原轴 | 对比基组/STAB 前后 EA、anion HOMO、legal 标签 | 现有标签已稳健；仅几何问题 | 标签在补证据后不变且子集充足 | PROPOSED |

### WP7/WP8/WP9

| 编号 | 假设 | 说明 | 状态 |
|---|---|---|---|
| **H2.1-12** | 显式局域环境可改变响应方向/排序，且非加和项可测 | 由 WP7 区分性计算检验 | PROPOSED |
| **H2.1-13** | 某些静态物理规律在环境变化/方法变化下保持，某些反转；可由 SNR/残差协方差预测 | WP2+WP8 的独立预测 | PROPOSED |
| **H2.1-14** | 开放性探索将产生新的竞争机制与反例 | WP9 常驻 | 持续 |

## 2. 当前证据基线（来自 2.0；不作为 2.1 结论）

- 方法排序迁移、能隙控制翻转、Born/Onsager 优于线性 ε、Li 响应>free、同层轨道≈dSCF IP、
  Li 态主导 D_ens 为 B 级；外部轨道→IP→自由能排序链为 A 级。
- OR-P5、还原轴、显式 C2、A23 代表性仍是未解决/不可迁移项。

## 3. 2.1 结果更新（2026-12-17；状态以证据为准）

| 编号 | 2.1 状态 | 关键证据/限制 |
|---|---|---|
| H2.1-1 | SUPPORTED（恒等式，非预测） | `Cov(ΔX,ΔY)=aVar(ΔX)+Cov(ΔX,Δδ)` 代数核对；WP2 |
| H2.1-2 | SUPPORTED_WEAK | Pair A 静态 −0.981/响应 −0.370（SNR −0.642）；Pair C 0.947/0.930（SNR 2.678）；三对非独立，同平台 |
| H2.1-3 | SUPPORTED_WEAK | Pair A 跨介质 δ 相关 0.77–0.97，Δδ 0.89–0.97；环境截距移动是主因 |
| H2.1-4 | SUPPORTED_CONDITIONAL | Pair A 线性 R²=0.962；a 变 ~4%、b 2.48→0.59 eV；family η² 0.29–0.68；全局线性不足 |
| H2.1-5 | SUPPORTED_CONDITIONAL | neutral −0.058、M+ +4.578、LiM+ +3.388 eV；Li 特异性被电子态差异混杂；WP3 |
| H2.1-6 | SUPPORTED_WEAK | Li_q+Li_dist R² 0.16–0.21，残差 family η² 0.25–0.27；极化率子集 ρ=−0.47/−0.63；WP3 |
| H2.1-7 | NOT_IDENTIFIABLE | 无非加和 A/B/AB 同参考数据；C1→C2 仅单增量；WP7 |
| H2.1-8 | SUPPORTED_CONDITIONAL | 7/12 参考主导；8/12 历史 |D_ens| 大于 |C_stat|；TMP C_ref_D=+0.253 vs C_stat_D=−0.0107 eV；n=12、coverage limited |
| H2.1-9 | INCONCLUSIVE | C_stat 在已注册池内小（31/48<0.01 eV），但未检验与 n_eff 的定量关系；coverage limited |
| H2.1-10 | SUPPORTED_WEAK（设计） | E1 n≈51.5；E2 n≈76.1；联合点 80/CI 105；逐分子 ratio 不稳定；WP5 |
| H2.1-11 | SUPPORTED_CONDITIONAL / METHOD_LIMITED | ORCA gas legal 0/28；paired κ=0；EA/bound gas 0.593；缺 diffuse/STAB/adiabatic/explicit EA；WP6 |
| H2.1-12 | NOT_IDENTIFIABLE | C2 PROVISIONAL；DEC missing；S2/S4 h_method 0.18–0.74 eV、DEC|SL 符号翻转；WP7 |
| H2.1-13 | FROZEN_FOR_FUTURE | WP8 登记 9 条预测，尚未独立验证 |
| H2.1-14 | ONGOING | WP9 10 个开放问题；无新计算 |

### 新提出的假设（WP9，PROPOSED/EXPLORATORY）

- **H2.1-15**：带电态 HOMO/SOMO 的 SMD 响应（cation/LiM+）不是溶剂化自由能，可为正；需 ORCA 同集对照。
- **H2.1-16**：在家族/尺寸匹配后，极化率可能是 Li 响应的负向指标。
- **H2.1-17**：参考构象选择是历史系综标签的一阶误差源。
- **H2.1-18**：W21 中 donor_atoms=0 / 负 Li Mulliken 电荷的 Li 态不是目标 Li+ 配位，需 QC 标记。
- **H2.1-19**：C2 的 S2/S4 方法敏感性需完整 AnFreq/ensemble audit 才能判定。

### 新假设版本说明

- 本登记保留最初 2026-12-17 的 PROPOSED 表；上表为结果更新，不删除原始版本。
- 未把统计不显著等同于理论被否定；未把探索性/同平台结果升级为独立确认；未修改历史门槛。
