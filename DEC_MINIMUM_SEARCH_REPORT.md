# DEC_MINIMUM_SEARCH_REPORT — OPEN RESEARCH 2.3 (WP2319/2320)

- 日期：2026-12-18；状态：**未获得合法极小点**（搜索诊断 + 建议）。

## 1. WP2319 鞍点分析（读原始输出）

- 来源：`outputs/physics_completion/explicit_solvation/tier1_package/optanfreq_20261201/DEC_LiMR_plus_normal/job.out`
  `VIBRATIONAL FREQUENCIES` 块：第 6 模 **−61.36 cm⁻¹**（imaginary）；最低真实模 40.88 cm⁻¹。
- 另有 `escape_r1`（−51.59 cm⁻¹）；`escape_r2` 在 AnFreq 阶段 segfault。
- 虚频模是低频配位/骨架运动（−61 cm⁻¹，低于最低真实模 40.9 cm⁻¹）；
  不能简单当“数值噪声”（−61 远大于常见数值噪声级 ~−10 cm⁻¹；相比之下 DOL+ 的 −8.24 是噪声级）。
- 结论：DEC LiMR+ 的 normal 结构是**鞍点**（真实虚频），不是极小点 → `MISSING_STATE` 的
  物理原因不只是 timeout。
- 2.2 的“鞍点”结论复核一致。

## 2. WP2320 新极小点搜索（未执行，需要计算）

- 方法：从虚频模正负方向位移（±0.1–0.3 Å），结合不同配位几何（Li 给体构型）/
  不同初始构象，xTB 预筛后 ORCA wB97X-D4/def2-TZVPD Opt+AnFreq。
- 验收：正常终止、几何/SCF 收敛、无虚频（或仅噪声级）、目标电子态合法、热力学可追溯。
- 本次未启动（预算/时间）；建议下一步在 HPC 上做：从 DEC_LiMR_plus_normal 的
  job.xyz 沿虚频模 ± 方向生成 2–4 个起点 + 不同给体配位；先 xTB 优化筛。
- 在此之前，C2 的 DEC 仍 MISSING_STATE；C2 仍 PROVISIONAL；多体非加和 NOT_IDENTIFIABLE。
- 不删除虚频、不把鞍点当极小点。
