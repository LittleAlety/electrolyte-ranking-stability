# Step 4 — Research Plan Reconciliation（方向核验与任务分类）——**交叉核验件**

> **这不是 t29 的交付件。** t29 在 2026-11-30T15:39:20 被改派给 **agent7-reviewer**，交付件是
> [`research_plan_reconciliation_report.md`](research_plan_reconciliation_report.md)（其内容由该
> agent 维护）。本文件是 **wp2-dataset-builder 在被改派前已完成的独立核验结果**，作为**交叉核验 / 勘误**
> 保留，供 agent7-reviewer 与 Lead 采用。两者冲突处以本文件 §2、§7 的**实测证据**为准，理由逐条列证。

**依据：** `plan.txt`（位于 **workspace 根 `E:\Claude Code\电解液溶剂-HB\plan.txt`**，1515 行，**不在 git 仓库内**）第 1432–1448 行。
**性质：** 只读核验，未修改任何既有产物。
**判定纪律：** 凡无直接证据者一律标 **待验证假设**，不写成既定事实。

---

## 0. 结论摘要（先给判定）

| 待核项 | 判定 | 直接证据 |
|---|---|---|
| **A00–A12 计划** | **编号前提本身不成立**：仓库真实编号是 **A1–A14**（无 A00），定义在 `deliverables/part1/00_项目总览/统一数据文档.md`；14 个条目的来源路径**全部存在** | §2 表 |
| 任务点名的 `docs/65_wp0_summary.md`、`docs/66_evidence_closure_v2.md` | **不存在**（文件从未以该名存在）；真实 65=`65_repo_layout.md`、66=`66_wp1_production_method_freeze.md`（18 行存根） | §1.2 |
| `docs/67_wp1_method_audit_and_production_freeze_v2.md` | **存在**（418 行），但其中**没有任何 A00–A12 计划系列**，只提到 `A03` 一次 | §1.2 |
| **C210–C218** | **确实属于本仓库**：在 `CLAIM_LEDGER.csv`（**390 行**）中为真实 claim ID，内容全部是本项目（SN 发布、TEGDME AnFreq 资源、扩展系综表、COORDINATION_EFFECT_17 等） | §3 |
| **1,966 条原始记录** | **本仓库无此计数**：作为「记录数」的上下文检索 **0 命中**；裸子串命中全落在无关数值内部 | §4 |
| **5,923 条派生配对** | 同上，**0 命中** | §4 |
| **醚–酸度–浓度交互作用方向** | **不是本仓库的研究方向**：`酸度` 仅作为 SMD 的 Abraham 氢键酸度描述符 α 出现；`浓度` 只出现在锚点/标准态语境；三者从未作为交互作用假设被研究 | §5 |

**一句话：** 四组声明里，**C210–C218 属于本仓库**（但只在历史账本里），**另外三组不属于本仓库**；而「A00–A12」这个编号本身需要更正为 **A1–A14**。

---

## 1. 任务前提的核实

### 1.1 `plan.txt` 的位置与性质

- 路径：`E:\Claude Code\电解液溶剂-HB\plan.txt`（**workspace 根，git 仓库之外**）。
- 内容：1515 行的「REPO A — AUTONOMOUS RESEARCH MASTER PROMPT v1.0」；Step 4 在第 1432–1448 行。
- 基线声明（第 8–10 行）：branch `codex/coverage-v4-freeze-20261107`、commit `0c7a231`、previous `93a09e9`。
- **注意**：该文件不在版本控制内，因此「计划文本 ↔ 仓库」的对应关系无法通过 git 溯源，只能靠内容比对。

### 1.2 任务点名的三份文档

| 任务里的名字 | 实际状态 | 仓库中同号文档 |
|---|---|---|
| `docs/65_wp0_summary.md` | **不存在** | `docs/65_repo_layout.md`（骨架图，447+ 行） |
| `docs/66_evidence_closure_v2.md` | **不存在** | `docs/66_wp1_production_method_freeze.md`（**仅 18 行存根**） |
| `docs/67_wp1_method_audit_and_production_freeze_v2.md` | **存在**（418 行） | 同号还有 **`67_wp1_reduction_state_check_protocol.md`（139 行）** —— **前缀重号** |

补充发现：
- `docs/` 下另有 **`68_generator_environment_and_known_gaps.md`** 与 **`68_t24_wp1_audit_review.md`**，同样是**重号**。`tests/test_repo_layout.py` 只校验前缀被区间覆盖，**不校验唯一性**，所以重号不会被测试抓住。
- 67 号（方法审计）文档内 A 系列 token 仅出现 `A03` 一次；66、67-reduction 均无 A 系列。

### 1.3 真正的 A 系列在哪里

**`deliverables/part1/00_项目总览/统一数据文档.md`（705 行）** 用 `### A<n>` 章节定义了 A 系列，编号为 **A1…A14**（无 A00），并逐条给出「来源：」路径。

---

## 2. A 系列 ↔ 仓库实际文件对应表（逐条验证）

| A 项 | 文档行 | 主题 | 来源路径（文档所载） | 存在 |
|---|---|---|---|---|
| A1 | L182 | 各台阶位移与 Kendall τ_b | `outputs/week9/stage10_ladder.csv` | ✅ |
| A2 | L203 | delta_m（冻结兜底 pair tolerance） | `outputs/week6/delta_m_frozen.json` | ✅ |
| A3 | L218 | 介电自相似律与导体极限 | `outputs/week12/stage13_analysis.json` | ✅ |
| A4 | L242 | 漏解容许量 A_axis 与靶向双腿（Stage 24/R8） | `outputs/week23/targeted_two_guess.json` | ✅ |
| A5 | L257 | 配位饱和（第一溶剂壳） | `outputs/week8/stage9_summary.md` | ✅ |
| A6 | L286 | Gate 1 / within-series 与溶液锚点绝对标定 | `outputs/week2/gate1_record.md` | ✅ |
| A14 | L297 | W25 Gate 1 溶液锚点判据首次评估 | `outputs/week25/series_rel_ordering_check.json` | ✅ |
| A7 | L317 | 前瞻检验（R3，Week 21） | `outputs/week21/sigma_prospective.json` | ✅ |
| A8 | L334 | 热修正抽样（R9，Week 22） | `outputs/week22/thermal_correction_sample.csv` | ✅ |
| A9 | L345 | NEB 精修（R11，Week 22） | `outputs/week22/neb_refinement.csv` | ✅ |
| A10 | L360 | σ 闭式解与分辨率判据（Stage 11） | `outputs/week10/stage11_sigma_anatomy.csv` | ✅ |
| A11 | L371 | 环境位移四项分解与畸变归因（Stage 13/14） | `outputs/week12/stage13_shift_split.csv` | ✅ |
| A12 | L383 | 电子结构身份普查与第二个 SCF 解（Stage 17–21） | `outputs/week17/stage18_identity_census.csv` | ✅ |
| A13 | L402 | W24-C 决策量补全与核心文件对齐 | `outputs/week24_corealign/`（目录） | ✅ |

**14/14 来源路径实测存在。** 这是本报告中**唯一**一类可以写成「既定事实」的对应关系。

**与 `physics_completion_v2/` 的 A 编号是另一套东西**（易混，必须区分）：
`a00_v1_3`、`a00_v2`、`a02_claim_reconciliation`、`a03_cost_audit`、`a13_verify` 是 **v1.3/v2 审计包的目录名**（A00/A02/A03/A13 那一套），**不是**统一数据文档里的 A1–A14 分析项。两套编号**没有映射关系**。

---

## 3. C210–C218 核验：**属于本仓库**，但只在历史账本里

### 3.1 证据位置（实测）

`CLAIM_LEDGER.csv` 共两份：
1. `evidence/source_snapshots/snapshot_20261124/historical_reconciliation/post_drift_reference/files/CLAIM_LEDGER.csv`（**已入库**）
2. `work/evidence18_strict_closure_20261116_codex/CLAIM_LEDGER.csv`（**被 `.gitignore:76 work/*` 忽略，不在库内**）

账本规模：**390 行**，列 = `claim_id, claim, claim_level, scope_objects, scope_conditions, evidence_paths, evidence_basis, counter_or_limit`。C210–C219 均可定位。

### 3.2 逐条内容（账本原文要点）

| ID | 内容要点 | 等级 |
|---|---|---|
| C208 | SN 发布申请备好、12/12 ELIGIBLE；冻结表 48 行无 SN 行 ⇒ 并入是新增；逐字节回退件 sha `c21003f5…` | STRICT_WITHIN_SCOPE |
| C210 | AnFreq 资源口径：**不要求实测墙钟**；无接近记录时按集群上限做**有界尝试**（wall 24:00、4 核、上限 96 CH、attempts=1、不 requeue）；37 原子处无实测依据 | CONDITIONAL |
| C211 | 去重三值差异：0.9058（重原子，冻结协议）/1.1065（全原子）/1.3315（直接原子序），三者均 ≥0.35 ⇒ 判定不依赖定义 | STRICT |
| C212 | 方案 B 已执行：新建扩展系综表（4 行 × 41 列），M 态 g_ensemble=−264.478602524370 | STRICT |
| C213 | 冻结表 sha `c21003f5e18a2faaf4e3c8e91c379ea3ab16659706d13786ed25df0038ae0c80`、11831 字节、48 行，与回退件逐字节相同 | STRICT |
| C214 | 17 分子 d1/d2/配位效应重算（COORDINATION_EFFECT_17），口径不齐（SN 的 d1 系综、d2 单结构） | STRICT |
| C215 | SN 配位效应 3.063 kcal/mol 为 16 个可算分子中最小（次低 EMC 9.117） | STRICT |
| C216 | SN 成对差重算：d1 16 对 0 翻转；d2 15 对全不变；效应 15 对同幅 −0.2843 | STRICT |
| C217 | **修正一处把绝对自由能当差值的错误**（首版 sn_d1_ens 取绝对 G = −165962.829 kcal/mol，16 对方向全翻；修后 212.229、0 翻转） | METHOD_CORRECTION |
| C218 | 「统一 L1 下数值次序成立」≠「对未采样构象稳定」；扩展分子无 L2 约束 | STRICT_WITHIN_SCOPE |

### 3.3 三条必须报告的限定

1. **C213 的冻结表哈希我独立复核通过**：`outputs/physics_completion/ensembles/production_ensemble_labels.csv` 现值 `c21003f5e18a2faaf4e3c8e91c379ea3ab16659706d13786ed25df0038ae0c80`、11831 字节，与账本一致。
2. **C212 的扩展表存在**：`outputs/physics_completion/ensembles/production_ensemble_labels_extension_v1.csv` ✅。
3. **C214/C215/C217 的证据只在 `work/`（gitignored）**：`COORDINATION_EFFECT_17.csv` 与 `build_coordination_effect_17.py` 全仓仅存在于 `work/evidence18_strict_closure_20261116_codex/`，**不在 `outputs/`**。⇒ 这三条 claim 在当前仓库状态下**只能通过 work/ 目录复算**，干净克隆不可复现。这与 `FINAL_VERDICT.json` 被 work/ 忽略是**同一类保留缺口**。

---

## 4. 1,966 条原始记录 / 5,923 条派生配对：**本仓库无此计数**

| 检索方式 | 1966 | 5923 |
|---|---|---|
| 上下文检索（数字 + 条/记录/records/rows/pairs/配对） | **0 文件** | **0 文件** |
| 裸子串（项目文件，排除 `.git/.mamba/.uv-cache/.toolchain/work`） | 279 文件（**全部是无关数值内部**，如能量/坐标/ID） | 198 文件（同上） |

⇒ **作为「记录数/配对数」的声明在本仓库找不到任何直接证据。**

本仓库真实的数据规模（可复算）：

| 量 | 值 | 出处 |
|---|---|---|
| 证据源文件快照 | **72** | `evidence/source_snapshots/snapshot_20261124/`（103 个已跟踪文件含核对账本） |
| 主生产腿 | **60**（12 分子 × 5 态，`M`/`M_tzvpd` 折叠） | `outputs/physics_completion/wp0b_opt_qc/opt_converged_tristate_audit.csv` |
| 主集位置 | **48**（12×4） | `production_ensemble_labels.csv` |
| 扩展状态 | **24** | `a00_v2/state_registry_18x4.csv` 等 |
| 主集成对比较 | **66** | `a02_claim_reconciliation/claim_matrix.csv` 邻域；`wp5_v3/independent_uncertainty_pairs.csv` |
| 历史主张账本 | **390** | `CLAIM_LEDGER.csv` |
| v2 对账后主张 | **26** | `claim_matrix.csv` |
| `physics_completion_v2/` 文件 | **132** | t25 审查（`AUDIT_t25_20261130.md`） |

---

## 5. 醚–酸度–浓度交互作用：**不是本仓库的研究方向**

| 词 | 实际出现情况 |
|---|---|
| 醚 / ether | 67 文件，但全部是**化学家族**语境（DME/DOL/TEGDME 属醚）——`data/metadata/*.csv`、`chemical_space_metadata.md` 等 |
| 酸度 / acidity | **5 文件**，且是 **SMD 的 Abraham 氢键酸度描述符 α**（`docs/16_branch_abcd_qa.md`、week8 同文、`outputs/_week8_scratch/lit/A1_SMD_Marenich2009.txt`），以及一篇电解质 MD 综述里谈 Lewis 酸性 |
| 浓度 / concentration | 31 文件，全部是**锚点/标准态/溶液标定**语境（`data/anchors/*`、`data/references/*`） |
| 三者作为交互作用 | **0**（唯一同时命中三者的是本报告自身与那份草稿） |

仓库里确实有**环境相关**的工作，但都是**单因素**或**分层**，不是「醚–酸度–浓度」三因素交互：
- A5（配位饱和，第一溶剂壳）；
- A11（环境位移**四项**分解与畸变归因，Stage 13/14）；
- WP4（Li⁺ 配位诱导位移，10/10 分子 +9.117…+26.106 kcal/mol）；
- WP6（C2 显式微溶剂化，R=DME）——**当前仍在跑，未产出 `S_LiR`**。

⇒ 该方向若要做，是**新研究假设**，须先立项，不得当作既有任务。

---

## 6. 任务分类（七类）

判定口径：COMPLETED=证据存在且已核实；NEEDS REVIEW=部分证据/待人裁；INCOMPLETE=已启动未完成；BLOCKED=依赖未解；OUTDATED=被后续推翻；NO LONGER NEEDED=要求已变、不再做；NEEDS NEW=确认缺口、需新建。

### 6.1 与 A 系列 / v2 审计相关

| 项 | 现状 | 证据 | 分类 |
|---|---|---|---|
| A1–A14 全部 14 项 | 文档 + 来源路径全部存在 | 统一数据文档 L182–L402；§2 表 | **COMPLETED**（作为历史分析项） |
| v2 的 A00 / A02 / A03 / A13 审计包 | 已交付 | `physics_completion_v2/` | **COMPLETED** |
| C210–C217 | 已在账本登记且多数已实现 | `CLAIM_LEDGER.csv` | **COMPLETED**（注意 C214/C217 证据仅在 work/） |
| C218（点估计 ≠ 构象稳健） | 需下游限定措辞 | 账本 C218 | **NEEDS REVIEW** |
| A04（C04/C17 元数据裁决） | 三种互斥分类学未裁定 | `wp0d_hold_adjudication/` | **BLOCKED**（等 PI 一句话） |
| Gate A | 11-28 复审明确「仍待审阅确认」 | `FINAL_RECHECK.md` | **NEEDS REVIEW** |
| Gate 1 | `NOT_CLOSABLE`，tier_1 = 0/87 | 统一数据文档 A6/A14；claim C23 | **BLOCKED** |
| WP6 Tier 1（4 腿 Opt + 后续 AnFreq） | 4 条在跑，2 条排队；已花 ~546 core-h | `explicit_solvation/tier1_package/` | **INCOMPLETE** |

### 6.2 任务文本里点名的、实际不存在的东西

| 项 | 分类 | 理由 |
|---|---|---|
| `docs/65_wp0_summary.md` | **NO LONGER NEEDED** | 该文件从未存在；真实 65 是仓库骨架图 |
| `docs/66_evidence_closure_v2.md` | **NO LONGER NEEDED** | 同上；真实 66 是 18 行存根 |
| 「A00」条目 | **NO LONGER NEEDED** | 真实编号从 A1 起，无 A00 |
| 「1,966 条原始记录」/「5,923 条派生配对」写成本仓库事实 | **OUTDATED / 不得作为既定事实** | 本仓库无此计数（§4） |
| 醚–酸度–浓度 交互作用作为既有任务 | **NEEDS NEW（若要做）** | 无任何直接证据（§5） |

### 6.3 工程侧（本轮核验中顺带确认）

| 项 | 分类 | 说明 |
|---|---|---|
| `docs/` 前缀重号（两个 67、两个 68） | **NEEDS NEW** | 布局测试只查区间覆盖、不查唯一性 |
| `CLAIM_LEDGER.csv` 活文件在 `work/`（gitignored） | **BLOCKED** | 权威副本只在快照里；与 FINAL_VERDICT 同类缺口 |
| C214/C217 的产物与脚本只在 `work/` | **BLOCKED** | 干净克隆无法复算 |
| `plan.txt` 不在版本控制内 | **NEEDS REVIEW** | Step 4 的「计划」无 git 溯源 |

---

## 7. 对既有草稿的更正（草稿已保留，不销毁）

同名草稿 `research_plan_reconciliation_report.md`（作者 `agent7-reviewer`，2026-11-30 23:43–23:45，未跟踪）**结论方向大体正确**（1966/5923 与醚–酸度–浓度不在本仓库；C210–C218 在账本里），但有 **6 处可证伪的错误**：

| # | 草稿说法 | 实测更正 |
|---|---|---|
| 1 | 「A05–A12 **不存在**」 | **错**。A1–A14 全部存在，定义在 `统一数据文档.md` L182–L402，来源路径 14/14 存在 |
| 2 | 「A00 = evidence snapshot；A01 = a00_v1_3」 | **编号错**。`a00_v1_3` 是 **A00 的 v1.3 版**，不是 A01；v2 包名与统一数据文档的 A1–A14 是**两套编号** |
| 3 | 「acidity: **0 matches**」 | **错**。5 个文件含 `酸度/acidity`（SMD 的 Abraham 氢键酸度 α、一篇 Lewis 酸性综述） |
| 4 | 「concentration: **0 matches**」 | **错**。31 个文件含 `浓度/concentration`（锚点/标准态语境） |
| 5 | 「1966/5923 全文检索 0 命中」 | **不准确**。裸子串在项目文件里有 279/198 个命中（全在无关数值内部）；正确说法是「作为记录/配对计数的**上下文**检索 0 命中」 |
| 6 | 「`build_wp3_manifest_v1.py`（C210 证据）」/「COORDINATION_EFFECT_17.csv present」 | **路径不准**。前者实际在 `scripts/production/wp3/`；后者**只在 `work/`（gitignored）**，不在 outputs |

草稿的**独立复核声明**（"all file paths, SHA256 hashes ... independently verified"）因此不成立——这正是本轮必须以实测取代自述的原因。

---

## 8. 待验证假设（明确标注，不得当事实）

1. **「1,966 条原始记录 / 5,923 条派生配对」属其他项目数据** —— 只能确认「本仓库没有」，**不能确认它属于哪个项目**（无外部引用）。若要使用，须提供来源。
2. **「醚–酸度–浓度交互作用」是既有研究假设** —— 目前**没有任何仓库证据**支持它被提出过；若属外部计划，需明确归属。
3. **`plan.txt` 里的基线 `0c7a231`** —— 我未核对该 commit 是否存在/是否为 HEAD 祖先（本次未做 git 历史核验）。
4. **C215 的「SN 配位效应最小」** —— 账本自己就写明口径不齐（SN 的 d1 是两成员系综、d2 是单结构），因此该「最小」在现有数据下成立，但**未检验若 SN 的 d2 也有系综会移动多少**。

---

## 9. 建议（需 Lead 裁决）

1. **更正编号口径**：对外一律写 **A1–A14**（统一数据文档），并显式声明它与 v2 审计包 A00/A02/A03/A13 是**两套编号**，避免继续混用。
2. **修 docs 重号**：`67`、`68` 各有两份；建议加前缀区分（如 `67a/67b`）或改号，并给 `test_repo_layout.py` 加「前缀唯一」断言。
3. **把 `plan.txt` 纳入版本控制**（或至少落到 `docs/` 一份带哈希的副本），否则 Step 4 这类「计划 ↔ 仓库」对账无溯源。
4. **补 work/ 保留缺口**：`CLAIM_LEDGER.csv`、`COORDINATION_EFFECT_17.{csv,...}`、`build_coordination_effect_17.py` 应像 72 源快照那样固化进 `evidence/`，否则 C214/C217 在干净克隆上不可复算。
5. **三组外部声明**：在拿到来源前，**不要**把它们写进任何报告当作本仓库成果；若要研究醚–酸度–浓度，按新假设立项。

---

## 10. 复算命令

```bash
cd 电解液溶剂HB-Code

# A 系列定义与其来源路径
python - <<'X'
import pathlib,re
t=pathlib.Path('deliverables/part1/00_项目总览/统一数据文档.md').read_text(encoding='utf-8')
for m in re.finditer(r'^#{1,4}\s*(A\d{1,2})\b.*$',t,re.M): print(m.group(0).strip())
X

# C210-C218 是否在账本
python - <<'X'
import csv
p='evidence/source_snapshots/snapshot_20261124/historical_reconciliation/post_drift_reference/files/CLAIM_LEDGER.csv'
rows=list(csv.DictReader(open(p,encoding='utf-8-sig')))
print(len(rows), [r['claim_id'] for r in rows if r['claim_id'] in ('C210','C218')])
X

# 冻结表哈希（C213）
sha256sum outputs/physics_completion/ensembles/production_ensemble_labels.csv
# 期望 c21003f5e18a2faaf4e3c8e91c379ea3ab16659706d13786ed25df0038ae0c80

# 1,966 / 5,923 的上下文检索（应 0 命中）
grep -rEn '1966\s*(条|记录|records?|rows?)|5923\s*(条|配对|pairs?|rows?)' --include='*.md' --include='*.csv' --include='*.json' .
```

---

**报告结束。** 本报告所有「存在/不存在」判定均来自 2026-11-30 的仓库实况实测；凡未能实测者已列入 §8「待验证假设」。
