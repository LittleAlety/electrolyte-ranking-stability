# OPEN RESEARCH 2.3 FINAL REPORT — Electrostatic Reference, Electronic-State Validity and Transferability of Molecular Response

- 日期：2026-12-18
- 基准：Repo A `802bb9a`（2.2）；第二仓库 `cdf8f7e`（design05，只读）
- 本阶段计算：**20 个新 ORCA 作业**（WP2305 ghost 匹配 12 + WP2309 高层级 8）
  + 2.2 的 100 个（复核）；不启动 552 全批/77–105 确认/T6。
- 历史负结果全部保留。

## 0. 执行总览

| WP | 内容 | 结果 |
|---|---|---|
| WP2301 | 2.2 独立复审 | 数字全复算；P3.1 是“新计算验证”非独立分子/方法 |
| WP2302 | 100 作业合法性 | 98 terminated+SCF；0 自旋污染；2 失败（AN/DME anion water） |
| WP2303 | 共同势移闭合 | 逐分子 `ΔHOMO=ΔCore+ΔInt` 残差 0.0；2.2 的 3.788/4.223/−0.361 是逐分子差的中位 |
| WP2304 | 电势参考理论 | 绝对轨道能/核心代理规范依赖；参考差中位 69 eV（最大 210）；轨道差/总能量差/密度差规范不变 |
| WP2305 | 匹配空腔 ghost-Li | 空腔体积与 Li⁺ 完全相同；ghost_only≈neutral；ghost_pc 仍低 ~4 eV → 空腔不解释；静态点电荷不参与 SMD 反应场 |
| WP2306 | 反应场一致性 | 点电荷不是可极化/反应场粒子；SMD 中 Li⁺ 被溶剂化 → 差异是反应场不是空腔 |
| WP2307 | 深芯参考可靠性 | 三个参考定义差异大；跨金属参考不可比 |
| WP2309 | 高层级方法 | wB97X-D4/def2-TZVPD 复现共同势移（DMC/DME：dCore 4.25/4.25，dInt −0.41/−0.50） |
| WP2310 | 离子特异性 | Na≈Li（≤0.2 eV）；K 未做 |
| WP2312 | 外场 | `%scf EField` 可行；系统扫描未做 |
| WP2315/2316 | 响应理论 | SNR/Λ/c 完整式；均值≠相关；边界行为 |
| WP2318 | 冻结预测 | 15 条（2.1 9 + 2.2 6）状态汇总；P3.1 证据等级审计 |
| WP2319/2320 | DEC | 鞍点 −61.36 cm⁻¹ 确认；未找到新极小点 |
| WP2322/2323 | 构象 C3 | **C3 NOT EXECUTED**；C1≈C2 Top-6 但 3/66 翻转 |
| WP2324/2325 | 电子态 | 2.2 3 分子 diffuse+STAB；还原轴 NOT_ESTABLISHED |
| WP2326 | OR-P5 | 未启动诊断/确认 |
| WP2327/2328 | 跨仓库 | 读 design05；负结果保留；接口 2.3 |
| WP2329/2330 | 开放理论 | 竞争理论/候选新意；无统一 T5 |

## 1. 最重要新结果

1. **空腔匹配不解释 2.2 的 3–4 eV**：ghost-Li 匹配空腔体积（DMC 721.677 Å³ 完全等于 Li⁺），
   ghost_only HOMO ≈ neutral（差 ≤0.1 eV）；ghost_pc（匹配空腔 + 点电荷）仍低 ~4 eV。
   → 差异来源是**点电荷不参与 SMD 反应场**（不被溶剂化），不是空腔大小。
2. **静态点电荷不能代表真实 Li⁺**：ORCA `%pointcharges` 是静态外部电荷，无反应场/无极化。
   Li⁺ 的 SMD HOMO 上移（+3.4…4.6 eV）是带电离子在连续介质中的溶剂化（共同势移）。
3. **共同势移主导在 wB97X-D4/def2-TZVPD 复现**（DMC/DME）：dCore ~4.25 eV，dInt −0.41/−0.50，
   与 r2SCAN-3c 几乎相同（<0.03 eV）→ 非 r2SCAN 伪影。
4. **参考依赖大**：三个深芯参考中位差 69 eV（最大 210）；不存在唯一“真实 ΔV_common”；
   规范不变的是轨道差/总能量差/密度差。
5. **Na≈Li；Li 特异性仍 NOT_IDENTIFIABLE**；K/距离/方向未做。
6. **DEC LiMR+ 是鞍点（−61.36 cm⁻¹）**，不是 timeout；未找到极小点；C2 PROVISIONAL。
7. **C3 未执行**；OR-P5 诊断未启动；还原轴仍 NOT_ESTABLISHED；无统一 T5 理论。

## 2. 验收门（OR23-G0..G12）

见 `OPEN_RESEARCH_2_3_GATE_STATUS.csv`：G0 PASS、G1 PASS、G2 PARTIAL、G3 PARTIAL、G4 NOT_ACHIEVED、
G5 NOT_ACHIEVED、G6 PARTIAL、G7 NOT_ACHIEVED、G8 PARTIAL、G9 PARTIAL、G10 PASS、G11 PASS、G12 PASS。

## 3. 负结果与限制

- 见 `OPEN_RESEARCH_2_3_NEGATIVE_RESULTS.md`。
- 最关键限制：小样本（ghost 6 分子、高层级 2 分子）、仅 r2SCAN-3c/wB97X、仅 gas/water；
  未做 K⁺/距离/方向/显式壳层/密度差分/C3/OR-P5 诊断；参考定义依赖大；点电荷模型技术限制。

## 4. 后续（2.4 候选）

- 可极化/参与反应场的点电荷模型或显式环境；K⁺/距离/方向扫描；密度差分/轨道交叠；
  C3 构象搜索；DEC 新极小点；OR-P5 诊断；绝热/显式 EA；更高层级更多分子。

## 5. 交付/复现

核心文件见 §16 清单；`SHA256SUMS.txt`、`REPRODUCIBILITY_MANIFEST.json`；
新计算原始输出在 `work/or_2_3/`；台账 `HPC_RESOURCE_LEDGER.csv`（120 行，118 ok，3.017 core-h）。

## 6. 追补（WP2311/WP2312，2.3 新增 23 个 ORCA 作业）

- **WP2311 距离扫描**（DMC/DME，1.6–2.5 Å，gas/water，16 SP，全部 ok）：
  gas HOMO 随距离减小而降低（DMC −11.87@1.6 → −11.04@2.5）；water 距离依赖被屏蔽
  （−7.81→−7.63）；1.9 Å 与 2.2 E_li_frozen 一致。支持静电场/反应场主导。
- **WP2312 外场**（DMC neutral gas，F=0, ±0.005, ±0.01, ±0.02 a.u.，7 SP，全部 ok）：
  E(F)=E0−μF−½αF² 拟合 E0=−343.552358 Eh、μ=−0.005427 Eh/a.u.、α=61.02 Eh/a.u.²，
  最大残差 6.4e-6 Eh → 二阶展开在 |F|≤0.02 良好。总能量 μ/α 与 HOMO 轨道响应分开。
- 2.3 新 ORCA 总数更新为 **43**（12+8+16+7）；台账 143 行、141 ok。
