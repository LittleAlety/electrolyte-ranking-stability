# OPEN RESEARCH 2.2 FINAL REPORT — Mechanistic Identification and Predictive Molecular Microphysics

- 日期：2026-12-17
- 历史基准：Repo A `0fcac62`；启动时远端同步确认
- 第二仓库：`617be6c` 历史锚点 → 最新已提交 `0e048bc`（design03，只读）；未修改 Repo B
- 本阶段计算：**首批 84 个 ORCA r2SCAN-3c 单点**（6 分子 × 7 对照 × 2 环境），全部正常结束；
  其余为零新计算分析/审计/设计。未启动 552 全批、未启动 77–105 正式 OR-P5 确认。

## 0. 执行总览

| WP | 内容 | 结果 |
|---|---|---|
| **WP0** | 2.1 独立复审 | Pair A “平均截距导致相关下降”**错误已更正**（常数均值不改变 Pearson r；低相关由残差方差/协方差驱动）；M⁺=SOMO/开壳层 vs Li⁺=闭壳层；TMP/OR-P5/还原/360 复算一致；9 条预测未改 |
| **WP1** | 静电势 vs 内部重排 | 新 ORCA：Li⁺/Na⁺/cation 的 ΔHOMO ~+3.8–4.6 eV 主要是共同势移（深芯中位 Δcore ~4.2–4.8），Δinternal 仅 −0.1…−0.4 eV |
| **WP2** | 电荷/场/配位区分 | 点电荷 1.9 Å 仅 −0.4…+0.4 eV；Na⁺≈Li⁺（差 0.0–0.2）；几何弛豫 +0.1…+0.7；Li 特异性不可识别 |
| **WP3** | 迁移理论/预测 | 更正 Pair A 解释；SNR/残差框架（代数恒等式）；**P3.1 新计算 PASS**（Li−pc 差 3.0–4.4 eV）；其余 8 条仍 NOT_TESTED |
| **WP4** | 构象充分性 | C0→C1 参考选择是主因；Top-6 C1=C2；C1→C2 3/66 翻转；pool_limited 未解；C3 未执行 |
| **WP5** | 还原态诊断 | 仍 NOT established；给出 diffuse/STAB/adiabatic/explicit EA 最小诊断设计；未启动新计算 |
| **WP6** | 显式配位/多体 | C2 PROVISIONAL；DEC LiMR+ 仍 MISSING；S2/S4 0.36–1.49 eV；非加和 NOT_IDENTIFIABLE |
| **WP7** | OR-P5 分阶段 | 552 碳酸酯结构审计 552/552 ok（仅结构，不是确认）；诊断/确认设计保留 52/77/80/105；未启动正式批次 |
| **WP8** | 跨仓库接口 2.2 | L0–L4 分层、独立标记、安全子集；读取 design03（D3-G3/G5 FAIL、G6 PARTIAL、G9 第一仓库未接入） |
| **WP9** | 开放理论 | 竞争理论矩阵、已有理论区分、candidate novelty 声明（未系统查新） |

## 1. 最重要的新计算结论（首批 ORCA，6 分子）

### 1.1 “Li⁺ 大 HOMO 位移”主要是共同势移，不是内部轨道重排

- gas→SMD(water) 的 ΔHOMO（中位）：
  - E Li⁺ frozen **+3.788 eV**；Δcore median **+4.223**；Δinternal **−0.361**；
  - F Li⁺ relaxed **+4.115**；D Na⁺ frozen **+3.704**；G cation **+4.650**；
  - A neutral **−0.108**；B point charge **−0.002**；H far point charge **−0.066**。
- 即 Li⁺/Na⁺/阳离子的 HOMO 位移几乎等于深芯参考的共同移动；内部响应小且多为负。
- 这支持“电荷态/连续介质共同势”主导，而不是“Li 配位引起内部电子结构重排”的简单叙事。
- **注意**：ΔV_common 是模型内深芯代理，不是绝对静电势；依赖方法/基组/芯价空间。

### 1.2 点电荷 ≠ 真实 Li⁺；但空腔/反应场不匹配

- B_pc（+1 点电荷，1.9 Å，无 SMD 空腔）HOMO 位移仅 −0.411…+0.388 eV；
  Li⁺（同位置、闭壳层、SMD）为 +3.40…+4.57 eV；差 **3.0–4.4 eV**（P3.1 PASS）。
- 但点电荷没有 SMD 空腔/反应场，Li⁺ 有；因此差异**不能唯一**归因于 Li 特异性电子结构。
- Na⁺ 与 Li⁺ 的 ΔHOMO 几乎相同（差 −0.08…+0.20 eV）→ 不是 Li 特异；主项是电荷态/共同势。
- 几何弛豫（F vs E）使 ΔHOMO 变 +0.1…+0.7 eV（DME 最大），是小修正但非零。

### 1.3 垂直 IP 与轨道环境响应不同

- 新 ORCA 垂直 IP gas→water：DMC −2.510、DME −2.221、AN −2.953、DMF −2.584、
  TMP −1.939、HEX −2.331 eV（全部负，环境稳定化）。
- 中性 HOMO 位移只 −0.45…+0.18 eV。轨道环境响应不能当 IP/自由能响应。
- Cation 是 SOMO（开壳层），Li⁺ 是闭壳层 HOMO；二者不是同一电子态，不能混为一个“HOMO”。

## 2. 2.1 复审更正（必须保留）

- 2.1 Pair A 文档中“平均截距变化导致响应相关下降”是**错误解释**。
  常数均值移动不改变 Pearson 相关系数（中心化后 r 仍 −0.3702）；
  低响应相关来自 `sd(Δη)≈0.305`、`Cov(ΔX,Δη)=+0.0148`、`a=−1.046`；
  若 Var(η)=0 → r=−1；若 Cov=0 → r=−0.540。
- 该更正不改变 2.1 的数值结论/冻结预测；2.1 文件保留，2.2 审计为更正依据。

## 3. 竞争机制判定（当前证据）

| 机制 | 判定 | 依据 |
|---|---|---|
| H-A 净电荷/反应场主导 | **最强支持（条件）** | Li/Na/cation ΔHOMO 几乎全为共同势移；Na≈Li |
| H-B 局域电场主导 | 不足 | 点电荷只 ~0.0±0.3 eV；无 SMD 空腔 |
| H-C 诱导极化主导 | 弱 | 中性响应小；B_pc 总位移近 0 |
| H-D Li 特异性配位/电荷转移 | **不可识别** | Li≈Na；点电荷差大但空腔不匹配；无同电子态对照 |
| H-E 几何弛豫主导 | 次要 | 0.1–0.7 eV 对 4 eV 主效应 |
| H-F 多机制耦合 | 当前最稳健表述 | 共同势移为主，几何/内部/空腔为次 |

## 4. 验收目标（§5）逐项

- **A 区分部分竞争机制**：是（共同势移 vs 内部重排；电荷态 vs 点电荷；Na vs Li；几何 vs 电子）。
- **B 对至少一项冻结预测获得真实独立计算证据**：P3.1 在新 ORCA 计算 PASS（6 分子；
  新计算验证，不是独立分子/方法验证）。
- **C 建立/否定有适用域的迁移模型**：SNR/残差框架是代数恒等式；2.2 给出 Pair A 更正与
  ORCA 新证据；**没有**统一 T5 模型。
- **D 低能构象 vs 完整系综必要性**：C1 与 C2 Top-6 相同、3/66 细翻转；pool_limited 未解；
  C3 未执行。
- **E 改善还原/显式配位合法性**：未升级；给出诊断设计；C2 PROVISIONAL；DEC missing。
- **F 形成可被第二仓库检验的新信息**：L0–L4 接口 + 新 ORCA pilot 元数据；design03 负结果保留。

## 5. 后续（2.3 或专项）

1. 点电荷匹配 SMD 空腔 + Li⁺ 电子结构对照（分离“空腔/反应场” vs “Li 特异性”）；
2. 更高层级（wB97X-D4/def2-TZVPD）复核共同势移；
3. DEC LiMR+ 补全 + C2 完整 AnFreq method audit；
4. 还原态 diffuse/STAB/adiabatic/explicit EA 最小诊断；
5. C3 额外构象搜索（4–6 体系）；
6. OR-P5 诊断 12–20（需授权），不直接启动 77–105；
7. 文献系统查新（WP9）。

## 6. 交付/复现

- 核心 md/csv：本目录 14 个核心文件 + 2.2 wp 输出。
- 新 ORCA 原始输出：`work/or_2_2/batch1/<mol>/<control>_<medium>/job.out`。
- HPC 台账：`HPC_RESOURCE_LEDGER.csv`（84 行，84 ok，wall 851.8 s，core-h ~0.946）。
- 脚本：`build_open_research_2_2_*.py`（wp0_audit、wp2_controls、wp1_wp2_analysis、
  wp3_predictions、wp7_candidate_audit、ledger）。
- 测试与 Git 提交待本文件后补（见提交记录）。

## 7. 诚实结论

- 首批 ORCA 支持“电荷态/共同势移主导 Li⁺ 大 HOMO 位移”，削弱“Li 内部电子结构重排主导”；
  但 Li 特异性仍不可识别（Na≈Li；点电荷空腔不匹配）。
- 2.1 的 Pair A 均值截距解释被更正（不等于 2.1 数值错误）。
- 还原轴、非加和、C2、OR-P5 正式确认均未解决；所有历史负结果保留。
- 本阶段为“机制识别的第一步”，不是统一理论；结论仅适用 6 分子 + r2SCAN-3c + gas/SMD water。

## 8. 追加关键结果（gas 对照更新机制判定）

- Gas 中 Li⁺ 与 +1 点电荷的 HOMO 位移几乎一致（差 −0.014…+0.383 eV，6 分子）；
  Na⁺ ≈ Li⁺（≤0.2 eV）。因此 gas 的 Li⁺ 位移是静电/电荷态效应，无额外 Li 特异性。
- Water 中 Li⁺ 与点电荷差 3.0–4.8 eV，但点电荷未进入 SMD 空腔/反应场（其 HOMO 仍低 ~4.6 eV），
  而 Li⁺ 复合物被 SMD 稳定化；差异应归因于连续介质溶剂化/空腔，不是 Li 电子特异性。
- 结论强化：**H-A 电荷态/连续介质反应场主导**；H-D Li 特异性证据更弱；
  需更高层级/显式溶剂/空腔匹配对照进一步区分。`wp2_binding_effects.csv` 提供逐分子值。

## 9. 第一批后 Lead 评估（是否扩展）与 DEC 新原因

**第一批后评估**（6 分子 × 7 对照 × 2 环境 = 84 SP，全部 ok）：
- 已区分部分竞争机制：电荷态/连续介质共同势移 vs 内部重排；gas 点电荷≈Li⁺；
  Na≈Li；几何弛豫为次项。
- 未区分：Li 特异性电子贡献（空腔不匹配）；更高层级是否保持；更大分子集是否一致。
- 方法依赖：仅 r2SCAN-3c/gas+SMD water；xTB 几何；无更高层级/显式溶剂。
- 可验证预测：P3.1 已 PASS；新 6 条 P2.2-1..6 已冻结。
- 成本：84 SP 总 wall 851.8 s，4 核，约 0.946 core-h（本地 ORCA，非 WHU-HPC）。
- **决定**：暂不扩展更多同类单点；优先补“空腔匹配点电荷/更高层级/显式”等能区分机制的小计算；
  不启动 552 全批或 77–105 正式确认。

**DEC LiMR+ 复查更新**：`optanfreq_results_20261202.csv` 显示 DEC LiMR+ normal 已收敛但
**有 1 个虚频 −61.36 cm⁻¹**（escape_r1 −51.59）→ 是鞍点；这解释了 `MISSING_STATE`
不只 timeout。补 DEC 需要一个无虚频的 LiMR+ 极小点（不同构象/配位），不能只重跑同一输入。

## 10. WP5 小规模还原诊断（2.2 新计算，补入）

- 3 分子 DMC/AN/DME，**wB97X-D4/ma-def2-TZVPP（弥散）+ STAB**，gas 与 SMD(water)：
  - Gas EA：DMC −0.507、AN −0.302、DME −0.761 eV（均负）；阴离子 STAB 均 stable，⟨S²⟩≈0.750。
  - Water：DMC EA **+0.741 eV**（环境稳定化）；AN、DME 阴离子 SCF 失败（不填数）。
  - 结论：弥散基组+STAB 不改 gas 非束缚判断；SMD 可稳定 DMC 阴离子；小样本，不外推；
    还原轴仍 NOT established。adiabatic/显式 EA 未做。
- 新增：`work/or_2_2/wp5diag/` 16 个 job，`outputs/.../wp5_20261217/wp5_ma_def2_stab_diagnostic.csv`。
- 新增 HPC 作业 16 个（见 `HPC_RESOURCE_LEDGER.csv` 仅 84 batch1；需另记 wp5diag 作业，
  见下节台账补充）。
