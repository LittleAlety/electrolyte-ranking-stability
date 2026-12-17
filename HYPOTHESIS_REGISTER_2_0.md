# HYPOTHESIS REGISTER 2.0 — OPEN RESEARCH 2.0（Repo A）

- 版本：2026-12-17（启动）
- 规则：每条假设必须有预注册判据、对照、独立验证单位；失败判据不改写。
- **旧登记保持不变**：`HYPOTHESIS_REGISTER.md` 继续作为 OPEN RESEARCH 1.0 的冻结记录。

## 0. 继承的历史判定（不改写）

| 编号 | 假设/结论 | 判定 |
|---|---|---|
| STRICT-48 | 48 个状态全部通过 | 保留 |
| H701 | 电子结构/配位描述符改善 LOFO `D_coord` 预测 | **FAIL** |
| H702 | 区间裕量符号可预判 Top-k 变化 | **FAIL** |
| H703 | 决策价值策略降低查询成本 | **FAIL** |
| T6 | 新计算 | **不启动** |
| Gate 1 | 外部实验验证 | **NOT_PASSED** |
| OR-P2 | `|D_ens|` 由分子柔性控制（内部 LOO） | **FAIL** |
| OR-P5 | 轨道能口径 vs 自由能口径 | **EXPLORATORY**（未确认） |
| OR-P6 | 三项分解量级相当 | **FAIL**（闭合成立；量级假说不成立；“不可只报电子项”在 Top-6 成立） |

## 1. OPEN RESEARCH 2.0 候选假设（尚未预注册；先审计/查新再冻结）

写入此表仅表示**候选**，不构成确认性检验。任何确认性检验必须先有独立预注册文档。

| 编号 | 问题 | 候选命题 | 需要的独立证据 | 会推翻它的结果 | 状态 |
|---|---|---|---|---|---|
| 2.0-Q1-H1 | Q1 | 不同电子结构层级（GFN2→ORCA r2SCAN-3c→wB97X-D4/def2-TZVPD）之间，中性溶剂的相对排序比绝对量级更可迁移 | 同一分子集、同几何/异步几何的层级对照 | 若排序相关低而绝对差也小（或反之） | 待预注册 |
| 2.0-Q1-H2 | Q1 | 分子对能隙与家族异质性控制排序稳定性；分子对不能当作独立样本 | 分子对分组/簇 bootstrap/家族分层 | 若同族/大能隙对仍同样不稳定 | 待预注册 |
| 2.0-Q1-H3 | Q1 | 还原轴的部分负 EA/未束缚态不满足可靠 EA 的物理定义，不能进入氧化还原窗口的定量结论 | w23/w24 的 `anion_unbound`、ORCA 弥散基组与 SMD 对照 | 若未束缚态在更大基组/SMD 下稳定且 EA 可重复 | 待预注册 |
| 2.0-Q2-H1 | Q2 | 连续介电环境响应的幅度与非线性可用有物理依据的 Born/Onsager 形式在适用域内描述 | 242 分子多介电层；原始量定义核对；留出分子/环境 | 若残差结构明显或物理近似不优 | 待预注册 |
| 2.0-Q2-H2 | Q2 | Li⁺ 配位引起的氧化自由能位移（`D_coord`）可由独立量预测/确认 | 独立分子样本 + 冻结判据；先做 OR-P5 确认 | OR-P5 独立样本方向相反或相关消失 | 待预注册 |
| 2.0-Q2-H3 | Q2 | 系综修正对排序的影响集中在边界对，可由构象配分函数解释抵消/放大 | 主集 12 的 66 个无序分子对 + 构象统计 | 若系综项对排序无系统性影响 | 待预注册 |
| 2.0-WP4-H1 | Q1/Q2 迁移 | 既有规律在独立化学空间（新家族/新杂原子/新态）仍成立 | 冻结独立验证样本；零新计算优先 | 若独立样本不成立 | 待预注册 |

## 2. WP2A 已执行结果（2026-12-17，零新计算，预注册确认性）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP2A_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP2A_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp2a_20261217/`。

| 假设 | 判定 | 关键证据 |
|---|---|---|
| H2A-1 排序比量级更可迁移 | **PASS** | GFN2 vs ORCA（同 GFN2 几何，n=239）：5/5 量 ρ≥0.80；4/5 量 MdAPE≥0.10 |
| H2A-2 垂直 IP/EA 排序可迁移 + ORCA 绝对更准 | **PASS** | ρ(IP)=0.869、ρ(EA)=0.898（n=27）；实验 IP MAE ORCA 0.202 vs GFN2 4.722 eV |
| H2A-3 态合法性层级稳健 | **FAIL** | 合法标签一致率 0.955 但 κ=0.000；`ea_positive` 一致率 0.318（GFN2 15/22 vs ORCA 0/22） |
| H2A-4 几何效应小于方法效应 | **PASS** | 偶极/极化率/gap 的几何效应中位均小于方法效应（3/3） |
| H2A-5 Repo A `S_f` vs ORCA 垂直 IP（描述） | — | 18 个重叠；SMD：ρ=0.948、median 差 +0.091 eV；gas：median 差 −2.36 eV；定义不同，不作判定 |

- **数据质量修正**：`orca_r2scan3c_descriptors.csv` 的 `homo_lumo_gap_ev_v7` 与 B703 的
  `sp_gap_ev` 实际是 GFN2 gap，不是 ORCA gap；本 WP 从原始 `job.out` 重解析 ORCA
  HOMO/LUMO/gap（239/239 成功）。此外 committed `xtb_descriptors_b100.csv` 的
  `homo_lumo_gap_ev` 对应优化前第一块，而 ORCA SP 用 xTB 优化几何（239/239 匹配
  `xtbopt.xyz`，max |Δ|=5e-9 Å）；本 WP 的 GFN2 HOMO/LUMO/gap 取优化几何 final-singlepoint 块。
- **EA 符号冲突**：27 个分子中 GFN2 正 19、ORCA 正 1、同号仅 9；排序相关不等于绝对值/符号可用。
- H2A-3 预注册预期 44 行（22×{gas,smd}），实际因 GFN2 表无 smd_acetonitrile 只有 gas 22 行；
  判据未改，列为限制。

## 3. WP2B 已执行结果（2026-12-17，零新计算，预注册确认性）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP2B_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP2B_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp2b_20261217/`。

| 假设 | 判定 | 关键证据 |
|---|---|---|
| H2B-1 近简并主导排序翻转 | **PASS** | 5/5 量翻转率随能隙箱单调下降；B1 vs B4：HOMO 0.314 vs 0、LUMO 0.434 vs 0.008、gap 0.358 vs 0、偶极 0.387 vs 0.034、极化率 0.323 vs 0 |
| H2B-2 家族效应（探索） | — | B1 同族低于跨族 4/5 量，但极化率反向；与能隙/大小共变，不作确认 |
| H2B-3 构象处理改变排序 | **PASS** | 偶极 ρ(single,Boltzmann)=0.957、Top-10 改变、8.4% 对翻转；极化率 ρ=1.000、Top-10 不变 |
| H2B-4 构象修正 vs 柔性（探索） | — | 偶极修正与 dipole_spread ρ=0.812、与 energy_range ρ=0.258；极化率均弱相关 |

- 所有区间用**分子级 bootstrap**（B=2000，种子 20261217）；分子对不作为独立样本。
- 结论边界：仅 CORE239 与 B704（39 分子多构象）；不外推到 W21-246 或液相。

## 4. WP2C 已执行结果（2026-12-17，零新计算，预注册确认性）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP2C_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP2C_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp2c_20261217/`。

| 假设/规则 | 判定 | 关键证据 |
|---|---|---|
| H2C-1 连续介质扩大 GFN2 合法还原态集合 | **PASS** | ε 1→80.4：legal 52→154→154→161（比例 0.211→0.654）；EA 中位 1.75→4.07 eV |
| H2C-2 ORCA 层可支撑还原轴且跨层一致 | **FAIL** | ORCA gas legal 0/28（配对 0/22）；SMD 4/28；paired legal 一致率 0.955 但 κ=0 |
| H2C-3 GFN2 的 EA>0 与阴离子束缚态自洽 | **FAIL** | 全体一致率 0.877（gas 仅 0.588）；N-methylaniline gas anion HOMO +0.4388 但 EA 2.67 eV |
| H2C-4 弥散/波函数稳定性证据 | 硬缺口 | 本次审计的还原态数据与脚本中均无（MISSING_NOT_COMPUTED） |
| 可靠还原轴 | **不可判定** | legal≥5、跨层一致、EA-束缚自洽、弥散/稳定性证据均不满足 |

- 电荷/多重度：neutral 0/1、cation +1/2、anion −1/2；几何失败 GFN2 4–5/246、ORCA 1/28。
- 结论：GFN2 的 legal 子集只能作条件性描述；不得视为已跨层验证的还原轴；不得把 GFN2 的 EA>0
  当作 Bound 的充分证据。

## 5. WP3A 已执行结果（2026-12-17，零新计算，预注册确认性）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP3A_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP3A_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp3a_20261217/`。

| 假设 | 判定 | 关键证据 |
|---|---|---|
| H3A-1 饱和型 Born/Onsager 优于线性 ε | **PASS** | 6/6 组合饱和型中位 RMSE 更小；Li 态线性 ε RMSE 2.04/2.27 eV |
| H3A-2 free/Li 最优响应形式不同 | **FAIL** | 仅 gap 不同；HOMO 均 Born、LUMO 均 Onsager；free 的 Born/Onsager 几乎相同 |
| H3A-3 环境改变 free 态排序 | **FAIL** | free gas vs water：ρ=0.984/0.993/0.998，Top-10 全同；但 Li 态 ρ≈0.83–0.85（描述） |
| H3A-4 Li 配位态环境敏感性更大 | **PASS** | 3/3 量；HOMO 中位幅度 3.225 vs 0.062 eV、LUMO 3.711 vs 0.081 eV |
| H3A-5 轨道响应 vs 垂直 IP 不可互换 | **PASS** | median|r_IP|/|r_HOMO|=32.2；Spearman=−0.291（n=239） |

- 有效样本：free 240/246、Li 236/246；预计算 delta 不一致 0 处。
- 家族描述：离子液体/盐 free HOMO 幅度最大（0.360 eV），酯/线性碳酸酯次之；仅描述。
- 结论边界：GFN2-xTB/ALPB 的轨道能与垂直 dSCF；不是 Gibbs 自由能、不是实验 ε、不是电化学窗口。

## 6. WP3C 已执行结果（2026-12-17，零新计算，OR-P6 后续机制）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP3C_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP3C_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp3c_20261217/`。

| 假设 | 判定 | 关键证据 |
|---|---|---|
| H3C-1 E→S 翻转是少数 | **PASS** | 6/66 对翻转 |
| H3C-2 S→Ens 翻转是少数 | **PASS** | 8/66 对翻转；Top-6 改变（Jaccard 0.714） |
| H3C-3 Li 配位态主导 D_ens | **PASS** | 9/12（LiM_plus 3、LiM_2plus 6、M 1、M_plus 2） |
| H3C-4 TMP/SL 机制（描述） | — | TMP LiM+ offset 7.656 kcal、δ 8.063 kcal；SL 小；TMP/SL 对 margin 0.204、|ΔD_ens| 0.295 → 翻转 |

- 恒等式 `D_ens = δ_M − δ_Mp − δ_Li1 + δ_Li2` 最大残差 4.9e-7 eV；S→Ens 翻转恒等式不一致 0。
- TMP/SL 翻转的关键：TMP 的 single primary 远离最低构象（offset 7.66 kcal）+ 状态符号，
  不是简单“柔性更大”。
- **OR-P6 FAIL 保持不变**；会计恒等式不包装为预测理论；仅主集 12。

## 7. WP3B 已执行结果（2026-12-17，零新计算，预注册确认性）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP3B_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP3B_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp3b_20261217/`。

| 假设 | 判定 | 关键证据 |
|---|---|---|
| H3B-1 同层 orbital vs dSCF IP 一致（gas，独立） | **PASS** | 独立 227 中有效 198：ρ=0.932，median|D_orb−D_IP|=0.234 eV |
| H3B-2 4 介质稳健 | **PASS** | 4/4；gas/thf/benzaldehyde/water ρ=0.932/0.904/0.928/0.915；median 差 0.12–0.23 eV |
| H3B-3 Repo A 闭合 + D_coord>0 | **PASS** | 23 分子 max 残差 1e-6 eV；D_coord>0 22/23（PS 为 −0.099） |
| H3B-4 OR-P5 独立自由能确认 | **NOT_TESTED** | 246/227 样本无 Gibbs；OR-P5 仍 EXPLORATORY（r=0.382） |

- 同层 GFN2 的 orbital–IP 一致性说明 OR-P5 差异不能仅归因于“轨道 vs IP 定义”；
  涉及 Gibbs/热修正/方法/相；但不构成自由能确认。
- water 介质有 11/200 个符号冲突（两者都近 0）；高相关不等于符号总相同。
- 未启动新计算；历史负结果不变。

## 8. WP3D 已执行结果（2026-12-17，零新计算，预注册确认性）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP3D_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP3D_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp3d_20261217/`。

| 假设 | 判定 | 关键证据 |
|---|---|---|
| H3D-1 显式第一壳层改变 S_Li | **PASS** | 3 分子中位 |S_LiR−S_Li|=0.214 eV；范围 0.18–0.71 |
| H3D-2 稳健 pair 翻转 | **PASS** | 1/3：DME|DOL 翻转且 |D_S_LiR|=0.178 eV>0.05；DOL|SL=0.042 仍 UNSOLVED |
| H3D-3 C1→C2 改变垂直 IP/EA | **PASS** | gas 中位 |ΔIP|=1.369、|ΔEA|=0.893 eV |
| H3D-4 C1→C2 改变排序 | **PASS** | EA ρ=0.913；Top-10 J(IP/EA)=0.667/0.667 |
| H3D-5 配位竞争 | **PASS** | DME 挤掉 M 0/12；36/36 腿 ok；verdict 全 M_BOUND_R_BOUND |

- PROVISIONAL：Repo A C2 的 `S_LiR` 无 method audit；`S_LiR` 多一个显式 DME，
  不是溶剂化自由能；DEC C2 为 MISSING_STATE。
- 不启动新计算；历史负结果不变。

## 9. WP4 已执行结果（2026-12-17，零新计算，独立外部验证）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP4_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP4_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp4_20261217/`。

| 假设 | 判定 | 关键证据 |
|---|---|---|
| H4-1 独立 Batt-P30K：−HOMO→IP 排序 | **PASS** | n=29,417，ρ=0.984（排除 A23/W21/CORE 后；中性单分子） |
| H4-2 独立 RX-392：IP→氧化自由能排序 | **PASS** | n=380，ρ=0.943 |
| H4-3 独立 RX-392：EA→还原自由能排序 | **PASS** | n=380，ρ=−0.876（绝对相关 0.876；负号为方向约定） |
| H4-4 OR-P5 独立 Li 自由能确认 | **NOT_TESTED** | 外部数据无 Li 态 Gibbs；OR-P5 仍 EXPLORATORY |

- 排除集 364；Batt-P30K 29,417 独立中性；RX-392 381 独立（1 个 charged 排除）。
- 功效分析：r=0.382 时约需 n≈51.5；12/24 个分子功效约 0.23/0.45 → **未冻结 12–24 确认样本**；
  候选池 198 个（W21-227 中 gas Li 数据齐全）留待未来 ≥52 分子预注册。
- 外部数据为 wB97X-V/def2-TZVPPD/SMD(18.5)，非 Repo A 协议；仅证明排序链，不证明 Li 配位。

## 10. WP5 已执行结果（2026-12-17，零新计算，综合/理论评估）

协议：`docs/OPEN_RESEARCH_2_0_PREREG_WP5_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP5_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp5_20261217/`。

- **不宣称单一统一定理**：LRF 8 条标准中 3 条 PARTIAL（热力学自洽、独立验证、解释现象），5 条 PASS。
- 证据 A：外部独立数据的“轨道→IP→自由能”排序链（Batt-P30K n=29,417 ρ=0.984；RX-392 n=380 ρ=0.943 / −0.876）。
- 证据 B：方法排序>绝对量级、能隙控制翻转、Born/Onsager 优于线性 ε、Li 响应>free、同层轨道≈dSCF IP、Li 态主导 D_ens。
- 证据 C/D：OR-P5 仍 EXPLORATORY；还原轴不可判定；显式 C2 为 PROVISIONAL；A23 不外推。
- 19 条 law register 已写入 `law_register.csv`（含适用域、反例、推翻条件、迁移性、证据）。
- 预测 P1–P5 均为“尚未计算”；本 WP 不启动新计算。

## 11. WP6 已执行结果（2026-12-17，零新计算，跨仓库接口）

报告：`docs/OPEN_RESEARCH_2_0_WP6_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp6_20261217/`。

- `descriptor_catalog.csv`（22 描述符/目标，含定义/单位/协议/域/成本/失效/泄漏/验证/等级）。
- `microphysics_handoff_246.csv`：246 W21 分子 × 46 列分子描述符；**不含实验 ε**（防目标泄漏）。
- `microphysics_handoff_A23.csv`：23 分子 Repo A 响应表。
- `handoff_manifest.json`：SHA256/计数/目标政策。
- 证据等级沿用 WP5；A 仅外部排序链；还原轴/EA 为 D；显式 C2 为 C；不宣称能预测液相性质。
- 未修改 Repo B；未启动新计算；历史负结果不变。

## 12. WP7 已执行结果（2026-12-17，零新计算，联合 Pareto 接口）

预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP7_20261217.md`；报告：
`docs/OPEN_RESEARCH_2_0_WP7_20261217.md`；
输出：`outputs/physics_completion/open_research_2_0/wp7_20261217/`。

| 假设 | 判定 | 关键证据 |
|---|---|---|
| H7-1 Repo A S_f 覆盖 <5 | **PASS** | 13 个 INNOV6 候选中仅 3 个有 S_f（TMP/DMSO/TEGDME） |
| H7-2 GFN2 IP 轴改变高 ε 前沿 | **PASS** | 公共子集纯前沿 DMA/DMF/DMSO；加 IP 后 TMP 进入 |
| H7-3 复现 INNOV6 v1 前沿 | **PASS** | 8 个集合完全一致 |
| H7-4 无加权综合分 | **PASS** | 无 score/weight 列 |
| 候选并集 | 13 | v1 12 ∪ v2 8；v2 新增 MEIM（ε=CRAFT 预测） |

- 分层输出：B-pure-v1、B-pure-high-eps、AB-GFN2-high-eps、A-only-S_f；**不合并成一个总排序**。
- 物理边界：S_f/S_Li 是计算 Gibbs；GFN2 IP 是垂直 dSCF 代理；ε/黏度为纯组分物性；
  不宣称新电解液/新候选。
- 未启动新计算；历史负结果不变。

## 13. 纪律

- 不改写 §0 的历史判定；不在新工作包中弱化负结果。
- 新任务标注 Q1 / Q2 / 跨仓库接口；Q3/Q4 移交第二仓库。
- 恒等式（热力学循环/代数闭合）不能当独立预测。
- 确认性样本冻结后不得因结果调成员；探索性异常分子单列。
