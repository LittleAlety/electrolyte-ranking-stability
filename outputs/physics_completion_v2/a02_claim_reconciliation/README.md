# A02 — 科学主张修正与对账（`a02_claim_reconciliation`）

**角色：** A02 科学主张修正执行者
**仓库：** `E:\Claude Code\电解液溶剂-HB\电解液溶剂HB-Code`
**分支 / HEAD：** `codex/coverage-v4-freeze-20261107` / `93a09e9ab3f941599f5babeb4d6ffbb57d381110`
**解释器：** `.venv/Scripts/python.exe`
**上游权威输入：** `outputs/physics_completion_v2/a00_v2/`（A00-v2 审查报告、主张更正矩阵、owner 裁决登记、四份独立审查）
**性质：** 只读审计 + 本地工程。**未提交 HPC、未运行 ORCA/xTB、未修改任何冻结阈值、正式生产表或历史审计文件、未删除任何证据、未把 limited/provisional 升级为 accepted。**

---

## 0. 结果摘要

| 项 | 值 |
|---|---|
| 处理的主张 | **26**（`C01…C26`，即 `a00_v1_3/science_claim_correction_matrix.csv` 的原始 26 条） |
| 裁决分布 | **CONFIRMED 5 · CORRECTED 14 · WITHDRAWN 4 · HOLD 3 · BLOCKED 0** |
| 影响论文结论 | **17 条**：C01 C02 C03 C04 C06 C07 C09 C10 C11 C12 C13 C14 C15 C16 C17 C18 C23（逐条见 `claim_matrix.csv` 的 `affects_paper_conclusion`） |
| 需人工动作 | **6 条**：科学卡点 C04、C17；裁决卡点 C21；措辞裁决 C09、C10；发布动作 C18（OD-9 的提交） |
| 可零计算闭合 | **19 条**（CONFIRMED 或 CORRECTED 且 `recompute_required = no`）；26 条全部 `recompute_required = no` |
| 文档旧数字 | **37 处**（28 处 FAIL、6 处 PASS_WITH_LIMITATION、3 处 PASS 对照） |
| 对 `a02_claim_reconciliation/` 之外的写入 | **0** |

---

## 1. 交付物

| 文件 | 内容 |
|---|---|
| [`claim_matrix.csv`](claim_matrix.csv) | **26 行**主表。字段：claim_id / claim_group / a00_v2_same_id / original_statement / original_evidence / current_evidence / old_vs_new_delta / correction_reason / affects_paper_conclusion / paper_sections / recompute_required / human_adjudication_required / **verdict_type** / verdict_basis / replacement_statement / owner_ruling_ref / evidence_anchor_status / cross_ref_reviews / residual_action |
| [`claim_review.md`](claim_review.md) | 叙述层：为什么每条是这个裁决；已知问题逐条核对；为什么 BLOCKED = 0；为什么本轮不改文件 |
| [`claim_dependency_graph.json`](claim_dependency_graph.json) | 40 个节点 / 34 条边 / 6 个崩塌情景：哪条被推翻会连带影响哪些主张、哪些文档、哪个布尔量 |
| [`old_vs_new_conclusions.md`](old_vs_new_conclusions.md) | 旧结论原文 vs 新结论逐条对照，**4 条被撤回的保留原文与推翻理由** |
| [`unresolved_claims.csv`](unresolved_claims.csv) | 11 条仍未解决项，含"缺什么证据 / 什么能闭合 / 是否需要新计算 / 严重度" |
| [`stale_number_reconciliation.csv`](stale_number_reconciliation.csv) | **37 行**，逐处 `file:line` 列出旧数字、权威值、差异类别、**替换原文**、责任人、能否立即生效 |
| [`t1_headline_correction.md`](t1_headline_correction.md) / [`.json`](t1_headline_correction.json) | 已知问题 #1 的**可执行改写件**：`2.906 < 3.851` 的替代表述 + 12 个待判失效位置 + 禁止/允许表述表 |
| [`c17_seven_point_verification.json`](c17_seven_point_verification.json) | owner OD-5 要求的 C17 七点核验的机器可读结果 |
| [`stale_number_scan.json`](stale_number_scan.json) | 14 份文档的全文扫描中间结果（含权威值重算） |
| `scripts/c17_seven_point_verify.py` | 七点核验脚本（只读） |
| `scripts/stale_number_scan.py` | 权威值重算 + 旧数字扫描脚本（只读） |
| `scripts/build_a02_tables.py` | 生成三张 CSV 的确定性构建脚本 |
| [`SHA256SUMS.txt`](SHA256SUMS.txt) | 本目录全部交付物的摘要 |

---

## 2. 复现

```bash
cd 电解液溶剂HB-Code
PY=.venv/Scripts/python.exe

$PY outputs/physics_completion_v2/a02_claim_reconciliation/scripts/c17_seven_point_verify.py
$PY outputs/physics_completion_v2/a02_claim_reconciliation/scripts/stale_number_scan.py
$PY outputs/physics_completion_v2/a02_claim_reconciliation/scripts/build_a02_tables.py

cd outputs/physics_completion_v2/a02_claim_reconciliation && sha256sum -c SHA256SUMS.txt
```

`build_a02_tables.py` 自断言：26 行、裁决取值域被约束在五值内、分布可复算。

---

## 3. 三个必须最先读的事实

1. **编号冲突。** A00-v1.3 与 A00-v2 复用 `C04`/`C17`/`C26` 指向不同对象。owner 的 OD-4（EC\|LiM_2plus）与 OD-5
   （TMP\|LiM_plus）**不能**套用到本文件的 C04/C17。只有 C26 是同一件事。见 `claim_review.md` §1。
2. **OD-9 还没有真正"入库"。** `evidence/source_snapshots/snapshot_20261124/` 有 72 个原始文件、47 MB、
   `SHA256SUMS_source.txt` 齐备，但 `git ls-files evidence/` = **0**，`git status` 仍是 `?? evidence/`。
   所以 A00-v2 §8 标题里的"源文件入库"目前只兑现成"磁盘快照"。见 C18。
3. **T1 头条仍用被判无效的操作数。** `2.906 < 3.851` 在 **5 个文件、11 个行位置**（另有 1 处同源的算子混用）仍在断言；A13 早在 2026-11-22 就判它
   `INCOMPARABLE_OPERANDS` 并要求改写，但从未落地。本轮交付 `t1_headline_correction.md` 作为 append-only 取代件，
   **不就地改冻结 verdict 文件**（理由见 `claim_review.md` §5）。

---

## 4. 边界自证

- 未提交任何 HPC 作业；未运行任何 ORCA / xTB。
- 未修改 `production_ensemble_labels.csv`、`production_ledger.csv`、`production_qc.csv`、`EVIDENCE_MATRIX_18x4.csv`、
  `core18_v2_state_registry.csv`、`A13_refinement_verification.json`、`config/production_method_freeze_v1.json` 或任何阈值。
- 未修改 `FINAL_VERDICT.json` / `CLOSURE_REPORT_20261117.md` / `FINAL_CONCLUSIONS_20261117.md` / `CLAIM_LEDGER.csv` /
  `work/…/README.md`（第二次改写会销毁审计轨迹）。
- 未修改 `README.md` / `计划.md` / `docs/PROJECT_GUIDE.md` / `docs/physics_completion_final_report.md`（生成物与文档 owner 层）。
- 未删除、未移动、未 `git restore` 任何证据；未 `git add` / `commit` / `push`。
- 未把任何 `limited` / `provisional` 升级为 `accepted`；未把任何 HOLD/FAIL 改写成 PASS。
- 未对"不可估计"的量插值、补数或扩大分母。
