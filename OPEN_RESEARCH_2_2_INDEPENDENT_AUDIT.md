# OPEN RESEARCH 2.2 独立复审（OPEN RESEARCH 2.3 / WP2301–2302）

- 日期：2026-12-18；基准：2.2 最终 `802bb9a`；零新计算（复算）
- 脚本：`build_open_research_2_3_wp2301_2304_audit.py`
- 输出：`outputs/physics_completion/open_research_2_3/wp2301_20261218/`、`wp2302_20261218/`

## 1. 数字复算（全部通过）

| 量 | 2.2 报告 | 本次复算 |
|---|---:|---:|
| Pair A 静态 Pearson | −0.9806 | −0.9806 |
| Pair A 响应 Pearson | −0.3702 | −0.3702 |
| 公式 ρ（SNR/rδ） | −0.3702 | −0.3702 |
| signed SNR | −0.6424 | −0.6424 |
| rδ | 0.2573 | 0.2573 |
| TMP C_ref_D | +0.2529 | +0.2529 |
| TMP C_stat_D | −0.0107 | −0.0107 |
| TMP 历史 D_ens | −0.2422 | −0.2422 |
| OR-P5 E1 n | 51.47 | 51.47 |
| OR-P5 E2 n | 76.14 | 76.14 |
| 2.2 batch1 ORCA 作业 | 84 ok | 84 ok（raw）；ledger 100 行（84+16）|

## 2. 100 个 ORCA 作业的物理合法性（WP2302）

- 100 个 `job.out`：**98 terminated normally + SCF converged**；2 个失败
  （AN_anion_water、DME_anion_water，SCF 未收敛）；GP 84/84 + wp5diag 14/16。
- 自旋污染检查：开壳层（mult>1）的 ⟨S²⟩ 若偏离 0.75 超过 0.1 则标记——**0 个**。
- 电荷/电子数一致性：100 个作业均有 charge/NEL/NTotal 字段，未发现不一致。
- **normal termination ≠ 物理合法**：
  - 2.2 的 Li⁺/Na⁺/cation 对照是“电荷态/溶剂化共同势移”，本身通过 SCF 合法性；
  - 2.2 的“点电荷”不是量子体系（无电子），物理上不等于 Li⁺；
  - 2.2 的 anion water 失败是数值失败，不是 EA 标签；
  - 2.2 的 WP5 诊断：gas EA<0（非束缚）+ STAB stable 不矛盾（STAB 是波函数稳定，不是热力学稳定）。
- WP2302 输出 `wp2302_job_validity.csv`（100 行）记录每个作业的 terminated/SCF/charge/mult/
  NEL/NTotal/S²/HOMO/LUMO/cavity/pointcharge/SMD 等。

## 3. P3.1 预测的证据等级

- P3.1 原文（2.1 冻结）：外部 +1 点电荷在 Li 位置产生比真实 LiM+ 小 ≥1.0 eV 的 HOMO 响应。
- 2.2 检验：6 分子，Li − point charge = 3.0–4.4 eV → PASS。
- **证据等级**：新计算验证（new calculation），**不是**独立分子验证（6 分子与 2.2 同批）、
  **不是**独立方法验证（同 r2SCAN-3c 家族）、**不是**独立实验。
- 2.3 WP2305 进一步显示：匹配空腔的点电荷仍不能复现 Li⁺（因为点电荷不参与 SMD 反应场），
  因此 P3.1 的 PASS **不能**解释为“Li 特异性已被证实”；它只证实“点电荷模型 ≠ 真实离子”。
- P3.1 不修改原定义/门槛；状态保持 PASS（按原判据），但证据等级需降级说明。

## 4. 结论

- OR23-G0：**PASS**（数字复算全部一致；作业状态清楚；P3.1 证据等级已审计）。
- 提醒：2.2 的“Li 特异性不可识别”结论不变；2.3 的 ghost/高层级/参考审计继续。
