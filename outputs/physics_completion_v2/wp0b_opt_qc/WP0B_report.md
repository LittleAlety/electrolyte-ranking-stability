# WP0-B 报告：`opt_converged` 的 fail-closed 三态 QC

**日期：** 2026-11-26 · **任务：** t3 (`WP0-B`)
**口径文件：** [`config/qc_state_machine_v1.json`](../../../config/qc_state_machine_v1.json)
**实现：** [`opt_converged_qc.py`](../../../scripts/production/validation/opt_converged_qc.py)
**账本生成：** [`build_wp0b_opt_qc_audit.py`](../../../scripts/production/validation/build_wp0b_opt_qc_audit.py)
**回归测试：** [`tests/test_opt_converged_tristate.py`](../../../tests/test_opt_converged_tristate.py)（33 条，全绿）

---

## 0. 一句话

`opt_converged` 从"布尔 + 硬编码"改成 **PASS / FAIL / UNKNOWN**，且**只有 PASS 能通过任何验收门**。
拿 60 条规范生产日志逐条重判：**60/60 = UNKNOWN（OPT_SECTION_MISSING）** —— 旧表里的 `true`
**一条都没有日志支撑**。同时按 owner OD-1 给每个位置定协议层级：**58 个 TightOpt ⇒ LEGACY_PILOT**，
**2 个 VeryTightOpt ⇒ FROZEN_STANDARD**（`C08|M_tzvpd`、`C09|M_tzvpd`）。

---

## 1. 缺陷是什么（用机器可读账本说话，不抄 .md 旧数字）

| 环节 | 旧行为 | 后果 |
|---|---|---|
| `import_hpc_numfreq.py:232` | `opt_converged="true"` **硬编码** | 空值转真值的源头之一 |
| `import_hpc_opt_numfreq.py:640` | `opt_converged="true"` **硬编码** | 同上；60 条规范腿走的就是这条路径 |
| `run_wp2_production.py:245`、`run_wp2_extra.py:168` | `"true" if 匹配 else "false"` | 把"没验过"说成"验过且失败"（反向同类错误） |
| `verify_archive.py:236` | 同上两态 | 归档复核也会把 AnFreq-only 判成 `false` |
| `wp2_progress._frozen_accepted` | `row.get("opt_converged", "true")` | **缺键默认成真**，读端 fail-open |
| `emit_wp2.py` 验收门 | `r["opt_converged"] == "true"` | 靠常量通过 |
| `build_wp2_closure.py` QC 检查 | `row["opt_converged"] == "true"` | 同上 |

---

## 2. 修成什么样

### 2.1 三态与判据（`config/qc_state_machine_v1.json` + 实现）

| 状态 | 触发 | 能否通过验收门 |
|---|---|---|
| `PASS` | 日志里读到 `THE OPTIMIZATION HAS CONVERGED` 等收敛声明 | ✅ |
| `FAIL` | 读到 `GEOMETRY OPTIMIZATION DID NOT CONVERGE` 等失败声明（**优先于 PASS 判**） | ❌ |
| `UNKNOWN` | 没有 Opt 段（`OPT_SECTION_MISSING`）/ 空日志 / 读不到 / 有 Opt 段但无结论 | ❌（也不许写成 `false`） |

### 2.2 硬不变量（测试钉住）

- `is_pass(x)` 只对 **字符串 `"PASS"`** 返回 `True`；`"true"` / `True` / `""` / `None` / `"UNKNOWN"` 一律 `False`。
- 读历史账本另有兼容谓词 `is_pass_compatible()`（只认 `"PASS"` 与旧 marker 派生值 `"true"`），**不得用于验收门**。
  这么分的原因：`work/wp2prod/*.json` 里历史 `"true"` 是旧写入端**当场搜到收敛声明**才写的，有证据来源；
  若一并否掉，45 条严格腿会翻成"未验证"——那是改写冻结科学结论，不是修 bug。
- 缺键 ⇒ 不通过（旧代码的 `row.get(..., "true")` 已删）。

### 2.3 改了哪些文件

| 文件 | 改动 |
|---|---|
| `config/qc_state_machine_v1.json` | **新增**：三态定义、判据、优先级、reason code、legacy 迁移映射、TightOpt 层级规则、实测证据 |
| `scripts/production/validation/opt_converged_qc.py` | **新增**：`classify` / `classify_file` / `classify_segments` / `is_pass` / `is_pass_compatible` / `legacy_claim` / `coerce_status` / `protocol_tier` |
| `scripts/production/validation/build_wp0b_opt_qc_audit.py` | **新增**：60 条逐行重判 + 层级标注 + 硬不变量 |
| `scripts/production/ingest/import_hpc_numfreq.py` | 硬编码 → `classify_segments([本地Opt, HPC续算])`；新增 `opt_converged_status/_reason/_segment` |
| `scripts/production/ingest/import_hpc_opt_numfreq.py` | 硬编码 → `classify(日志)`；新增 `opt_converged_status/_reason` |
| `scripts/production/jobs/run_wp2_production.py` | 两态 → 三态 + 新字段 |
| `scripts/production/jobs/run_wp2_extra.py` | 两态 → 三态 + 新字段 |
| `scripts/production/release/verify_archive.py` | 重算列改三态；`same_value(..., field)` 增加 legacy↔三态兼容比较 |
| `scripts/production/validation/wp2_progress.py` | 删掉缺键默认成真；`_opt_pass()` 统一读路径判定 |
| `scripts/production/ingest/emit_wp2.py` | 验收门改 `opt_converged_status == "PASS"` |
| `scripts/production/analysis/build_wp2_closure.py` | QC 检查改 `opt_converged_status == "PASS"` |
| `tests/test_opt_converged_tristate.py` | **新增** 33 条回归测试 |
| `tests/test_hpc_opt_numfreq_import.py` | 断言从 `== "true"` 改为 `== "PASS"` + 新字段（语义变更，非放宽） |

---

## 3. 60 条生产腿的实测结果（`opt_converged_tristate_audit.csv`）

| 项 | 实测 |
|---|---:|
| `production_qc.csv` 行数 | 60 |
| 能 join 到规范日志 | **60 / 60** |
| 选中规范作业 | 60（排除 2 个 `_saddle_attempt1` 淘汰尝试） |
| 日志 sha256 有值 | 60 / 60 |
| **三态 = UNKNOWN** | **60**（reason 全为 `OPT_SECTION_MISSING`） |
| 三态 = PASS / FAIL | **0 / 0** |
| legacy 声称 `true` 但三态非 PASS | **60** |
| 协议层级 `LEGACY_PILOT` | **58** |
| 协议层级 `FROZEN_STANDARD` | **2**（`C08|M_tzvpd`、`C09|M_tzvpd`） |

**全库旁证：** `provenance/job_archive_manifest.csv` 的 **2167** 个归档作业里，只有 **3** 条日志含收敛声明
（`work/audit/EMC_Li/EMC_m1_G2Li_opt.log`，以及两条被淘汰的 `_saddle_attempt1`）。
**60 条规范 wp2 生产日志 0 条含 Opt 段。** 所以那 60 条只能是 `UNKNOWN`——这不是判断口味，是可复算的读日志结果。

### 3.1 TightOpt 的定性（OD-1）

- 来源：`work/evidence18…/GEOMETRY_PROVENANCE_V3_AUTHORITATIVE.csv` 的 `geometry_opt_level`
- **58 个位置是 `TightOpt` ⇒ `LEGACY_PILOT`，不得追认合规**；只有 2 个 `VeryTightOpt` 是冻结标准档。
- **登记为未消解的冲突：** `GEOMETRY_PROVENANCE_MAIN.csv` 对同一批位置给出
  32 TightOpt / 11 默认 Opt / 7 未弛豫 / 8 生产者输入缺失 / 2 VeryTightOpt，与 V3 的 58/2 **不能同时成立**。
  本报告采 V3（自称 authoritative），冲突本身留给 Lead 裁决，不在 WP0-B 内消解。

---

## 4. 没有做的事（明确边界）

1. **没有就地改写 `production_qc.csv`。** 它是正式生产表；A00-v2 的 OD-2 决定也是
   "先把 60 行标成 NOT_VERIFIED，不动生产标签"。所以本轮把真值放进**并行的三态账本**，
   让"旧表说什么 / 日志支持什么"并排可读。就地改写需要 Lead 授权，一条命令即可：
   ```bash
   # 需要一个授权过的迁移脚本：读 opt_converged_tristate_audit.csv，
   # 把 production_qc.csv 的 opt_converged 改成 status、并新增 opt_converged_status/reason 两列
   # （本轮未写，因为改正式生产表属于变更控制范围）
   ```
2. **没有重算任何科学数值、没有提交 HPC/ORCA/xTB、没有改冻结阈值。**
3. **没有把 UNKNOWN 说成失败。** 60/60 是"未验证"，不是"未收敛"。

---

## 5. 残余问题（不属本轮范围，登记给 Lead）

| # | 位置 | 问题 | 建议 |
|---|---|---|---|
| 1 | `scripts/run_t2_opt_freq.py:185` | `opt_converged(text) -> bool`，把 UNKNOWN 落成 `False`（反向同类错误，但不属"空值转真值"） | 下一轮改三态；该脚本无 `_paths`，需先接 sys.path |
| 2 | `scripts/wp_production/build_compute_provenance.py`（legacy 副本） | 仍有两态派生 `"true" if 匹配 else "false"` | 随 legacy 副本一起退役或同步改 |
| 3 | `emit_wp2.py` 的 `production_qc.csv` 列定义 | 未加 `opt_converged_status/_reason` 两列（生成器内部 `csv_text` 对缺失键的行为未确认，避免 KeyError 未改） | 与迁移脚本一起加列；届时行构造必须同时产这两个字段 |
| 4 | `wp2_progress._frozen_accepted` 的 `terminated` 默认值 | 仍是 `row.get("terminated", "true")`（同类 fail-open，但今天被 `imaginary_modes` 守卫挡住、行为无变化） | 顺手收掉 |

---

## 6. 复现

```bash
cd 电解液溶剂HB-Code
# 三态实现自检
./.venv/Scripts/python.exe -B scripts/production/validation/opt_converged_qc.py
# 重判 60 条生产腿（写账本 + summary）
./.venv/Scripts/python.exe -B scripts/production/validation/build_wp0b_opt_qc_audit.py
# 回归测试
python -m pytest tests/test_opt_converged_tristate.py -q
```

期望：`tristate: {'UNKNOWN': 60}` / `tiers: {'LEGACY_PILOT': 58, 'FROZEN_STANDARD': 2}` /
`legacy true but not PASS: 60` / `invariant failures: (none)` / 33 passed。

---

## 7. 状态声明

- `EVIDENCE_RECORD_AUDIT` 仍 **HOLD**；本报告不把它升级为 PASS。
- `CHEMICAL_IDENTITY_AUDIT = PASS` 与本报告无关，**不得传播**。
- 本报告的"60/60 UNKNOWN"只否定 `opt_converged` 这一列的**证据充分性**，
  **不否定**"这些腿算完了、也没有虚频"（那是 R3 独立复算成立的部分）。
