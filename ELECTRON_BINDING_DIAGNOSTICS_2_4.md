# ELECTRON_BINDING_DIAGNOSTICS_2_4 — OPEN RESEARCH 2.4 (WP2450/2451/2452)

- 日期：2026-12-18
- 状态：**还原轴仍 NOT_ESTABLISHED**；本轮完成 AN/DME 水相阴离子重试（WP2450）。
- 数据：`outputs/physics_completion/open_research_2_4/wp2450_20261218/wp2450_anion_water_retry.csv`

## 1. 2.2 失败根因（审计）

- 2.2 `AN_anion_water` / `DME_anion_water` 的 `job.inp` **实际缺 `SMD(water)`**：
  输入只有 `! wB97X-D4 ma-def2-TZVPP TightSCF SlowConv STAB`，所以它们其实是"气相阴离子 + SlowConv"，
  与标签 water 不一致（`DMC_anion_water` 有 `SMD(water)` 且收敛）。
- 因此 2.2 的 "AN/DME water SCF 失败" 不能直接解读为水相阴离子不收敛。

## 2. WP2450 重试（正确 SMD(water) + STAB，DMC 对照）

- 方法：`wB97X-D4/ma-def2-TZVPP TightSCF SMD(water) STAB`，`MaxIter 500`；几何取 2.2 的
  anion_water 几何；DMC 作为对照（重算以确认可复现）。
- 结果：

| 分子 | 阴离子 SCF | STAB | 合法 EA | 备注 |
|---|---|---|---|---|
| DMC | 收敛（37 cycles） | **stable** | **+0.741 eV**（与 2.2 完全相同） | s²=0.750089；对照复现 |
| AN | 收敛（205 cycles；STAB 5 次尝试均收敛） | **unstable（5/5）** | 无 | 无合法阴离子态；中止于 LEANSCF |
| DME | 收敛（46 cycles；STAB 5 次尝试均收敛） | **unstable（5/5）** | 无 | 无合法阴离子态；中止于 LEANSCF |

- AN/DME 的 `Total Energy after SMD CDS correction` 不能当作合法 EA：STAB 失败时没有打印
  `FINAL SINGLE POINT ENERGY`，且 CDS 修正与 2.2 的 EA 口径不一致。
- gas 值（2.2，保留）：DMC −0.507、AN −0.302、DME −0.761 eV；均 STAB stable（这是
  "波函数稳定"≠"热力学束缚"）。

## 3. 解释（保守）

1. 2.2 的 "water 失败" 一部分是**输入错误**（缺 SMD(water)）；2.4 修正后 AN/DME 的 SCF 能收敛，
   但**波函数不稳定**（STAB 5 次仍 unstable）→ 在该方法/基组/几何下没有合法的水相阴离子态。
2. DMC 是唯一 STAB stable 的水相阴离子（EA +0.741 eV，与 2.2 一致）；说明环境能稳定 DMC 阴离子，
   但不能推广到 AN/DME。
3. 还原轴仍 **NOT_ESTABLISHED**：没有绝热 EA、没有显式溶剂 EA、没有自旋/电荷局域化/解离分析、
   没有 22 分子配对统计；不能把 DMC 的结果当作普遍规律。
4. 下一步：换泛函/基组/初猜（如 PBE0、def2-TZVP、HF 预收敛）、EOM-EA/ADC、显式第一壳层；
   每个失败体系不再无限重试（2.4 已用 3 个作业）。

## 4. 冻结预测状态

- P6.1（22 分子 diffuse+STAB+adiabatic EA 改变 ≥5/22 EA 符号/合法性）：**NOT_TESTED**（不是 22 分子、非绝热）。
- P2.2-3（同上）：**NOT_TESTED**。
