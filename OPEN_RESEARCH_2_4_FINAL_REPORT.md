# OPEN RESEARCH 2.4 FINAL REPORT — Gauge-Consistent Molecular Response and Ion-Specific Interaction Theory

- 日期：2026-12-18
- 基准：Repo A `e245f91`（2.3 最终）；分支 `research/open-research-2.4`
- 第二仓库：design03 `0e048bc`、design04 `f0fde1d`、design05 `cdf8f7e`（只读；design06 未使用）
- 本阶段计算：**35 个新 ORCA 作业**（33 ok + 2 failed）：
  polarizability 面板 12 + 3D 外场 7 + K⁺ 4 + 显式第一壳层 4 + DEC 4 + AN/DME 重试 3 + Polar 能力探针 1；
  xTB GFN2 几何 2 个；2.2 的 100 个、2.3 的 43 个保留。
- 历史负结果全部保留；不启动 552 全批、77–105 OR-P5 确认、历史 T6。

## 0. 执行总览

| WP | 内容 | 结果 |
|---|---|---|
| WP2401 | 2.3 独立复审 | 数字全复算；143 台账行（141 ok，2 failed） |
| WP2402 | 深芯参考异常诊断 | **参考定义混用**（TMP P 1s、Na 1s），不是 bug；同元素 C1s 离子行差中位 0.10 / 最大 0.33 eV |
| WP2403 | 轨道匹配 | 42 行；同基组能量+占据 Hungarian；全部有近简并标记；跨基组 AO 重叠不可用 |
| WP2404/2408 | 规范一致响应理论 | 观测量清单/不可声称；均值不改变 Pearson；同元素 C1s 代理 |
| WP2406/2407 | 轨道差/参考 | 离子匹配轨道整体上移 ~4 eV；C1s 估计量测试 |
| WP2409 | 软件能力矩阵 | ORCA 点电荷不参与 SMD；SAPT 不可用；无极化嵌入 |
| WP2410 | 匹配反应场 | 严格软件限制证明；无新反应场匹配计算 |
| WP2411/2412 | Li/Na/K | K⁺ dHOMO 3.724/3.572；Li≈Na≈K（极差 0.114/0.167 eV） |
| WP2415–2420 | 离子特异性理论/竞争机制 | Li 特异 NOT_IDENTIFIABLE；H-F 多机制耦合最稳 |
| WP2421–2425 | 响应张量 | α_iso gas→water 6/6 增大（+32–39%）；DMC 3D 有限场 46.82 vs 解析 46.80；|F|≤0.02 域 |
| WP2426–2432 | 张量理论/数据 | α 是总能量响应，不是 HOMO 响应；P2.4-1/5 冻结 |
| WP2433/2434 | 显式第一壳层 | Li⁺·DMC/DME·(H₂O)₂：dHOMO 3.386/3.757、dCore 4.095/3.996 eV |
| WP2435–2444 | 多体/显式环境 | 显式 cluster 支持共同势移持续；多体仍 NOT_IDENTIFIABLE |
| WP2445/2446 | DEC 极小搜索 | 鞍点 −61.36 cm⁻¹；r2SCAN-3c 局部极小（0 虚频）但 wB97X SP 比鞍点高 +0.0186 eV；无合法 wB97X 极小 |
| WP2447/2448 | C2/C3 | C2 PROVISIONAL；C3 NOT EXECUTED |
| WP2450–2453 | 电子态/还原轴 | 2.2 "water" 输入缺 SMD；重试后 AN/DME SCF 收敛但 STAB 5/5 不稳定；仅 DMC 稳定（EA +0.741 eV）；还原轴 NOT_ESTABLISHED |
| WP2454 | OR-P5 | NOT EXECUTED；未确认 |
| WP2455/2456 | 迁移理论/信息消融 | 静态 0.98 vs 响应 0.37；c-only 翻号；均值不改变 r |
| WP2457 | 模型竞争 | 18 模型 M01–M18；9 可用/部分，6 阻塞，多体不可识别 |
| WP2458/2459 | 预测管理 | 15 条历史：P3.1 PASS（新计算验证）、P2.2-2 PASS、P2.2-1 FAIL、12 NOT_TESTED；新增 P2.4-1..6 冻结 |
| WP2460–2464 | 跨仓库/新意/登记/报告 | handoff 2.4；6 条候选新意；假设/门/证据/负结果/报告 |

## 1. 最重要新结果

1. **深芯 69–210 eV 异常是参考定义混用，不是代码 bug**：TMP P 1s（−2093 eV）与 Na 1s（−1045 eV）
   把 mean 拉离 median；同样本中 TMP 行 median−mean 106.6 eV、Na 行 141.1 eV、其余 36.5 eV。
   同元素 C1s 中位在离子行上与 all-deep 中位差中位 0.10 / 最大 0.33 eV → 推荐 C1s 代理。
   不宣称唯一真实 ΔV_common；优先同 Hamiltonian 轨道差/总能量差/偶极/极化率。
2. **Li⁺ 的 ~3.8 eV HOMO 位移由电荷态/连续介质共同势移主导**，不是 Li 特异内部电子结构：
   Li/Na/K 同几何同位置 dHOMO 极差 0.114/0.167 eV；显式第一壳层水仍保留 3.386/3.757 eV；
   静态点电荷 ~0；匹配空腔 ghost_pc 仍低 2.96–5.63 eV。Li 特异 **NOT_IDENTIFIABLE**。
3. **极化率响应**：6 分子 gas→SMD(water) α_iso 全部增大（DMC 46.80→62.59，DME 57.55→77.11，
   AN 26.82→35.40，DMF 47.51→66.25，TMP 69.06→93.30，HEX 68.75→94.92 a.u.）；
   DMC 三维有限场 α_iso 46.82 vs 解析 46.80（0.04%）；二次响应在 |F|≤0.02 成立。
4. **冻结预测**：P2.2-1 **FAIL**（匹配空腔点电荷不在 1.0 eV 内）；P2.2-2 **PASS**（wB97X
   DMC/DME core/HOMO 1.11/1.13）；P3.1 仍 PASS 但仅"新计算验证"；其余 12 条 NOT_TESTED。
5. **显式第一壳层不消除共同势移**：Li⁺·DMC/DME·(H₂O)₂ dHOMO 3.386/3.757 eV、
   dCore 4.095/3.996 eV（与隐式 Li⁺ 差 0.45/0.02 eV）。
6. **DEC 仍无合法极小**：r2SCAN-3c 两侧收敛到同一局部极小（0 虚频），但 wB97X-D4/def2-TZVPD SP
   比 −61.36 cm⁻¹ 鞍点高 +0.0186 eV → 方法依赖；C2 仍 PROVISIONAL；DEC 仍 MISSING_STATE。
7. **还原轴仍 NOT_ESTABLISHED**：2.2 的 AN/DME "water" 输入实际缺 SMD(water)；
   修正后 AN/DME SCF 收敛但 STAB 5/5 不稳定；仅 DMC 稳定（EA +0.741 eV，复现 2.2）。
8. **信息消融**：静态 |ρ| 0.9806 vs 响应 |ρ| 0.3702；只保留 SNR/c 分别 −0.5405/+0.2573；
   去掉均值移动不变（−0.3702）→ 低相关不是均值截距造成；仍非独立验证。
9. **C3/OR-P5 未执行；多体 NOT_IDENTIFIABLE；无统一 T5 理论**。

## 2. 验收门（OR24-G0..G15）

见 `OPEN_RESEARCH_2_4_GATE_STATUS.csv`：G0 PASS、G1 PASS、G2 PASS、G3 PASS（同基组限制）、
G4 PASS、G5 NOT_ACHIEVED、G6 PARTIAL、G7 PASS、G8 PARTIAL、G9 PARTIAL、G10 NOT_ACHIEVED、
G11 PARTIAL、G12 NOT_ACHIEVED、G13 PASS、G14 PASS、G15 PASS。

## 3. 负结果与限制

见 `OPEN_RESEARCH_2_4_NEGATIVE_RESULTS.md`。关键限制：小样本（6 分子 panel、2 分子高层级/显式）、
仅 r2SCAN-3c + wB97X-D4/def2-TZVPD（DMC/DME/DEC）、仅 gas/SMD(water)（DEC SMD(MeCN)）；
参考定义依赖；点电荷/嵌入软件限制；AN/DME 阴离子 STAB 不稳定；DEC 方法依赖；C3/OR-P5/多体未做。

## 4. 核心交付与状态

见 `OPEN_RESEARCH_2_4_MASTER_PLAN.md` §6（30 个核心文件）、§7（12 个持久状态文件）；
`REPRODUCIBILITY_MANIFEST.json` 与 `SHA256SUMS.txt` 覆盖全部核心/状态文件。

## 5. 后续（2.5 候选）

- 参与反应场的可极化点电荷/嵌入模型（需装软件/新方法）；
- DEC 的 wB97X-D4/def2-TZVPD Opt+AnFreq（HPC）；
- C3 构象搜索；OR-P5 分阶段诊断/确认（需授权）；
- 多体 A/B/AB 最小 cluster；
- 独立分子/方法检验 P2.4-1..6；
- 2.4 的 3D 响应张量/极化的独立方法复核。
