# WPB5 价格感知采集（price-aware acquisition）结果

- 日期：2026-12-15
- 预注册：`docs/WPB5_PRICE_AWARE_PREREGISTRATION_20261215.md`
- 新增脚本：`analysis/run_wp5_price_aware_replay.py`（纯计算，无 ORCA）
- 产物：`outputs/.../wpb5_full12_20261211/price_aware/{AB_round_summary.csv,price_aware_report.json}`

---

## 1. 结论

在冻结的 12 分子池上，新基线 `price_aware`（`ranking_aware` 的 top-k 熵 ÷ 实测 label
成本）**没有全面胜过 `ranking_aware`**：

| 对照臂 | 格数 | `LOWER_COST` | `NOT_DEMONSTRATED` |
|---|---|---|---|
| `ranking_aware` | 8（2 task × 4 models） | **0** | 8 |
| `uncertainty` | 8 | **2**（A 轴 `krr_rbf`、`gpr_rbf`） | 6 |

所有 16 格 `n_success = 20/20`（两臂都在 20 个 repeat 内达标），所以失败不是覆盖率
问题，而是**成功成本没有压到 0.8 倍以下**。

- 对 `ranking_aware`：成本比 0.80–1.00（A 轴）/ 0.88–1.00（B 轴），未达预注册的
  `≤ 0.8` 门槛。
- 对 `uncertainty`：A 轴 `krr_rbf` 0.48、`gpr_rbf` 0.47 → `LOWER_COST`；
  其余 6 格 0.82–1.01 → 未达。
- 即：价格感知**能省掉 uncertainty 的浪费**（它不看价格，会买贵的分子），但
  **打不过本来就更好的 ranking_aware**。

---

## 2. 成功成本（中位，core-h）

```
prerequisite (task B, free 对全池) = 48.304

cell                                       price_aware   ranking_aware/uncertainty
A | knn_baseline | ranking_aware              21.948          21.948
A | knn_baseline | uncertainty                21.948          23.024
A | ridge_std    | ranking_aware              21.066          21.139
A | ridge_std    | uncertainty                21.066          23.373
A | krr_rbf      | ranking_aware              18.194          21.927
A | krr_rbf      | uncertainty                18.194          38.261  ← LOWER_COST
A | gpr_rbf      | ranking_aware              18.194          22.660
A | gpr_rbf      | uncertainty                18.194          38.979  ← LOWER_COST
B | knn_baseline | ranking_aware              84.325          84.325
B | knn_baseline | uncertainty                84.325          83.655
B | ridge_std    | ranking_aware              78.298          84.399
B | ridge_std    | uncertainty                78.298          81.890
B | krr_rbf      | ranking_aware              80.960          90.990
B | krr_rbf      | uncertainty                80.960          99.428
B | gpr_rbf      | ranking_aware              80.960          91.827
B | gpr_rbf      | uncertainty                80.960          99.019
```

成功定义沿用停止预算门槛：`O_3 ≥ 2/3` 且 `R_3 ≤ 0.10 eV`；成本用实测 AnFreq 基
（label = 证据 pass + 重复 pass）重算，含 task B 前置。

---

## 3. 实现要点

- **不改冻结文件**：导入冻结的 `run_wp5_AB_replay`，把 `Acquirer` 子类化出
  `price_aware`（同一 top-k 熵 ÷ 价格）；冻结的 `knn_v1/`、`model_v2/` 表只读。
- **成本口径**：冻结回放的 `total_core_hours_incl_prerequisite` 是空的（按旧账本
  定价），所以两臂成本都从 queried 集合用实测基重算。
- **variant 维度**：成本 key 带 variant，避免 `knn_v1` 与 `model_v2` 的候选行在同一
  key 上叠加。

---

## 4. 这个结果说明什么

- 与 G3 复核一致：价格差距确实存在（14.4×），但**把价格放进采集公式**并不自动带来
  优势——相对"排名感知"这个更强的基线，收益被它的信息效率抵消。
- 唯一确实的收益是打在 `uncertainty` 上：不看价格的 `uncertainty` 会追着高不确定
  但昂贵的分子跑，价格感知把它砍半。
- 这是一个**描述性**结果（20 repeats、单池、单冻结版本），不是显著性结论。
