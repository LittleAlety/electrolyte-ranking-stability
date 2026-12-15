# WPB5-P3 结果：同家族四态扩展（SN / MA / THTO / DEE）

- 日期：2026-12-16
- 预注册：`docs/WPB5_P2_P3_PREREGISTRATION_20261215.md`
- 产物：`outputs/physics_completion/wpb5_p3_extension_20261215/{extension.json,cost_actual.json}`
- 作业：`5137295`（主 16 腿）+ `5139503`（2 条鞍点修复）+ `5140090`（SN/LiM_2plus 续跑）

---

## 1. 结论

| 分子 | `S_f` | `S_Li` | `D_coord` |
|---|---|---|---|
| **SN** | 9.208863 | 9.268549 | **0.059687** |
| **MA** | 7.741744 | 8.720177 | 0.978432 |
| **THTO** | 6.323584 | 7.158085 | 0.834501 |
| **DEE** | 6.874091 | 7.6073 | 0.733209 |

（参照池：主集 12 + ES/PS/HMDSO 3 + P2 4 = 19；扩后 23）

| 轴 | 名义判定 | 三向扫描 | 最终 |
|---|---|---|---|
| `S_f` | `DOES_NOT_SUPPORT` | DOES_NOT_SUPPORT / DOES_NOT_SUPPORT / MIXED | **`FRAGILE`** |
| `S_Li` | `MIXED` | MIXED / MIXED / MIXED | **`MIXED`**（三向一致） |
| `D_coord` | `MIXED` | DOES_NOT_SUPPORT / MIXED / MIXED | **`FRAGILE`** |

- `S_f`：DEE 距 VC 0.0201、MA 距 SL 0.0089、THTO 距 DMSO 0.0272（都 < h_hi）；
  SN 距 AN 0.1486（过线）。低于阈值 5/171 → 9/253（2.92% → 3.56%）。
- `S_Li`：DEE 距 DME 0.0136、MA 距 EC 0.0134、THTO 距 DMSO 0.0083；SN 距 FEC 0.0766。
  成对比例反而下降（12/171 → 15/253，7.02% → 5.93%），故为 **MIXED**（三向一致）。
- `D_coord`：SN 的 `D_coord = 0.0597` 远低于主集最小值（0.395），是一个全新低端；
  MA 0.978 过线，但 THTO 0.8345 / DEE 0.7332 都落在既有分子旁。**MIXED / FRAGILE**。

---

## 2. 计算过程中的 3 处问题（都已修复，最终全为 0 虚频）

| 问题 | 处理 |
|---|---|
| MA/LiM_plus 频率 **−52.6 cm⁻¹** 虚频 | 沿虚频模态移 0.30 Å → Opt+Freq → **0 虚频** |
| THTO/LiM_plus 频率 **−49.05 cm⁻¹** 虚频 | 同上 → **0 虚频** |
| SN/LiM_2plus Opt 跑满 50 步未收敛（`maximum cycles`） | 从第 50 帧续跑（MaxIter 200）→ 收敛 → 频率 **0 虚频** |

**观测**：与 P2 一致——Li 阳离子态在 TZVPD 下更容易出现虚频/鞍点（P2 修了 4 个、P3 修了
2 个），全部通过"沿虚频模态位移 + 重优化"修复。

---

## 3. 成本

`cost_actual.json`（`core_hours = sacct TotalCPU / 3600`）：

| 作业 | 内容 | core-h |
|---|---|---|
| 5137295 | P3 主阵列 16 腿（`_3` SN/LiM_2plus 跑满步数 FAILED） | **45.933** |
| 5139503 | 2 条鞍点修复（MA、THTO 的 LiM_plus） | 4.940 |
| 5140090 | SN/LiM_2plus 续跑 Opt + 频率 | 0.973 |
| **合计** | | **51.845** |

预注册估计 80–160（中心 120），实际 **51.8**——**远低于**估计，与 P2（208.5）形成鲜明对比：
P3 四个分子都是 10–16 原子的刚性小分子，而 P2 的 TEGDME 是 38 原子、12 个可旋转键的
柔性链。

---

## 4. 累计（P0–P3）

| 阶段 | 分子 | 结果 | 成本 core-h |
|---|---|---|---|
| P0 | ES/PS/HMDSO free 对 | `S_f` **DOES_NOT_SUPPORT** | 75.584 |
| P1 | ES/PS/HMDSO Li 对 | `S_Li`/`D_coord` 名义否定、FRAGILE | 49.055 |
| P2 | FEC/VC/EA/TEGDME 四态 | `S_f`/`S_Li` 否定(FRAGILE)、`D_coord` MIXED | 208.516 |
| P3 | SN/MA/THTO/DEE 四态 | `S_f` FRAGILE、`S_Li` MIXED、`D_coord` FRAGILE | 51.845 |
| **合计** | | **没有一条轴变成"支持扩池"** | **385.000** |

- 只有 P3 的 `S_Li` 是唯一一个三向一致的 `MIXED`（不是否定，但也不是支持）。
- 没有任何一次扩池在任意轴上给出 `SUPPORTS_EXPANSION`。
