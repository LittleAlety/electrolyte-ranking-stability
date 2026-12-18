# CONFORMATIONAL_SUFFICIENCY_C3_REPORT — OPEN RESEARCH 2.4 (WP2448)

- 日期：2026-12-18
- 状态：**C3 NOT EXECUTED**；C2 仍 **PROVISIONAL**；`pool_limited` 未解。
- 这是显式的未完成声明，不是新结果。

## 1. 历史状态（保留）

- 2.1/2.2：C0→C1 的参考选择是主因；C1 与 C2 的 Top-6 相同；C1→C2 有 3/66 细翻转；
  构象池有限（pool_limited）。
- 2.3：C3 未启动；2.2 的 C2 结论保留 PROVISIONAL。
- 2.4：未执行 C3（预算优先给 WP2433 显式第一壳层、WP2446 DEC、WP2450 AN/DME 重试）。

## 2. 冻结预测状态

- P2.2-5（C3 扩展构象搜索会让 4–6 个测试体系中至少 2 个的 G_min 降低 >0.05 eV）：
  **NOT_TESTED**。原文与阈值不变（`INDEPENDENT_PREDICTION_REGISTER_2_2.csv`）。
- C3 验收门（2.4 OR24-G7）：**NOT_ACHIEVED**。

## 3. C3 最小设计（保持可执行）

1. 4–6 个体系（DMC、DME、AN、DMF、TMP、HEX 中选）。
2. xTB GFN2 构象搜索 + 去重；保留全部候选几何与能量。
3. 对 Top 构象做 ORCA r2SCAN-3c SP（必要时 wB97X-D4/def2-TZVPD 复核）。
4. 比较 C1/C2/C3 的 Boltzmann 加权响应：G_min、ΔHOMO、Δcore、Δα_iso。
5. 判定：至少 2/6 体系 G_min 降低 >0.05 eV = PASS；0/6 = FAIL；其余 = 边界。
6. 报告构象数、去重阈值、能量窗、Boltzmann 温度。

## 4. 不能声称

- 不能声称"构象充分"；不能把 C2 当最终系综；不能把 C1/C2 的 Top-6 一致当作 C3 的证据。
- 在 C3 完成前，M18 conformer ensemble = blocked_compute。
