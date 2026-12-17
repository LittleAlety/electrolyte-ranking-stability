# MANY_BODY_RESPONSE_REPORT — OPEN RESEARCH 2.2 (WP6)

- 日期：2026-12-17
- 数据：2.1 WP7 审计（C2 LiMR、S2/S4 method axis、C1→C2、step0）；本阶段未做新的多体计算
- 状态：C2 仍 **PROVISIONAL**；DEC LiMR+ **未补**；非加和 **NOT_IDENTIFIABLE**。

## 1. C2 现状（复算自 2.1）

| 分子 | S_Li implicit | S_LiR explicit | Δ | status |
|---|---:|---:|---:|---|
| DEC | 8.448 | NA | NA | MISSING_STATE |
| DME | 7.621 | 7.407 | −0.214 | COMPUTED |
| DOL | 7.407 | 7.585 | +0.178 | COMPUTED |
| SL | 8.251 | 7.543 | −0.708 | COMPUTED |

- DME|DOL 稳健翻转（|Δ|=0.178>0.05）；DOL|SL |0.042|<0.05 仍 UNSOLVED。
- C2 比 C1 多一个 DME，组成不同；不是纯“隐式 vs 显式”溶剂化自由能。

## 2. S2/S4 方法敏感性（2.1）

- 冻结几何 SP：S2=wB97X-D4/def2-TZVPD，S4=PBE0-D4/def2-TZVPD；
  D 变化 0.36–1.49 eV，h_method 0.18–0.74 eV；
  配对层面 DEC|SL 的 D 由 +0.957 变为 −0.169（符号翻转）；DME|DOL 同号。
- 含义：C2 排序/响应不是 method-robust；不能 certified。

## 3. DEC LiMR+ 缺失（下一步最小补计算）

- DEC `s_lir_ens_table` 状态 `MISSING_STATE`：LiMR+ 无可接受极小点。
- 原始 tier1_package/DEC_LiMR_plus 有 job.inp/geom.xyz（wB97X-D4 def2-TZVPD Opt
  VeryTightOpt AnFreq SMD(acetonitrile)），但未完成/无 OptAnFreq 结果。
- 最小补计算：DEC_LiMR+ 的 Opt+AnFreq（保留原协议），然后 DEC LiMR_2plus 已有；
  生成 S_LiR；再做 S2/S4 method audit。**本阶段未启动**（在授权/预算评估后）。
- 需要记录：几何来源、虚频、SCF 收敛、与 DEC LiMR_2plus 的组成一致性、温度/标准态。

## 4. 多体/非加和（不可识别）

- 无 A/B/AB 同参考态的单独显式簇能量；C1→C2 只是单增量；配位数只有 1/2 两级；
  无法算 `Δ_nonadditive = Δ_AB − Δ_A − Δ_B`。
- 明确区分：
  - 几何非加和：几何弛豫后能量差；
  - 电子非加和：同几何下 A/B/AB 电子能；
  - 统计非加和：系综/热权重。
  当前三者均无同协议数据。
- 需要的最小控制：固定分子/方法，1/2/3 配位或 A/B/AB 显式簇，统一参考态/热化学/系综；
  在方法不确定性（0.36–1.49 eV）仍大于待识别多体效应时，保留 NOT_IDENTIFIABLE。

## 5. 结论

- WP6 的 2.2 状态：C2 PROVISIONAL、DEC missing、非加和 NOT_IDENTIFIABLE；无新结论。
- 不做新多体计算（本轮）；先补 DEC 与 method audit，再决定是否扩展配位/非加和计算。

## 6. DEC LiMR+ 的真实原因（2.2 复查，重要更新）

复查 `tier1_package/optanfreq_20261201/optanfreq_results_20261202.csv` 与 `OPTANFREQ_REPORT.md`：

- DEC LiMR+（`normal`，Normal tier）**已收敛并完成解析频率**，但**有 1 个虚频 −61.36 cm⁻¹**
  （`escape_r1` 为 −51.59 cm⁻¹）；最低真实模 40.88 cm⁻¹。即 DEC LiMR+ 是**鞍点**，
  不是极小点 → `MISSING_STATE` 的物理原因不只是 timeout，而是**鞍点/虚频**。
- `OptAnFreq` 各腿（VeryTight）均为 TIMEOUT；`DEC_LiMR_plus_normal` 给出 Gibbs
  −738.91769742 Eh 但 `gibbs_usable=False`。
- 影响：DEC C2 的缺失不能靠“重新跑一次相同输入”解决；需要一个**无虚频的
  DEC LiMR+ 极小点**（不同构象/配位几何/给体）或明确接受鞍点限制。
- 这也说明：即便补上 DEC LiMR+，还要检查其是否是真极小、方法敏感性是否仍大于多体效应。
