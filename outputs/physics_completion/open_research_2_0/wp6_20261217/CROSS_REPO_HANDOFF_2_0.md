# CROSS-REPO HANDOFF 2.0 — 向 Repo B 的微观物理接口

- 日期：2026-12-17；Repo B 锚点：`617be6c`；零新计算
- 接口清单：`descriptor_catalog.csv`（22 个描述符/目标）、`microphysics_handoff_246.csv`（246 分子）、`microphysics_handoff_A23.csv`（23 分子）、`handoff_manifest.json`。

## 1. 最重要边界

1. **不宣称这些描述符能预测液相宏观性质**；液相/宏观验证属于 Repo B。
2. **不包含实验 ε 作为特征**；`microphysics_handoff_246.csv` 只有分子描述符，Repo B 自行 join 标签，避免目标泄漏。
3. 所有描述符都带：物理定义、单位、协议、适用域、成本、失效条件、目标泄漏风险、独立验证状态、证据等级。
4. A 级证据只有外部排序链（H4-1/2/3），且不是 Li 配位；OR-P5 仍 EXPLORATORY。
5. 还原轴/态合法性为 D，不得作为可靠标签；GFN2 EA 绝对符号不可用。

## 2. 描述符分组（详见 catalog）

| 组 | 描述符 | 证据等级 | 适用域 |
|---|---|---|---|
| Repo A 响应 | A_S_f, A_S_Li, A_D_coord, A_D_elec, A_D_thermal, A_D_ens | C/B | Repo A 23 |
| Repo B 轨道/方法 | B_GFN2_HOMO/LUMO/GAP, B_ORCA_DIPOLE/POLAR/ORBITALS, B_B3LYP | B | W21-246 / CORE239 |
| Li 配位 | B_GFN2_D_ORB, B_GFN2_D_IP | B | W21-246 |
| 环境响应 | B_ENV_AMP_FREE, B_ENV_AMP_LI | B | W21-246 |
| 态合法性/还原 | B_GFN2_EA, B_GFN2_STATE_LEGAL | D | W21-246（不可靠） |
| 显式壳层 | B_EXPLICIT_S_LIR | C (PROVISIONAL) | 3 分子 |
| 目标（不入特征） | B_TARGET_EPS | 目标 | Repo B |

## 3. 使用建议（Repo B）

- 用 `D_orb`、`D_IP` 做**排序/趋势**代理，不做绝对自由能或窗口。
- 用 `ORCA` 描述符（偶极/极化率/轨道）时，确认几何来源（GFN2 geometry vs ORCA opt）与层级。
- 把 `state_legality`/`EA` 只作为**带警告标志**，不进入可靠还原稳定性回归。
- 若做 ε 预测，不要把 `B_TARGET_EPS` 或任何由 ε 派生的量当特征；`microphysics_handoff_246` 已排除 ε。
- 读取后按 InChIKey join；merge 前检查 `identity_class`（含盐/离子对）。

## 4. 已知失效条件（必读）

- GFN2 绝对 HOMO/LUMO 与 ORCA 差数 eV；IP 差 ~4.8 eV（WP2A）。
- GFN2 EA 与 ORCA 符号冲突（27 中仅 9 同号）；EA/HOMO/legal 不自洽（WP2C）。
- OR-P5 的“自由能 vs 轨道”未确认；外部链只到 IP/自由能排序。
- A23 不代表 W21-246/CORE239；不要把 A23 规律外推。
- `S_LiR` 只有 3 分子且 PROVISIONAL，不是溶剂化自由能。

