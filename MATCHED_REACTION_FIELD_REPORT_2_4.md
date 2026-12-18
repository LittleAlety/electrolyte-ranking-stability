# MATCHED_REACTION_FIELD_REPORT_2_4 — OPEN RESEARCH 2.4 (WP2410/2409)

- 日期：2026-12-18
- 状态：**软件限制严格证明**（ORCA 6.1.1 point charge 不参与 SMD 反应场）；无新反应场匹配计算（2.3 ghost 已做过）。

## 1. 软件能力（WP2409，实测）

- ORCA：`%pointcharges`（静态外部电荷）可用；`%scf EField` 可用；`%elprop Polar 1` 可用；
  SMD/CPCM 可用；STAB 可用；`orca_eda.exe`/`orca_vpt2.exe` 存在（未测）；**无 SAPT 可执行**；
  无 "point charge in cavity with reaction field" 支持（2.3 已验证 ghost_pc 仍 ~4 eV 低）。
- 未安装：PySCF、Psi4、OpenMM、ASE、CREST（`EMBEDDING_CAPABILITY_MATRIX.csv`）。
- 结论：在可用软件内无法构造"参与反应场的点电荷"；要分离 Li 特异性需要可极化嵌入/显式环境
  或有效核势模型（未实现）。

## 2. 2.3 ghost 的复核（WP2401）

- ghost-Li 匹配空腔（DMC 721.677 Å³ = Li⁺）→ ghost_only HOMO ≈ neutral（差 ≤0.1 eV）；
- ghost + 点电荷仍比真实 Li⁺ 低 ~4 eV；点电荷不在 SMD 反应场 → 差异是反应场不是空腔。
- 2.4 不重复：保留 2.3 结论；本报告只确认软件限制与文献/方法路径。

## 3. 建议（2.5）

- 可极化嵌入/Drude/fluctuating charge（需装软件）；或有效核势 + 显式溶剂；或 EDA/SAPT（需装）。
- 在此之前 Li 特异性 NOT_IDENTIFIABLE；不把点电荷差当 Li 特异。
