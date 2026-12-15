# WPB5-P2 结果：同家族四态扩展（FEC / VC / EA / TEGDME）

- 日期：2026-12-16
- 预注册：`docs/WPB5_P2_P3_PREREGISTRATION_20261215.md`
- 产物：`outputs/physics_completion/wpb5_p2_extension_20261215/{extension.json,cost_actual.json}`
- 作业：`5124343`（主 16 腿）+ `5130846`（3 条鞍点修复）+ `5134977`（TEGDME Li 兜底）+ `5135146`（TEGDME LiM_plus 鞍点修复）

---

## 1. 结论

| 分子 | `S_f` | `S_Li` | `D_coord` |
|---|---|---|---|
| **FEC** | 8.871409 | 9.345114 | 0.473704 |
| **VC** | 6.85404 | 7.378637 | 0.524596 |
| **EA** | 7.665837 | 8.483062 | 0.817225 |
| **TEGDME** | 6.580344 | 8.371653 | **1.791309** |

（参照池：主集 12 + ES/PS/HMDSO 3 = 15；扩后 19）

| 轴 | 名义判定 | 三向扫描 | 最终 |
|---|---|---|---|
| `S_f` | `DOES_NOT_SUPPORT` | MIXED / DOES_NOT_SUPPORT / DOES_NOT_SUPPORT | **`FRAGILE`** |
| `S_Li` | `DOES_NOT_SUPPORT` | MIXED / DOES_NOT_SUPPORT / MIXED | **`FRAGILE`** |
| `D_coord` | `MIXED` | MIXED / MIXED / MIXED | **`MIXED`** |

**同家族 4 个分子没有让任何一条轴变成"支持扩池"。**
- `S_f`：EA 距 ES 仅 **0.0106 eV**、TEGDME 距 DME **0.0171 eV**（都 < h_hi）；
  成对低于阈值 2/105 → 5/171（1.90% → 2.92%）。
- `S_Li`：TEGDME 距 GBL **0.0019 eV**、EA 距 PS **0.0112 eV**、VC 距 HMDSO **0.0225 eV**；
  低于阈值 6/105 → 12/171（5.71% → 7.02%）。
- `D_coord`：**唯一 `MIXED` 且三向一致**——TEGDME 的 `D_coord = 1.791` 明显大于主集上限
  1.132（距 DEC 0.659 eV），是真正的新点；但 FEC/VC/EA 三个仍落在既有分子旁
  （0.0208 / 0.0008 / 0.0016 eV）。

---

## 2. 鞍点与修复

主计算里有 3 个态的频率出现虚频，按主集标准（v < −1.0）QC 失败：

| 态 | 虚频 (cm⁻¹) | 修复 |
|---|---|---|
| VC/LiM_plus | −79.12, −23.97 | 沿最负模态移 0.30 Å 再 Opt+Freq → 0 虚频 |
| VC/LiM_2plus | −38.46 | 同上 → 0 虚频 |
| EA/M_plus | −17.45 | 同上 → 0 虚频 |

TEGDME 两个 Li 态也遇到同类问题：
- `TEGDME/LiM_plus` 原频率有 **−18.15 cm⁻¹** 虚频 → 修复后 **0 虚频**；
- `TEGDME/LiM_2plus` 主作业到 12h wall `TIMEOUT`，改用兜底频率（从已收敛 Opt 几何）
  → **0 虚频**。

**观测**：这些 Li 阳离子态在 TZVPD 下容易落到鞍点 / 平缓模式，必须靠"沿虚频模态位移
再优化"才能得到真正的极小点。所有最终标签都是 0 虚频。

---

## 3. 成本

`cost_actual.json`（`core_hours = sacct TotalCPU / 3600`）：

| 作业 | 内容 | core-h |
|---|---|---|
| 5124343 | P2 主阵列 16 腿（含 TEGDME 两腿跑到 wall） | **170.116** |
| 5130846 | 3 条鞍点修复 | 6.611 |
| 5134977 | TEGDME Li 兜底频率（1 条取消 + 1 条完成） | 16.017 |
| 5135146 | TEGDME LiM_plus 鞍点修复 | 15.772 |
| **合计** | | **208.516** |

预注册估计 80–160（中心 120），实际 **208.5**，**1.74 倍**上限。

> 记账备注：TEGDME 两条腿各跑满 12h wall（38 原子、12 个可旋转键的柔性链），单腿
> TotalCPU 达 44–47 core-h——这是成本超预期的主因，也是"同族分子不便宜"的直接证据。

---

## 4. 未做的事

- P3（SN/MA/THTO/DEE 四态）已提交 `5137295`，正在跑。
- 不因 P2 改写 P0/P1 的判定；不合并三轴成一个布尔。
