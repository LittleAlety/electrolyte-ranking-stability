# WPB5-P0 结果：3 个新家族锚点（free 对）

- 日期：2026-12-14（结果 2026-12-15 补齐）
- 预注册：`docs/WPB5_P0_PREREGISTRATION_20261214.md`（跑前写定，含修正记录）
- 产物：`outputs/physics_completion/wpb5_p0_extension_20261214/{S_f_extension.json,S_f_extension.csv,cost_actual.json}`
- 新增脚本：`analysis/build_p0_sf_analysis.py`、`extension/build_p0_extension_package.py`

---

## 1. 结论

| 分子 | 状态 | `S_f` (eV) | 最近的主集分子 | 最近邻分离 (eV) |
|---|---|---|---|---|
| **ES**（sulfite） | ok | **7.65522** | GBL (7.70303) | **0.0478** |
| **PS**（sultone） | ok | **8.570551** | DMC (8.304819) | 0.2657 |
| **HMDSO**（siloxane） | ok | **7.005357** | DOL (7.007707) | **0.0024** |

**判定：`DOES_NOT_SUPPORT`（三个扫描方向一致，非 FRAGILE）。**

预注册规则：每个新分子与主集最近邻必须 ≥ `h_hi = 0.0422 eV` 才算支持扩池。
- ES 过线（0.0478，仅高 13%），PS 明显过线（0.2657）；
- **HMDSO 与 DOL 几乎重合（0.0024 eV，比 h_hi 小 17 倍）**——它提供的分离度是零；
- 低于阈值的成对比例从 1/66 = **1.52%** 升到 2/105 = **1.90%**；
- 单构象 vs 主集系综的实测偏差 `δ = 0.0340 eV` 下正负扫描，三者**一致** `DOES_NOT_SUPPORT`
  （`sweep_lo` 时 HMDSO 仍只有 0.0364，`sweep_hi` 时 0.0317，均远低于 h_hi）。

**加这三个新家族不能改善 free 轴的可辨识性。** 这是 P0 要回答的问题的否定答案，判定干净。

> 判定只覆盖 `S_f` 轴。P0 没买 Li 标签，对 `D_coord` 或成本效益任何结论都不成立。

---

## 2. 判定细节（预注册规则逐字执行）

```
rule: SUPPORTS_EXPANSION iff 每个新分子与主集最近邻 >= h_hi 且低于阈值的成对比例不升
      DOES_NOT_SUPPORT iff 存在新分子 < h_hi 且该比例上升
      否则 MIXED；正负扫描与名义判定不一致 → FRAGILE
h_hi = 0.0422 eV（D7.3 H2 记录的 h_method 上端，非新造阈值）
δ    = 0.0340 eV（运行时实测：主集上 |单构象 S_f − 冻结系综 S_f| 的最大值，DEC）
```

| 扫描 | ES−GBL | HMDSO−DOL | PS−DMC | 低于阈值的成对 | 判定 |
|---|---|---|---|---|---|
| `sweep_lo`（−δ） | 0.0818 | 0.0364 | 0.2317 | 2/105 = 1.90% | DOES_NOT_SUPPORT |
| `nominal` | 0.0478 | **0.0024** | 0.2657 | 2/105 = 1.90% | DOES_NOT_SUPPORT |
| `sweep_hi`（+δ） | 0.0138 | 0.0317 | 0.2998 | 3/105 = 2.86% | DOES_NOT_SUPPORT |
| 判定前（只看主集 12） | — | — | — | 1/66 = 1.52% | — |

三个方向一致 → 最终判定 `DOES_NOT_SUPPORT`，不存在上一版那样的 `FRAGILE`。

### 2.1 HMDSO 的两次 Opt

| 尝试 | 结果 |
|---|---|
| 1 | Opt 跑 **7h33m**，梯度已收敛（RMS 3.6e-5 < 1e-4）但 RMS/MAX 步长判据始终未满足（0.0053 / 0.0197 vs 0.002 / 0.004）；取消。用轨迹末帧跑频率 → 1 个虚频 **−4.05 cm⁻¹** → 按主集约定（v < −1.0）判 QC 失败，该日志保留在 `work/_p0_results/HMDSO_M_plus_fallback_rejected/` |
| 2 | 从该几何、**带精确 Hessian**（`InHess Read` 该频率运行的 `job.hess`）重优化：**11 步收敛**，四条判据全 YES；频率 → 81 模、**0 虚频**、最低正频 10.03 cm⁻¹ |

`HMDSO/M` 本身干净（0 虚频，最低 10.64 cm⁻¹）。

---

## 3. 实际成本 vs 预注册

`cost_actual.json`（`core_hours = sacct TotalCPU / 3600`）：

| 作业 | 状态 | core-h | 说明 |
|---|---|---|---|
| 5112718 | cancelled | 1.823 | 第 1 次提交：链条错（AnFreq 是频率-only，跑成两次单点） |
| 5112830 | cancelled | 8.749 | 第 2 次提交：集群 python 3.9 不接受 `write_text(newline=)` |
| 5113629 | partial | 50.126 | 正确链条；其中 HMDSO/M_plus 的首次 Opt 占 **29.34** |
| 5118609 | complete | 5.481 | HMDSO/M_plus 兜底频率（有虚频，后判废） |
| 5119736 | complete | 9.405 | HMDSO/M_plus 带精确 Hessian 重优化 + 频率 |
| **合计** | | **75.584** | |

对比预注册：中心 **12.4**（区间 1.5–22），实际 **75.6**，**6.1 倍**；保留 192，剩余 116.4。

关键教训：估计失效不是费用本身，而是**一个松弛阳离子 Opt 可能永远满足不了步长判据**。
补充方案（把上一次频率的精确 Hessian 读回来）把 29.3 core-h 的绝望重试变成 4 步收敛
——这说明"优化不收敛"往往是**初猜 Hessian 差**，而不是 PES 没有极小点。

---

## 4. 过程中修掉的问题

1. **链条**：`AnFreq` 在 ORCA 6.1.1 是频率-only（1 单点 + 解析 Hessian，不优化）。
   正确链条是 `Opt → AnFreq`，不是 `AnFreq → AnFreq`。
2. **python 3.9**：`Path.write_text(newline=)` 是 3.10+；改用 `open(..., newline=)`。
3. **虚频 QC**：主集要求 0 虚频；新增门槛把任何虚频判为 `failed_qc`，避免鞍点进入 S_f。
4. **续跑**：pass1 已收敛则复用，避免下游失败重付 Opt 费用。
5. **scp 语义**：`scp -r` 到已存在目录会嵌套而非合并，导致一次"改了本地、远端没变"；
   已改为按文件更新（并由 sbatch 内的 grep 守卫拦下了那次 stale 提交）。
6. **自检**：`label_S_f_ev` 来自 `g_ensemble_eh` 而非 `g_single_eh`（8/12 分子多 member），
   预注册初稿写错，被自检抓出（最大 3.404e-02 eV）并在读任何 P0 输出之前改正。

---

## 5. 结论的含义与未做的事

- **P0 的答案是否定的**：在 free 轴上，加 ES/PS/HMDSO 不能改善可辨识性——HMDSO 与 DOL
  重合，ES 压线，只有 PS 提供明显分离。
- 因此**不应**据此扩池到 P1/P2/P3；花钱买更多同族分子不会解决分离度问题。
- 若要提升 free 轴可辨识性，需要的是**更宽的分离**（换/增候选分子），而不是更多分子。
- 未做：Li 对（P1）、其余同族扩展（P2/P3）、价格感知采集。均未授权、未运行。
