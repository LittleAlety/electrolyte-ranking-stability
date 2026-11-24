# A00-v2 审查报告 — 最新证据冻结

**生成：** 2026-11-24
**基准提交：** `93a09e9ab3f941599f5babeb4d6ffbb57d381110`
**分支：** `codex/coverage-v4-freeze-20261107`
**性质：** 只读审计 + 本地工程。**未提交 HPC、未运行 ORCA/xTB、未修改冻结阈值、未改正式生产表。**

---

## 0. 🟢 第一句话：两个独立状态，不得合并

owner 2026-11-24 明确要求：

| 状态 | 值 | 依据 |
|---|---|---|
| **`CHEMICAL_IDENTITY_AUDIT`** | **PASS** | R1 逐位置 72/72：组成、电荷、多重度、NEL、原子数、重原子连接性、Li 计数全部与「SMILES + 态定义」一致；声明源 sha256 72/72；日志 72/72 正常终止 |
| **`EVIDENCE_RECORD_AUDIT`** | **HOLD** | R1 记录层 3 项 P0；R2 10 条 FAIL；R3 4 项实质缺陷；R4 执行层 FAIL |

**化学身份 PASS 不等于记录层 PASS。** 0/72 mismatches 只证明被检查的身份字段相互一致，不证明原始计算、协议与证据文件已经完整可复现。

---

## 1. 第一轮 10 项执行清单

| # | 任务 | 状态 | 证据 |
|---|---|---|---|
| 1 | 版本与哈希审计（93a09e9 / 工作树 / 72 源 / 18 重写） | ✅ | §2 |
| 2 | 72 态身份冻结（身份 PASS，记录 HOLD） | ✅ | `state_registry_18x4.csv` |
| 3 | 频率指针修正 → **24/24** | ✅ | §4 |
| 4 | 协议缺陷登记（opt_converged / TightOpt / DEC\|M） | ✅ | `protocol_deviation_matrix.csv` |
| 5 | 科学卡点登记（C04、C17 各自 HOLD） | ✅ | `science_claim_correction_matrix.csv` |
| 6 | 标签冲突登记（扩展 0/24 confirmed） | ✅ | `extension_label_reconciliation.csv` |
| 7 | C26 关闭（append-only） | ✅ | 同上 |
| 8 | 源文件入库准备（72 文件不可变快照） | ✅ | `evidence/source_snapshots/snapshot_20261124/` |
| 9 | 历史版本对账（18 重写 / 6 失效 pin） | ✅ | `historical_reconciliation/` |
| 10 | Gate 1 状态冻结（NOT CLOSABLE） | ✅ | `A00_v2_validation.json` |

---

## 2. 版本与哈希审计

| 项 | 实测 |
|---|---|
| HEAD | `93a09e9ab3f941599f5babeb4d6ffbb57d381110` |
| 分支 | `codex/coverage-v4-freeze-20261107` |
| 工作树 | 干净（仅 `?? .py` 与本次新增目录） |
| 本地 vs 远端 | 完全同步 |

### 2.1 🔴 证据源的关键口径（本轮修正了三处错误）

| # | 错误口径 | 正确口径 |
|---|---|---|
| 1 | 用注册表 `source_file` 作为每位置源 | 它指向**派生矩阵自身**（72 行同一个 sha）。真实源在矩阵 `source_path` 列 |
| 2 | 用注册表 `source_sha256` 作 pin | 它是**矩阵文件自身**的 sha（唯一值数 = 1）。真实 pin 在矩阵 `source_sha256` 列（72 个不同值） |
| 3 | 用 `os.path.join` 判根 | `../` 开头 = **parent_root**（13 个），否则 repo_root（59 个） |

**首版脚本因此把矩阵复制了 36 次并伪造出 36 个 MATCH。** 修正后：

| 项 | 值 |
|---|---|
| `repo_root` | **59** |
| `parent_root` | **13** |
| 总字节 | **45.89 MB** |
| **SHA 匹配** | **72/72 MATCH** |
| 非 MATCH | **无** |

**与 R2 独立得出的 59/13 完全一致。**

### 2.2 🔴 位置键在三份文件里不一致（已建映射）

| 层 | 主集 M 态 | 扩展分子 |
|---|---|---|
| 注册表 | `C01\|M` | `C06\|M`（mol_id） |
| 矩阵 | **`C01\|M_tzvpd`** | **`FEC\|M`**（分子名） |

**这是 R3/R4 早就指出的「位置键不统一」的具体形态。** 本脚本内置三重索引（原键 / `M_tzvpd`→`M` 别名 / name 与 mol_id 互通）。A05 与 A09 必须沿用同一映射，否则 36 个位置会 join 失败。

---

## 3. 72 态注册表

`state_registry_18x4.csv` — 72 行，每行同时携带：

- **`CHEMICAL_IDENTITY_AUDIT = PASS`**
- **`EVIDENCE_RECORD_AUDIT = HOLD`**
- `opt_converged_status = NOT_VERIFIED` / `opt_converged_reason = OPT_SECTION_MISSING`
- `protocol_deviation = true` + 偏差说明
- 快照路径 + 源路径 + 所有者决定引用

---

## 4. 频率指针修正：23/24 → **24/24**

| 项 | 值 |
|---|---|
| 缺口位置 | **`EA|LiM_2plus`**（R1 正确；R2/R3 误写为 `EA|LiM_plus`） |
| 真实频率源 | `work/acceptance_4new_20261117/EA_LiM_2plus/job.out`（job **4363501**） |
| G | **−315.00882351 Eh**（与注册表**逐位相同**） |
| 频率行 | **45 = 3N** |
| 负频 | **0** |
| `job.hess` | 存在 |

**这是证据指针错误，不是证据缺失。修指针是加强，不是放宽。**

实测：`EA_LiM_plus/` 目录**不存在**，`EA_LiM_2plus/` 存在 —— 分歧由本会话直接裁定。

---

## 5. 协议偏差登记（owner 裁决 OD-1 / OD-2 / OD-3）

| ID | 范围 | 观测 | 冻结要求 | 状态 |
|---|---|---|---|---|
| **PD-01** | 58/58 几何生产者日志 | `TightOpt` | `VeryTightOpt` | **LEGACY_PILOT** |
| **PD-02** | `production_qc.csv` `opt_converged` 60 行 | `true`（硬编码） | 须来自真实 Opt 段 | **NOT_VERIFIED** |
| **PD-03** | `DEC\|M` / `DEC\|M_tzvpd` 几何 | `xtb_M/xtbopt.xyz`（xTB 极小点） | DFT 绝热几何 | **WITHDRAWN_DECLARATION** |
| **PD-04** | 阈值执行不对称 | 恢复腿按 ΔE=3.13e-7 判失败；生产腿 46-48 用 TightOpt 却标 `PROTOCOL_CLEAN` | 一把尺子 | **HOLD** |

**owner 裁决落实：**
- 不重算全部 46-48；三层管理（legacy / 严格证据 / 后续补算）
- `opt_converged` 60 行 → **`NOT_VERIFIED / OPT_SECTION_MISSING`**（既不判收敛，也不判失败）
- DEC\|M 的 `adiabatic` **撤回**；保留能量与几何；不得悄然改称 `vertical`
- 不得比较恢复腿与生产腿的成功率

---

## 6. 科学主张更正（7 条）

| 主张 | 对象 | 旧 | 新 | 决定 |
|---|---|---|---|---|
| **C04** | EC\|LiM_2plus | provisional | **HOLD** | 保留；不升级；不判物种错误；不得以重复搜索替代覆盖证据 |
| **C17** | TMP\|LiM_plus | v1 accepted | **HOLD** | 保留；**不得**简单认定 1.769 错误，须做 7 点核验 |
| **C26** | 幻影删除 | open blocker | **CLOSED** | append-only 关闭 |
| **CP-DEC-M** | DEC\|M adiabatic | adiabatic | **WITHDRAWN** | 撤回声明 |
| **CP-EXT-LABEL** | 扩展 accepted 数 | 两表冲突 | **0/24 confirmed** | 4 项待核验；冲突 HOLD |
| **CP-FREQ-EXT** | 扩展频率覆盖 | 23/24 | **24/24** | 指针修正 |
| **CP-GATE1** | Gate 1 | NOT CLOSABLE | **NOT CLOSABLE** | 保持 |

### 6.1 C17 的 7 点核验清单（owner 要求，A02/A07 执行）

1. 对应 XYZ 坐标文件
2. Li 与两个 O 的原子索引
3. 几何 SHA256
4. 原始计算 job ID
5. 声明值 1.769 Å 的实际计算脚本
6. 1.988/1.996 Å 对应的来源结构
7. 两份结构是否属于相同配位 motif

**只冻结 C17 这一条，不连带否定 TMP 另外三态。**

---

## 7. 扩展集标签对账

| 指标 | 裁决 |
|---|---|
| 扩展态主计算完成 | **24/24** |
| 频率证据 | **24/24** |
| **已确认 accepted 系综** | **0/24** |
| 声称 accepted 但待核实 | **4/24** |
| 标签冲突 | **HOLD** |

**0/24 指当前可确认的数量，不是另 24 个全部失败。**

4 个 `accepted` 字符串要成立，必须逐一提供：候选清单 / 去重记录 / Opt+AnFreq QC / 能量与权重 / 冻结阈值 / 来源 SHA256 / 与其他扩展态一致的验收流程。

**不得仅凭表中字符串 `accepted` 接受。**

---

## 8. 源文件入库（owner 裁决 OD-9）

```
evidence/source_snapshots/snapshot_20261124/
├── raw/                        72 个原始文件（45.89 MB）
├── source_manifest.csv         72 行，含 pin / 实际 / 快照三路哈希
├── SHA256SUMS_source.txt       72 行，`sha256sum -c` 实测 72 OK / 0 FAILED
├── provenance.json             两个根、口径说明、禁令说明
└── historical_reconciliation/
    ├── source_hash_reconciliation.csv
    └── HISTORICAL_BYTES_STATUS.json
```

### 8.1 🔴 历史字节不可恢复（不得假装恢复）

- `work/evidence18_strict_closure_20261116_codex/` 有 **18 个文件在 A00-v1.3 冻结后（2026-11-24 07:42）被重写**
- 主张矩阵 **6/26 哈希 pin 失效**：C10, C11, C12, C14, C15, C16
- `work/` 在 `.gitignore:76` 下、无备份 ⇒ 旧字节**在仓库与 git 历史中都不存在**
- 处置：**`HISTORICAL_BYTES_UNRECOVERABLE`**；**未用摘要重建**

**仍完好**：`EVIDENCE_MATRIX_18x4.csv` 自 2026-11-22 未被改、与 pin 一致 ⇒ 科学内核（45/2/1、72/72、27 缺口、7 HOLD、三项不可比）**逐条仍可验证**。

---

## 9. 三个完成布尔量（独立判定，不用一个 `complete=true`）

| 布尔量 | 值 | 理由 |
|---|---|---|
| `COVERAGE_CLOSED` | **false** | 27 个位置是 `AUDIT_OPEN_*`（全部带明确理由 ⇒ 缺的是闭合动作） |
| `STRICT_ENSEMBLE_COMPLETE` | **false** | 主集 45/48；扩展 0/24 confirmed |
| `SCIENTIFIC_REPORT_COMPLETE` | **false** | C04、C17 仍 HOLD；C26 已关；7 条中 5 条可零计算闭合 |

## 10. Gate 1

**`NOT_CLOSABLE`（保持，owner OD-8）**
不修改旧 Gate 1；不放宽 7 分子要求；不用内部计算替代实验验证；不拼接不同来源。

---

## 11. 本轮明确未做的事

- 未提交任何 HPC 作业
- 未运行任何 ORCA / xTB
- 未修改任何冻结阈值、正式生产表、历史审计文件
- 未删除任何失败分子或失败状态
- 未把 `limited` / `provisional` 升级为 `accepted`
- 未把扩展集 4 个 `accepted` 当作已确认
- 未用摘要重建不可恢复的历史字节

## 12. 下一步（按 owner 指令）

| 阶段 | 任务 | 依赖裁决 |
|---|---|---|
| P0 | **A00-v2**（本文件） | 否 ✅ 已完成 |
| P0 | A02 主张修正 | 否 |
| P0 | A03 成本审计 | 否 |
| P1 | A05 扩展态 QC | 否 |
| P1 | A07 电子态身份 | 否 |
| P1 | A06 系综规划（离线部分） | 否 |
| P1 | A09 Top-3 重审（不依赖争议态的部分） | 否 |
| P1 | A10 WP5 | 依赖标签冻结 |
| P0 | Strict Gate | 最后 |

**A06 只做候选池、构象分类、成本预算、任务优先级，不得借此提交新计算。**

## 13. 复现

```bash
cd 电解液溶剂HB-Code
python scripts/production/validation/build_a00_v2_snapshot.py     # 72 源快照
python scripts/production/validation/build_a00_v2_registries.py   # 其余交付物
cd evidence/source_snapshots/snapshot_20261124 && sha256sum -c SHA256SUMS_source.txt
cd outputs/physics_completion_v2/a00_v2 && sha256sum -c SHA256SUMS.txt
```
