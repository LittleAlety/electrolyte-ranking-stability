# A02 — 26 条科学主张修正审查（叙述层）

**角色：** A02 科学主张修正执行者
**仓库：** `E:\Claude Code\电解液溶剂-HB\电解液溶剂HB-Code`
**分支 / HEAD：** `codex/coverage-v4-freeze-20261107` / `93a09e9ab3f941599f5babeb4d6ffbb57d381110`
**解释器：** `.venv/Scripts/python.exe`
**生成：** 2026-11-24
**性质：** 只读审计 + 本地工程。**未提交 HPC、未运行 ORCA/xTB、未修改任何冻结阈值、正式生产表或历史审计文件、未删除任何证据、未把 limited/provisional 升级为 accepted。**

> 本文件的每一条判断都指向一份可复查的产物（A00-v2 / A13 / R1–R4 / 本次新增的两个脚本）。
> 凡与上游不一致处，保留原表述 + 推翻理由，不静默改写。

---

## 0. 一句话结论

26 条原有主张的裁决分布是 **CONFIRMED 5 / CORRECTED 14 / WITHDRAWN 4 / HOLD 3 / BLOCKED 0**。
其中 **17 条直接影响论文结论**，**19 条可零计算闭合**（且 26 条全部 `recompute_required = no`）；
需要人工动作的共 **6 条**：科学卡点 C04、C17，裁决卡点 C21，措辞裁决 C09、C10，发布动作 C18。
**没有任何一条主张被"保留成功结论"式处理**：4 条被撤回、14 条被改写，且每条都保留了原表述与推翻理由（见 `old_vs_new_conclusions.md`）。

---

## 1. 主张编号的三处冲突（先读这一节，否则会答错题）

A00-v2 与 A00-v1.3 使用了**同一套 `C01…C26` 编号却指不同的对象**。这是本次对账最容易出错的地方，必须先钉住：

| 编号 | A00-v1.3（本文件处理的 26 条） | A00-v2（2026-11-24 的 7 条） | 是否同一件事 |
|---|---|---|---|
| **C04** | 「DMC\|M_plus 与 DMC\|LiM_2plus 是数值验收问题」 | 「EC\|LiM_2plus 保留 HOLD/limited」 | **否** |
| **C17** | 「60 主腿共享一套几何协议，故 7 分子洁净子集是分析基础」 | 「TMP\|LiM_plus 的 `li_o_ang=1.769` 需 7 点核验」 | **否** |
| **C26** | 幻影删除（53 幻影 + 1 个 R100） | 幻影删除 | **是** |

**后果：** owner 的 **OD-4（EC\|LiM_2plus）** 与 **OD-5（TMP\|LiM_plus）** 只裁 A00-v2 的那两条，**不能**套用到本文件的 C04 / C17。
本文件的 C04 / C17 至今**没有任何 owner 裁决**，因此它们的 HOLD 是"真的没裁"，而不是"裁了没执行"。
`claim_matrix.csv` 的 `a00_v2_same_id` 与 `owner_ruling_ref` 两列逐行记录了这一区分。

---

## 2. 逐条裁决与理由

判定口径（写入 `claim_matrix.csv` 的 `verdict_type`，只允许五值）：

- **CONFIRMED** — 原表述就其字面意义仍然成立（可附新增限定，但不需要改写句子）。
- **CORRECTED** — 原表述在数值/口径/范围上错了，且已有一个有证据支持的替代表述。
- **WITHDRAWN** — 原表述无法修补成同类句子（被证伪，或其核心推论是错的），只能撤回。
- **HOLD** — 证据不足或等待人工裁决，本轮不下结论。
- **BLOCKED** — 完全无法推进。

### C01 — 48 主态通过主态验收 48/48 → **CORRECTED**

执行轴与数值轴都成立（60/60 腿运行、48/48 主态、60/60 频率独立重解无虚频），但"**验收**"这个词失去了依据：
验收门 `emit_wp2.py:284-289` 判的是 `opt_converged=="true"`，而该字段在 `import_hpc_numfreq.py:232` 被**硬编码**为 `true`，
60/62 行归档清单里 `opt_converged` 本来是空串。OD-2 已裁定 60 行改为 `NOT_VERIFIED / OPT_SECTION_MISSING`（既不判收敛也不判失败）。
⇒ 保留"48/48 执行 + 48/48 数值可追溯"，删除"科学验收"。

### C02 — 严格系综 44 accepted / 4 limited → **CORRECTED**

本次从冻结表 48 行逐行重算得 **45 / 2 / 1**（`stale_number_scan.py` 的 `authority` 输出），三个非 accepted 位置是
`C01|M_plus`、`C01|LiM_2plus`、`C04|LiM_2plus`；与 `plan_compliance.md:21`、`strict_recovery_v1_report.md`（`--check OK`）三源一致。
但**修正的传播没有完成**：6 份下游文档仍写 34/14/0、44/4 或 45/3（见 `stale_number_reconciliation.csv` D1、D3、D5–D12）。

### C03 — 四个 limited 态 → **CORRECTED**

改为 2 limited（DMC 两态）+ 1 provisional（EC）+ 1 released（DOL）。
新增限定：`C09|LiM_2plus` 的 Li–O = **2.415 Å**（次近 4.566 Å）——在项目的 `li_contact_a=3.0` 规则内算成键，
在 1.20×共价半径（Li–O 2.33 Å）判据下会裂成两片段，**A3 分类对阈值敏感**（R1-P63）。

### C04 — DMC 两态是"数值验收问题" → **HOLD**（真科学卡点）

三种互斥说法并存：① 冻结表 `sampling_limited + rescue_budget_exhausted`；② FINAL_VERDICT `E_single_screened_QC_failed`
+ 几何重复证据（RMSD 0.035–0.048 / 0.043–0.077 Å）；③ 记录在案的失败其实是 VeryTightOpt 收敛判据（ΔE 4.344e-7 > 2e-7）
+ `max_cycles_exhausted` + 候选 QC。①和②回答的是两个不同问题（"再给预算" vs "这条路走不通"），决定下一次动作。
**没有任何 owner 裁决**（OD-4 不是给这一条的）。R4 把这条与 C17 并列为七条 HOLD 里**仅有的两个真科学卡点**。

### C05 — A04 须走 DMC 几何五阈值清单 → **CORRECTED**

记录的失败是**收敛 QC**（VeryTightOpt 阈值）+ **候选构象 QC**，不是几何五阈值违规（R3-C09/C31 独立复核）。
另叠加 A00-v2 的 PD-04：恢复腿按 3.13e-7 判死，生产腿 58/58 用 TightOpt 却标 `PROTOCOL_CLEAN`——**同一阈值两套执行**。
三个判据（收敛 QC / 几何五阈值 / 系综缺失）从此并列，不再合并。

### C06 — DOL\|LiM_2plus 是待救援的 limited 态 → **CONFIRMED**

`C09|LiM_2plus` 已 accepted；历史 `n_limited=1` 保留而非清零；缺口记作"试过、没产出可分辨成员"（recovery 4369383
重复 RMSD 0.1683 Å）。新增限定同 C03（2.415 Å 长接触）。

### C07 — 扩展 24 态一个都没跑 → **CORRECTED**

`A1_execution = COMPLETED 72/72`（矩阵 sha `94760956…`，自 2026-11-22 未被改动）。R1 从 24/24 `job.out` 独立重建
电荷/多重度/NEL/分子式/连接性，全部一致；指针修正后 24/24 有可解析频率块。**缺的是系综轴，不是执行轴。**

### C08 — 扩展执行 20 完成 / 4 未开始 → **CORRECTED**

真正的冲突是**代际**：`EVIDENCE_MATRIX_18x4_summary.json`（11-17 20:51）比 CSV（11-22 17:10）早五天且从未重生成，
而且它**自称 schema v3 却仍带 v2 的 axis_tally**。CSV + `FINAL_VERDICT#evidence_matrix_after_tegdme` 双源一致 = 24/24。
⇒ 纯账务，可离线闭合（从 CSV 重生成 summary），不需裁决。

### C09 — ROBUST_INVERSION = 0（双源 σ）意味着排序稳定 → **WITHDRAWN**

这是定义性零，不是观测值。σ_ij ≡ |d0−d1|/√2 由被比较的两个模型自身给出，于是
`z* = 1/√2 = 0.7071 < z_primary = 1.0 < 1.96` ⇒ ROBUST_INVERSION **在代数上不可能**（8 个 block 逐对复算，最大偏差 8.88e-16 eV；
z=1.0 下双方解析 504 对中 discordant = 0）。仓库唯一的冻结 pair 表给的是 **2**——那是**另一套约定**：66 对共用一个全局常数
σ = 0.206521142 eV 的绝对阈值符号检验，也不是显著性结论。而 plan v1.2 要求的"两来源 σ"（方法源 + 构象源）工件**全库不存在**。
⇒ "0 ⇒ 排序稳定"这一读法无法修补，只能撤回；**0 与 2 都不许引作显著性**。
**仍未闭合的一点：** 4 处正式产物仍把 0 当观测值列（含本周期 week40 WP3），缺 T6a 注记（见 D23–D26）。

### C10 — 主集 Top-3 = {AN, DMC, EC} 是稳定决策 → **WITHDRAWN**

A13 早已判 `2.906` 与 `3.851` 为 `INCOMPARABLE_OPERANDS`（cohort 12 vs 8、pair EC–PC vs EC–DME、层 L2 系综自由能 vs
单构型绝热单点、算子单间距 vs 28 对最大值）。R4 独立复现并**加严两点**：

1. `3.851` 所属那一对的间距是 **37.916**，比值仅 0.102；28 对可测对上 **0/28 翻转**、最大比值 **0.487**——即"最大值 3.851"
   根本不构成对任何单个间距的威胁。
2. **PC (C05) 从未进入 8 分子方法审计 cohort（METHOD_AXIS 的 28 行里没有 EC–PC）** ⇒ 第三席自身的泛函轴位移
   **不可估计**，既不能证伪也不能证实。

而 A13 要求的改写**从未落地**：`FINAL_VERDICT.json:115` 与 `:230` 仍以 `2.906 < 3.851` 为**唯一理由**。
⇒ 原来的"稳定决策"撤回；替代表述为 **`TOP2_STABLE` + `THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS`**（见 `t1_headline_correction.md`）。

### C11 — 跨集 Top-3 = {SN, AN, FEC}，间距 13.153 → **CONFIRMED**（附限定）

13.153 复现。限定：FINAL_VERDICT 的鲁棒性句混了两类算子——`1.062`（逐分子 M_plus 系综偏移）与 `2.051`（逐分子基组替换）
是**分子级**，`3.851/5.971` 是**逐对**；分子级上界去"上界"一个 pair 间距最多会低估 2×。
且"applicable to those molecules"对 5 个扩展分子无测量可适用（`METHOD_AXIS.cohort_note = extension six = NOT_AVAILABLE`）。
结论方向仍成立（13.153 远大于 3.851），故不改结论，只改措辞。

### C12 — LiM2+ 的第二次氧化是锂氧化 → **CORRECTED**

本次**独立复算**（不是引用 FINAL_VERDICT）：`outputs/physics_completion/state_identity/state_identity_qc.csv` 里
LiM_2plus **12/12** `redox_localization_class = solvent_centered`，`max spin_share_li = 0.001083`；
LiM_plus **12/12** `Li_centered`，`charge_share_li ∈ [0.921884, 0.966601]`——与 FINAL_VERDICT 的 0.922–0.967 一致。
这一条特别重要：它的原始引用 pin 已失效，但**替代锚点是完整的一手产物**，所以改写站得住。

### C13 — 存在 18 分子严格排序 → **WITHDRAWN**

27/72 无 accepted 系综（主集 3 + 扩展 24）；`MA|LiM_2plus` 目标物种在收敛端点丢失（Li 3.956 Å）；TEGDME 单构象；
扩展 0/24 confirmed accepted（OD-7）。没有任何单层覆盖 18 分子。⇒ 改为两条分开的封闭主张（T1 层 / T2 跨集层）。

### C14 — 热修正不改变任何可分辨的逐对方向 → **CONFIRMED**

66 对；L0→L1 恰 1 次符号翻转（DMC-EC，0.19 kcal/mol），被裁为 **UNRESOLVED 而非翻转**；严格恢复报告保留全部失败腿
（未放宽阈值）。本轮未出现推翻证据。

### C15 — Li 配位抬高氧化自由能差 → **CORRECTED**（数值不变，限定改为强制）

10/10 为正、效应 `+9.1174 … +26.1058 kcal/mol`、L0/L1/L2 符号一致（R4 从 `COORDINATION_EFFECT.csv` 独立复算）。
**新增强制限定（已知问题 #7）：**

- **来源簇数 = 1**（同一泛函、同一基组、同一溶剂模型、同一代码、同一几何协议）⇒ **source-clustered SE = NOT_ESTIMABLE**（分母 = 1）。
- 分子 bootstrap 区间 `[11.7682, 18.8198]`（B=2e4，SE=1.8023）只描述**分子轴**，**不得**当来源独立性。
- 层轴离散更大：`max |L0−L2| = 6.0062 kcal/mol`（DME，中位 1.8442）是分子 bootstrap SE 的 **3.3 倍** ⇒ 用分子区间报精度会低估总不确定度。

### C16 — 两套集合的构象搜索深度足够 → **CORRECTED**

"足够"被推翻：48 主集位置只有 80 unique / 98 evaluated（18 QC 失败），约 2 候选/位置、最大 3，**24/48 只有 1 个成员**；
扩展每态 1 个起点、M 与 M_plus 共用几何 ⇒ 四个实测位移是**下界**。
三处审计加严：`n_registered` 不含 primary，**3 个 `n_registered=0` 的位置仍标 accepted/complete**（R3-C26）；
扩展标签表把 3 行 `sampling_limited` 标成 `accepted`，违反冻结的 `acceptance_decision`（R3-C29）；OD-7 判扩展 0/24 confirmed。

### C17 — 60 主腿共享一套几何协议，故 7 分子洁净子集是分析基础 → **HOLD**

前提被**证伪**：58/58 几何生产者日志是 `TightOpt`，且 58/58 至少违反 1 项冻结 VeryTightOpt 阈值（ΔE 53/58、RMSg 49/58、
MAXg 37/58、RMSd 53/58、MAXd 55/58）；46/48 主集位置来自 TightOpt、仅 `C08|M`/`C09|M` 为 VeryTightOpt（来自 `M_tzvpd` 救援），
但 48/48 都标 `a4 = PROTOCOL_CLEAN`。另外"7 分子洁净子集"的 4.8367（PC–TMP）与 12 分子的 2.906（EC–PC）**cohort 与席位都不同**。
⇒ 前提错了，但**替代口径（12 / 7 / 8 哪个是主分析层）是 PI 决定**，故 HOLD 而非 CORRECTED。

### C18 — 18×4 closure 证据集不在可审计仓库内 → **CONFIRMED**

仍然成立，且本次**重新量化**：`.gitignore:76 work/*` 覆盖 59 条路径；13 条父根路径不在任何 git 仓库；`git ls-files` 命中 **0/72**。
**新增实测：** A00-v2 的 OD-9 交付物 `evidence/source_snapshots/snapshot_20261124/`（72 raw / 47 MB / `SHA256SUMS_source.txt`）
确实在磁盘上，但 `git ls-files evidence/` = **0**、`git status` 仍是 `?? evidence/`
⇒ **OD-9 目前交付的是"磁盘快照"，不是"入库"**。这一条必须原样上报，不能因为 A00-v2 §8 的标题写着"源文件入库"就放过。

### C19 — 557.185 core-hours 是项目计算总量 → **CORRECTED**

557.185 CH 是 **60 腿主表小计**。三条腿（EA\|M、EA\|M_plus、MA\|M_plus）工时未知，**永远不能读成零**。
R3-C19 补一层：2 行 `incomplete` 是**设计使然**——`cost_scope` 原文写着 *do not substitute zero or HPC runtime*，
所以"HPC 段已知（17.211738 / 17.452770）、总计刻意留空"，不是"没回填"。
R3-C22：`6.03` 是**均值之比**，逐腿是 **4.75×–7.61×**，预算只能用逐腿区间。R3-C21：TEGDME 431.08111 CH 精确，
但其四腿全是 AnFreq-only（无 Opt）⇒ 是生产腿的**下界**。

### C20 — 六个扩展分子与五个 broad-pool 候选构成扩展 cohort → **CORRECTED**

扩展池 11 行 = 6 `core_remaining` + 5 `broad_pool`；只有 6 个 core_remaining 在 18 分子核心集内。
新增限定（R1-G11）：两个 cohort 是"**分开登记**"而非"**独立来源**"——扩展池 SMILES 与 `core_set.csv` 逐字相同。

### C21 — 18 个母体分子有中性 InChIKey → **HOLD**

本次复核：`grep -rli inchikey data/` = **0 命中**；registry 记 `not_available_in_source` 并回退 canonical SMILES。
H1-01 交接无法构建。闭合方式是**离线**的（RDKit/OpenBabel 即可），或正式把 H1-01 降级为 SMILES-identity——需一句裁决。

### C22 — 72 个位置都登记了电荷/多重度 → **CORRECTED**

**52/72 有源记录，20/72 为空**（FEC/VC/EA/MA/SN × 4）。但那 20 个的事实不缺：R1 从 20/20 `job.out` 重建 q/m/NEL/分子式，
**全部与期望一致**；只是归档缺。R3-C18 进一步指出注册表里这 20 行的 `basis` 与 q/m 是**推断值**，不是来源记录值。
⇒ 改写为"事实可重建、归档待补"，A07 承接入册；冻结矩阵不得回填。

### C23 — 计算得到的氧化还原排序已被实验验证 → **WITHDRAWN**

Gate 1 **NOT_CLOSABLE**（OD-8）：锚点审计 87 行，`tier_1 = 0`、`tier_2 = 14`、`tier_3 = 73`，并带永久 transcription 限制；
门槛要求 ≥7 条同源可比实验序列，不放宽、不用内部计算替代、不拼接不同来源。
⇒ "验证"二字必须删除，改写为"**在已计算条件下的决策质量**"。

### C24 — 60 条运行腿映射到 48 个 canonical 位置 → **CONFIRMED**

12 × 5 = 60；`M` 与 `M_tzvpd` 折叠为同一中性位置 ⇒ 48。A00-02 PASS。附两处限定：12 条 def2-TZVP 的 `M` 行违反冻结的
`basis_by_state` 且与生产行在账本里不可区分；位置键在产物间不统一（`A5_EVIDENCE` 用 `C0x|M_tzvpd`，标签表用 `mol_id+state`），
机械 join 会失败。

### C25 — 72 键注册表可从账本机械生成 → **CORRECTED**

假的：账本每分子 5 个状态标签、扩展池 6 个角色给 11 行，机械构建得 **84 或 60，永不为 72**。注册表必须以
`EVIDENCE_MATRIX_18x4.csv` 为位置权威、以账本为腿溯源。已按此实现，A00-01 PASS（72 唯一键）。

### C26 — commit 06fca61 归档的 coverage-v4 证据存在于工作树 → **CORRECTED**（CLOSED, append-only）

`git status --porcelain` 删除数 = **0**；53 个 coverage 文件全部在盘且是 `H` 标志（`.gitattributes` 引起的幻影删除，HEAD 已清理）；
第 54 个 `scripts/wp_production/wp1_audit_src.txt` 是 `93a09e9` 里的 **R100 重命名**到 `scripts/production/ingest/wp1_audit_src.txt`
（100% 相似 ⇒ 逐字节相同），文件在盘上。⇒ 原表述"54 个删除、磁盘上没字节"对 53/54 为假；**零字节丢失**，按 OD-6 关闭。
**关闭不等于所有源文件都入库**——见 C18。

---

## 3. 为什么 BLOCKED = 0（这一节是解释，不是辩解）

26 条里没有一条落到 `BLOCKED`，因为每一条都还能从存活证据拿到一个裁决——即使是被推翻。
真正的"阻塞"出现在**子项层**，已在 `claim_matrix.csv` 的 `evidence_anchor_status` 列与 `unresolved_claims.csv` 里逐项登记：

| 子项 | 阻塞形态 | 处置 |
|---|---|---|
| C10/C11/C12/C14/C15/C16 的原始引用 | `FINAL_VERDICT.json`（`56e42784`）、`CLAIM_LEDGER.csv`、`work/README.md`（`795d9422`）在 2026-11-24 07:42 被重写，旧字节在仓库与 git 历史中都不存在 | 按 R2 的口径处理为"**引用锚点失效**"，**不得**按"主张被推翻"处理；C12/C11/C15/C14 已找到替代一手锚点，C16 的 README 锚点已丢失 |
| C10 的第三席 | EC–PC 泛函轴位移 | **NOT_ESTIMABLE**；补齐 PC 进方法审计 = 新量化计算 = **未授权** |
| C15 的来源聚类 | 来源数 = 1 | **NOT_ESTIMABLE**，永久限定，不得用分子 bootstrap 顶替 |
| C18 的 OD-9 | 72 证据已落盘 47 MB，git 跟踪 0 个 | 需要一次授权提交（A02 无权 commit） |
| C21 的 InChIKey | `data/` 下 0 命中 | 离线可生成，等一句裁决 |

**如果未来某条主张既失去锚点、又找不到替代一手证据、又不允许补算，它就会是第一条 BLOCKED。** 目前没有这样的主张。

---

## 4. 已知问题的核对结果（逐条给结论）

| # | 已知问题 | 实测 | 结论 |
|---|---|---|---|
| 1 | `FINAL_VERDICT.json` 的 T1 头条仍用被判无效的 `2.906 < 3.851` | 确认，且不止一处：`FINAL_VERDICT.json:115,:230`、`CLOSURE_REPORT_20261117.md:727,1503,1505,1510,1757`、`work/…/README.md:17`、`FINAL_CONCLUSIONS_20261117.md:293,499`、`CLAIM_LEDGER.csv:9` = **11 处** | **改写已交付**：`t1_headline_correction.md`（append-only 取代件）。**不修改冻结的 verdict 文件**——见 §5 |
| 2 | `f_robust_inv=0` 是定义性零，4 处缺 T6a 注记（含 `outputs/week40/wp3_pair_evidence.json`） | 确认 4 处家族：`frozen_rung_ladder.csv:2-11`、`outputs/week40/wp3_pair_evidence.json`（10 个键）+ `wp3_summary.md:18-28`、`统一数据文档.md:408`、`FINAL_CONCLUSIONS.md:9,49,53`；另 `README.md:54` 有口语化注记但未说"代数必然" | 全部登记为 D23–D28，共 6 行 |
| 3 | `docs/physics_completion_final_report.md` L27/L31/L51 写 34/14/0 | 确认，三处原文：L27「accepted **34** / limited **14** / provisional **0**」、L31「前者 34/48」、L51 同 L27 | D10–D12 |
| 4 | `计划.md:5`（HEAD 新写入）写「45 accepted／3 limited」 | 确认——同一次提交一边把账本改成 45/2/1、一边在计划里写 45/3 | D5（另有 L60/L68/L235 = D6–D8） |
| 5 | `README.md:16` 写 `provisional 0·limited 3` | 确认：`accepted 45/48` 正确，两个分项互换 | D1（README 是生成物，唯一修法是重跑生成器） |
| 6 | `docs/PROJECT_GUIDE.md:33` 仍 44/0/4，且把已放行的 `DOL\|LiM_2plus` 列为未 accepted | 确认；四项里三项定性错误（DOL 已于 2026-10-28 `aafec18` 放行，EC 是 provisional 不是 limited） | D3–D4 |
| 7 | S2 分子 bootstrap 的来源簇数 = 1 ⇒ source-clustered SE = NOT_ESTIMABLE | 确认；补充：层轴离散（6.0062）是分子 bootstrap SE（1.8023）的 3.3 倍，因此分子区间**同时**低估总不确定度 | C15 已按强制限定改写；见 `unresolved_claims.csv` |

**额外查出的、不在原清单里的问题（4 条）**

1. **OD-9 未真正入库**：`evidence/` 是未跟踪目录，`git ls-files evidence/` = 0（C18）。
2. **A13 的 `STRICT_ENSEMBLE_COMPLETE.detail = "45/72 actual accepted"` 分母错误**（45 的分母是 48，见 D29）。
3. **A13 的 `verdict.confirmed[3] = "24/24 extension ensemble missing"` 与扩展标签表 4 行 accepted 冲突**，按 OD-7 应改为
   "0/24 confirmed + 4 claimed-but-unverified"（D30）；A00-v2 已裁，但 A13 未改。
4. **`C01` 的"48/48 科学验收"其实由硬编码常量驱动**（C01 的方法学基础），这一条此前未被任何审查列为独立主张缺陷。

---

## 5. 为什么这一轮不改文件（以及"必须改写"是怎么落实的）

owner 的指令里第 1 项写着"必须改写"。本轮的实际做法是**交付可执行的改写件，但不就地改冻结产物**，理由三条：

1. **`FINAL_VERDICT.json` 已经被重写一次**（2026-11-24 07:42，18 个文件），原始字节 `56e42784` 已不可恢复，并因此让
   6 条主张的 pin 失效。**再改一次会产生第三世代且无审计轨迹**，正好是 A00-v2 §8.1 与 R2 §7 R-D 明令禁止的形态。
2. **`README.md` 是生成物**（`build_github_readme.py --check` 现报 `MISMATCH`）。手改会破坏生成器幂等性，唯一允许的修法是
   **重跑生成器**——那是一次会改写受控文件的发布动作，不是审计动作。
3. **`计划.md` L5 是 HEAD 提交本身写入的**，它的修正涉及"这个提交到底要发什么"，属于 owner/提交层决定。

因此本轮的"改写"落实为：

| 对象 | 交付物 | 可执行性 |
|---|---|---|
| T1 头条裁决 | `t1_headline_correction.md` + `t1_headline_correction.json` | 逐字可粘贴；明确列出 12 个待判失效的行位置与被禁表述 |
| 6 处文档旧数字 | `stale_number_reconciliation.csv` 的 `proposed_text` 列 | 逐行 old→new 原文，含行号与 action_owner |
| `f_robust_inv` 的 4 处缺注记 | 同上 D23–D28 | 逐处给出要插入的注记文本 |

**本轮对 `a02_claim_reconciliation/` 之外的文件写入次数 = 0。**（可用 `git status` 与文件 mtime 复核。）

---

## 6. 两份新增的只读核验脚本

| 脚本 | 作用 | 输出 |
|---|---|---|
| `scripts/c17_seven_point_verify.py` | 执行 owner OD-5 要求的 C17 七点核验（xyz / 原子索引 / 几何 SHA / job id / 1.769 来源 / 1.988–1.996 来源 / 是否同一 motif） | `c17_seven_point_verification.json` |
| `scripts/stale_number_scan.py` | 从冻结表重算权威系综计数，再扫 14 份文档找同组数字的所有竞争代际与行号 | `stale_number_scan.json` |

```bash
cd 电解液溶剂HB-Code
.venv/Scripts/python.exe outputs/physics_completion_v2/a02_claim_reconciliation/scripts/c17_seven_point_verify.py
.venv/Scripts/python.exe outputs/physics_completion_v2/a02_claim_reconciliation/scripts/stale_number_scan.py
.venv/Scripts/python.exe outputs/physics_completion_v2/a02_claim_reconciliation/scripts/build_a02_tables.py
```

### 6.1 C17 七点核验的结论（owner OD-5 要求执行）

| # | 要求 | 实测 |
|---|---|---|
| 1 | 对应 XYZ 坐标文件 | `work/wp2prod/TMP/LiM_plus/anfreq_rescue/geom.xyz`，18 原子，注释行写 `job 3704628_3, VeryTightOpt` |
| 2 | Li 与两个 O 的原子索引 | Li = **18**（1-based）；两个最近 O = **5**（1.987573 Å）与 **7**（1.996320 Å）；次近是 P（2.728 Å）、O（3.645/3.847 Å） |
| 3 | 几何 SHA256 | `0fa42c38c8c761a8b4b84a51c84b2663a4b55bb1206f457f45cd33fd2724dc62`（1306 B） |
| 4 | 原始计算 job ID | **3704628_3**；且 `TMP_LiM_plus.log` 的末次几何与 `geom.xyz` **逐原子完全一致（max Δ = 0.000000 Å，元素序一致）** |
| 5 | 声明值 1.769 Å 的实际计算脚本 | 值不由任何"算 1.769"的脚本产生：`li_o_ang` 的生产代码是 `scripts/production/ingest/import_hpc_numfreq.py:246`，定义为 **min(Li–O/N)** 并截到 3 位小数；在 primary 几何上它会算出 **1.988**。`1.769` 是从 `superseded_numfreq/TMP_LiM_plus.pre_rescue.json` **整字段搬运**过来的（该 JSON `status=failed`、`imaginary_modes=2`、`li_o_ang="1.769"`），并在 `TMP_LiM_plus_opt.xyz` 上可精确复现为 **1.769170** |
| 6 | 1.988–1.996 Å 的来源结构 | primary/rescue 几何本身（原子 5 与 7，两个甲氧基 O），也就是 `TMP_LiM_plus.log` 实际计算的那个结构 |
| 7 | 是否同一配位 motif | **不同**。primary 是**双齿**（3.0 Å 内有 2 个 O + 1 个 P 接触）；被取代腿是**单齿**（3.0 Å 内只有 1 个 O = 4 号原子，即 P=O 氧）。**1.769 与 1.988/1.996 都是正确的测量值，只是属于两个不同的结构。** |

⇒ **C17 的性质判定：不是物种错误、不是测量错误、不是伪造，而是"值–结构"错配**：`g_single` 与 `geometry_start` 在 rescue 导入时
已更新为双齿结构，`li_o_ang` 没有跟着重算，`geometry_producer_input` 仍写着 `superseded_numfreq/…inp`。
按 OD-5，**只冻结这一条，不连带 TMP 另外三态**（`C17|M`、`C17|M_plus`、`C17|LiM_2plus` 的 `li_o_ang` 分别为空、空、1.834，无矛盾）。
C17 保持 **HOLD**：需要 owner 在"改 `li_o_ang` 为 1.988/1.996（双值并列）+ 改 `geometry_producer_input` + 把配位重述为双齿"
与"保留 1.769 并标注其为被取代腿"之间选一个。

---

## 7. 对四份独立审查的引用（不复制，只指路）

四份审查全文在 `outputs/physics_completion_v2/a00_v2/four_agent_review/`，本文件只引用它们的条目号：

| 审查 | 本文件用到的条目 | 用途 |
|---|---|---|
| [R1 化学与分子身份](outputs/physics_completion_v2/a00_v2/four_agent_review/review_R1.md) | §1.1 关键计数；§2.3 独立核验；R1-G05/G10/G11/G12/G18；R1-P63/P65/P66；IC-1（`C17\|LiM_plus`）、IC-3（`EA\|LiM_2plus` 指针）、IC-4（扩展系综两表冲突）、IC-5（20 处 q/m 归档缺失）、IC-6（`n_registered` 语义） | C01/C03/C06/C07/C12/C16/C17/C22/C24 |
| [R2 来源与证据](outputs/physics_completion_v2/a00_v2/four_agent_review/review_R2.md) | S-05/S-06/S-07（0/72 入库、manifest 覆盖 11/72）、S-09/S-10（扩展频率指针）、S-11–S-14（45/2/1 三源一致；HEAD 标签变更）、S-17（矩阵未再改）、**S-18（6 条 pin 失效）**、S-19（manifest 三处口径）、S-20（README 生成物）、S-21（PROJECT_GUIDE）、S-22（计划.md）、S-24（final_report 34/14/0）、S-27（C26 = 53 幻影 + 1 真删除）、§4 D1–D17、§7 R-A…R-E | C02/C13/C18/C26 与整张 `stale_number_reconciliation.csv` |
| [R3 计算与协议](outputs/physics_completion_v2/a00_v2/four_agent_review/review_R3.md) | R3-C02（12 条 TZVP 违反 basis_by_state）、**R3-C04（DEC\|M 用 xTB 几何）**、R3-C05/C06/C07（频率 60/60、3N 含 6 零模、cutoff 1 cm⁻¹）、**R3-C08（`opt_converged` 硬编码）**、R3-C09/C10（58/58 不达冻结阈值、46 vs 2 档位）、R3-C13/C14（频率缺口位置与指针）、R3-C18（20 处 q/m 为推断值）、R3-C19–C24（成本口径）、R3-C26（`n_registered` 语义）、R3-C27（位置键）、R3-C28/C29（扩展标签表两处违规）、R3-C31（未放宽阈值）、R3-C34（EC 的 2 条 pending） | C01/C04/C05/C16/C19/C22/C24 |
| [R4 统计与决策](outputs/physics_completion_v2/a00_v2/four_agent_review/review_R4.md) | R4-01/R4-02/R4-03（不可比操作数 + 判定未落地 + EC–PC 不可估计）、R4-04/R4-05/R4-06（定义性零、4 处缺 T6a、pair_evidence 的 2）、**R4-07/R4-08（来源簇 = 1、层轴主导）**、R4-09/R4-10（bootstrap 口径）、R4-11–R4-14（WP5 与平均 MAE）、R4-16（T2 算子混用）、R4-17（final_report 34/14/0）、§3 不可比清单 U1–U8、§4 七条 HOLD 的卡点归类 | C09/C10/C11/C13/C15/C16/C17 |

**不复制它们的内容**，因为它们是独立审查原件；A02 只做"主张层"的合并与裁决，冲突时以一手产物为准。

---

## 8. 本轮明确未做的事

- 未提交任何 HPC 作业；未运行任何 ORCA / xTB。
- 未修改 `production_ensemble_labels.csv`、`production_ledger.csv`、`production_qc.csv`、`EVIDENCE_MATRIX_18x4.csv`、
  `core18_v2_state_registry.csv`、`A13_refinement_verification.json`、`config/production_method_freeze_v1.json` 或任何阈值。
- 未修改 `FINAL_VERDICT.json` / `CLOSURE_REPORT` / `FINAL_CONCLUSIONS` / `CLAIM_LEDGER` / `work/README.md`（第二轮改写会销毁审计轨迹）。
- 未修改 `README.md` / `计划.md` / `docs/PROJECT_GUIDE.md` / `docs/physics_completion_final_report.md`（前者是生成物，其余属文档 owner 层）。
- 未删除、未移动、未 `git restore` 任何证据；未 `git add` / `commit` / `push`。
- 未把任何 `limited` / `provisional` 升级为 `accepted`；未把任何 HOLD/FAIL 改写成 PASS；未把 0/24 写成 24/24。
- 未对"不可估计"的量做插值、补数或扩大分母。
