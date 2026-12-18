# OPEN RESEARCH 2.4 MASTER PLAN — Gauge-Consistent Molecular Response and Ion-Specific Interaction Theory

- 日期：2026-12-18
- 基准：Repo A `e245f91`（2.3 最终）；启动时远端同步确认
- 新分支：`research/open-research-2.4`（从 `e245f91` 创建）
- 第二仓库：design03 `0e048bc`、design04 `f0fde1d`、design05 `cdf8f7e`；`design06` 本地分支已存在但 fetch 失败（网络），未使用未提交内容
- 性质：规范一致响应 + 离子特异性相互作用 + 响应张量 + 多体；三批预算规划（60/180/300 条件性）。
- 不启动：552 全批、77–105 正式 OR-P5 确认、历史 T6。
- 历史负结果全部保留（H701–H703 FAIL、OR-P6 FAIL、Gate1 NOT_PASSED、T6 NOT_STARTED、
  还原轴 NOT_ESTABLISHED、C2 PROVISIONAL、多体非加和 NOT_IDENTIFIABLE、OR-P5 未确认、
  pool_limited、第二仓库负结果）。

## 1. 启动核验

- Repo A HEAD `e245f91`，与 origin 同步；工作树干净。
- Repo B HEAD `cdf8f7e`（design05）；`design06` 本地分支存在但 `git fetch` 失败（Recv failure），
  只用已提交 design03/04/05。
- 2.3 新 ORCA 43 个（ghost 12、高层级 8、距离 16、外场 7）；2.2 100 个；合计 143 台账行（141 ok，2 失败）。
- 环境：ORCA 6.1.1 本地、xTB 6.7.1pre、RDKit；无 PySCF/Psi4/OpenMM/ASE/CREST、无 SAPT 可执行。

## 2. 六条候选理论（TH24-01…06）

- TH24-01 规范一致的分子电子响应理论（WP2401–2408）
- TH24-02 局域场与离子特异性（WP2409–2420）
- TH24-03 分子响应张量及非线性（WP2421–2432）
- TH24-04 显式环境与多体非加和（WP2433–2444）
- TH24-05 电子态合法性与构象充分性（WP2445–2454）
- TH24-06 微观规律的响应迁移理论（WP2455–2464）

## 3. 18 种物理模型 M01–M18

见 `MODEL_REGISTRY_2_4.yaml`：M01 孤立中性、M02 均匀外场、M03 静态点电荷、M04 ghost+点电荷、
M05 有限分布电荷、M06 反应场参与电荷、M07 可极化嵌入、M08 Li⁺、M09 Na⁺、M10 K⁺、M11 Mg²⁺、
M12 显式第一壳层、M13 显式+连续介质、M14 多体极化、M15 SAPT/EDA、M16 ΔSCF IP/EA、M17 高层级波函数、
M18 构象系综。状态：可用/部分可用/阻塞（软件）/不可识别/不适用。

## 4. 本轮已执行（第一批，35 个新 ORCA 作业，33 ok + 2 failed）

- WP2401：2.3 复审（数字复算；143 台账；100+43 作业）。
- WP2402：深芯参考异常诊断（见 `CORE_REFERENCE_ANOMALY_REPORT.md`）：
  **不是代码 bug，而是参考定义混用**——Na 1s（~−1045 eV）、TMP P 1s（~−2093 eV）等重原子深芯
  把 mean 拉离 median（TMP 107 eV、Na 141 eV、其他 36.5 eV）。中位数阈值 estimator 非原子组成
  不变，不是唯一物理势；同元素 C1s 中位在离子行与 all-deep 差中位 0.10 / 最大 0.33 eV。
- WP2403：轨道匹配（能量+占据 Hungarian；42 行；近简并标记；跨基组 AO 重叠不可用）。
- WP2409：软件能力矩阵（ORCA: SCF/EField/Polar/STAB/pointcharges 可用；SAP/Apt 不可用；
  PySCF/Psi4/OpenMM/ASE/CREST 未装；ORCA point-charge-in-cavity 不可用）。
- WP2421–2425：极化率张量（6 分子 gas/water，12 SP；Polar 1）；三维外场（DMC，7 点，
  E(F) 二阶；µ、α 与解析 Polar 一致：α_iso 46.82 vs 46.80）。
- WP2412：K⁺ 小规模（DMC/DME gas/water，4 SP）：K≈Li（dHOMO 3.72/3.57 vs Li 3.84/3.74；
  dCore 4.43/4.33 vs Li 4.22/4.24）→ 仍非 Li 特异。
- WP2433：显式第一壳层（Li⁺·DMC/DME·(H₂O)₂；xTB 几何 + r2SCAN-3c gas/water，4 SP）：
  dHOMO 3.386/3.757、dCore 4.095/3.996 eV → 共同势移持续；显式壳层不消除。
- WP2446：DEC 最小搜索（2 个 r2SCAN-3c Opt + Freq + wB97X SP，4 作业）：
  r2SCAN-3c 两侧收敛同一局部极小（0 虚频），但 wB97X-D4/def2-TZVPD SP 比 −61.36 cm⁻¹ 鞍点高
  +0.0186 eV → 方法依赖；无合法 wB97X 极小；C2 仍 PROVISIONAL；DEC 仍 MISSING_STATE。
- WP2450：AN/DME 水相阴离子重试（正确 SMD(water)+STAB；DMC 对照，3 作业）：
  DMC 稳定（EA +0.741 eV，复现 2.2）；AN/DME SCF 收敛但 STAB 5/5 不稳定 → 无合法阴离子态；
  还原轴仍 NOT_ESTABLISHED。
- 其余 WP：设计/待做（见 `ACTIVE_TASKS.csv`/`BLOCKED_TASKS.csv`）。

## 5. 目录

`outputs/physics_completion/open_research_2_4/wp2401..wp2464/`、`model_comparison/`、
`theory/`、`predictions/`、`cross_repo/`、`figures/`、`manifests/`、`hpc/`。
文档根目录沿用 2.1–2.3 约定（核心交付 md/csv/json 在仓库根），并登记 `docs/65_repo_layout.md`。

## 6. 核心交付（§33）

`OPEN_RESEARCH_2_4_MASTER_PLAN.md`、`OPEN_RESEARCH_2_3_INDEPENDENT_AUDIT.md`、
`CORE_REFERENCE_ANOMALY_REPORT.md`、`GAUGE_CONSISTENT_RESPONSE_THEORY.md`、
`ORBITAL_MATCHING_REPORT.md`、`MATCHED_REACTION_FIELD_REPORT_2_4.md`、
`EMBEDDING_CAPABILITY_MATRIX.csv`、`ION_SPECIFICITY_THEORY_2_4.md`、
`ION_SPECIFICITY_COMPETING_MECHANISMS.csv`、`MOLECULAR_RESPONSE_TENSOR_THEORY.md`、
`POLARIZABILITY_TENSOR_PANEL.csv`、`FIELD_RESPONSE_VALIDITY_DOMAIN.csv`、
`MANY_BODY_RESPONSE_THEORY_2_4.md`、`PAIR_AND_CLUSTER_RESPONSE_DATASET.csv`、
`DEC_MINIMUM_SEARCH_REPORT_2_4.md`、`CONFORMATIONAL_SUFFICIENCY_C3_REPORT.md`、
`ELECTRON_BINDING_DIAGNOSTICS_2_4.md`、`ORP5_DIAGNOSTIC_REPORT_2_4.md`、
`RESPONSE_TRANSFERABILITY_THEORY_2_4.md`、`MODEL_COMPETITION_RESULTS.csv`、
`INFORMATION_ABLATION_RESULTS.csv`、`INDEPENDENT_PREDICTION_RESULTS_2_4.csv`、
`CROSS_REPO_HANDOFF_2_4.md`、`NOVELTY_AND_COMPETING_THEORIES_2_4.md`、
`HYPOTHESIS_REGISTER_2_4.md`、`OPEN_RESEARCH_2_4_GATE_STATUS.csv`、
`OPEN_RESEARCH_2_4_NEGATIVE_RESULTS.md`、`OPEN_RESEARCH_2_4_FINAL_REPORT.md`、
`REPRODUCIBILITY_MANIFEST.json`、`SHA256SUMS.txt`。

## 7. 持久状态文件

`RESEARCH_STATE.json`、`ACTIVE_TASKS.csv`、`BLOCKED_TASKS.csv`、`COMPLETED_TASKS.csv`、
`DECISION_LOG.md`、`MODEL_CALL_LEDGER.csv`、`HPC_RESOURCE_LEDGER.csv`、
`HYPOTHESIS_REGISTER_2_4.csv`、`PREDICTION_REGISTER_2_4.csv`、`MODEL_REGISTRY_2_4.yaml`、
`CALCULATION_REGISTRY_2_4.csv`、`EVIDENCE_REGISTER_2_4.csv`。
