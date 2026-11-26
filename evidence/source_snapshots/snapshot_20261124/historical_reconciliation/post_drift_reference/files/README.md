# evidence18 strict closure — 交付索引（2026-11-17）

本目录是「18 分子严格科学证据闭环」的一次**零电子结构计算**接管周期的完整产物。
它不新增计算、不改正式标签、不提交 Git。

**先读**：`CLOSURE_REPORT_20261117.md`（结论 + 适用条件 + 不能声称的清单）

---

## 一句话结论

严格成立三件事：(1) 热校正不改变任何可分辨的成对方向（1/66 翻转且 0.19 kcal/mol，应判 UNRESOLVED）；
(2) Li 配位使氧化自由能差 d2 比游离态 d1 大 **+9.12 ~ +26.11 kcal/mol**，10/10 为正，且改写 5–8/45 对相对次序（其中 4 对三层一致）；
(3) d2 的电子身份是**溶剂中心第二次氧化**（LiM²⁺ 的 Li 自旋份额 |·| ≤ 0.0011），不是 Li 的氧化。

同时证伪两件事：(a) "d1 与 d2 给出同一排序"；(b) "主集 Top-3 = {AN, DMC, EC} 是稳定决策"
（k 边界间隔 2.906 < 官能团轴成对位移 3.851 kcal/mol；且 DMC 的腿几何异质）。

**Critical 发现**：主集 60 条腿的**几何来源不是一套协议**。按**实际用到的腿**判
（d1 只用 `M_tzvpd`+`M_plus`，d2 只用 Li 两态），协议干净的是 **7 个分子**
（EC、PC、DME、DOL、DMSO、AN、TMP）。在这 7 个上可严格主张：
**AN > EC > PC > TMP > DOL > DME > DMSO，Top-3 = {AN, EC, PC}，第 3–4 名间隔 4.84 kcal/mol（L2）/ 5.83（L1）**；
其中 d2 也干净的 5 个分子上，**Li 配位只改写 10 对中的 1 对（DME–DOL，L1 与 L2 同）**。
（v1 曾按"五条态腿全干净"误判为 6 个分子、间隔 26.45；v2 已纠正，见 `CLAIM_LEDGER.csv` 的 C19。）

**覆盖面最广的选集结论**（只用协议干净分子：主集 7 个 TightOpt SMD + 扩展 5 个 VeryTightOpt SMD = 12 个）：
**SN > AN > FEC > EC > PC > TMP > MA > EA > DOL > VC > DME > DMSO，Top-3 = {SN, AN, FEC}，
第 3–4 名间隔 13.342 kcal/mol**，大于适用于这 12 个分子的每一项已测扰动（≤5.971）。
边界：扩展 5 个无系综、无方法轴；不是 18 分子排序。见 `CLEAN_CROSSSET_SINGLE_STRUCTURE.json`。

**构象风险的定量化（本版已修正"主集搜过、扩展没搜"这个不准确对比）**：
主集 12 分子的单结构→系综偏移是 `M ≤0.785`、`M_plus ≤1.062`、`LiM_plus ≤8.063`、`LiM_2plus ≤3.311` kcal/mol。
但主集的搜索深度本身很浅——按**实际成员数** `n_members`：48 位置共 80 个唯一成员 / 98 个评估候选（含 18 个 QC 失败），
即**平均 ~2 个候选/位置、最大 3 个，且 24/48 个位置只有 1 个成员**（这些位置"系综"就等于单结构）；
扩展组则是**每态 1 个起点、且 `M` 与 `M_plus` 共用同一几何文件**（`DEDUP_CHECK.txt` 20 行）。
⇒ **两套数据都浅，上面四个数对两者都只是下界，不是风险估计。** Li 态的 8.063（TMP）说明真风险可能远大于 1。
⚠ 注意 `n_registered` **不是**总候选数（25/48 位置 `n_unique ≠ n_registered`，有其它批次额外成员）；用它判搜索深度会低估。
主集侧 L1↔L2 换层后 12 分子排序**位次变化 0**。

仍未成立：**18 分子的任何整体排序**。72 位置里 27 个仍有缺口（6×D 计算未完成 / 1×E 目标物种不适用 / 20×F 采样不足）。

---

## 文件清单

| 文件 | 作用 | 交付项 |
|---|---|---|
| **`FINAL_VERDICT.json`** | **机器可读的终判：状态、三条严格结论、两个选集结论、三条已核轴、7 条不可声称、成本、待决申请** | **H/I** |
| **`FINAL_CONCLUSIONS_20261117.md`** | **合并后的结论正文（交付项 I）——先读这一份** | **I** |
| `CLOSURE_REPORT_20261117.md` | 主报告（含全部撤回记录）：分层定义、协议比对、严格结论、条件性结论、不能声称、成本、授权、WP3/5/6、自查 | A/D/E/F/G/I |
| `CLOSURE.json` | 机器可读全量结果（含 `source_registry` 全部输入 SHA256+bytes） | B/D/E |
| `D1_D2_LAYERS.csv` | 逐分子逐层 d1/d2（L0 电子 / L1 单结构 / L2 系综 + 基组变体） | D |
| `COORDINATION_EFFECT.csv` | 配位效应 d2−d1 三层 + 是否严格 | D |
| `PAIRWISE_DECISION.csv` | 5 组层对的成对符号一致性（含每个翻转的幅度） | E |
| `PAIR_RESOLUTION.csv` | 每对差值在 0.5/1/2/3/6 kcal/mol 阈值下是否可分辨 | E |
| `PAIR_RESOLUTION_SUMMARY.json` | 未解决对的紧凑清单 + 实测扰动尺度表 | E/F |
| `METHOD_AXIS.json` | 方法轴（官能团/基组 × 垂直/绝热）28 对符号一致性 | F |
| `EVIDENCE_MATRIX_18x4.csv` | **72 位置 × 五轴**矩阵（执行/数值/目标物种/身份协议/采样系综）+ **每位置的几何协议真实状态**（v2 几何感知） | A |
| `EVIDENCE_MATRIX_18x4_summary.json` | 五轴计数 + 每位置是否带源 SHA | A |
| `EVIDENCE_INDEX_MEMBERS.csv` | 主集 75 腿的成员级索引：几何 SHA + 原始日志 SHA + 身份类 | B |
| `EVIDENCE_INDEX_EXT.csv` | 扩展 20 行的 JobID + G + 核收件 SHA + 独立审阅件 SHA | B |
| **`EVIDENCE_INDEX_RAW_JOBOUT.csv`** | **78 条腿的原始 `job.out` 路径 + SHA256 + 字节 + 从日志重抽的 G/e_sp + ORCA 版本 + 温度 + 虚频标记 + 正常终止** | **B** |
| `EVIDENCE_INDEX_RAW_JOBOUT_summary.json` | 78/78 复现、0 不符、ORCA 6.1.1 统一、298.15 K 统一 | B |
| `GAPS_AND_DISPOSITION.csv` | 27 个缺口：类别 / 为何停 / 最小下一步 / 阻断条件 | C |
| **`GEOMETRY_PROVENANCE_MAIN.csv`** | **60 条主集腿的几何来源审计：产生该几何的输入文件 + 是否真的请求 Opt + 溶剂模型 + 判定** | **C（Critical）** |
| `GEOMETRY_PROVENANCE_MAIN_summary.json` | 按态汇总的几何来源分布 | C |
| `GEOMETRY_STRATIFIED_ANALYSIS.json` | v1 分层（按"五条态腿全干净"，**过严，已被 v2 取代**，仅留档） | E |
| **`GEOMETRY_STRATIFIED_ANALYSIS_V2.json`** | **v2 分层（按实际用到的腿：d1 用 `M_tzvpd`+`M_plus`，d2 用 Li 两态）—— 采用此版** | **E** |
| **`COST_LEDGER.csv`** | **82 行按唯一作业元素的实际成本；失败/恢复保留；精确分数 + 6 位小数；UNKNOWN 显式** | **G** |
| `COST_LEDGER_summary.json` | 主集小计 / 扩展合计 / 失败成本 / 各批次上限与剩余 | G |
| **`CLEAN_CROSSSET_SINGLE_STRUCTURE.json`** | **只用协议干净 12 分子的跨主集/扩展单结构层排序、Top-3、间隔、<3/<6 kcal 的对** | **E** |
| **`D1_VERTICAL_VS_ADIABATIC.csv`** | **逐分子判定 d1 是垂直式(M 与 M+ 同一几何)还是绝热式 + 垂直−绝热差** | **D（Critical）** |
| **`D2_VERTICAL_VS_ADIABATIC.csv`** | **逐分子判定 d2 是垂直式还是绝热式 + d1/d2 是否同类（V/V、A/A、MIXED）** | **D（Critical）** |
| **`one_command_check.py`** | **一行命令自查三件事（AN 的 L1 d1 / 60 腿数值 QC / 日志几何≠geometry_start），约 5 秒** | 自查 |
| **`COMPLIANCE_CHECK.csv`** | **任务禁令与口径要求的可执行验收：22 项机器检查（22/22 pass）** | **验收** |
| **`THRESHOLD_COUNTS_RECONCILIATION.csv`** | **阈值类计数（25 组 + 5 列表长度）从源 JSON 独立重算，30 项全部吻合；含负对照** | **验收** |
| **`INDEPENDENT_REVIEW_IDENTITY_THERMAL_20261117.md`** | **第五轮独立复核（PASS）：d2 电子身份与热校正不翻排序均被复现；三条头号结论至此全部有独立复现** | **审核** |
| `REVIEW_identity_thermal_ORIGINAL.md` | 第五轮复核者原文（sha256 `c8d8317e…`，未改一字） | 审核 |
| **`INDEPENDENT_REVIEW_D2_COORDINATION_20261117.md`** | **第四轮独立复核（PASS）：d2 绝热性（TMP 2.304963 Å）与 AN 配位效应 +13.5760 均被复现** | **审核** |
| `REVIEW_d2_coordination_ORIGINAL.md` | 第四轮复核者原文（sha256 `38ffd577…`，未改一字） | 审核 |
| **`INDEPENDENT_REVIEW_REDUCTION_RANKING_20261117.md`** | **第三轮独立复核（PASS）：还原轴 33/45 反转 τ_b=−0.466667 与 17 分子 Top-3={SN,AN,FEC}、间隔 13.1526 均被复现** | **审核** |
| `REVIEW_reduction_ranking_ORIGINAL.md` | 第三轮复核者原文（sha256 `73335733…`，未改一字） | 审核 |
| **`INDEPENDENT_REVIEW_FOCUSED_AB_20261117.md`** | **第二轮聚焦独立复核（PASS）：v3 记录链与绝热判定的关键判据各获 1 条独立复现；抽样级** | **审核** |
| `REVIEW_focused_AB_ORIGINAL.md` | 第二轮复核者原文（sha256 `c7f64914…`，未改一字） | 审核 |
| **`INDEPENDENT_REVIEW_MIN_20261117.md`** | **独立非作者复核归档（PASS，最小范围）+ 本件的判读与三条限定** | **审核** |
| `REVIEW_minReviewer_ORIGINAL.md` | 复核者原文（sha256 `b71dc567…`，未改一字） | 审核 |
| **`Q5A_SCOPE_MAP.csv`** | **把缺口表 21 个 G 类与 Q5a 的 11 条腿逐位对齐（24 = 21 G + 3 F；11 = 7 M + 4 M_plus）** | **授权** |
| **`D2_PAIR_RISK_MAP.csv`** | **d2 的成对风险图：仅 TMP 两侧都有多成员；EC/DOL 两侧都是单成员；且唯一可全程检验的 TMP 修正量最大** | **结论** |
| `build_d2_pair_risk_map.py` | 成对风险图构建器 | 生成 |
| **`ENSEMBLE_RISK_REFINED.csv`** | **系综偏移逐位分级：9 个是完整值（非下界）、24 个 Li 态未覆盖、13 个本就有多成员、1 下界 + 1 近下界** | **结论** |
| `build_ensemble_risk_refined.py` | 风险分级表构建器 | 生成 |
| **`check_package_dirs.py`** | **作业包目录层级预检：48 个历史包里精确抓出 4359475 的 v1 缺陷，其余 47 个 PASS** | **验收** |
| **`Q5A_DISTINCTNESS_AUTHORITATIVE.csv`** | **Q5a 11 个位置的权威构象差异表（1 明确 / 1 边界 / 9 无），含组成断言** | **计算** |
| `build_q5a_distinctness.py` | 权威表构建器（组成不符即抛错） | 生成 |
| **`D2_CONFORMER_PRESCREEN.json`** | **d2 侧 13 个位置的溶剂骨架预筛（0 CH）：5/13 有不同构象；明确不覆盖 Li 几何** | **计算** |
| **`SL_C14M_RECHECK.json`** | **SL SMILES 写错的自纠：正确构象差 0.3501 Å，卡在阈值上（边界）** | **验收** |
| `d2_conformer_prescreen.py` | d2 溶剂骨架预筛脚本 | 生成 |
| `sl_c14m_recheck.py` | SL 重算脚本（正确 SMILES） | 生成 |
| `build_sn_variants.py` | SN 位移重优化的两个退路包构建器（反向 / 加倍，0 CH 预建） | 生成 |
| `build_sn_disp_package.py` | SN\|LiM_2plus 沿虚频模位移重优化包构建器 | 生成 |
| `q5a_feasibility.py` | Q5a 可行性预检脚本（RDKit ETKDGv3 + MMFF 去重） | 生成 |
| **`build_li_recovery_bounded_v3.py`** | **EC/DOL 有界恢复包 v3（模态改用打印模 / 数值负频判据 / 固定母体排除集），含 5 项自测** | **生成** |
| **`SN_ENSEMBLE_V2_ISOLATED.json`** | **SN 隔离 v2 系综（未发布）：d1 +0.2843、16 对同幅平移、0 翻转** | **结论** |
| **`SN_ENSEMBLE_V2_ISOLATED.csv`** | **SN vs 其余 16 的间隔旧/新逐对** | **结论** |
| **`build_sn_ensemble_v2_isolated.py`** | **隔离 v2 系综构建器** | **生成** |
| **`TOP3_ROBUSTNESS_PER_BASIS.json`** | **三口径稳健性：位移后 Top-3 全不变；只有 A 是有效替换检验** | **结论** |
| **`build_top3_robustness.py`** | **稳健性构建器（自我标注 B/C 替换检验退化）** | **生成** |
| **`TOP3_THREE_BASES.json`** | **Top-3 三口径分开输出（统一 L1 / 主集 L2 / 混合）+ 撤回"次序不可判定"** | **结论** |
| **`build_top3_three_bases.py`** | **三口径比较构建器** | **生成** |
| **`D2_NAMING_CORRECTION.md`** | **d2 命名纠正：一次失电子自由能差，非自动"溶剂第二次氧化"** | **纠正** |
| **`STATUS_DECLARATION.md`** | **状态声明（取代已删除的 CLOSING_STATEMENT）：阶段材料已交付 / 口径已统一 / TEGDME 链未完成，不结项** | **状态** |
| **`OPT_CYCLES_VS_ATOMS.json`** | **19 位次的原子数-周期数据（r²=0.13，不能外推到 37 原子）** | **诊断** |
| **`TEGDME_M_OPT_TRAJECTORY_DIAGNOSIS.md`** | **4369786 收敛轨迹诊断：未停滞/未发散，绑定判据是 ΔE 且震荡** | **诊断** |
| **`build_extension_ensemble_table.py`** | **方案 B：建扩展系综表（冻结表保留 assert 守卫）** | **生成** |
| **`outputs/.../production_ensemble_labels_extension_v1.csv`** | **扩展系综表（4 行 SN 四态，41 列）** | **发布** |
| **`RETIRED_TIMER_ARCHIVE/`** | **已退役定时器的完整存档（XML/脚本/队列）+ 退役说明** | **存档** |
| **`EXTENSION_TABLE_REGISTRY.json`** | **扩展表当前权威 sha/行数/列数（唯一登记处）** | **登记** |
| **`AUTHORIZATION_AMENDMENT_001.md`** | **授权 amendment：扩大自主执行权限；唯一提交者；基础设施限制如实登记** | **授权** |
| **`outputs/.../production_ensemble_labels_extension_v1.csv`** | **扩展系综表：SN 四态（41 列，冻结表 28 列全保留）** | **发布** |
| **`build_coordination_effect_17.py`** | **17 分子 d1/d2/配位效应重算（原表只有主集 12）** | **结论** |
| **`COORDINATION_EFFECT_17.csv`** | **16 个可算分子的配位效应排序；SN 3.063 最小** | **结论** |
| **`COORDINATION_EFFECT_17.json`** | **SN 全部受影响成对差** | **结论** |
| **`SN_RELEASE_APPLICATION.md`** | **SN 并入的版本化发布申请（A/B/C 三方案，冻结表未改）** | **申请** |
| **`verify_sn_release.py`** | **独立复核（重原子去重/协议/权重/下游影响）12/12** | **验收** |
| **`SN_RELEASE_APPLICATION_VERIFICATION.json`** | **复核结果与派生量** | **结论** |
| **`ROLLBACK/`** | **冻结表逐字节回退件 + 回退说明** | **回退** |
| **`MONITORING_STATUS.md`** | **监测能力核对：定时器不能唤醒会话，终态后分析未自动化** | **状态** |
| **`LOST_ARTIFACT_CLOSING_STATEMENT.md`** | **已删文件的缺失记录（不可恢复，不重造）** | **记录** |
| **`TEGDME_D1_FIRST.json`** | **TEGDME 首次得到的 d1 = 152.2010；与 DME 仅差 0.060** | **结论** |
| **`build_tegdme_state_anfreq.py`** | **TEGDME 各态的 AnFreq 包构建器（逐态 charge/mult/modes；守卫已前移）** | **生成** |
| **`TEGDME_GIBBS_TABLE.json`** | **TEGDME 前三态 Gibbs + d1；d2 仍缺 LiM_2plus** | **结论** |
| **`build_tegdme_lim_2plus_continuation.py`** | **从 TIMEOUT 轨迹末帧取续算几何（六项核验）** | **生成** |
| **`build_tegdme_d2_effect_impact.py`** | **d2 与配位效应在统一 L1 / 主集 L2 两口径下重算（逐值标层）** | **生成** |
| **`build_ensemble_shift_bound.py`** | **实测系综偏移分布，判定它能否推翻 Top-3** | **生成** |
| **`build_unified_l1_with_sn_ensemble.py`** | **口径 III：SN 两成员系综接入全 18 分子比较** | **生成** |
| **`work/xtb_rest_20261123/`** | **TEGDME 19 / EA 3 个窗内弛豫几何** | **证据** |
| **`work/embed_rest_20261123/`** | **EA/MA/VC/TEGDME 的嵌入起点（69 个；TEGDME 64）** | **证据** |
| **`SN_D2_ENSEMBLE_IMPACT.json`** | **SN 的 d2 与配位效应四种口径（3.3477→2.4856，跨度 0.86）** | **结论** |
| **`SN_LIM2PLUS_ENSEMBLE_V2.json`** | **SN LiM_2plus 两成员系综：G_ens -271.58964313，降低 0.2805** | **结论** |
| **`work/sn_lim2p_c008_result_20261123/`** | **SN LiM_2plus c008 DFT 结果（4488229，33 模 0 负频）** | **证据** |
| **`build_li_conformers.py`** | **Li 态扭转驱动器——已写但实测不可用（产物重复，已删）** | **失败记录** |
| **`build_c030_freq_recovery.py`** | **c030 频率恢复包构建器（唯一改动 nprocs 4→2）** | **工具** |
| **`TEGDME_C030_OPT_FROZEN.json`** | **c030 的 Opt 冻结核对（收敛、37 原子、几何 C10H22O5、无频率）** | **证据** |
| **`freeze_tegdme_c030_opt.py`** | **c030 Opt 冻结核对脚本（可复跑）** | **工具** |
| **`SN_MPLUS_ENSEMBLE_V2.json`** | **SN\|M_plus 两成员系综：G_ens −264.14127542，降低 0.2961 kcal/mol** | **结论** |
| **`work/sn_mplus_anti_result_20261123/`** | **SN\|M_plus anti 的 DFT 结果（4486447，30 模 0 负频）** | **证据** |
| **`work/xtb_step2_20261123/`** | **第②步 20 个弛豫几何** | **证据** |
| **`step2_xtb_relax.sbatch`** | **第②步集群脚本（GFN2-xTB 弛豫，未提交）** | **工具** |
| **`step2_state_charges.csv`** | **8 个态的 q/m（实测自 job.out；矩阵该列空白）** | **数据** |
| **`PREREG_top3_conformer_pool.md`** | **Top-3 子集（SN+FEC，7 位置）的构象池构建预注册（FROZEN，未执行）** | **预注册** |
| **`UNIFIED_L1_WITH_SN_ENSEMBLE.json`** | **SN 212.2288 接入后：名次与 Top-k 全不变，领先 AN 扩到 3.2988** | **结论** |
| **`build_ensemble_closure_plan.py`** | **把 27 行缺系综拆成 A/B 两级并估算成本** | **生成** |
| **`ENSEMBLE_CLOSURE_PLAN.json`** | **A 级 3 行（QC）+ B 级 24 行（扩展组无池）；全量 1440–2400 CH** | **结论** |
| **`ENSEMBLE_SHIFT_BOUND.json`** | **最大偏移 6.18 > Top-3 内部间隔 3.01/4.26 ⇒ 内部次序不稳健** | **结论** |
| **`adjudicate_c04_lim2plus.py`** | **裁定 `C04|LiM_2plus` 的 A5 标签（继承标签→按证据重判）** | **生成** |
| **`build_tegdme_matrix_rows.py`** | **把 TEGDME 四态证据写进 18x4 矩阵（A5 仍留缺口）** | **生成** |
| **`TEGDME_D2_EFFECT_IMPACT.json`** | **d2 最低在两口径下稳健；配位效应名次不稳健（L1 13/17，L2 13/13）** | **结论** |
| **`TEGDME_FOUR_STATE_FINAL.json`** | **TEGDME 四态完成：d1 152.2010 / d2 161.2366 / 效应 9.0355** | **结论** |
| **`build_tegdme_ranking_impact.py`** | **TEGDME 进入排序后两口径重算 Top-k / 相邻对 / 成对差** | **生成** |
| **`TEGDME_RANKING_IMPACT.json`** | **口径 I（统一 L1，18 个）与口径 II（主集 L2，13 个）的排序结果** | **结论** |
| **`build_tegdme_li_placement.py`** | **Li⁺ 起点生成：冻结规则 + 208 候选 → 5 通过 → 选 1** | **生成** |
| **`TEGDME_LI_PLACEMENT/`** | **Li 放置候选与筛选结果** | **结论** |
| **`build_tegdme_state_opt.py`** | **TEGDME 后续态的 Opt 包构建器（逐态 charge/mult/atoms/modes）** | **生成** |
| **`accept_tegdme_anfreq_stage4.py`** | **第④段频率-only 核收（不要求收敛表；含质量加权重对角化）** | **验收** |
| **`accept_tegdme_m_stage2.py`** | **TEGDME\|M 第②段核收器（优化/物种，不核频率；未落地时按设计拒绝）** | **验收** |
| **`build_tegdme_m_anfreq.py`** | **TEGDME\|M 第③段 AnFreq 包构建器（预置，几何未产生时按设计拒绝）** | **生成** |
| **`TEGDME_STATE_REGISTRATION.md`** | **TEGDME 四态逐态资源登记与依赖（M 运行中，其余未登记）** | **登记** |
| **`extend_raw_index.py`** | **把新成立的三个点并入原始 job.out 重抽索引（78 → 81 条）** | **验收** |
| **`accept_jobs_3.py`** | **三作业完整核收（DOL/EC/SN，60 项 0 失败；终点去重最关键）** | **验收** |
| **`build_sn_second_member.py`** | **SN 第二成员的系综影响（DFT 次序与 MMFF 相反）** | **结论** |
| **`SN_M_SECOND_MEMBER.json`** | **SN 两成员 Boltzmann 结果：d1 211.9445→212.2288** | **结论** |
| **`build_per_molecule_class.py`** | **逐分子结论分级（RELIABLE 12 / POINT 3 / SENSITIVE 2 / UNDET 1）** | **结论** |
| **`PER_MOLECULE_CONCLUSION_CLASS.json`** | **分级汇总与定义（机器可读）** | **结论** |
| **`PER_MOLECULE_CONCLUSION_CLASS.csv`** | **18 分子的最终分级与依据** | **结论** |
| **`build_pairwise_17_full.py`** | **成对结论同层全覆盖（d1 136 对 / d2 105 对 / L1→L2 66 对 0 翻转）** | **结论** |
| **`PAIRWISE_17_FULL.csv`** | **136+105 对逐条方向与间隔** | **结论** |
| **`PAIRWISE_17_FULL.json`** | **成对全覆盖汇总（含排除理由）** | **结论** |
| **`build_source_path_check.py`** | **校验矩阵每条 source_path 是否在单一基准下解析（曾混用两种基准）** | **验收** |
| **`SOURCE_PATH_CHECK.csv`** | **逐位置的路径解析结果（68/68 解析、4 条空）** | **结论** |
| **`run_all_checks.py`** | **单一复现入口：按依赖序重建全部派生产物 + 跑全部校验器** | **复现** |
| **`A5_EVIDENCE.csv`** | **72 位置逐个的 A5 采样证据（分类：无成员/多成员/筛过只重复/QC失败/仅1候选/从未筛）** | **结论** |
| **`A5_EVIDENCE_META.json`** | **A5 分类汇总（关键：从未筛过的位置 = 0）** | **结论** |
| **`build_a5_evidence.py`** | **A5 证据表构建器** | **生成** |
| **`accept_dol_4369383.py`** | **DOL\|LiM_2plus 4369383 完整核收（21/21 通过；终点 DUPLICATE 0.1683 Å）** | **验收** |
| **`build_d1d2_ranking_17.py`** | **17 分子 d1/d2 排名复算 + 联合压力测试 + 化学一致性（结果与既有文档一致）** | **复现** |
| **`D1D2_RANKING_17.csv`** | **17 分子逐条 d1/d2 明细（含可用性与警示）** | **结论** |
| **`D1D2_RANKING_17.json`** | **17 分子排名（Top-3 {SN,AN,FEC}, k=3 = 13.153，已标为复现）** | **结论** |
| **`sn_conformer_clusters.py`** | **SN 构象按冻结规则聚类（2 族：anti −180.00° / 生产 gauche −62.71°）** | **诊断** |
| **`SN_M_CONFORMER_CLUSTERS.json`** | **SN 的 2 族结果（含四处方法错误更正）** | **结论** |
| **`build_sn_candidate2.py`** | **SN\|M 第二构象候选包（anti 出发，24 CH 上限，已提交 4369924）** | **生成** |
| **`ext6_conformer_prescreen.py`** | **扩展 6 分子骨架构象预筛（图自同构+反射；SN/TEGDME 有真缺口，VC/MA/FEC 无）** | **诊断** |
| **`EXT6_CONFORMER_PRESCREEN.json`** | **预筛结果（含 v1 三处方法错误的更正）** | **结论** |
| **`build_tegdme_formal_m.py`** | **TEGDME\|M 正式 Opt-only 包（几何字节=冻结 cc6690c2687f；退出契约有正负对照）** | **生成** |
| **`diagnose_dmc_candidates.py`** | **DMC 候选诊断：0 虚频但 ΔE 未达项目门（HURRAY 不等于五项全 YES）** | **诊断** |
| **`dedup_dmc_candidates.py`** | **DMC 候选终点去重：全部是已保留成员的重复（0.035–0.077 Å）** | **结论** |
| **`build_ensemble_level_targets.py`** | **从全部 80 kept 成员重建 d1/d2/d2−d1（48/48 与标签表自检一致）** | **结论** |
| **`ENSEMBLE_LEVEL_TARGETS.csv`** | **逐分子 d1/d2 两套口径并排（单结构 vs 系综）** | **结论** |
| **`ENSEMBLE_LEVEL_TARGETS.json`** | **系综层目标量：排序不变、k=3 边界 2.9058、d2 位移（TMP +6.18）** | **结论** |
| **`TEGDME_PROBE_4368186_CLOSEOUT.md`** | **探针终态核收与资源标定（3.3933 CH、763 s/循环、内存超配 170×）** | **收尾** |
| **`hessian_recompute.py`** | **离线 Hessian 重对角化（四例与 ORCA 逐模一致 0.000 cm⁻¹）+ 模态约定判定** | **验收** |
| **`h_transfer_check.py`** | **氢迁移检查：比每个 H 的具体连接重原子（起末），四例 0 迁移** | **验收** |
| **`build_li_recovery_bounded_v2.py`** | **EC/DOL 有界恢复包 v2（分元素净空/母体连接/Li 配位/冻结负频口径）** | **生成** |
| **`PC_SL_FINAL_DEDUP.json`** | **PC/SL 用终点几何跑冻结去重：PC 0.5667 / SL 0.3504（刀锋）** | **验收** |
| **`PC_SL_CONDITIONAL_REBUILD.json`** | **两成员假设下的敏感性结果（含 distinct/duplicate 两支），非完整系综重建** | **结论** |
| **`accept_4new_narrowed.py`** | **收窄版核收：几何绑定 + 目标物种 + EA 父优化（25 项 0 失败）** | **验收** |
| `pc_sl_final_dedup.py` | 终点几何去重脚本 | 生成 |
| `pc_sl_conditional_rebuild.py` | 条件重建脚本 | 生成 |
| `build_li_recovery_bounded.py` | EC/DOL 有界恢复包构建器（0 CH，未提交） | 生成 |
| **`LI_SIDE_TRACE_20261117.md`** | **Li 侧追查(0 CH): 7.656 溯源、EC/DOL 无漏接、替代起点已用尽、最小补算报价(待批)** | **结论** |
| **`accept_4new_results.py`** | **四个新结果的完整独立核收（71 项检查、0 失败；从原始 ORCA 字节现算）** | **验收** |
| **`build_ensemble_rebuild_v2.py`** | **PC/SL 系综的 Boltzmann 隔离重建（旧版本不动）** | **生成** |
| **`ENSEMBLE_REBUILD_V2.json`** | **PC/SL 系综 Boltzmann 重建结果（PC −0.4386、SL −0.5368 kcal/mol）** | **结论** |
| **`D1_DIFF_OLD_VS_NEW.csv`** | **d1 旧→新逐分子差异，含排序变化标记** | **结论** |
| **`Q5A_SL_MEMBER_RECORD.json`** | **SL 第二构象成员记录（单结构差 −0.2300；系综修正 −0.5368；未动已登记哈希的源）** | **计算** |
| **`ACCEPTANCE_CRITERIA_PENDING_20261117.md`** | **三个在跑作业的预注册验收判据（结果未出时先写死，防事后放宽）** | **计算** |
| **`COMPUTE_EXECUTION_LEDGER.md`** | **计算执行台账：每次提交的 JobID、退出码含义、实耗 CH、失败与自纠** | **计算** |
| **`Q5A_FEASIBILITY.json`** | **Q5a 零 CH 预检：8 分子中 5 个只有单一构象极小** | **计算** |
| `build_ea_r1b_package.py` | EA\|LiM_2plus R1b 诊断包构建器 | 生成 |
| `build_ea_anfreq_package.py` | EA\|LiM_2plus AnFreq 包构建器 | 生成 |
| `build_q5a_packages.py` | Q5a 构象补充包构建器（排列穷举判据） | 生成 |
| **`DELIVERY_MANIFEST.csv`** | **对照 objective 原文的 13 项交付完成清单（11 DELIVERED / 1 NOTHING_TO_EXECUTE / 1 DELIVERED_WITH_SCOPE）** | **结项** |
| **`GAPS_AND_DISPOSITION_V2.csv`** | **完整缺口表（48 行）：D6/E1/F20/G21；G=位置已 accepted 但只有单一构象** | **缺口** |
| **`SOURCE_REGISTRY_CHECK.csv`** | **CLOSURE.json 的 24 个来源 SHA256 逐个复核（24/24 相符；路径基准是工作区根）** | **验收** |
| **`CROSSDOC_CONSISTENCY.csv`** | **跨文档一致性（14 量 × 6 文档，含负对照）；本轮据此修正 3 处陈旧条数** | **验收** |
| **`WEEK31_CROSSCHECK.csv`** | **本件与 week31/WP4 的逐项对照（7 项，0 冲突）+ 两处防误合并** | **验收** |
| **`GEOMETRY_PROVENANCE_V3_AUTHORITATIVE.csv`** | **权威几何来源审计（v3，采用）：60/60 腿的几何都是 wB97X-D4/SMD 生产级 Opt 驻点，60/60 SHA 与 AnFreq 清单相符** | **D（Critical）** |
| `GEOMETRY_PROVENANCE_V2_LOG_ANCHORED.csv` | 几何来源审计 v2（**已作废**）：候选池不全，产生 25 条假 UNVERIFIED 与 7 条假 NOT_PROD | 存档 |
| **`QUANTITY_CHARACTER_FROM_RAW_LOGS.csv`** | **量纲判定：12/12 主集分子的 d1 与 d2 都是绝热的（日志距离谱偏差 0.081–1.590 Å）** | **D（Critical）** |
| **`WP4_IDENTIFIABILITY_INTEGRATION.csv`** | **18 个比较 × 7 个 z 的不可分辨比例；氧化 vs 还原在 z=1 的上侧未分辨比 0.157 vs 0.621** | **E** |
| `DECISION_CLASSES_CERTAIN.csv` | 8 个 `certain` 决策的完整清单（AN/SN/DME） | E |
| 各 CSV 的伴生汇总件 | 与该 CSV 同名的 _summary.json，含 schema、判据与反例边界（不单列） | — |
| **`DECISION_CLASSES_18MOL.json`** | **逐分子决策分级：588 标签中仅 8 个 certain；唯一可辩护的氧化分子是 AN、SN，正是生产排序前两名（只支持 top-2）** | **E（决策）** |
| **`WP4_IDENTIFIABILITY_INTEGRATION.json`** | **代数陷阱（z>1/√2 时 robust-inversion=0 是必然）+ 本件哪些数字可承重的自我分类（5 条精确符号事实 / 25 组阈值约定）** | **验收** |
| **`REDUCTION_AXIS_C0_C1.csv`** | **还原轴：Li 配位把 EA 排序几乎倒转（33/45 反转，tau_b = -0.467），SN 与 DOL 互换首尾；机制是 EA 跨度被压缩 2.8 倍** | **D（Critical）** |
| **`PILOT_VS_PRODUCTION_IP.csv`** | **几何来源 vs 泛函敏感性对比：仅换几何源（xTB→生产 SMD），竖直 IP 变 −0.03~−1.22 eV（至 28 kcal/mol），是泛函效应 0.273 eV 的 4.5 倍** | **F** |
| **`LOWER_LEVEL_18MOL_RANKING.csv`** | **r2SCAN-3c 层级的 18 分子(含 TEGDME)排名 + 与生产协议的 tau/top-3 对比** | **E** |
| **`REGRET_BY_PROTOCOL.csv`** | **选择稳定性: top-k 集合在层轴与方法轴上的 regret / 集合损失 / Jaccard（144 行）** | **E** |
| **`PAIR_D1_VS_D2_BY_LAYER.csv`** | **d1 vs d2 次序矛盾的分层表(每行带 layer)：L0 8/45、L1 7/45、L2 5/45** | **E** |
| **`TWO_AXIS_STRATIFICATION.json`** | **量纲 × 协议 两轴分层的类内排序；跨集绝热类 8 分子** | **E** |
| **`ENSEMBLE_RISK_AND_LAYER_SENSITIVITY.json`** | **逐态单结构→系综偏移分布（M 0.785 / M_plus 1.062 / LiM_plus 8.063 / LiM_2plus 3.311）+ 主集侧 L1↔L2 换层检验（位次变化 0）** | **F** |
| `CLAIM_LEDGER.csv` | 结论台账（条数以文件为准）：STRICT / CONDITIONAL / NOT_CLAIMABLE / CRITICAL_FINDING / METHOD_CORRECTION … | I |
| `AUTHORIZATION_AND_MINIMAL_REQUEST.md` | 授权台账（逐载体）+ P0 最小批次 + 六项是/否问题 | — |
| `RECOVERY_RECORD.md` | 交接用恢复记录（下一步、前置条件、禁止重复动作） | — |

## 生成脚本（可复跑）

```bash
cd "E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code"
for s in build_closure build_matrix72_v2 build_method_axis build_pair_resolution build_gaps build_evidence_index build_raw_jobout_index build_geometry_provenance build_geometry_provenance_v2 build_geometry_provenance_v3 build_geometry_stratified build_geometry_stratified_v2 build_cost_ledger build_clean_crossset build_ensemble_risk build_d1_character build_d2_character build_two_axis build_quantity_character_raw build_pair_d1_vs_d2_by_layer build_regret build_compliance_check build_lower_level_18 build_unused_products build_reduction_axis build_wp4_integration build_decision_classes build_week31_crosscheck build_crossdoc_consistency build_threshold_reconciliation build_inventory_check build_source_registry_check build_gaps_v2 build_q5a_scope_map build_delivery_manifest; do
  PYTHONIOENCODING=utf-8 ./.venv/Scripts/python.exe -B work/evidence18_strict_closure_20261116_codex/$s.py
done
```

`build_closure.py` 会重写 `CLOSURE.json` 与三个 CSV；其余脚本只读已有产物 + 源 CSV。
全部脚本对每个输入计算 SHA256 并写进 `source_registry`，**没有网络、没有 HPC、没有 ORCA**。

## 自带校验器（全部含负对照或独立重算）

`verify_final_conclusions.py`（终结论证数值可追溯）、`build_compliance_check.py`（22 项禁令/口径验收）、`build_crossdoc_consistency.py`（跨文档一致）、`build_threshold_reconciliation.py`（阈值计数对账）、`build_inventory_check.py`（本清单与实际文件一致）、`one_command_check.py`（3 事一行自查）。

## 交叉核对（不是独立复核）

本件六个核心量（`Eox_adiabatic` / `Gox_single` / `li_ip_g` / `coordination_shift_g` /
`thermal_step_free` / `thermal_step_li`）与**另一个会话独立产出**的
`outputs/physics_completion/closure/four_molecule_labels.csv` 在 4 个分子上
**16/16 吻合到 ≤5.1e−07 eV**。详见主报告 §2.8。
⚠ 这**不能替代**"非作者审阅本件"：它只覆盖 4 个分子 6 个量，
不覆盖分层判据、成对统计、缺口分类与成本台账。

## 独立复核

- `work/closure_independent_review_20261117_codex/` — 本目录结论的非作者复核。
  **已落地 `REVIEW.json`（13 项检查 / 12 PASS / 1 FAIL）**，FAIL 为 `05_pairwise`，
  归因：该检查把 `d1_vs_d2` 当作 L1 层，而本件行定义在 L2 层——两者都是真值（L1 7/45、L2 5/45）。
  本件据此把 §2.5 改为三层并列（并承认初稿只报一层不够严格）。**该会话尚未署出 `REVIEW.md`。**
  其脚本由本会话执行，输出存档于 `REVIEW_SCRIPT_EXECUTION_LOG.txt`，脚本 SHA 见 `REVIEW_SCRIPT.sha256`。
- `work/tegdme_v7_review_lead_nonauthor_20261117/REVIEW7_LEAD_NONAUTHOR.md` —
  TEGDME 探针 v7 的**非作者定向复核，已完成**（复核者 = Lead 会话；该包作者是另一个会话）。
  结论：**不可提交**（16/16 冻结字节相符，但 `G8a` 的"已改真执行"声明与代码不符，Important）。

在 `closure_independent_review` 署出 `REVIEW.md` 之前，本目录的 §2/§3 状态是
「作者已复算 + 非作者脚本已交叉验证 + 非作者判定待签」。
`CLOSURE.json` 里的 Decimal 复算只是作者自查，**不是**独立复核。
