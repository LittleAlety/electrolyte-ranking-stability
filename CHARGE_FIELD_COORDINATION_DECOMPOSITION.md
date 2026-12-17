# CHARGE_FIELD_COORDINATION_DECOMPOSITION — OPEN RESEARCH 2.2 (WP2)

- 日期：2026-12-17
- 数据：新 ORCA r2SCAN-3c 首批 6 分子 × 7 对照 × 2 环境 = **84 个单点**，全部正常结束
- 原始输出：`work/or_2_2/batch1/<mol>/<control>_<medium>/job.out`
- 脚本：`build_open_research_2_2_wp2_controls.py`、`build_open_research_2_2_wp1_wp2_analysis.py`
- 输出：`outputs/physics_completion/open_research_2_2/wp2_20261217/`、
  `outputs/physics_completion/open_research_2_2/wp1_20261217/`
- 相关：`ELECTROSTATIC_REFERENCE_AUDIT.md`、`RESPONSE_TRANSFERABILITY_THEORY.md`

## 0. 对照定义（每个都记录电荷/电子数/自旋/几何/环境）

| 对照 | 定义 | charge | mult | 电子 | 几何 |
|---|---|---:|---:|---|---|
| A_neutral | 中性分子 | 0 | 1 | 闭壳层 | xTB opt 中性 |
| B_pc | 中性 + 外部 +1 点电荷（Li 位置，1.9 Å） | 0 | 1 | 不含点电荷 | 中性几何 |
| E_li_frozen | 中性几何 + Li⁺ | +1 | 1 | 闭壳层（Li⁺ 无电子贡献） | 中性几何 |
| F_li_relaxed | xTB 弛豫的 LiM⁺ | +1 | 1 | 闭壳层 | xTB opt Li |
| D_na_frozen | 中性几何 + Na⁺ | +1 | 1 | 闭壳层（Na⁺ 有芯电子） | 中性几何 |
| G_cation | 中性分子失去 1 e⁻ | +1 | 2 | 开壳层 SOMO | 中性几何 |
| H_pc_far | +1 点电荷在 3.8 Å | 0 | 1 | 不含点电荷 | 中性几何 |

- 方法：ORCA 6.1.1 `r2SCAN-3c TightSCF`；gas 或 `SMD(water)`；`%pal nprocs 4`。
- 全部 84 个作业 `ORCA TERMINATED NORMALLY`；记录在 HPC 台账（见 `HPC_RESOURCE_LEDGER.csv`）。
- **边界**：点电荷模型没有放入 SMD 空腔/反应场；Li⁺/Na⁺/阳离子的连续介质边界也不同；
  不能直接把对照差当作唯一物理贡献。B/E/F/G 的电子数/自旋/几何也不同。

## 1. 环境位移（gas→SMD water）的逐分子结果

`wp1_electrostatic_decomposition.csv`：每个对照/环境的 HOMO、core_median、internal shift。

| 分子 | 对照 | ΔHOMO (eV) | Δcore_median | Δinternal |
|---|---|---:|---:|---:|
| DMC | A neutral | −0.454 | −0.368 | −0.086 |
| DMC | B_pc | +0.020 | −0.639 | +0.659 |
| DMC | E_li_frozen | +3.838 | +4.222 | −0.384 |
| DMC | F_li_relaxed | +4.010 | +4.333 | −0.323 |
| DMC | D_na_frozen | +3.755 | +4.143 | −0.388 |
| DMC | G_cation | +4.590 | +4.675 | −0.085 |
| DMC | H_pc_far | −0.102 | −0.510 | +0.408 |
| DME | A neutral | −0.172 | +0.086 | −0.258 |
| DME | B_pc | −0.411 | −0.264 | −0.147 |
| DME | E_li_frozen | +3.739 | +4.236 | −0.497 |
| DME | F_li_relaxed | +4.426 | +4.462 | −0.036 |
| DME | D_na_frozen | +3.653 | +4.064 | −0.411 |
| DME | G_cation | +4.640 | +4.809 | −0.169 |
| DME | H_pc_far | −0.260 | +0.035 | −0.296 |
| AN | A neutral | −0.043 | +0.233 | −0.276 |
| AN | B_pc | +0.173 | −0.639 | +0.812 |
| AN | E_li_frozen | +4.572 | +4.636 | −0.064 |
| AN | F_li_relaxed | +4.607 | +4.667 | −0.060 |
| AN | D_na_frozen | +4.378 | +4.394 | −0.015 |
| AN | G_cation | +6.000 | +5.951 | +0.049 |
| AN | H_pc_far | −0.029 | −0.286 | +0.257 |
| DMF | A neutral | −0.001 | −0.128 | +0.127 |
| DMF | B_pc | −0.046 | −0.344 | +0.297 |
| DMF | E_li_frozen | +4.034 | +4.137 | −0.104 |
| DMF | F_li_relaxed | +4.221 | +4.299 | −0.078 |
| DMF | D_na_frozen | +3.913 | +3.963 | −0.051 |
| DMF | G_cation | +4.895 | +5.007 | −0.112 |
| DMF | H_pc_far | −0.019 | −0.195 | +0.176 |
| TMP | A neutral | −0.428 | −0.402 | −0.027 |
| TMP | B_pc | −0.023 | −0.392 | +0.369 |
| TMP | E_li_frozen | +3.399 | +3.736 | −0.337 |
| TMP | F_li_relaxed | +3.689 | +3.801 | −0.112 |
| TMP | D_na_frozen | +3.334 | +3.316 | +0.018 |
| TMP | G_cation | +4.659 | +4.859 | −0.200 |
| TMP | H_pc_far | −0.182 | −0.545 | +0.362 |
| HEX | A neutral | +0.176 | +0.198 | −0.022 |
| HEX | B_pc | +0.388 | −0.194 | +0.582 |
| HEX | E_li_frozen | +3.402 | +4.225 | −0.824 |
| HEX | F_li_relaxed | +3.692 | +4.087 | −0.394 |
| HEX | D_na_frozen | +3.349 | +4.415 | −1.066 |
| HEX | G_cation | +4.564 | +4.480 | +0.084 |
| HEX | H_pc_far | +0.381 | +0.087 | +0.294 |

## 2. 竞争机制分解（H-A … H-F）

| 解释 | 证据 | 当前判断 |
|---|---|---|
| **H-A 净电荷/反应场主导** | Li⁺/Na⁺/cation 的 ΔHOMO ~+3.8–4.6 eV，几乎全由共同势移（Δinternal −0.1…−0.4）；Na⁺ 与 Li⁺ 几乎相同（Δ 0.0–0.2） | **最强支持（新计算）**；但“净电荷”与“SMD 反应场”混杂（点电荷无空腔） |
| **H-B 局域电场主导** | +1 点电荷 1.9 Å 仅使 HOMO 变化 −0.4…+0.4 eV；远小于 Li⁺ | **不足**；点电荷未入 SMD 空腔，需匹配空腔；不能只靠电场解释 ~4 eV |
| **H-C 诱导极化主导** | 中性响应小；B_pc 内部位移 +0.5 eV 左右，但 HOMO 总位移近 0；极化不足以解释 Li⁺ 4 eV | **弱/不足**（作为主因） |
| **H-D 特异性配位/电荷转移** | Li⁺ vs Na⁺ 几乎相同；Li⁺ vs 点电荷差异大但空腔不匹配；内部位移小 | **证据不足**；不能宣称 Li 特异性主导；需要匹配空腔/电子结构对照 |
| **H-E 几何弛豫主导** | F vs E 差异 ΔHOMO ≈ −0.25…+0.69 eV（DME 最大）；对 4 eV 主效应是小修正 | **次要**；但 DME/HEX 内部位移显示几何仍有影响 |
| **H-F 多机制耦合** | 共同势移+电荷态是主项，几何/内部/环境空腔为次项；无唯一单项 | **当前最合理但仍需分解**；不能把残差自动叫“特异配位能” |

### 关键量化（water，中位数）
- E Li⁺ frozen: ΔHOMO **+3.788**、Δcore **+4.223**、Δinternal **−0.361** eV（共同势移主导）。
- F Li⁺ relaxed: +4.115 / +4.316 / −0.095。
- D Na⁺ frozen: +3.704 / +4.104 / −0.219。
- G cation: +4.650 / +4.834 / −0.099（开壳层 SOMO）。
- A neutral: −0.108 / −0.021 / −0.056。
- B pc: −0.002 / −0.368 / +0.475。
- H pc far: −0.066 / −0.241 / +0.276。

## 3. 垂直 IP 与 HOMO 位移（同批 ORCA）

| 分子 | IP gas | IP water | ΔIP |
|---|---:|---:|---:|
| DMC | 10.580 | 8.070 | −2.510 |
| DME | 8.721 | 6.500 | −2.221 |
| AN | 12.140 | 9.187 | −2.953 |
| DMF | 9.102 | 6.518 | −2.584 |
| TMP | 10.057 | 8.118 | −1.939 |
| HEX | 10.060 | 7.729 | −2.331 |

- ΔIP 全部为负（环境稳定化阳离子），量级 1.9–3.0 eV；
  中性 HOMO 位移只 −0.45…+0.18 eV；**轨道环境响应不能当 IP/自由能响应**。
- Cation 的 SOMO 位移 +4.6…+6.0 eV，与 Li⁺ HOMO 同向但电子态不同（SOMO vs 闭壳层 HOMO）。

## 4. 诚实边界

1. **84 个单点只是首批、小样本（6 分子）**；所有结论为“初步/新计算证据”，不是全空间定论。
2. **点电荷/Na⁺/Li⁺ 的连续介质空腔与电子态不匹配**；B–E 差不能直接叫“Li 特异性能”。
   Na⁺ 与 Li⁺ 几乎相同说明“净电荷/共同势”是主项；Li 特异性若是次项，需更高精度/对照。
3. **共同势移**用深芯中位作代理，不是绝对电势；依赖方法/基组/相对论/芯价空间差异；
   SMD 对芯/价响应也可能不等比。需要更高层级（wB97X-D4/def2-TZVPD）复核。
4. **几何弛豫**只用 xTB 弛豫几何；ORCA 弛豫/更高层级可能改变 F vs E 差异。
5. **没有做**：更高层级泛函/基组、显式第一壳层、点电荷匹配空腔、Li 电子结构对照、
   电荷转移/密度分解、更多家族/分子。结论适用域 = 这 6 个分子 + ORCA r2SCAN-3c + gas/SMD water。
6. 不把 2.1 的 GFN2/ALPB 结果与本批 ORCA r2SCAN-3c 结果混合做显著性比较；两者方法/定义不同。

## 5. 关键补充：gas 中 Li⁺≈+1 点电荷；water 差异来自 SMD 空腔/反应场

`wp2_binding_effects.csv`（binding effect = HOMO_control − HOMO_neutral）：

| 分子 | gas Li−pc | gas Li−Na | water Li−pc | water Li−Na |
|---|---:|---:|---:|---:|
| DMC | +0.075 | −0.079 | +3.893 | +0.003 |
| DME | −0.014 | −0.007 | +4.137 | +0.079 |
| AN | +0.383 | −0.198 | +4.782 | −0.004 |
| DMF | +0.092 | −0.123 | +4.172 | −0.002 |
| TMP | +0.085 | −0.074 | +3.507 | −0.009 |
| HEX | +0.004 | +0.005 | +3.017 | +0.058 |

- Gas：Li⁺ 与 +1 点电荷的 HOMO 位移几乎一致（差 −0.014…+0.383 eV）→ 静电/电荷态效应
  足以解释 gas 的 Li⁺ 位移；没有额外 Li 特异性。
- Water：Li⁺ 与点电荷差 3.0–4.8 eV —— 但这是**点电荷未进 SMD 空腔/反应场**造成的
  （点电荷 HOMO 仍低 ~4.6 eV；Li⁺ 复合物被 SMD 稳定化）；不是 Li 电子特异性。
- Na⁺ ≈ Li⁺（≤0.08 eV），再次支持“共同势移/电荷态主导、Li 特异性不显著”。
- 更新竞争机制：**H-A 电荷态/反应场（含连续介质溶剂化/空腔）最强；H-D Li 特异性
  仍无独立证据**。需更高层级/显式溶剂/空腔匹配对照才能进一步区分。
