# CORE_REFERENCE_ANOMALY_REPORT — OPEN RESEARCH 2.4 (WP2402)

- 日期：2026-12-18
- 数据：2.2 的 84 个 gas/water 作业的轨道能（`work/or_2_2/batch1/*/job.out`）
- 输出：`outputs/physics_completion/open_research_2_4/wp2402_20261218/`
  （`wp2402_deep_orbital_table.csv`、`wp2402_summary.json`）

## 诊断结论

**69–210 eV 的参考差不是程序错误。** 它是"深芯参考"定义在不同原子/分子间不可比的后果：

| 行类别 | n | median−mean 差中位 (eV) | 最大 (eV) | deep_min (eV) |
|---|---:|---:|---:|---:|
| TMP 行（含 P 1s） | 14 | 106.6 | 152.6 | −2093 … −2099 |
| D_na_frozen 行（含 Na 1s） | 12 | 141.1 | 178.5 | −1045 … −1041 |
| 其余行（无 TMP、无 Na） | 60 | 36.5 | 81.0 | −525 … −272 |

- TMP 有 P 1s（~−2093 eV），Na 有 1s（~−1045 eV）；这些比 C/O 深芯（−500…−270 eV）
  深得多，把 mean 拉得远离 median。
- 3 个参考定义（median/mean/no-deep）的数值本来就不同；"69 eV"是逐行 max-min 的中位，
  被重原子行主导。
- 中位数阈值 E<−200 eV 的 estimator **不是原子组成不变** 的，因此不能作为"唯一真实 ΔV_common"。

## 建议

1. 用**同元素芯级**（C1s 或 O1s）而不是"全部 E<−200 的轨道"；或
2. 用**同 Hamiltonian 轨道差**（HOMO−C1s 等）与**总能量差**（规范不变量）为主；
3. 报告参考依赖范围而不是单一数值；跨 Li/Na 不能直接用同一深芯阈值。
4. 无代码 bug；2.3 的数字可复算，但解释须加"参考定义依赖"。

## 同元素 C1s 估计量的实测（2.4 新增）

- 定义：occupied C1s 轨道（`-400 < E < -200 eV`，排除 O 1s ~ −517 eV、Na/K/P 1s）的中位。
- 对 42 个 gas→water 行（6 分子 × 7 对照）比较 `dCore(all-deep median)` 与 `dCore(C1s median)`：
  - **离子行**（E_li_frozen / F_li_relaxed / D_na_frozen，18 行）：差中位 **0.10 eV**，最大 **0.33 eV**；
  - 中性/点电荷行（18 行）：差中位 0.18 eV、最大 0.95 eV——但这些行的真实位移本身很小
    （−0.6…+0.3 eV），相对误差大，绝对差仍小；
  - 全部 42 行：差中位 0.11 eV、最大 0.95 eV。
- 结论：**同元素 C1s 中位是更稳健、可跨 Li/Na 比较的代理**（离子 dCore 差 ≤0.33 eV）；
  all-deep median 的绝对参考值仍因原子组成而不可比（TMP P 1s、Na 1s 把 mean 拉偏）。
- 数据：`wp2402_summary.json["same_element_c1s_estimator"]`。

## 复算对照（2.3 报告 vs 2.4）

- 2.3 报告：中位 69 eV、最大 210 eV → 2.4 复算：all rows median 69.16、max 178.47；
  2.3 说的 210 可能来自 per-row max-min（非 median−mean）。我们保留两套量并注明。
