# WP5 结果：分层响应框架与证据分级（Q1/Q2 综合）

- 日期：2026-12-17；协议：`docs/OPEN_RESEARCH_2_0_PREREG_WP5_20261217.md`
- 综合 WP1–WP4 的预注册结果；零新计算；不把恒等式包装成预测理论。

## 1. 结论（先写死）

- **不宣称存在单一统一定量理论**：8 条标准中 3 条为 PARTIAL（热力学自洽、独立验证、解释现象），其余 5 条 PASS；因此只报告**分层响应框架（LRF）**和局部规律。
- 成立且证据较强的局部规律：外部独立数据的“轨道→IP→自由能”排序链（A）；方法层级排序>绝对量级（B）；能隙控制翻转（B）；Born/Onsager 优于线性 ε（B）；Li 配位响应远大于 free（B）；同层轨道≈dSCF IP（B）；Li 态主导 D_ens（B）。
- 未解决/不可迁移：OR-P5 自由能 vs 轨道（C/EXPLORATORY）；还原轴（D/不可判定）；显式 C2（C/PROVISIONAL）；A23 不外推到大空间（WP1）。

## 2. 8 条标准逐项评估

| 标准 | 状态 | 证据 |
|---|---|---|
| 1 thermodynamic self-consistency | **PARTIAL** | Layer 0 identities exact; Layers 2/4 empirical/PROVISIONAL, not a closed thermodynamic theory. |
| 2 dimensional consistency | **PASS** | All energies in eV or kcal with explicit conversion; no mixed-dimension score. |
| 3 physical definitions clear | **PASS** | Exact identities, physical approximations and empirical/exploratory quantities are tagged separately. |
| 4 falsifiable | **PASS** | Every local law has a pre-registered falsification condition; negative results retained. |
| 5 independent validation | **PARTIAL** | Only the external orbital->IP->free-energy rank chain (H4-1/2/3) is externally validated; method/Li/ensemble rules are B/C. |
| 6 applicability domain explicit | **PASS** | Each law lists molecular set, level, phase, state and media. |
| 7 explains observed phenomena | **PARTIAL** | Explains method/order gaps, conformer flips, Li response difference, explicit-shell sensitivity; does not resolve OR-P5 or reduction legality. |
| 8 testable predictions | **PASS** | Predictions P1-P5 below. |

## 3. 规律登记（摘要）

| id | 层级 | 证据等级 | 通过 | 陈述 |
|---|---|---|---|---|
| L0-IDENTITY | L0 identity | IDENTITY | exact | D_coord = S_Li - S_f = dG_attach(cation) - dG_attach(neutral) = D_elec + D_thermal - D_ens |
| L1-ORDER | L1 method/phase | B | True | Ordering transfers across method levels better than absolute magnitudes |
| L1-GAP | L1 method/phase | B | True | Pairwise ranking flips concentrate in small-gap (near-degenerate) pairs |
| L1-GEOM | L1 method/phase | B | True | Geometry effect is smaller than method effect for dipole/polarizability/gap |
| L1-CONF | L1 method/phase | B | True | Conformer treatment changes dipole ranking but not polarizability ranking in B704 |
| L2-SAT | L2 implicit dielectric | B | True | Saturation-type Born/Onsager functions beat linear-in-epsilon for orbital response |
| L2-STATE | L2 implicit dielectric | B/C | True | Free-state orbital ranking is stable gas->water; Li-state ranking changes |
| L2-LIAMP | L2 implicit dielectric | B | True | Li-coordinated states have much larger environmental response than free states |
| L2-ORB-IP | L2 implicit dielectric | B | True | Orbital response and vertical dSCF IP response are not interchangeable |
| L3-CLOSURE | L3 Li coordination | B | True | Li coordination increases oxidation free energy in 22/23 Repo A molecules; D_coord identity closes |
| L3-SAME-LEVEL | L3 Li coordination | B | True | At the same GFN2 level, Li orbital shift and vertical dSCF IP shift agree |
| L3-ORP5 | L3 Li coordination | C (EXPLORATORY) | not confirmed | OR-P5: free-energy vs orbital Li shift remains EXPLORATORY (r=0.382, n=23) |
| L3-ENS | L3 Li coordination | B | True | Li-coordinated states dominate D_ens for 9/12 main molecules; TMP/SL flip is from primary-vs-min offset |
| L4-EXPLICIT | L4 explicit shell | C (PROVISIONAL) | True | Explicit DME first-shell microsolvation shifts S_Li by 0.18-0.71 eV; DME|DOL flips robustly |
| L4-SECOND-SHELL | L4 explicit shell | B (same platform) | True | Second explicit shell (C1->C2) changes GFN2 vertical IP/EA and ranking |
| L5-EXT-CHAIN | L5 transfer/decision | A | True | External data support an orbital->IP->free-energy (and EA->reduction free energy) rank chain |
| L5-REPRESENT | L5 transfer/decision | C | audit | Repo A 23 molecules are NOT a representative sample of W21-246 or CORE239 |
| L5-REDUCTION | L5 transfer/decision | D (undecidable) | False | Reliable reduction axis is not established; state legality is level-dependent |
| L-NEG-ORP6 | L3 Li coordination | B (negative) | False | OR-P6 three-term magnitude hypothesis is FALSE (D_ens not comparable to D_elec for most) |

完整字段见 `law_register.csv`（含适用域、反例、推翻条件、迁移性、证据）。

## 4. 可检验预测（尚未计算）

- **P1**：In an independent protocol-matched Li-state Gibbs sample (>=52), D_coord vs D_orb rank correlation will exceed OR-P5's 0.382; if it remains <0.60, Li coordination has a ligand-specific free-energy term not captured by HOMO.
  - 检验：Pre-register >=52 independent molecules, compute LiM+/LiM2+ Gibbs at wB97X-D4/def2-TZVPD/SMD/AnFreq.
- **P2**：Explicit first-shell microsolvation will shift S_Li by >=0.1 eV in >=2/3 of new molecules; the DME|DOL robust flip will replicate.
  - 检验：Same C2 LiMR protocol with method audit; report all molecules, no cherry-picking.
- **P3**：Free-state orbital ranking across gas->water remains stable (rho>=0.95) while Li-state ranking does not.
  - 检验：Repeat WP3A on the independent >=52 set and a new solvent set.
- **P4**：Method-level ordering transfer (HOMO/LUMO/gap/dipole/polarizability) holds on an independent CORE-like set, while absolute MdAPE stays >=0.10 for at least 3/5 quantities.
  - 检验：New ORCA r2SCAN-3c + GFN2 calculations on molecules outside CORE239/W21.
- **P5**：Adding diffuse functions and wavefunction-stability checks will change EA/legality labels for a non-negligible fraction of anions and reduce the ORCA legal subset rather than enlarge it without basis.
  - 检验：Pre-register diffuse-basis (e.g., ma-def2-TZVPP) + STAB calculations on the 22 paired molecules.

## 5. 诚实结论

1. 现有证据支持“分层/分域”的局部规律，不支持一个跨层、跨态、跨化学空间的统一方程。
2. 最强证据是外部独立数据的轨道→IP→自由能排序链（A）；它不外推到 Li 配位。
3. 最关键的未解决项是 OR-P5 的独立 Li 态自由能确认与还原轴合法性（D）。
4. 恒等式/会计关系（D_coord 分解、δ 状态会计、翻转条件）不是预测理论；它们只用于核算与解释数值差异。
5. 未启动新计算；H701–H703、OR-P6、Gate 1、T6 历史判定不变。

