# CROSS-REPO RESOURCE AUDIT（WP1，2026-12-17）

## 0. 仓库锚点与证据政策

- Repo A：`codex/wpb5-d6-d8-20261212` @ `eeca59bb6ac07390a99a90b36adeb35890f1c538`（审计启动锚点 `bfcd3ef`）
- Repo B：`design03` @ `617be6ceb0de345dc689d6c428cd66618a6d7ace`（审计锚点 `617be6c`）
- Repo B 工作区 `git status --porcelain` 行数：976；存在未提交 `docs/design03/`：True。
- 证据政策：Repo B 只读 tracked-at-anchor 文件；未提交的 `docs/design03/` 等不作为本轮证据（它们可能属于其他并行工作，且未进入锚点提交）。

## 1. 资源盘点（实际去重计数）

| 资源集 | 行数（观测/状态） | 唯一分子 InChIKey | 层次/协议 | 主要物理量 |
|---|---:|---:|---|---|
| A_WB97XD4_TZVPD_SMD | 23 | 23 | wB97X-D4 / SMD(acetonitrile) | E_el,G(qRRHO),HOMO,LUMO,gap,S_f,S_Li,D_coord,D_elec,D_thermal,D_ens,Li geometry |
| B_GFN2_XTB_ALPB_W23_MEDIUM | 246 | 246 | GFN2-xTB 6.7.1pre / ALPB gas; thf 7.58; benzaldehyde 18.0; water 80.4 | HOMO,LUMO,gap (orbital energies); Li geometry/charge |
| B_GFN2_XTB_ALPB_W23_REDOX | 246 | 246 | GFN2-xTB 6.7.1pre / ALPB gas/thf 7.58/benzaldehyde 18.0/water 80.4 | vertical dSCF IP/EA, Koopmans offsets, anion_unbound flags, HOMO/LUMO/gap |
| B_GFN2_XTB_COND_W24 | 246 | 246 | GFN2-xTB 6.7.1pre / ALPB gas/thf/benzaldehyde/water | orbital energies, dSCF IP/EA, Li geometry/charge, geometry QC |
| B_GFN2_XTB_W21_LI | 246 | 246 | GFN2-xTB / gas | HOMO,LUMO,gap; Li geometry/charge |
| B_ORCA_R2SCAN3C_W24_2 | 28 | 28 | ORCA 6.1.1 r2SCAN-3c (r2SCAN-D4-gCP) / gas + SMD(acetonitrile) | vertical dSCF IP/EA, Koopmans offsets, anion_unbound, HOMO/LUMO |
| B_ORCA_R2SCAN3C_239 | 239 | 239 | ORCA 6.1.1 r2SCAN-3c / gas | dipole, polarizability, HOMO-LUMO gap, total energy |
| B_PYSCF_B3LYP_DEF2SVP | 235 | 235 | B3LYP (PySCF) / gas | dipole, HOMO-LUMO gap, total energy |
| B_GFN2_XTB_239 | 239 | 239 | GFN2-xTB / gas | dipole, polarizability, HOMO-LUMO gap, energy |
| B_WB97XV_TZVPPD_SMD185 | 29911 | 29868 | wB97X-V / SMD(epsilon=18.5) | IP,EA,HOMO,LUMO,dipole,oxidation/reduction free energy |
| B_EXPERIMENT_THERMOML | 2013 | 2013 | experimental ThermoML / pure liquid (property dependent) | density; refractive index |
| B_EXPERIMENT_DIELECTRIC_V04 | 248 | 247 | experimental compiled dielectric / pure liquid | static relative permittivity |
| B_REDOX_LEGALITY_REGISTRY | 1028 | 246 | GFN2-xTB + ORCA (mixed levels) / gas/thf/benzaldehyde/water/smd_acetonitrile | geom_ok, homo_bound, ea_positive, legal, anion HOMO, EA |
| B_ORBITAL_SECOND_SOURCE | 912 | 912 | external orbital sources (PubChemQC/Batt) / gas | HOMO,LUMO,gap,dipole |

## 2. 去重分子宇宙

- 并集：**32612** 个唯一 InChIKey。
- 身份分类：neutral=30870；salt_or_ion_pair=1113；charged=3；unknown=626。
- 身份类别 unknown 的来源：total=626；orbital_second_source_only=563；thermoml_only=62；other_or_mixed=1。
- unknown 主要来自 `orbital_second_source`（无 SMILES）与 ThermoML-2013（processed 表无 SMILES）；它们无法做 RDKit 身份判定，因此单列，不进入基于 SMILES 的相似度/家族统计。
- CORE239 与 W21-246 的交集为 125；二者不是包含关系；ORCA239 的 239 个 InChIKey 与 CORE239 完全一致。
- 注意：`identity_class=salt_or_ion_pair` 指 SMILES 含多组分（如离子液体），它们是**分子身份**层面的盐/离子对，不应与中性单分子混入同一电子结构回归。

## 3. 电子结构物理量覆盖率

| 物理量/能力 | 覆盖分子数 | 占宇宙比例 |
|---|---:|---:|
| has_homo_lumo_gap | 30775 | 94.37% |
| has_vertical_ip_ea | 30034 | 92.09% |
| has_dipole | 30049 | 92.14% |
| has_polarizability | 255 | 0.78% |
| has_li_coordination | 250 | 0.77% |
| has_environment_orbital_response | 252 | 0.77% |
| has_environment_redox_response | 252 | 0.77% |
| has_ensemble | 12 | 0.04% |
| has_geometry | 392 | 1.20% |
| has_experimental_epsilon | 247 | 0.76% |
| has_legality_flag | 246 | 0.75% |
| has_thermoml_properties | 2013 | 6.17% |

## 4. 协议兼容性（相对 Repo A 的 wB97X-D4/def2-TZVPD/SMD(MeCN)/AnFreq）

| 协议 | 与 A 可比性 | 说明 |
|---|---|---|
| A_WB97XD4_TZVPD_SMD | reference | 12 main ensemble G; 11 extension single-conformer G; no explicit solvation. |
| B_GFN2_XTB_ALPB_W23_MEDIUM | no (method + orbital vs free energy) | 242/246 valid gas-free; 3-media subset; not Gibbs free energies. |
| B_GFN2_XTB_ALPB_W23_REDOX | no (method; vertical dSCF vs adiabatic G) | anion_unbound is a physics/definition flag, not a missing value. |
| B_GFN2_XTB_COND_W24 | partially (same Li-coordination idea, different level/quantity) | C2 is explicit microsolvation, not periodic liquid; no free energies. |
| B_GFN2_XTB_W21_LI | partially (Li-coordination trend, low level) | orbital-only; no redox free energies. |
| B_ORCA_R2SCAN3C_W24_2 | partially (same observable class, different method/vertical vs adiabatic G) | 27/28 states ok; 1 orca_failed; zero-point/thermal not included. |
| B_ORCA_R2SCAN3C_239 | no (gas-phase neutral descriptors; different observable) | all 239 SP/opt converged; not a redox or solvation set. |
| B_PYSCF_B3LYP_DEF2SVP | no (method/basis/program different) | 235/239; kept as historical method layer only. |
| B_GFN2_XTB_239 | partially (dipole/polarizability descriptor layer) | 239/239 CORE239; statuses EXISTING/CACHED/OK. |
| B_WB97XV_TZVPPD_SMD185 | partially (free-energy-like; different functional/basis/medium) | 29,911 rows / 29,868 InChIKeys; two source databases. |
| B_EXPERIMENT_THERMOML | no (macroscopic experimental property) | 2013 unique molecules; no electronic structure. |
| B_EXPERIMENT_DIELECTRIC_V04 | no (macroscopic experimental property) | 248 rows / 247 unique InChIKeys. |
| B_REDOX_LEGALITY_REGISTRY | partially (state-legality definition; mixed levels) | 1028 rows / 246 unique molecules; legal 523 vs not 505. |
| B_ORBITAL_SECOND_SOURCE | no (mixed external levels) | 912 rows; mixed sources, not a controlled method ladder. |

## 5. 代表性（详见 `chemical_space_representativeness.md`）

- Repo A 23 在 W21-246 中覆盖 19/23；在 CORE239/ORCA239 中仅 7/23；A12 在 CORE239 中仅 3/12。
- A23 缺失 W21-246 的多个大族（醇、芳香烃、卤代物、离子液体/盐等）。
- A23/W21/CORE239 的描述符分布与 Tanimoto 最近邻覆盖见代表性报告；结论：不能把 A23 当作 W21-246 或 CORE239 的代表样本。

## 6. 主要缺口与风险

1. **协议不可直接合并**：Repo A 是 wB97X-D4/def2-TZVPD/SMD/AnFreq 的绝热 Gibbs；Repo B 的 W23/W24 是 GFN2-xTB/ALPB 的垂直轨道/dSCF；ORCA239 是气相中性 r2SCAN-3c；w24_2 是 ORCA r2SCAN-3c/SMD 的垂直 dSCF（不同泛函/基组/几何）；redox_merged 是wB97X-V/def2-TZVPPD/SMD(18.5)。只能做层级/趋势对照，不能当同一测量。
2. **态合法性**：第二仓库的 `anion_unbound` 与 legality registry 显示大量未束缚/不合法还原态；在 WP2C 解决物理定义前，不把 negative EA/未束缚态用于氧化还原窗口结论。
3. **几何**：W23/W24 共享 GFN2 几何；ORCA239 有 SP/opt 两层；Repo A 为 ORCA 同协议优化；dipole/polarizability 的几何来源不同，不能跨层直接比较绝对数值。
4. **身份**：Repo B 的 246 集含 21 个离子液体/盐；Repo A 的 23 个为中性分子；跨仓库回归/迁移必须显式做身份过滤。
5. **数据规模≠进展**：本审计只确定“有什么、能回答什么、不能回答什么”；后续进展必须以科学认识/可证伪规律衡量。

## 7. 对后续 WP 的直接约束

- **WP2A/Q1**：先在 CORE239 的 ORCA239（r2SCAN-3c，gas，239）与 B3LYP-235/GFN2-246 做层级排序迁移；Repo A 的 23 只能作为高层锚点之一，不宣称代表 239/246。
- **WP2B/Q1**：必须保留分子对依赖；能隙/家族/方法/构象分层。
- **WP2C/Q1**：先处理 `anion_unbound`、legality、弥散基组/SMD 定义，再谈 EA 定量。
- **WP3A/Q2**：使用 W21-246 的多介质 xTB 层（242/246 有效）时，明确它是 GFN2-xTB/ALPB 的轨道能环境响应，不是 Gibbs 自由能，更不是宏观介电常数。
- **WP3B/Q2**：Repo B 有 246 个 C1/C2 Li 配位条件层（GFN2-xTB）；可做机制/趋势与OR-P5 的独立确认设计，但不能把 GFN2 轨道能当作 Repo A 的自由能。
- **WP4**：独立验证样本需先冻结；优先复用已有 ORCA239/246 数据做零新计算验证，确认性新计算只在预注册与功效分析后进行。
- **WP5/WP6**：只交付经过定义的描述符（含协议、单位、适用域、失效条件、目标泄漏风险）；不宣称可预测液相宏观性质。

## 8. 交付文件

- `molecule_universe.csv`：去重分子身份注册表 + 各资源成员/态/协议标志
- `electronic_structure_coverage.csv`：逐分子电子结构覆盖与协议
- `protocol_compatibility.csv`：逐协议兼容性表
- `resource_audit_summary.json`：机器可读汇总（与报告数字一致）
- `chemical_space_representativeness.md`：代表性分析

