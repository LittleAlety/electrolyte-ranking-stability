# T1 头条裁决修正件（取代 `2.906 < 3.851`）

**状态：** `SUPERSEDING_CORRECTION`（append-only；**不改写**任何既有文件）
**取代对象：** `FINAL_VERDICT.json#selection_conclusions[0]` 的 `reason` 与 `#not_claimable[1].reason`
**授权依据：** A13 `operand_comparability`（`INCOMPARABLE_OPERANDS`）+ R4-01/R4-02/R4-03
**生成：** 2026-11-24 · A02

> 本文件存在的理由：`2.906 < 3.851` 已被项目自己的 A13 判为**不可比操作数**，但该判定从未被执行。
> 本文提供唯一的替代表述，并逐处点名需要被判为失效的 11 个位置。
> **不修改 `FINAL_VERDICT.json` 的原因**：该文件已在 2026-11-24 07:42 被重写一次，原始字节 `56e42784` 不可恢复，
> 并已使 6 条主张的 pin 失效；再写一次会产生无审计轨迹的第三世代。正确做法是 append-only 取代。

---

## 1. 被取代的原文（逐字保留）

```text
id: T1
scope: "main set, 12 molecules, L2 ensemble layer"
top3: ["AN", "DMC", "EC"]
kth_margin_kcal: 2.906
verdict: "TOP2_STABLE_THIRD_UNRESOLVED"
reason: "k=3 margin 2.906 kcal/mol < measured functional pairwise shift 3.851 (adiabatic) / 5.971 (vertical)"
```

```text
not_claimable:
  claim: "main-set top-3 is a stable decision"
  reason: "k=3 margin 2.906 < functional pairwise shift 3.851"
```

---

## 2. 为什么这条理由无效（三条独立理由，任一成立即推翻）

**R1 — 操作数不可比（cohort / pair / layer / operator 四项全不同）**

| 维度 | `2.906` | `3.851` |
|---|---|---|
| cohort | 主集 **12** 分子 | 方法审计 **8** 分子（`{C01,C02,C04,C08,C13,C14,C16,C17}`） |
| pair | **EC–PC**（C04–C05） | **EC–DME**（C04–C08） |
| layer | L2 系综 Gibbs 自由能 | 单构型绝热单点（S2→S4） |
| operator | 单个相邻间距 | 28 对中的**最大值** |

**R2 — 即使不管可比性，这个比较也不成立**

`3.851` 所属那一对的间距是 **37.916 kcal/mol**，比值 `3.851/37.916 = 0.102`。
在 28 对可测对上：`0/28` 符号翻转，`|shift|/|gap|` 中位 0.0900、p90 0.3565、最大 **0.4870**，
没有任何一对的位移消耗自身间距超过 50%。"全体最大值 3.851"不是一个能威胁单个间距 2.906 的量。

**R3 — 第三席自身根本没有被测量**

`METHOD_AXIS.json#functional_axis_adiabatic` 的 28 行里**没有 EC–PC 这一行**：PC（C05）从未进入方法审计 cohort。
因此 EC–PC 的泛函轴位移**不可估计**——既不能说它 UNRESOLVED，也不能说它 STABLE。
补齐它需要把 PC 加进方法审计 = **新的量化计算 = 当前未授权**。

---

## 3. 替代裁决（唯一可用的表述）

```text
id: T1
scope: "main set, 12 molecules, L2 ensemble layer"
top2: ["AN", "DMC"]
kth_margin_kcal: 2.906
verdict: "TOP2_STABLE_THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS"
reason: >
  The Top-2 ({AN, DMC}) is stable: no measured perturbation reverses either seat.
  The third seat (EC vs PC, 2.906 kcal/mol) is NOT ESTIMABLE on the method axis, because PC (C05)
  never entered the 8-molecule method-audit cohort, so the EC-PC functional-axis displacement
  does not exist in the evidence.  The figure previously used as the threat, 3.851 kcal/mol, is the
  maximum over 28 pairs of a different cohort and belongs to the EC-DME pair, whose own gap is
  37.916 kcal/mol (ratio 0.102).  On the 28 measurable pairs the functional axis consumes at most
  48.7% of a pair's own gap with 0/28 sign flips.  The comparison "2.906 < 3.851" is therefore
  INCOMPARABLE_OPERANDS (different cohort, pair, layer and operator) and must not be quoted as a
  significance, causal or stability statement.
same_cohort_operator:
  table: "outputs/physics_completion/method_audit/pair_gap_sensitivity.csv (28 pairs, adiabatic, S2 -> S4, same geometry, same basis)"
  n_pairs: 28
  n_sign_flip: 0
  abs_shift_over_abs_gap: {median: 0.0900, p90: 0.3565, max: 0.4870}
  n_pairs_consuming_gt_50pct_of_own_gap: 0
  ec_pc_row_present: false
not_estimable:
  quantity: "EC-PC functional-axis pairwise displacement"
  reason: "PC (C05) is absent from the 8-molecule method-audit cohort; METHOD_AXIS.cohort_note = 'extension six = NOT_AVAILABLE' and C05 is not among the 8"
  to_close: "authorise a new method-audit leg for PC (new quantitative computation; NOT authorised as of 2026-11-24)"
unchanged:
  - "the numbers 2.906 / 3.851 / 5.971 themselves (all three reproduce exactly)"
  - "Top-2 membership {AN, DMC}"
  - "the fact that 'main-set top-3 is a stable decision' is NOT claimable (only the reason changes)"
```

---

## 4. 必须被判为失效的 11 个位置

| # | 文件 | 行 | 现状 |
|---|---|---|---|
| 1 | [`work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json`](work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json) | 115 | `reason` 字段，T1 的唯一理由 |
| 2 | 同上 | 230 | `not_claimable[1].reason` |
| 3 | 同上 | 132 | T2 的鲁棒性句（`5.971/3.851` 与分子级量混用，另见 D15） |
| 4 | [`work/evidence18_strict_closure_20261116_codex/CLOSURE_REPORT_20261117.md`](work/evidence18_strict_closure_20261116_codex/CLOSURE_REPORT_20261117.md) | 727 | 「第 3 席在方法轴上 UNRESOLVED…3.851/5.971 > 2.906」 |
| 5 | 同上 | 1503 | 「现存的唯一理由（方法轴）…」 |
| 6 | 同上 | 1505 | 「——**大于** 2.906」 |
| 7 | 同上 | 1510 | 「第 3 席（EC vs PC，差 2.906）在方法轴上 UNRESOLVED」 |
| 8 | 同上 | 1757 | 「在方法轴上 UNRESOLVED（…3.851/5.971 > 2.906）」 |
| 9 | [`work/evidence18_strict_closure_20261116_codex/README.md`](work/evidence18_strict_closure_20261116_codex/README.md) | 17 | 「k 边界间隔 2.906 < 官能团轴成对位移 3.851」 |
| 10 | [`work/evidence18_strict_closure_20261116_codex/FINAL_CONCLUSIONS_20261117.md`](work/evidence18_strict_closure_20261116_codex/FINAL_CONCLUSIONS_20261117.md) | 293 | 「⚠ 第 3 席未解决…3.851/5.971 > 2.906」 |
| 11 | 同上 | 499 | 「第 3 席 k 边界 2.906 < 方法轴成对位移 3.851」 |
| 12 | [`work/evidence18_strict_closure_20261116_codex/CLAIM_LEDGER.csv`](work/evidence18_strict_closure_20261116_codex/CLAIM_LEDGER.csv) | 9 | `C8` 的 reason |

（第 3 行属同一缺陷的算子混用形态，一并登记，故实际是 12 个位置 / 11 处 `2.906 < 3.851` 断言。）

**已正确、无需改动的对照件：**
[`outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json`](outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json) 的
`operand_comparability` 块（:38 `value_kcal: 2.906`、:48 `value_kcal: 3.851481`、:73 `consequence`）——
它保留两个数值但**明确禁止比较**，是本修正的上游依据，不是缺陷。

---

## 5. 从此禁止的表述 / 允许的表述

| 禁止 | 允许 |
|---|---|
| `2.906 < 3.851` | `2.906 与 3.851 为不可比操作数（cohort/pair/layer/operator 四项全不同）` |
| `TOP2_STABLE_THIRD_UNRESOLVED` | `TOP2_STABLE_THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS` |
| 「第三席在方法轴上未解决」 | 「第三席的泛函轴位移未测（PC 不在 8 分子方法审计 cohort）」 |
| 「k=3 边界被方法不确定性吞掉」 | 「在已测的 28 对上，泛函轴最多消耗自身间距的 48.7%，0/28 翻转；EC–PC 那一对没有测量」 |
| 把 `2.906` 与 `4.84`（7 分子洁净子集）放进同一句 | 先声明 cohort（12 / 7 / 8），再比较同 cohort、同席位、同算子的量 |
| 「Top-3 是稳定决策」 | 「Top-2 稳定；第三席不可估计」 |

**可以保留的有界外推（必须标注为外推）：** 在已测比值包络（最大 0.487）下，2.906 的间距需要 **≥1.415 kcal/mol** 的逐对位移才会翻转；
观测到的逐对位移上限 3.851 超过它，但那个上限来自另一对分子、自带 37.9 的分母、且其自身比值为 0.102。
**这是外推，不是测量**，写入报告时必须与"不可估计"并列，不得单独出现。

---

## 6. 与 owner 裁决的关系

owner 2026-11-24 的九条裁决**没有覆盖 T1**。本修正件因此**不是**对某条 OD 的执行，而是：

- 执行 A13 已经作出、但从未落地的 `consequence`（"A09 must rebuild a same-cohort operator"）；
- 执行 R4-02 的 FAIL 处置（"把 T1 的 reason 改写为不可估计 + 同 cohort 代理证据二段式"）；
- 把一个**已被项目自己判为无效**的比较从头条位置上撤下。

**仍需一句人工裁决：** 第三席的最终措辞（`NOT_ESTIMABLE` 是否可接受为最终定论），以及是否授权为 PC 补一条方法审计腿。
在此之前，`TOP2_STABLE_THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS` 是**唯一**有证据支持的表述。
