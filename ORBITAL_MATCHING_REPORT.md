# ORBITAL_MATCHING_REPORT — OPEN RESEARCH 2.4 (WP2403)

- 日期：2026-12-18
- 输出：`outputs/physics_completion/open_research_2_4/wp2403_20261218/wp2403_orbital_matching.csv`
- 脚本：`build_open_research_2_4_wp2403_2409.py`

## 方法

- 对 6 分子 × 7 对照的 gas/water 占据轨道做**能量+占据**的 Hungarian 最优匹配
  （在相同基组、相同电子数的同一分子/对照内）。
- 标记近简并：HOMO 附近 ±0.2 eV 内的轨道数。
- 局限：**跨基组（不同基组/不同电荷态）AO 重叠不可用**——job.gbw 未入库（.gitignore），
  无法做真正 AO 交叠矩阵；当前只做同基组能量匹配。跨环境同基组时，轨道对应可用
  能量+占据匹配；跨方法/跨基组需重新算并读 gbw。

## 结果摘要

- 42 行（6 分子 × 7 对照）；平均 |Δε| 匹配残差与近简并计数见 CSV。
- 匹配平均 |Δε|（gas→water，6 分子中位）：
  - A_neutral 0.203 eV；B_pc 0.449 eV；H_pc_far 0.241 eV；
  - E_li_frozen 4.158 eV；F_li_relaxed 4.239 eV；D_na_frozen 4.120 eV；G_cation 4.769 eV。
  → 离子体系的所有匹配轨道整体上移 ~4 eV（共同势移），不是单个 HOMO 的特殊响应。
- 每个对照都有至少 1 个 ±0.2 eV 近简并标记（42/42），因此能量匹配在这些子空间里可能误配。
- 注意：能量匹配对近简并轨道（±0.2 eV 内）可能误配；需用子空间/重叠（待做）。
