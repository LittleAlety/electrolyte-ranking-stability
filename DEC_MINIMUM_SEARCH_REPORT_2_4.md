# DEC_MINIMUM_SEARCH_REPORT_2_4 — OPEN RESEARCH 2.4 (WP2446)

- 日期：2026-12-18
- 状态：**仍无合法 C2 极小点**；C2 继续 **PROVISIONAL**；DEC LiMR⁺ 鞍点结论保留。
- 脚本：`scripts/production/analysis/build_open_research_2_4_wp2446_dec.py`
- 输出：`outputs/physics_completion/open_research_2_4/wp2446_20261218/`

## 1. 输入（2.3/2.4 保留）

- 鞍点：`DEC_LiMR_plus_normal`（35 原子，wB97X-D4/def2-TZVPD SMD(acetonitrile) Opt+AnFreq），
  `FINAL SINGLE POINT ENERGY = -739.175515 Eh`；虚频 **−61.36 cm⁻¹**（最低真实模 40.88 cm⁻¹）。
- 从 `job.out` 的 `NORMAL MODES` 读第 6 模（虚频），质量加权还原为 Cartesian 位移，
  最大原子位移 **0.30 Å**，生成 ± 两个起点。

## 2. 本轮计算（4 个新 ORCA 作业）

| 作业 | 方法 | 结果 |
|---|---|---|
| plus / minus | r2SCAN-3c SMD(acetonitrile) Opt | 两侧均收敛到**同一**结构/能量：−738.451752 / −738.451755 Eh（差 0.000003 Eh）；两侧几何收敛 |
| freq | r2SCAN-3c SMD(acetonitrile) Freq | 解析 Hessian；**0 个虚频**（最低模 +18.16 cm⁻¹）→ r2SCAN-3c 下的局部极小 |
| sp_wb97x | wB97X-D4/def2-TZVPD SMD(acetonitrile) SP | −739.174832 Eh |

## 3. 关键结果（方法依赖的 PES）

- 在 r2SCAN-3c 下，沿 wB97X 鞍点虚频模 ±0.30 Å 位移后，能量从“位移起点”下降 → 收敛到
  一个 r2SCAN-3c **局部极小**（0 虚频）；其 r2SCAN-3c 能量比同一位移起点的鞍点对应值低约 0.27 eV。
- 但在 **wB97X-D4/def2-TZVPD** 单点能上，该 r2SCAN-3c 极小结构为 **−739.174832 Eh**，
  比 wB97X 鞍点 **−739.175515 Eh** **高 +0.0186 eV**。
- 即：**r2SCAN-3c 的极小不是 wB97X-D4/def2-TZVPD 的弛豫下降点**；两种方法的 PES 形状不同。
  wB97X 的 −61.36 cm⁻¹ 鞍点仍成立，不能被 r2SCAN-3c 的极小“追认”为合法极小。
- 两侧（±）收敛到同一结构，说明没有找到两个不同的极小。

## 4. 结论与剩余工作

- **仍无合法 C2 极小点**（wB97X-D4/def2-TZVPD Opt+AnFreq 未完成）；C2 继续 **PROVISIONAL**；
  DEC 仍 **MISSING_STATE**；`MISSING_STATE` 不是简单 timeout（鞍点真实存在）。
- 下一步（HPC）：在该 r2SCAN-3c 候选结构上做 wB97X-D4/def2-TZVPD **Opt+AnFreq**（或从 ± 位移
  直接做 wB97X-D4/def2-TZVPD Opt），确认是否存在 wB97X 极小；若仍为鞍点，需换配位/构象起点。
- 在此之前不宣称 C2 热力学循环、不宣称多体/OR-P5 结论；P2.2-4/P7.1 仍 NOT_TESTED。

## 5. 与 2.3 的关系

- 2.3 的鞍点分析（−61.36 cm⁻¹）复核一致；2.4 新增了"r2SCAN-3c 极小 vs wB97X 单点"的
  方法依赖证据，但没有把它当作合法极小。
- 历史负结果保留：C2 PROVISIONAL、DEC MISSING_STATE、原子化/配位限制。
