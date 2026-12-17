# WP6 结果：还原态与异常电子态合法性审计（零新计算）

- 日期：2026-12-17；数据：Repo B `redox_state_legality_registry`、`w24_2_orca_dft_layer`、WP2C 审计；零新计算
- **历史结论保留：可靠还原轴未建立（NOT established）**。

## 0. 判定

- GFN2 合法子集存在（gas/thf/benz/water = 52/154/154/161），但不能作为跨层可靠标签。
- ORCA full 28：gas legal **0/28**、SMD(MeCN) legal **4/28**；paired 22：gas legal 0/22、SMD legal 2/22（registry 口径）。
- 配对 legal κ **0.000**；EA 符号一致率 **0.318**。
- GFN2 EA>0 与束缚态一致率：gas **0.593**、thf **0.972**、benz **0.972**、water **0.967**。

## 1. GFN2 legality

| medium | n | geom_ok | bound | EA>0 | legal | agreement |
|---|---:|---:|---:|---:|---:|---:|
| gas | 246 | 241 | 53 | 151 | 52 | 0.593 |
| thf | 246 | 242 | 156 | 159 | 154 | 0.972 |
| benzaldehyde | 246 | 242 | 155 | 160 | 154 | 0.972 |
| water | 246 | 241 | 161 | 169 | 161 | 0.967 |

## 2. ORCA legality

| subset | medium | n | EA>0 | unbound | legal |
|---|---|---:|---:|---:|---:|
| full_28 | gas | 27 | 1 | 27 | 0 |
| full_28 | smd_acetonitrile | 27 | 6 | 19 | 4 |
| paired_22_registry | gas | 22 | 0 | 22 | 0 |
| paired_22_registry | smd_acetonitrile | 22 | 3 | 16 | 2 |

## 3. 缺失的物理合法性证据

| evidence | status | 影响 |
|---|---|---|
| diffuse basis sensitivity | **MISSING_NOT_COMPUTED** | EA/anion binding can be basis-set dependent; no aug/ma-def2 check in committed tables. |
| wavefunction stability (STAB) | **MISSING_NOT_COMPUTED** | A lower-energy broken-symmetry/instability solution could change EA/legality. |
| adiabatic EA with geometry relaxation | **MISSING_NOT_COMPUTED** | vertical EA cannot separate electronic binding from geometry relaxation/dissociation. |
| explicit-solvent EA | **MISSING_NOT_COMPUTED** | local first-shell stabilization of anions not represented. |
| spin contamination / <S^2> | **MISSING_IN_PROCESSED_TABLES** | open-shell anions/cations may be spin-contaminated. |
| charge/spin localization | **MISSING_IN_PROCESSED_TABLES** | anion may localize/dissociate rather than remain a bound molecular state. |
| geometry/convergence outcome per state | **PARTIAL** | some states have geom_ok=0; an unbound/geometry-failed state is not a valid molecular EA label. |
| self-interaction / long-range correction audit | **NOT_ASSESSED** | GFN2/ORCA functional differences can change anion binding systematically. |
| chemical reaction / dissociation after reduction | **NOT_ASSESSED** | a reduced state may chemically decompose rather than form a stable anion. |

## 4. 失败分类（不能混为一类）

| class | 现有证据 | 2.1 计数/状态 | 含义 |
|---|---|---|---|
| numerical_nonconvergence | status/error fields; geom_ok; some geom_ok=0 | GFN2 geom_ok 241/242/242/241 per medium; ORCA status ok for most, but no STAB/SCF stability audit | cannot treat all legal flags as chemically meaningful |
| method_limitation | ORCA gas legal 0/28; paired GFN2/ORCA legal kappa=0; EA sign agreement 0.318 | ORCA full 28: gas 0 legal; SMD 4 legal; paired 22: gas 0, SMD 2 | method choice dominates legal/anion labels; reduction axis method-limited |
| isolated_nonbound_anion | homo_bound/ea_positive/anion_unbound flags | GFN2 gas bound 53/246, legal 52; unbound 188; EA vs bound agreement 0.593 gas | gas-phase anion not bound; continuum can stabilize a subset, but labels are not transferable |
| environment_stabilized | GFN2 legal increases with epsilon 52→154/154/161 | GFN2 legal 52/154/154/161 | environment stabilization is real but does not by itself validate the electronic state |
| structural_rearrangement_or_reaction | NOT_ASSESSED (vertical only, no relaxed anion/dissociation scan) | missing | cannot distinguish a bound molecular anion from dissociation/products |

## 5. 诚实结论与下一步

1. 不应因为 GFN2 legal 在 4 个介质都存在就宣称还原轴可判定；ORCA gas legal 0/28、paired κ=0、EA 符号冲突 0.318，说明跨层还原标签不可迁移。
2. 缺失弥散基组、波函数稳定性、绝热 EA、显式溶剂 EA、自旋污染/电荷局域化、还原后结构重排/解离证据；这些是**不同类别**的失败/合法性问题，不能只用一个 legal 标志替代。
3. 任何后续升级必须先做这些诊断；本 WP 不启动新计算，不改变历史结论。
4. 若未来要建立还原轴，优先顺序：弥散基组 + STAB + 绝热/显式 EA 的小规模诊断，再判断是否有足够可靠标签扩展。

