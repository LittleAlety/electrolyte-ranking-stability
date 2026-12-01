# `outputs/physics_completion_v2/` — 审计 / 对账 / 主张修正层（v2）

> 本 README 是 t34（Step 8，修 t25 四缺口之四）要求的**顶层索引**。它自身不产生任何物理数据。

## 1. 这个目录是什么

`physics_completion_v2/` 是叠加在 **v1 生产产物**（`outputs/physics_completion/`）之上的**审计层**：
逐个文件核对 v1 产物、逐条裁决主张、登记缺口与撤回。**它不替换 v1，也不产生新的电子结构数据**
（各子包自证：未提交 HPC、未运行 ORCA/xTB、未改冻结阈值）。

判定口径：所有数字以磁盘与 git 实况为准，不采信包内文档自述；v2 中已被后续工作推翻的自述见
`AUDIT_t25_20261130.md` §9。

## 2. 与 v1 的关系

- v1 = 生产批次（`outputs/physics_completion/`，**454 个 git 跟踪文件** / 40.2 MB，见 docs/65 §1）。
- v2 = 对 v1 的**逐条核对与裁决**，不是"v2 取代 v1"。机制化对照见
  `a00_v1_3/v1_v2_baseline_reconciliation.csv`：22 行，`agrees_with_authoritative` = yes 17 /
  no 4 / partial 1；`conflict_class` = CONSISTENT 17 / STALE_*（见该 CSV）。
- 四条被撤回的主张在 `a02_claim_reconciliation/claim_matrix.csv` 与
  `science_claim_correction_matrix.csv` 中逐条记录（原文保留 + 推翻理由）。

## 3. 目录索引（13 个子包 + 顶层审计报告）

| 子包 | 职责（一句话） | 当前入口 |
|---|---|---|
| `a00_v1_3/` | A00-v1.3 基线：72 态注册表、A13 证据根与 pytest 记录 | `A13_refinement_verification.json` |
| `a00_v2/` | A00-v2 第一批：72 文件证据清单、扩展标签对账、owner 裁决登记 | `A00_v2_validation.json`、`SHA256SUMS.txt`（+ 本轮的 `SHA256SUMS_20261201.txt`） |
| `a00_v2_recheck_20261128_codex_v2/` | **当前权威入口**：重核终检（`FINAL_SHA256_MANIFEST.json`，28/28 匹配、三项保护标志 true） | `FINAL_SHA256_MANIFEST.json` |
| `a00_v2_recheck_20261128_codex/` | 同一重核的第一版（历史，保留不删；生成器原在 `work/`，迁移见 §7） | 保留 |
| `a02_claim_reconciliation/` | 26 条主张逐条裁决 + T1 头条改写件 + 旧/新结论对照 | `claim_matrix.csv`、`t1_headline_correction.md` |
| `a03_cost_audit/` | 成本审计（只读）：逐作业/逐类核时、缺口单列 | `cost_audit.csv` |
| `final_verdict_v2/` | FINAL_VERDICT 的 **append-only 取代版**（T1 头条改为方法轴不可估；旧值留在 `superseded_v1`）+ 新旧对照与审计追踪（t35） | `FINAL_VERDICT_v2.json`、`v1_vs_v2_compare.csv` |
| `t27_navigation_audit/` | 文档导航审计（只读）：断链/重复/快捷方式指向 | `shortcuts.json`、`AUDIT_t27_20261130.md` |
| `t31_hpc_env/` | WHU-HPC 环境检查（只读）：分区/限额/软件/计费/探针 | `hpc_env_check.json`、`HPC_ENV_REPORT.md` |
| `wp0b_opt_qc/` | `opt_converged` 三态重判（60 腿全 UNKNOWN）；strict-table 审计 | `opt_converged_tristate_audit.csv`、`wp0b_summary.json` |
| `wp0c_dec_adiabatic/` | DEC\|M "adiabatic" 声明撤回 + 热力学定义账本 | `DEC_M_adiabatic_withdrawal.json` |
| `wp0d_hold_adjudication/` | C17 元数据版本化修正、C04 对账、扩展集 24 位置矩阵 | `c17_metadata_correction_v1.json`、`extension_label_matrix_24_v2.csv` |
| `wp0e_label_discrepancy/` | 冻结标签与文档化规则的差异登记 | `label_discrepancy_ledger.csv` |
| `AUDIT_t25_20261130.md` | t25 对 v2 的整体审计（4 缺口与逐条复核） | 顶层文件 |

## 4. 当前入口 vs 历史入口

- **当前权威入口**：`a00_v2_recheck_20261128_codex_v2/FINAL_SHA256_MANIFEST.json`
  （28/28 匹配，`protection_flags` 三项 true）。
- **历史/保留入口**：`a00_v2_recheck_20261128_codex/`（第一版，保留以支持回溯；不删）、
  `a00_v2/SHA256SUMS.txt`（旧 pin，保留作对比，见 `SHA256SUMS_CHANGE_LOG.md`）。
- **权威裁决文件**：`evidence/source_snapshots/snapshot_20261124/historical_reconciliation/post_drift_reference/files/FINAL_VERDICT.json`
  （sha256 `f82896ff…`；`work/` 下的活文件被 `.gitignore:76 work/*` 忽略，不能作为仓库可审计副本）。

## 5. 科学闸门（不在本层放宽）

| 闸门 | 状态 |
|---|---|
| `CHEMICAL_IDENTITY_AUDIT` | **PASS** |
| `EVIDENCE_RECORD_AUDIT` | **HOLD** |
| Gate 1 | **NOT CLOSABLE** |
| C26 | **CLOSED** |

本层任何文件都不得被用来把上述状态"升级"；v2 只做核对与登记。

## 6. 使用方式（只读校验）

```bash
# 1) 校验 a00_v2 当前 SHA 清单（本目录，13 条）
cd outputs/physics_completion_v2/a00_v2
python - <<'PY'
import hashlib, pathlib
bad = 0
for line in pathlib.Path("SHA256SUMS_20261201.txt").read_text(encoding="utf-8").splitlines():
    if line.strip():
        pin, rel = line.strip().split("  ", 1)
        got = hashlib.sha256(pathlib.Path(rel).read_bytes()).hexdigest()
        bad += got != pin
print("mismatch:", bad)
PY

# 2) 校验重核终检
python -c "import json;d=json.load(open('a00_v2_recheck_20261128_codex_v2/FINAL_SHA256_MANIFEST.json'));print(d.get('summary') or list(d)[:5])"

# 3) 生成器 --check（迁移入库后）
python scripts/production/validation/build_a00_v2_recheck.py --check
```

## 7. 已知缺口（t25 审计，2026-12-01 状态）

| # | 缺口 | 状态 |
|---|---|---|
| 1 | `FINAL_VERDICT.json` 仍是 `2.906 < 3.851` 的不可比算子；改写件未落到 verdict 文件 | **已修（t35）**：`final_verdict_v2/FINAL_VERDICT_v2.json` 为 append-only 取代版（T1 改 `TOP2_STABLE_THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS`，旧值留在 `superseded_v1`；附 26 条主张登记与审计追踪）；v1 原位未改，`--check` 逐字节复算通过 |
| 2 | `a00_v2` SHA 清单 2 处不符 | **本次已修**：新增 `SHA256SUMS_20261201.txt`（13/13 匹配）+ `SHA256SUMS_CHANGE_LOG.md`（保留旧 pin 对比） |
| 3 | `a00_v2_recheck_*` 生成器不在仓库内（`work/a00_v2_recheck_20261128_codex/finalize_recheck.py` 等） | **未完成**；迁移方案：复制 4 个脚本到 `scripts/production/validation/`、按 t20 登记 registry/docs/SCRIPT_INDEX、补测试 |
| 4 | 无顶层 README / 未在 docs/65 §1 登记 | **本次已修**：本文件 + `docs/65_repo_layout.md` §1 `outputs/` 子目录条目 |

## 8. 变更记录

- 2026-12-01（t35）：新建 `final_verdict_v2/`（`FINAL_VERDICT_v2.json` + `v1_vs_v2_compare.csv` +
  `AUDIT_FINAL_VERDICT_V2.md` + `SHA256SUMS.txt` + 生成器 `build_final_verdict_v2.py`），
  修 #1（T1 取代落地、v1 未改，`--check` 4 文件逐字节可复算）；README §7 的 #1 状态同步更新。
- 2026-12-01（t34）：创建本 README；新增 `a00_v2/SHA256SUMS_20261201.txt` 与
  `a00_v2/SHA256SUMS_CHANGE_LOG.md`（修 #2、#4）；#1/#3 见 §7 与 t34 报告。
- 2026-11-30（t25）：对 v2 全量审计，产出 `AUDIT_t25_20261130.md`（4 缺口）。
