# DECISION LOG — OPEN RESEARCH 2.4

- 2026-12-18: 启动 2.4；基准 Repo A `e245f91`；分支 `research/open-research-2.4`；
  第二仓库 design03/04/05 只读；design06 fetch 失败，不使用未提交内容。
- 2026-12-18: WP2401/2402（零新计算）：2.3 数字全部复算一致（143 台账行，141 ok）；
  69–210 eV 异常诊断为**参考定义混用**（TMP P 1s、Na 1s），不是代码 bug；
  同元素 C1s 中位在离子行与 all-deep 中位差中位 0.10 / 最大 0.33 eV → 采用为更稳健代理。
- 2026-12-18: 决定**不重复** 2.3 ghost 匹配；不启动 552 全批、77–105 OR-P5 确认、历史 T6；
  不修改历史负结果与冻结预测文本/阈值。
- 2026-12-18: WP2409 能力矩阵：ORCA 点电荷不参与 SMD 反应场；SAPT 不可用；
  PySCF/Psi4/OpenMM/ASE/CREST 未装 → 参与反应场的点电荷/可极化嵌入**不可用**；
  Li 特异性保持 NOT_IDENTIFIABLE，不再用同一静态点电荷方法重试。
- 2026-12-18: WP2421–2425（12 polar SP + 7 field SP）：α_iso gas→water 6/6 增大；
  DMC 三维有限场 α_iso 46.82 vs 解析 46.80；适配域 |F|≤0.02（2.3 拟合残差 6.4e-6 Eh）。
- 2026-12-18: WP2412（4 K⁺ SP）：DMC dHOMO 3.724、DME 3.572 eV → Li≈Na≈K
  （极差 0.114/0.167 eV）；不把 K dCore 参考混合读成 K 特异。
- 2026-12-18: WP2433（4 SP + xTB）：显式第一壳层 Li⁺·solvent·(H₂O)₂ 的 gas→water
  dHOMO 3.386/3.757、dCore 4.095/3.996 eV → 共同势移持续；不宣称 Li 特异/多体识别。
- 2026-12-18: WP2446（DEC）：从 −61.36 cm⁻¹ 鞍点沿虚频模 ±0.30 Å 位移做 r2SCAN-3c
  搜索 + Freq + wB97X-D4/def2-TZVPD SP：r2SCAN-3c 两侧收敛到同一局部极小（0 虚频），
  但该结构在 wB97X SP 上比鞍点高 +0.0186 eV → 方法依赖，无合法 wB97X 极小；C2 仍 PROVISIONAL。
- 2026-12-18: WP2450（AN/DME 水相阴离子重试）：2.2 的 "water" 输入实际缺 SMD(water)；
  用正确 SMD(water)+STAB 重试；DMC 对照收敛（EA +0.741 eV，复现 2.2）；AN/DME 的 SCF 收敛
  但 STAB 5 次均不稳定（无合法阴离子态）。还原轴仍 NOT_ESTABLISHED。
- 2026-12-18: 冻结预测评估：P3.1 PASS（仅新计算验证）、P2.2-2 PASS（DMC/DME 高层级）、
  P2.2-1 **FAIL**（匹配空腔 ghost_pc 仍低 2.96–5.63 eV）；其余 12 条 NOT_TESTED；
  新增 P2.4-1..6 冻结预测（不改历史）。
- 2026-12-18: 决定不执行 C3（WP2448）与 OR-P5 诊断（WP2454）、不做 A/B/AB 多体、
  不做 C2 热力学循环；预算优先给 polar/explicit/DEC/AN-DME。
- 2026-12-18: 所有 2.4 结果、寄存器、门、负结果、最终报告与测试提交并推送 Repo A 分支；
  不合并 main、不改写历史、不编辑 Repo B。
