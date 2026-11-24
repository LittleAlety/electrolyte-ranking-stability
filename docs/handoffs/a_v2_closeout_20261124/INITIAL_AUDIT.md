# INITIAL_AUDIT — A 仓库 v2 启动差异清单

**生成日期：** 2026-11-24
**执行者：** 本会话（总控 Agent）
**性质：** 只读审计（Task 1）+ 差异清单（Task 3）
**基准提交：** `93a09e9ab3f941599f5babeb4d6ffbb57d381110`

> 本文件所有数字均为本会话**重新读取机器账本**所得，未采信 Prompt 提供的快照。
> 凡与 Prompt 一致处，标注「已复核一致」；凡有出入处，单独列出。

---

## 1. Git 与工作树基准（已核实）

| 项 | 实测值 | 状态 |
|---|---|---|
| HEAD | `93a09e9ab3f941599f5babeb4d6ffbb57d381110` | 与 Prompt 基准一致 |
| 分支 | `codex/coverage-v4-freeze-20261107` | 一致 |
| 工作树 | 干净（仅 1 个未跟踪 `.py`） | — |
| 本地 vs 远端 | 两者同为 `93a09e9` | 完全同步 |

**未跟踪文件 `./.py`（25627 B）**：一次 shell 重定向把真实文件名吞掉后产生的误建文件，内容是一份 coverage review 的 Python 源码。**不是源码，不参与任何计算或验收**。已在 2026-11-24 的提交中排除。建议后续重命名为有意义的名字或删除——**待用户决定，本轮不动**。

**A00-v1.3 使用的是旧提交 `06fca61`**，与当前 `93a09e9` 之间相差 804 个文件（2026-11-24 提交）。因此 **A00-v1.3 不能作为当前提交的冻结证书**，必须新建 v2。这一点与 Prompt 一致。

---

## 2. 72 个 canonical positions — 五维状态（已核实）

来源：`outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json`

| 维度 | 值 | 说明 |
|---|---|---|
| A1 执行完成 | **72/72** | 全部有 COMPLETED 作业 |
| A2 数值验证 | **72/72** | 数值层通过 |
| A3 目标物种验证 | **71/72** | 唯一失败：`MA\|LiM_2plus` |
| A4 协议身份 | **72/72** | 协议一致 |
| A5 accepted 系综 | **45/72** | 见 §3 |

**五维不可互相替代。** 72/72 是执行覆盖，不是科学验收通过。

### 2.1 唯一的目标物种失败：`MA|LiM_2plus`

官方处置（`GAPS_AND_DISPOSITION_V2.csv`）逐字要点：

- `A1_execution = COMPLETED`、`A2_numerical = VERIFIED`、**`A3_target_species = FAILED`**
- `why_stopped`：**「数值收敛，但 Li 解离成 2 个片段；目标物种在端点丢失；正式差值已归档，不作为目标 d2；有界候选扫描未发现实质不同的起点」**
- `target_quantity_available = none`
- `minimum_next_step`：**「换维度（bidentate 生成器）或把它定义成独立方法问题；不要重跑同一条解离路径」**
- `blocking_condition`：MA 天花板尚余 11.804444 CH，但**在已批准范围内没有可行起点** ⇒ `H`

**这不是「不适用」，是「目标物种在收敛端点不存在」。** 两者不同：不适用是定义问题，FAILED 是实际缺失。本会话早前曾把它误述为「不适用」，已更正。

---

## 3. 主集标签（已核实，与 Prompt 完全一致）

权威文件：`outputs/physics_completion/ensembles/production_ensemble_labels.csv`（48 行）

| 列 | 分布 |
|---|---|
| `numerical_status` | available 48 |
| `sampling_status` | **complete 45 / in_progress 1 / sampling_limited 2** |
| `acceptance_status` | **accepted 45 / limited 2 / provisional 1** |

三个非 accepted 位置：

| 位置 | acceptance | sampling | n_registered |
|---|---|---|---:|
| `C01\|M_plus`（DMC） | limited | sampling_limited | **2** |
| `C01\|LiM_2plus`（DMC） | limited | sampling_limited | **2** |
| `C04\|LiM_2plus`（EC） | provisional | in_progress | **4** |

**不得覆盖历史标签。** 本会话未修改该文件（其 sha256 `c21003f5e18a2faa...` 保持冻结）。

---

## 4. 三个完成布尔量——全部为 false（已核实）

来源：A13 `three_boolean`

| 布尔量 | 值 | 官方理由 |
|---|---|---|
| `COVERAGE_CLOSED` | **false** | **27 个位置是 `AUDIT_OPEN_*`**；27 个都带明确理由，所以阻塞在「未闭合」而非「无文档」 |
| `STRICT_ENSEMBLE_COMPLETE` | **false** | 45/72 actual accepted |
| `SCIENTIFIC_REPORT_COMPLETE` | **false** | **7 条主张 `HOLD_NEEDS_DECISION`：C04, C08, C09, C17, C21, C22, C26** |

**这是本项目的核心阻塞结构**：
- 27 个 AUDIT_OPEN 位置 ⇒ 覆盖未闭合
- 7 条 HOLD_NEEDS_DECISION 主张 ⇒ 科学报告未完成

两者都不是「多跑几个作业」能解决的，前者需要采样授权，后者需要裁决。

---

## 5. 证据根——是两个，不是一个（已核实）

来源：A13 `evidence_roots`

| 根 | 位置数 | 哈希匹配 |
|---|---:|---:|
| `repo_root`（`电解液溶剂HB-Code/`） | 59 | 59 |
| `parent_root`（`电解液溶剂-HB/`） | **13** | 13 |
| 合计 | **72** | **72** |

A13 原文备注：v1.3 与 A00-v1.3 都假设了单一证据根，**13/72 实际解析到父目录**。

⇒ **任何只扫描仓库目录的审计都会漏掉 13 个位置的原始证据。** A00-v2 必须显式处理两个根。

---

## 6. 扩展六分子（已核实）

| 项 | 值 | 来源 |
|---|---|---|
| 主态执行 | **24/24** | A13 `full_source_hash` |
| 正常终止 | **24/24** | 同上 |
| 有频率结果 | **23/24** | 同上 |
| 来源 SHA256 | **24/24** | 同上 |
| accepted 系综 | **0/24** | A13 `verdict.confirmed` |

扩展集独立标签文件：`outputs/physics_completion/ensembles/production_ensemble_labels_extension_v1.csv`

**23/24 有频率**：缺的那一个必须逐项查明，**不得把缺失频率当作无虚频**。

---

## 7. 主集计算账本（已核实）

来源：`outputs/physics_completion/free_states/production_ledger.csv`

| 项 | 值 |
|---|---|
| 行数 | **60**（12 个分子：C01,C02,C03,C04,C05,C08,C09,C13,C14,C15,C16,C17） |
| `status` | computed **60/60** |
| **`imaginary_modes` 非零** | **0 行** |
| 缺 `n_freq` 的行 | **0 行** |
| `cost_status` | complete **58** / incomplete **2** |

**成本不完整的 2 行**：

| 位置 | `core_hours` | `hpc_core_hours` |
|---|---|---|
| `C03\|M_plus`（DEC） | 空 | **17.211738** |
| `C03\|LiM_plus`（DEC） | 空 | **17.452770** |

⇒ **这不是「真的没有成本」，而是 `core_hours` 列没回填而 `hpc_core_hours` 有值。** 属于数据口径不一致，A03 可直接修好，**不需要新计算**。

---

## 8. 成本尺度问题（已核实）

A13 `cost_audit`：

| 项 | 值 |
|---|---|
| TEGDME 四态实测总成本 | **431.08111 CH** |
| 与旧 p90 之比 | **6.03×** |
| **无成本的扩展位置数** | **20** |

A13 原文结论：**旧 p90（15.2–20.0 CH/leg）只描述 12 分子主集；TEGDME 四态单构象腿无法用 p90 估算扩展集系综预算。**

⇒ **任何「用 p90 估算扩展系综」的方案都是错的。** A03 必须按分子分列，不得外推。

---

## 9. 方法冻结（已核实，未被改动）

来源：`config/production_method_freeze_v1.json`

| 项 | 值 |
|---|---|
| `status` | **frozen** |
| schema_version | 1.3 |
| 泛函 | **wB97X-D4**（`audit_setting_id = S2`） |
| 溶剂 | **SMD(acetonitrile)** |
| 温度 | 298.15 K |
| 几何 | `Opt VeryTightOpt AnFreq TightSCF SlowConv` |
| 基组（四态） | 均 **def2-TZVPD** |
| 导数策略 | 解析梯度；**禁 NumGrad**；频率用 **AnFreq** |
| VeryTightOpt 阈值 | TolE 2e-7 / TolMaxG 3e-5 / TolRMSG 8e-6 / TolMaxD 2e-4 / TolRMSD 1e-4 |
| PBE0-D4 定位 | **独立敏感性控制，不是第二生产方法** |
| 选择禁令 | 生产方法**不是**为最大化 inversion 数或保持某个偏好符号而选的 |

**本会话未改动任何冻结项。**

---

## 10. 授权状态（已核实）

- 共发现 **40 个** `AUTHORIZATION.json`，全部为历史批次级授权（2026-10-23 ~ 2026-11-08）。
- **无任何有效期内的新计算授权。**
- 明确处于未授权状态的例子：`work/hpc_dmc_lim2plus_vtscf16_v1/AUTHORIZATION.json` → `state = HOLD`、`authorization_status = not_granted`。

**⇒ 与 Prompt 一致：新 HPC 提交 = 未授权；新量化计算 = 未授权；新预算 = null；历史 800 CH 不自动继承。**

本会话**未提交任何计算**。所有工作限制在只读审计、离线分析与本地工程。

---

## 10b. 🔴 P0 可复现性缺陷：注册表的唯一源文件不在仓库里

本会话独立发现一处**严重的可复现性缺陷**，优先级等同 P0。

`outputs/physics_completion_v2/a00_v1_3/core18_v2_state_registry.csv`（72 行）的 `source_file` 列：

| 项 | 值 |
|---|---|
| 72 行引用的**唯一源文件** | `work/evidence18_strict_closure_20261116_codex/EVIDENCE_MATRIX_18x4.csv` |
| 该文件的 `source_sha256` | `94760956d9f57c54e7470075509ac0c262e21f58fda4255eb53d2b5e4ac1783a` |
| 磁盘上是否存在 | **存在**，36961 B，实测 sha256 **与引用完全一致** |
| **git 是否跟踪** | ❌ **未跟踪**（`git ls-files` 返回 did not match） |
| **是否被 ignore** | ✅ `.gitignore:76` 的 `work/*` |

**⇒ 后果：整个 A00-v1.3 的 72 位置注册表，其唯一源头不在版本库里。**
新克隆只能拿到派生注册表，拿不到它的源；因此 **A00-v1.3 无法从零复现**。

**这不是文档问题，是证据链断裂。** 且它与 §5 的"两个证据根"问题正交：
即使正确处理了两个根，源文件仍然不在 git 里。

**A00-v2 必须先决定如何处置**，三条可选路径：

1. 把该 CSV 复制到**不被 ignore** 的路径（如 `outputs/physics_completion_v2/a00_v2/sources/`），
   保留原 sha256 并在清单中双向登记 —— **推荐**，它不改变 `work/` 本地暂存的既有约定
2. 在 `.gitignore` 加白名单 `!work/evidence18_strict_closure_20261116_codex/EVIDENCE_MATRIX_18x4.csv`，
   只放行这一个文件
3. 若决定不纳入版本库，则在 A00-v2 中把该 72 行全部标记为 **`BLOCKED_PROVENANCE_NOT_IN_REPO`**，
   并明确说明"派生注册表的源不可从仓库获得"

**本会话不自行选择其中一条** —— 它涉及"什么进版本库"的项目约定，应由用户决定。
但无论选哪条，**A00-v2 不能在没有说明的情况下继续沿用这个断链**。

## 10c. 🔴 文档中的过期数字（已实测）

| 文件 | 实测出现的 accepted 数字 |
|---|---|
| `README.md` | `48/48` 与 `accepted 45` —— **同一文件内自相矛盾** |
| `docs/PROJECT_GUIDE.md` | `48/48` ×2、`accepted / 0`、**`42/48`**、**`44/48`** |

**权威值是 45/48**（`production_ensemble_labels.csv`，见 §3）。

⇒ 文档里至少残留 **42、44、48** 三个旧代际数字。这与 Prompt Part 2.5 第 1 条一致。
**A00-v2 必须用权威账本重建这三个文件的相关段落**，且不得覆盖历史版本（新建 reconciliation 记录）。

## 11. 已复核一致 vs 需要修正的表述

### 11.1 与 Prompt 一致（已独立复核）

- Git 基准 `93a09e9`、分支、工作树
- 45 accepted / 2 limited / 1 provisional（三行位置名字全部对上）
- 24/24 扩展执行、23/24 频率、0/24 系综
- TEGDME 431.08 CH 量级
- 授权：新计算未授权

### 11.2 需要修正/补充的表述

| # | 事项 | 说明 |
|---|---|---|
| 1 | `MA\|LiM_2plus` 的定性 | 不是「不适用」，是 **`A3 = FAILED`（Li 解离，目标物种在端点丢失）** |
| 2 | 成本不完整 2 行 | **不是缺成本**，是 `core_hours` 未回填而 `hpc_core_hours` 有值——口径问题 |
| 3 | 证据根 | **两个**（59 + 13），不是单一仓库根 |
| 4 | 主集账本行数 | **60 行 / 12 个分子**，不是 48 行——含多腿记录，需在 A00-v2 中说明口径 |
| 5 | `COVERAGE_CLOSED` 的 27 个 AUDIT_OPEN | 全部带明确理由 ⇒ **缺的是闭合动作，不是文档** |

---

## 12. 本轮可立即执行的工作（已授权范围内）

| # | 工作 | 类型 | 依赖 |
|---|---|---|---|
| 1 | **A00-v2 证据冻结**：以 `93a09e9` 为基准，显式处理两个证据根，72 行注册表 | A 类只读 + C 类本地 | 无 |
| 2 | **A03 成本审计**：回填 C03 两行的 `core_hours`，分列 20 个缺成本位置 | B 类离线 | 无 |
| 3 | **A05 扩展 24 位置 QC**：12 维逐项，特别处理 `MA\|LiM_2plus` 与 23/24 频率缺口 | A 类 + B 类 | 无 |
| 4 | **A02 主张修正**：核对 26 条主张，重点是 7 条 HOLD_NEEDS_DECISION | B 类 | 建议在 A00-v2 后 |
| 5 | **A09 Top-3 重审**：建立 comparability contract，替换 2.906 vs 3.851 的不可比比较 | B 类 | A00-v2 |
| 6 | **A07 电子态身份复审**：重验 12/12 Li-centered、12/12 solvent-centered 的证据根 | A 类 | 无 |
| 7 | **A10 WP5 正式回放**：先写预注册，`knn_v1`→`model_v2` 接通 | B 类离线 | 标签冻结 |
| 8 | **Strict Gate v2**：三个布尔量独立判定 | C 类 | 以上 |

---

## 13. 必须等待新授权的工作

| # | 工作 | 为什么必须等 |
|---|---|---|
| 1 | 扩展六分子 24 位置的系综 DFT 腿 | 新量化计算未授权 |
| 2 | 27 个 AUDIT_OPEN 位置的闭合计算 | 同上 |
| 3 | `MA\|LiM_2plus` 的 bidentate 生成器重试 | 同上；且需先定义成独立方法问题 |
| 4 | `DMC\|M_plus` / `DMC\|LiM_2plus` 补充采样（各 n_reg=2） | 同上 |
| 5 | `EC\|LiM_2plus` 完成 in_progress 恢复 | 同上 |
| 6 | TEGDME 四态的系综补全 | 同上；且按实测成本尺度远高于 p90 估算 |
| 7 | 任何协议/阈值变更 | 冻结，需用户裁决 |

**可以准备完整任务包、预算与风险评估，但必须停在提交之前。**

---

## 14. 需要用户决策的事项

| # | 事项 | 为什么需要你决定 |
|---|---|---|
| 1 | **7 条 `HOLD_NEEDS_DECISION` 主张（C04, C08, C09, C17, C21, C22, C26）** | 这是科学裁决，不是计算问题 |
| 2 | 是否批准新的系综计算预算 | 授权台账为 null |
| 3 | `MA\|LiM_2plus` 是否作为「独立方法问题」立项 | 官方 minimum_next_step 明确要求这个选择 |
| 4 | Gate 1（外部效度）保持 `NOT CLOSABLE` 是否接受 | 需真正合格的新外部证据 |
| 5 | `./.py` 误建文件如何处置 | 无关科学，但属仓库整洁 |

---

## 15. 下一步建议（P0 / P1）

**P0（立即，无需新授权）**
1. **A00-v2 证据冻结** —— 其他一切的基础，必须处理两个证据根
2. **A03 成本口径修正** —— C03 两行回填 + 20 个缺成本位置分列

**P1（可并行，无需新授权）**
3. A05 扩展 24 位置 QC（12 维）
4. A07 电子态身份复审
5. A02 主张修正（依赖 A00-v2）
6. A09 Top-3 comparability contract
7. A10 WP5 预注册与 `model_v2` 接通

**冻结（需新授权）**
8. 所有新量化计算与 HPC 提交

**P2（最后）**
9. Strict Gate v2
10. 论文结论与交付

---

## 16. 本轮明确未做的事

- 未提交任何 HPC 作业
- 未运行任何 ORCA / xTB
- 未修改任何冻结文件、阈值、正式生产表
- 未修改 `production_ensemble_labels.csv`（保持 sha256 `c21003f5e18a2faa...`）
- 未删除任何失败分子或失败状态
- 未把任何 `limited`/`provisional` 升级为 `accepted`

---

*本文件为只读审计结论。所有数字可用 §17 的命令复现。*

---

## 18. 🔴 更正块（append-only，2026-11-24 四子智能体审查后）

本节**不删除上述任何原文**，只登记经审查员指出、由本会话确认成立的错误。
依据 PART 3.3 第 7 条：科学分类错误以 append-only correction matrix 处理。

### 18.1 §7 / §12 的动作项**必须撤销**

| 我写的 | 审查员 | 实际 | 更正 |
|---|---|---|---|
| 「C03 两行 `core_hours` 回填，**A03 可直接修好**」 | **R3-5** | `cost_segments()` 明文 `do not substitute zero or HPC runtime`；这两条是「本地段被中断、总计不可知」，**有意留空** | **撤销该动作项**。改为**补 `cost_basis` 列**说明"总计不可知，仅 HPC 段精确"；照原样回填会**违反冻结口径** |

HPC 段精确值保持不变：17.211738 = 15490.564×4/3600、17.452770 = 15707.493×4/3600。

### 18.2 §3 / §16 的「保持冻结」是**循环论证**

| 我写的 | 审查员 | 实际 |
|---|---|---|
| 用 `sha256 = c21003f5…` 证明 `production_ensemble_labels.csv`「未修改、保持冻结」 | **R2-3** | **`c21003f5` 是"变更后"的值**。`06fca61` 与 `3a8f092` 上是 **`c454fb7b`（45/3/0）**；HEAD `93a09e9` 把 `C04\|LiM_2plus` 从 `sampling_limited/limited/n_reg=2` 改成 `in_progress/provisional/n_reg=4` |

**⇒「现值 = 现值」不能证明"未变更"。** 该改写**本身有据**（两条 EC 真腿 3853042/3885000 + AUTHORIZATION + 候选/处置/结构三表新增行），但**提交信息未提此事**，属**披露不足**。

**正确的表述**：本会话**未修改**该文件（我这次没有动它），但它在 **HEAD 提交 `93a09e9` 中被改过**，且改动未在提交信息中说明。

### 18.3 「双证据根」不是 A13 的首次发现

| 我写的 | 审查员 | 实际 |
|---|---|---|
| §5 暗示这是 A13 才纠正的「单根假设」 | **R2-4** | 2026-11-14 入库的 `EVIDENCE72_RECONCILED` workbook **已有 68/72 父目录引用** |

**⇒ 更正为：A13 是把一个**已部分记录**的事实**显式化**，不是首次发现。**

### 18.4 §6 的「23/24」是**指针错误，不是真缺频率**

| 我写的 | 审查员 | 实际 |
|---|---|---|
| 「23/24 有频率；缺的那一个必须逐项查明」（§6） | **R2-5 / R3-4** | 缺口是 **`EA\|LiM_plus`**，且它**实际有合规 AnFreq**：job **4363501**（`work/acceptance_4new_20261117/EA_LiM_plus/job.out`），**45 = 3N、0 负频、6 零模、G = −315.00882351 与注册表逐位相同** |

**⇒ 修指针后扩展频率应为 24/24，这是加强而非放宽。**

**位置名分歧已裁定（2026-11-24 总控实测）**：R2/R3 写 `EA|LiM_plus`，R1 写 `EA|LiM_2plus`。
实测 `work/acceptance_4new_20261117/EA_LiM_plus/` **不存在**；`EA_LiM_2plus/job.out` **存在**，
其 `Final Gibbs free energy = −315.00882351 Eh`（与注册表逐位相同）、频率 **45 = 3N**、**0 负频**、有 `job.hess`。
**⇒ R1 正确：缺口位置是 `EA|LiM_2plus`。** R3 的实质正确但位置名写错。

### 18.5 新增：A00-v1.3 的引用锚点已实质失效

**R2-2 指出，本会话原文未提：**

- `work/evidence18_strict_closure_20261116_codex/` 有 **18 个文件在 2026-11-24 07:42（A00 冻结之后）被重写**
- 含 `FINAL_VERDICT.json`（`56e42784`→`14dc460e`）、`README.md`（`795d9422`→`97419bc7`）
- ⇒ 主张矩阵 **6/26 哈希 pin 失效**（C10/C11/C12/C14/C15/C16），**A00-12 的 PASS 现已不成立**
- 该代际原始字节：**BLOCKED / 不可恢复**（`work/` 无 VCS、无备份），**未用摘要重建**

**缓解**：72 位置锚点 `EVIDENCE_MATRIX_18x4.csv` 自 11-22 起未被改（本会话实测 sha256 `94760956…` 与注册表引用一致）；科学内核（45/2/1、72/72、27 缺口、7 HOLD、三项不可比）**逐条仍成立**。
**⇒ A00-v2 只需重取清单与锚点，不需要重做物理判断。**

### 18.6 新增：R3 的四个单方重大发现（本会话原文未覆盖）

| # | 发现 | 判定 |
|---|---|---|
| 1 | `production_qc.csv` 的 `opt_converged` **60/60 全 true，但 60 条日志无一条含 Opt 段**；归档清单自记 `""`（60/62 空），唯一 true 的 2 条是被淘汰的 saddle 作业；源头 `import_hpc_numfreq.py:232` 写死常量，`emit_wp2.py:286` 的验收门靠它通过 | **FAIL（空值转真值）** |
| 2 | **58 条几何生产者日志全部 `TightOpt`，58/58 至少违反 1 项冻结阈值**（ΔE 53/58）；而 strict recovery 因 ΔE=3.13e-7 判 5 条腿失败 | **HOLD（执行不对称，需裁决）** |
| 3 | `DEC\|M` / `DEC\|M_tzvpd` 的 `geometry_start` 是 `work/pilot12/C03/xtb_M/xtbopt.xyz`（xTB 几何），目录内无 DFT Opt 日志 ⇒ **DEC 的 `eox_adiabatic_ev` 不是 DFT 绝热值** | **FAIL** |
| 4 | `n_registered` **不含 primary**；**3 个位置 `n_registered=0` 却判 `accepted/complete`**（`C08\|LiM_plus`、`C16\|LiM_2plus`、`C02\|LiM_2plus`） | **口径 HOLD** |

### 18.7 新增：扩展集两份正式表互相矛盾（R1 + R3 双方确认）

| 来源 | 声称 |
|---|---|
| `production_ensemble_labels_extension_v1.csv`（2026-11-17） | **4 行全 accepted**，且 **3 行 `sampling_limited` 却 accepted**（违反冻结裁定） |
| A13（2026-11-22，更新） | **0/24 accepted / 24/24 missing** |

**⇒ 裁决前「0/24」与「4/24」都不得写入任何报告。**

### 18.8 §12 动作清单的替换版

**撤销**：原 §12 第 2 项「回填 C03 两行 `core_hours`」。

**替代**：
1. 补 `cost_basis` / `cost_scope` 列（说明总计不可知）
2. 修 `EA|LiM_plus`（并核 `EA|LiM_2plus`）频率指针
3. 修 `C17|LiM_plus` 的 Li 配位数矛盾（R1 指出）
4. 裁决扩展集标签冲突
5. 裁决 `opt_converged` 空值转真值
6. 裁决阈值执行不对称

**其余 §12 条目保持不变。**

## 19. 复现命令

```bash
cd 电解液溶剂HB-Code
git rev-parse HEAD
python -c "import csv;from collections import Counter;r=list(csv.DictReader(open('outputs/physics_completion/ensembles/production_ensemble_labels.csv',encoding='utf-8')));print(len(r),Counter(x['acceptance_status'] for x in r))"
python -c "import json;d=json.load(open('outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json',encoding='utf-8'));print(d['evidence_roots']['by_root']);print(d['three_boolean'])"
python -c "import csv;from collections import Counter;r=list(csv.DictReader(open('outputs/physics_completion/free_states/production_ledger.csv',encoding='utf-8')));print(len(r),Counter(x['cost_status'] for x in r))"
```
