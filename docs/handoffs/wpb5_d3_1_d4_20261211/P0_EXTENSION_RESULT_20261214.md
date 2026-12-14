# WPB5-P0 结果：3 个新家族锚点（free 对）

- 日期：2026-12-14
- 预注册：`docs/WPB5_P0_PREREGISTRATION_20261214.md`（跑前写定，含两次修正记录）
- 产物：`outputs/physics_completion/wpb5_p0_extension_20261214/{S_f_extension.json,S_f_extension.csv,cost_actual.json}`
- 新增脚本：`analysis/build_p0_sf_analysis.py`、`extension/build_p0_extension_package.py`

---

## 1. 结论

| 分子 | 状态 | `S_f` (eV) | 最近的主集分子 | 最近邻分离 (eV) |
|---|---|---|---|---|
| **ES**（sulfite） | ok | **7.65522** | GBL (7.70303) | **0.0478** ← 仅比阈值高 13% |
| **PS**（sultone） | ok | **8.570551** | DMC (8.304819) | 0.2657 |
| **HMDSO**（siloxane） | **failed_qc** | — | — | — |

**判定：`FRAGILE`。**

名义上 `SUPPORTS_EXPANSION`（两个合格分子都落在 `h_hi = 0.0422 eV` 之外，且低于阈值的
成对比例从 1/66 = 1.52% 降到 1/91 = 1.10%）；但在单构象 vs 主集系综的实测偏差
`δ = 0.0340 eV` 下正向扫描时，ES 与 GBL 的分离从 0.0478 掉到 **0.0138 < h_hi**，
成对比例升到 2/91 = 2.20% → `DOES_NOT_SUPPORT`。

三个方向不一致，按预注册降级为 **`FRAGILE`**——**扩池在 free 轴上没有被确立**。
原因不是数据差，而是 ES 正好落在判定边界上：它离 GBL 只有 1.13 个 `h_hi`，而单构象
与系综的不可比性就有 0.8 个 `h_hi`。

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

| 扫描 | ES−GBL | PS−DMC | 低于阈值的成对 | 判定 |
|---|---|---|---|---|
| `sweep_lo`（−δ） | 0.0818 | 0.2317 | 1/91 = 1.10% | SUPPORTS_EXPANSION |
| `nominal` | **0.0478** | 0.2657 | 1/91 = 1.10% | SUPPORTS_EXPANSION |
| `sweep_hi`（+δ） | **0.0138** ✗ | 0.2998 | 2/91 = 2.20% | DOES_NOT_SUPPORT |
| 判定前（只看主集 12） | — | — | 1/66 = 1.52% | — |

### 2.1 HMDSO 为什么没有 label

`HMDSO/M_plus` 的 Opt 跑了 **7 小时 33 分**，梯度已收敛（RMS 3.6e-5 < 1.0e-4）但
RMS/MAX **步长判据始终未满足**（0.0053 / 0.0197 vs 0.002 / 0.004），作业被取消。用其
轨迹最后一帧（第 55 帧）跑了频率，`ORCA TERMINATED NORMALLY`、81 个模式、**1 个虚频
−4.05 cm⁻¹**。按主集自己的约定（虚频 = v < −1.0）这是 QC 失败，因此 HMDSO 不产生
`S_f`，按预注册 §7 记为该分子的缺口，**不插值、不外推**。

`HMDSO/M` 本身是干净的：0 虚频、最低正频 10.64 cm⁻¹。

---

## 3. 实际成本 vs 预注册

`cost_actual.json`（`core_hours = sacct TotalCPU / 3600`）：

| 作业 | 状态 | core-h | 说明 |
|---|---|---|---|
| 5112718 | cancelled | 1.823 | 第 1 次提交：链条错（AnFreq 是频率-only，跑成两次单点） |
| 5112830 | cancelled | 8.749 | 第 2 次提交：集群 python 3.9 不接受 `write_text(newline=)` |
| 5113629 | partial | 50.126 | 正确链条；其中 HMDSO/M_plus 的 Opt 占 **29.34** |
| 5118609 | complete | 5.481 | HMDSO/M_plus 兜底频率 |
| **合计** | | **66.178** | |

对比预注册：中心 **12.4**（区间 1.5–22），实际 **66.2**，**5.3 倍**。保留量 192，剩余
125.8。两项须如实记录：

1. **前两次作废提交浪费 10.57 core-h**（链条错误 + python3.9 兼容）。
2. **估计失效的原因**：12.4 是从"已收敛、多为中性"的腿外推的，没有考虑一个松弛的
   阳离子 Opt 可能永远满足不了步长判据。HMDSO/M_plus 一条腿就 29.34 core-h。

---

## 4. 过程中修掉的问题

1. **链条**：`AnFreq` 在 ORCA 6.1.1 是频率-only（1 个单点 + 解析 Hessian，不优化）。
   正确链条是 `Opt → AnFreq`，不是 `AnFreq → AnFreq`。
2. **python 3.9**：`Path.write_text(newline=)` 是 3.10+；改用 `open(..., newline=)`。
3. **虚频 QC**：主集要求 0 虚频；新增门槛把任何虚频判为 `failed_qc`，避免鞍点进入 S_f。
4. **续跑**：pass1 已收敛则复用，避免下游失败重付 Opt 费用。
5. **scp 语义**：`scp -r` 到已存在目录会嵌套而非合并，导致一次"改了本地、远端没变"；
   已改为按文件更新（并由 sbatch 内的 grep 守卫拦下了那次 stale 提交）。
6. **自检**：`label_S_f_ev` 来自 `g_ensemble_eh` 而非 `g_single_eh`（8/12 分子多 member），
   预注册初稿写错，被自检抓出（最大 3.404e-02 eV）并在读任何 P0 输出之前改正。

---

## 5. 下一步（未授权、未做）

- HMDSO 需要一个真正收敛的 Opt（例如从当前帧用更稳的优化器/重算 Hessian），再跑频率；
  约 2–4 core-h。
- 由于判定是 `FRAGILE`，即使补上 HMDSO，ES 与 GBL 的边界位置也不会自动消失；
  若要真正回答 free 轴可辨识性，需要的是**更宽的分离**（换/增候选），而不是更多同族分子。
- 以上都未运行。
