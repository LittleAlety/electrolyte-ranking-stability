# WP6 LiMR 系综协议（方案 B）结论

> **修正记录（2026-12-16）**：本文件 §2.1 的两对差值与 §3 的结论 2 存在算术错误，
> 现按同目录 `s_lir_ens_table.csv` 的 `S_LiR_ens` 值重新计算并更正：
> - `DME | SL`：`-0.1262` → **`-0.135925`**（7.407190 − 7.543115）
> - `DOL | SL`：`+0.0520` → **`+0.042244`**（7.585359 − 7.543115）
> - `DME | DOL = -0.178169` 原本正确，未变。
>
> 由此原结论「三对全部拉开到 0.05 eV 以上」**不成立**：只有 DME|DOL 与 DME|SL
> 超过 0.05 eV；**DOL|SL = 0.0422 eV 仍低于 0.05 eV 数值地板**，该对仍是 UNSOLVED。
> 另：DOL|SL 从单构象 +0.0461 到系综 +0.0422 是**略缩小**，不是放大。
> 自动生成的 `WP6_S_LiR_ENS_REPORT.md` 的成对差值表本来就是正确的（-0.1782 / -0.1359 /
> +0.0422）；本次只修正了手写结论文件。

日期：2026-12-10
数据源：`ens_all_dft/`（WHU HPC，ORCA 6.1.1，wB97X-D4/def2-TZVPD，SMD(MeCN)）

---

## 1. 最终数值

### 1.1 系综 Gibbs（Eh）

| 分子 | 态 | 计入成员 | G_ens (Eh) |
|---|---|---|---|
| DOL | plus | 3 | −584.94883394 |
| DOL | 2plus | 2 | −584.67007714 |
| SL | plus | 3 | −1022.53190607 |
| SL | 2plus | 2 | −1022.25470169 |
| DME | plus | 1 | −625.47697213 |
| DME | 2plus | 4 | −625.20476293 |
| DEC | plus | 0 | —（无 DFT 极小点）|
| DEC | 2plus | 3 | −738.64344370 |

### 1.2 S_LiR_ens = G_ens(2+) − G_ens(+)

| 分子 | S_LiR_ens (eV) | 状态 |
|---|---|---|
| **DOL** | **7.585359** | COMPUTED |
| **SL** | **7.543115** | COMPUTED |
| **DME** | **7.407190** | COMPUTED |
| DEC | — | `MISSING_STATE`（SADDLE_PERSISTS）|

---

## 2. 与 t43 单构象口径（S_LiR_single）的对比

| 分子 | t43 `S_LiR_single` (eV) | 本次 `S_LiR_ens` (eV) | 差值 |
|---|---|---|---|
| DOL | 7.559405 | **7.585359** | +0.0260 |
| SL | 7.513270 | **7.543115** | +0.0298 |
| DME | 7.481352 | **7.407190** | −0.0742 |

### 2.1 成对差值——**全部放大**

| pair | t43 单构象 (eV) | 本次系综 (eV) | 放大倍数 |
|---|---|---|---|
| DME \| DOL | −0.0781 | **−0.1782** | 2.3× |
| DME \| SL | −0.0319 | **−0.135925** | 4.3× |
| DOL \| SL | +0.0461 | **+0.042244** | 0.9× |

**符号全部保持不变；DME|DOL 与 DME|SL 的绝对值增大，DOL|SL 略缩小（0.0461 → 0.0422）。**

---

## 3. 主要科学结论

1. **构象系综修正不可忽略。** DME 的 `S_LiR` 移动达 −0.074 eV，是数值地板（0.05 eV）的 1.5 倍；这直接说明 t43 用单构象做的点估计不足以支撑判决。

2. **三个原本"次序未确立"的对，在系综口径下只有 DME|DOL（0.178 eV）与 DME|SL（0.136 eV）拉开到 0.05 eV 以上；DOL|SL = 0.0422 eV 仍低于 0.05 eV 数值地板，该对仍是 UNSOLVED。** 因此不能声称「三对全部拉开」；t43 的 UNSOLVED 判定对 DOL|SL 仍然成立，对 DME|DOL、DME|SL 则说明构象采样不足是关键。

3. **DME 显著最不稳定**（S_LiR 最小，7.407 eV），比 DOL 低 0.178 eV、比 SL 低 0.136 eV。DOL 与 SL 最接近（0.042 eV，低于 0.05 eV 地板）。

4. **DEC⁺ LiMR 在 DFT 层无极小点**，这是本协议给出的又有力证据：
   - t43：两轮独立扰动（0.20 Å、0.30 Å，cos=+0.481）均回同一鞍点（MAX 0.0335 Å / RMS 0.0141 Å）
   - 本次：一个全新 GOAT 构象跑满 200 圈 Opt 仍未收敛
   - ⇒ DEC 的 `S_LiR` 应记为**不可确定**，而非取任一数值

5. **GFN2 → DFT 的势能面差异会制造鞍点。** 22 个结构中 5 个带虚频（DME+ 2 个、SL2+ 2 个、SL+ 1 个），说明 GFN2 层稳定的构象在 DFT 层常对应软模/鞍点。这是两级方法的系统性差异，不是计算错误。

---

## 4. 必须如实标注的边界

- **DEC 无 `S_LiR_ens`**：DEC⁺ 无 DFT 极小点，不能给出数值。
- **DME⁺ 系综只有 1 个成员**（t41 生产结构）；其 3 个 GOAT 构象中 2 个带虚频被排除、1 个因 ORCA 段错误未完成。因此 DME 的 `G_ens(+)` 实际等于单体值。
- **DOL_2+、SL_2+ 各仅 2 个成员**，统计量有限。
- 收敛层级为 **Normal Opt**（VeryTightOpt 对 DEC/DME/SL 实测不可达）。
- 混用 `VeryTight`（t41 生产结构）与 `Normal`（本次 GOAT 构象）两种 tier，tier 差异约 0.03 eV（下界估计）。
- `S_LiR_ens` 与 `S_LiR_single` **不可混用**；本文件只报告系综口径。

---

## 5. 已知 ORCA 缺陷（本批 2 例）

```
ORCA finished by error termination in SCF RESPONSE
  mpirun -np 8 orca_scfresp_mpi
signal 11 (Segmentation fault)
  CISDoLRCPCM / SHARK_Solve_CPSCF_Equations
```
发生在 AnFreq 的 CPSCF 求解阶段（Opt 已完成），与 t43 报告 §7.1 登记的是同一缺陷。
受影响结构（DME_plus_c3、DOL_plus_c3）的 Opt 几何仍保留，可用 `NumFreq` 或更换 ORCA 版本补算。

---

## 6. 数据位置

- HPC：`~/project/hpc_wp6_tier1/ens_all_dft/`
  - `WP6_S_LiR_ENS_REPORT.md`（自动生成的完整报告，含逐结构台账）
  - `s_lir_ens_table.csv`、`ensemble_aggregate.csv`
- 本地：`outputs/physics_completion/explicit_solvation/liMR_ensemble/`
