# FINAL_VERDICT v2 审计追踪（t35）

- 生成时间（UTC）：2026-12-01T05:55:00Z
- 任务：t35（Step 8-A：t25 四缺口之 HIGH 项）；零新增电子结构计算。
- **v1 未被修改**：live 副本 `work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json`（被 `.gitignore:76 work/*` 忽略）与仓库快照 `evidence/source_snapshots/snapshot_20261124/historical_reconciliation/post_drift_reference/files/FINAL_VERDICT.json`（sha256 `f82896ff8a036d69…`，175618 B）都原样保留。

## 1. 为什么要 v2（t25 的 HIGH 缺口）

`FINAL_VERDICT.json` 的 T1 头条唯一理由仍是 `k=3 margin 2.906 kcal/mol < measured functional pairwise shift 3.851 (adiabatic)`，而项目自己的 A13 已判其为 **INCOMPARABLE_OPERANDS**（cohort 12 vs 8、pair EC–PC vs EC–DME、layer 系综 vs 绝热、operator 单间距 vs 28 对最大值）；改写件 `t1_headline_correction.json` 自 2026-11-24 存在但从未落到 verdict 文件。另：v1 活文件在 `work/` 下不可从仓库获得，仓库内仅有快照副本。

## 2. v2 做了什么（append-only）

| 位置 | 动作 | 旧值保留在 |
|---|---|---|
| `selection_conclusions[0].verdict` | `TOP2_STABLE_THIRD_UNRESOLVED` → `TOP2_STABLE_THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS` | `superseded_v1.verdict` |
| `selection_conclusions[0].reason` | 改为 A13 合规表述（Top-2 稳定；第三席在方法轴上不可估） | `superseded_v1.reason` |
| `not_claimable[1].reason` | 理由改写（claim 本身仍不可声明） | `superseded_reason` |
| 新增 `corrections_register` | 26 条主张裁决登记（来自 a02 claim_matrix） | — |
| 新增 `t1_correction` / `version_compare` / `audit_trail` / `gate_status` | 审计追踪 | — |

**未改**：所有数字（2.906 / 3.851 / 5.971 均在位）、Top-2 成员、其余 verdict 字段、四项闸门状态（CHEMICAL_IDENTITY_AUDIT=PASS / EVIDENCE_RECORD_AUDIT=HOLD / Gate 1=NOT CLOSABLE / C26=CLOSED）。

## 3. 仍需人裁决的两点（来自 t1_headline_correction）

1. 接受 `THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS` 作为最终措辞；
2. 是否授权补 PC 的方法审计腿（**新的量化计算，当前未授权**——本 v2 不发起）。

## 4. 如何复核（只读）

```bash
python outputs/physics_completion_v2/final_verdict_v2/build_final_verdict_v2.py --check
python - <<'PY'
import hashlib, pathlib
root = pathlib.Path('outputs/physics_completion_v2/final_verdict_v2')
bad = 0
for line in (root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    if line.strip():
        pin, rel = line.strip().split('  ', 1)
        bad += hashlib.sha256((root/rel).read_bytes()).hexdigest() != pin
print('mismatch:', bad)
PY
```

## 5. 文件与 pin

| 文件 | 说明 |
|---|---|
| `FINAL_VERDICT_v2.json` | 取代版（内嵌完整 v1 内容 + 两处取代 + 注册表 + 审计轨迹） |
| `v1_vs_v2_compare.csv` | 机器可读新旧对照（7 行） |
| `AUDIT_FINAL_VERDICT_V2.md` | 本文件 |
| `SHA256SUMS.txt` | 上述三个文件的 pin（另在 v2 JSON 内记录 v1 sha） |
