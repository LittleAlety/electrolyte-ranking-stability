# t26 — QC 三态逻辑与测试审计

- 审计对象：`scripts/production/validation/opt_converged_qc.py`（552 行，HEAD `0c7a231`）、
  `tests/test_opt_converged_tristate.py`（44 tests）、`tests/test_wp0b2_tristate_consumers.py`（24 tests），
  以及三态在验收链上的消费端：`scripts/production/ingest/emit_wp2.py`、
  `scripts/production/analysis/build_wp2_closure.py`、`scripts/production/validation/wp2_progress.py`、
  `scripts/production/analysis/build_compute_provenance.py`、各导入器。
- 方式：只读代码与产物；每条 finding 都有可复现探针
  `outputs/physics_completion_v2/wp0b_opt_qc/t26_audit/repro_probe.py`（不写任何表）。
- 测试现状：`pytest tests/test_opt_converged_tristate.py tests/test_wp0b2_tristate_consumers.py`
  → **68 passed**（review venv 3.10.11）。

## 裁决摘要

三态（PASS / FAIL / UNKNOWN）的**方向**是对的：`is_pass()` 只认 `"PASS"`；FAIL 优先；空日志、
读不到文件、无 Opt 段一律 UNKNOWN；`classify()` 不会把"没见过的证据"变成通过。这些都有测试钉住。

但**"普通优化收敛 = 完整科学验收"这个等式目前不是靠架构挡住的，而是靠数据恰好为 UNKNOWN 挡住的**：
验收门由 `terminated + opt_converged_status==PASS + imaginary_modes==0` 三项组成，缺 SCF 收敛、
缺协议层级（VeryTightOpt）、缺身份正确性；而且门本身有三处 fail-open / 空集真空通过。另有两处
状态折算 fail-open（legacy `"pass"` 升级为 PASS；`terminated` 缺键默认为真），
以及"可进 Tier 1"的第四态不检查非正常终止与 SCF 收敛。

结论：**当前不满足"几何收敛不得自动等同科学验收"的强要求**。在 60 条生产腿的证据补齐之前，
这条等式暂时不成立；但一旦 Opt 证据落地，F2/F4/F6 会让等式悄悄成立。

## Findings

### F1（HIGH，fail-open）legacy 声称词 `"pass"` 被折算成 `PASS`

复现：
```
coerce_status('pass')  -> 'PASS'   is_pass=True    legacy_claim=CLAIMED_TRUE_UNVERIFIED
coerce_status('PASS ') -> 'PASS'   (is_pass('PASS ') 却是 False)
qc_fields({'opt_converged': 'pass'}) -> ('PASS', 'DERIVED_FROM_LEGACY_CLAIM')
qc_row({'opt_converged': 'pass'})    -> {'opt_converged': 'true', 'opt_converged_status': 'PASS', ...}
```
`LEGACY_MAP` 明确把 `"pass"` 归为 `CLAIMED_TRUE_UNVERIFIED`（声称，不是结论），
模块 docstring 也写"legacy 只是声称"。但 `coerce_status()` 先做 `upper()` 再查 `STATES`，
于是 `"pass"/"PASS "/"Pass"` 直接命中 `PASS`；`qc_fields()` 走 legacy 分支时会把它写成
`opt_converged_status=PASS`，`qc_row()` 还会顺手把 legacy 列改写成 `"true"`。
影响：任何来源表里出现 legacy `opt_converged="pass"`，就会在交付表里变成 PASS，
`build_wp2_closure.qc_ok` 与生成器验收门都以 status=PASS 为准 ⇒ 无日志证据的通过。
现状：`outputs/**` 里 5 个含该列的 CSV 实测只有 `true`(2063) / `''`(244) / `True`(74)，
**没有 `"pass"`**，所以是潜伏缺陷（latent），不是已发生的错误结论。
建议：`coerce_status` 只接受**状态列**的字符串；legacy 列走 `legacy_claim()` 分支
（`true/pass`→UNKNOWN，`false/fail`→FAIL）。补测试 `test_legacy_pass_word_is_never_upgraded`。

### F2（HIGH，fail-open）`build_wp2_closure` 把"空虚频"当"零虚频"

`scripts/production/analysis/build_wp2_closure.py:511-514`：
```python
qc_ok = all(row.get("opt_converged_status", "") == "PASS"
            and row["terminated"] == "true"
            and row["imaginary_modes"] in ("", "0")     # <-- 空串算通过
            ...)
```
复现：`{"opt_converged_status":"PASS","terminated":"true","imaginary_modes":""}` → `qc_ok=True`。
`""` 的语义是"没测到/未知"，不是"零虚频"；而 `emit_wp2.py` 的同一检查要求严格 `== "0"`，
两个验收门对同一字段口径不一致。
建议：改为 `== "0"`，并在 detail 里区分 `missing` 与 `nonzero`。

### F3（HIGH，fail-open，已知未修）`_frozen_accepted` 的 `terminated` 缺键默认为真

`scripts/production/validation/wp2_progress.py:83`：
```python
return (row.get("terminated", "true").lower() == "true" and _row_opt_pass(row))
```
复现：`_frozen_accepted({"status":"computed","imaginary_modes":"0","opt_converged_status":"PASS"}) -> True`
——**没有 terminated 证据也算正常终止**。这不是理论问题：`production_ledger.csv` 60 行
**没有任何 terminated 列**（实测 `rows carrying 'terminated'=0`），也就是说只要某行补上
`opt_converged_status=PASS`，它就会在"没有终止证据"的情况下被计入 `frozen.accepted`。
配置 `config/qc_state_machine_v1.json` 的 `terminated_field_plan` 已登记此缺陷（t14 迁移项），
但截至本审计仍在代码里。
建议：按该 plan 先做影子判定（从 canonical log 重判 terminated_status），再改读端；
在迁移完成前，`_frozen_accepted` 至少应要求显式 `terminated` 存在。

### F4（HIGH，真空通过）空集合上的 `all()` 恒真

`emit_wp2.CHECKS_BLOCK` 与 `build_wp2_closure` 的产物检查都是
`ok = all(... for r in produced_rows)`。复现：`all([]) == True`。
当账本路径写错、过滤后为空、或 `registered=0` 时，检查结果为 **true**（detail 里 `produced=0`
却 `ok=true`）。这类"零样本通过"对验收门是最危险的一种真相。
建议：`ok = bool(produced_rows) and all(...)`，或显式要求 `produced == expected`。

### F5（MEDIUM）"可进 Tier 1"的第四态不检查非正常终止与 SCF 收敛

`evaluate_hurray_strict_table()` 读 `hurray / optimization_run_done / max_cycle_warning`
与硬项（3N 模式、虚频、Gibbs、连通性），但**完全不读** `orca_terminated_normally` 与
`scf_converged`（模块内 grep 这两个字段为 0 命中），尽管 WP3 pilot 的 leg 载荷里两者都有。
复现（拿 pilot 第一条腿改一个字段）：
```
baseline                              -> CONVERGED_HURRAY_STRICT_TABLE_UNMET
orca_terminated_normally=False        -> CONVERGED_HURRAY_STRICT_TABLE_UNMET   (应为 FAIL)
scf_converged=False                   -> CONVERGED_HURRAY_STRICT_TABLE_UNMET   (应为 FAIL)
```
该状态按裁决**可以进入 Tier 1**，所以这条不是"少写一个标记"：一个非正常终止或 SCF 未收敛的腿
可以带着"可进 Tier 1"的判决往下走。
建议：把两项加入条件 1（`orca_terminated_normally is True`、`scf_converged is True`），
失败给 `HURRAY_ABNORMAL_TERMINATION` / `HURRAY_SCF_NOT_CONVERGED`（或并入 `HURRAY_MARKER_MISSING`），
并补两条回归测试。

### F6（MEDIUM）验收门缺协议层级与身份正确性

- `protocol_tier()` 的调用点实测只在审计脚本（`build_wp0b_opt_qc_audit`、`build_geometry_source_attribution`），
  **不在** `emit_wp2` / `build_wp2_closure` / `wp2_progress` 的任何验收判定里。
  即：一条 `TightOpt`（`LEGACY_PILOT`）腿只要 terminated + PASS + 0 虚频，就能通过生产验收门。
- 身份检查：`build_wp2_closure` 的 `li_states_carry_connectivity_and_identity_qc` 只要求
  `identity_label` 非空（**存在性**），不校验 `identity_class` 是否正确；`state_identity_qc.csv`
  本身没有被任何验收门消费。
建议：验收门加 `protocol_tier(level) == "FROZEN_STANDARD"`（或显式豁免名单），
并把 `identity_class`/`reduction_state_qc_status` 写进 accepted 行、至少要求非 `unknown`。

### F7（MEDIUM）`qc_fields` 接受无证据绑定的 `PASS`

`qc_fields()` 只要行里有 `opt_converged_status == "PASS"` 就直接采用，不检查 canonical log 路径、
sha256、命中标记。配置 `states.PASS.evidence_required` 要求这三样，但代码不强制。
这与本模块要修的原始缺陷（R3-C08 硬编码 true）是同一形态，只是上移了一层：
写入端只要写 `PASS` 就能通过，没有任何证据校验。
建议：PASS 必须携带 `opt_converged_log`/`opt_converged_marker`（或缺省时降级
`UNKNOWN / EVIDENCE_MISSING`），并补测试。

### F8（LOW）`classify_segments` 的顺序语义：前段 PASS 掩盖后段 FAIL

复现：`classify_segments([("local_opt","THE OPTIMIZATION HAS CONVERGED"),
("hpc_retry","GEOMETRY OPTIMIZATION DID NOT CONVERGE")]) -> PASS`。
同一段文本里 PASS+FAIL 时 `classify()` 判 FAIL（保守），两个 API 的优先级不一致。
现有导入器只把"本地 Opt 段 + HPC AnFreq 段"拼进来（后段无 Opt 结论），所以**当前无实际影响**；
但函数契约是通用的。
建议：以**最后一段有结论的判定**为准，或"PASS 之后不得再出现 FAIL 段"。

### F9（LOW）`coerce_status` 与 `is_pass` 对同一字符串不一致

`coerce_status("PASS ") == "PASS"`，而 `is_pass("PASS ") is False`。方向是安全的（门用 `is_pass`），
但两个函数对"同一个值"给出不同答案，容易在写入端/读端之间制造静默分歧。
建议：写入端 normalize 一次，或在 `is_pass` 里明确文档"必须无空白"。

### F10（LOW）`build_compute_provenance.qc_accepted` 列的口径

该列用 `is_pass_compatible()`（认 legacy `"true"`）加 `terminated=="true"`、`imaginary=="0"` 计算，
docstring 已说明这是"读历史载荷、不是验收门"。风险在**列名**：下游读者会把它当验收结论；
且它同样不含 SCF/层级/身份。
建议：改名为 `qc_accepted_historical` 并加 `basis` 列（说明依据是声称值还是日志重判）。

### F11（INFO）测试覆盖评估

68 条测试通过，覆盖得好的部分：`is_pass` 只认 PASS、FAIL 优先、空/读不到=UNKNOWN、
无 Opt 段=UNKNOWN、`qc_fields` 不升级 legacy `"true"`、`qc_row` 一致性、生成器缺列默认 UNKNOWN、
`protocol_tier` 分档、四条件矩阵（含 WP3 pilot 复现）、布尔/数值类型校验、阈值放宽检测、
配置与模块状态集一致。

缺口（与上面 findings 一一对应）：
1. 没有 `coerce_status("pass")` 用例（F1 因此未被发现）；
2. 没有 `imaginary_modes=""` 的验收门用例（F2）；
3. 没有"缺 `terminated`"的 `_frozen_accepted` 用例——现有用例都显式给了 `terminated:"true"`（F3）；
4. 没有"空产物集不得算通过"的用例（F4）；
5. 没有第四态对非正常终止/SCF 的用例（F5）；
6. 没有"验收门要求 FROZEN_STANDARD / 身份正确"的用例（F6）；
7. 没有"PASS 必须有证据"的用例（F7）；
8. 没有 `classify_segments` 顺序语义的用例（F8）。

## 对"final scientific disposition"的判断

1. **已成立**：三态本身不把"没有证据"变成通过；`UNKNOWN` 在验收门上等价于不通过；
   FAIL 优先于 PASS；60 条生产腿当前全部 UNKNOWN ⇒ `wp2_production_states_terminated_without_imaginary`
   为 false（生成器 75 checks / 1 failed），没有任何一条腿被当成验收通过。
2. **不成立**：验收门的组成不足以阻止"普通优化收敛 = 科学验收"。
   F2（空虚频通过）、F4（空集真空通过）、F6（无层级/无身份正确性）是结构性缺口；
   F1、F3 是两个仍在代码里的 fail-open；F5 让"可进 Tier 1"的第四态绕过终止与 SCF 检查。
3. **建议的处置顺序**（最小改动、可独立验证）：
   1) 先修 F1、F2、F4（纯代码 + 回归测试，不改任何冻结表）；
   2) F5 修完之前，**Tier 1 不应接纳第四态腿**（或只在四条件加上 termination/SCF 后接纳）；
   3) F3 按 `terminated_field_plan` 走影子判定迁移，不要直接改读端；
   4) F6 在验收门里加 tier 与身份，属口径变更，需 Lead 授权；
   5) F7/F8/F9/F10 作为读取端加固逐项落地。

## 证据路径

- 探针（可复跑）：`outputs/physics_completion_v2/wp0b_opt_qc/t26_audit/repro_probe.py`
- 机器可读结论：`outputs/physics_completion_v2/wp0b_opt_qc/t26_audit/t26_findings.json`
- 关联配置：`config/qc_state_machine_v1.json`（`terminated_field_plan`、`states.PASS.evidence_required`、
  `consumer_rules.downstream_flags`）
- 关联产物：`outputs/physics_completion/free_states/production_ledger.csv`（60 行，无 terminated 列）、
  `outputs/physics_completion/production/wp3_pilot_qc_v1.json`（0 PASS / 2 第四态 / 2 FAIL）
