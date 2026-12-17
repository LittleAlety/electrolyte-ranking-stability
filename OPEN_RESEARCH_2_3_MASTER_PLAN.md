# OPEN RESEARCH 2.3 MASTER PLAN — Electrostatic Reference, Electronic-State Validity and Transferability of Molecular Response

- 日期：2026-12-18
- 历史基准：Repo A `802bb9a`（2.2 最终）；启动时远端同步确认
- 第二仓库：design03 `0e048bc`、design04 `f0fde1d`、design05 `cdf8f7e`（最新 `design05`，只读；工作区有未提交 `.gitattributes` 等改动，不作证据）
- 第一仓库工作分支：`codex/wpb5-d6-d8-20261212`
- 阶段性质：**静电参考、电子态合法性与响应可迁移性**；首批 40–60 个新增量化作业；
  不启动 552 全批、不启动 77–105 正式 OR-P5 确认、不重启历史 T6。
- 历史保留：H701–H703 FAIL、OR-P6 FAIL、Gate 1 NOT_PASSED、T6 不启动、还原轴 NOT_ESTABLISHED、
  C2 PROVISIONAL、多体非加和 NOT_IDENTIFIABLE、OR-P5 未确认、pool_limited、
  2.1/2.2 冻结预测原文与状态。

## 1. 启动核验

- Repo A HEAD = `802bb9a`，与 `origin/codex/wpb5-d6-d8-20261212` 同步，工作树干净。
- Repo B HEAD = `cdf8f7e`（`design05`）；已读取 design04 负结果（A0 MAE 12.81 vs A6 21.45）与
  design05 负结果（pair descriptors 无增益、校准失败等）。
- 计算环境：本地 ORCA 6.1.1（`E:/ORCA软件/ORCA/orca_6_1_1/orca.exe`），xTB 6.7.1pre 可用；
  历史 100 个 ORCA 作业在 `work/or_2_2/`。
- 历史 2.2 数字复核：Pair A 静态 −0.9806/响应 −0.3702；公式 −0.3702；SNR −0.6424；rδ 0.2573。

## 2. 六条理论路线（TH23-01…TH23-06，避免与历史 T6 任务冲突）

- TH23-01：化学环境引起的共同静电势移动与内部电子结构响应（WP2303/2304/2307/2308/2309）。
- TH23-02：净电荷、局域电场、诱导极化及短程配位作用的可识别性（WP2305/2306/2310/2311/2312）。
- TH23-03：静态物理规律的差分迁移条件及失效预测（WP2315–2318）。
- TH23-04：最低构象搜索与完整统计系综的计算充分性（WP2319–2323）。
- TH23-05：电子态合法性与环境诱导电子束缚（WP2324–2325）。
- TH23-06：局域多体配位及分子间关联的非加和响应（WP2321/2328）。

## 3. 工作包与优先级

| WP | 优先级 | 内容 | 本轮 |
|---|---|---|---|
| WP2301 | P0 | 2.2 独立复审（数字/合法性/预测证据等级） | 已执行 |
| WP2302 | P0 | 100 个 ORCA 作业物理合法性验收 | 已执行 |
| WP2303 | P0 | 共同势移闭合审计（ΔHOMO=ΔV+Δint） | 已执行 |
| WP2304 | P0 | 电势参考理论（深芯/多轨道/外部参考/总能量） | 已执行 |
| WP2305 | P0 | 匹配空腔点电荷（ghost Li + 点电荷） | 已执行新计算 |
| WP2306 | P0 | 反应场一致性（SMD vs PCM；点电荷是否反应场） | 已审计（技术限制） |
| WP2307 | P0 | 深芯轨道参考可靠性（多个参考定义） | 已执行 |
| WP2308 | P1 | 多轨道响应（HOMO/LUMO/深芯/近简并匹配） | 待做 |
| WP2309 | P0 | 高层级方法验证（wB97X-D4/def2-TZVPD 代表分子） | 已启动 |
| WP2310 | P1 | 离子特异性 Li/Na/K 距离/场匹配 | 部分（Na 已有）；K 待做 |
| WP2311 | P1 | 距离/方向扫描（稀疏） | 待做 |
| WP2312 | P1 | 外场响应理论（%scf EField 可行） | 已测试可行性；待做系统扫描 |
| WP2313 | P1 | 显式第一溶剂壳层 | 待做 |
| WP2314 | P1 | 电子密度/轨道重排（复用 .gbw/densities） | 待做 |
| WP2315 | P0 | 一般响应理论（完整保留 Var/Cov） | 已写 |
| WP2316 | P0 | 无量纲参数 Λ/c 边界 | 已写 |
| WP2317 | P1 | 事前预测模型（低成本独立变量） | 已写（样本有限，不训练复杂模型） |
| WP2318 | P0 | 冻结预测管理（2.1 9 条 + 2.2 6 条） | 已汇总 |
| WP2319 | P0 | DEC 鞍点分析（−61.36 cm⁻¹） | 已读原始输出 |
| WP2320 | P0 | DEC 新极小点搜索 | 待做（可能需 HPC） |
| WP2321 | P1 | C2 热力学循环恢复 | 依赖 DEC 极小点 |
| WP2322 | P0 | C3 扩展构象池（4–6 体系） | 待做（构象搜索） |
| WP2323 | P0 | 构象计算充分性 C0–C3 | 待做（依赖 C3） |
| WP2324 | P0 | 电子束缚性（diffuse/STAB/EA） | 部分（2.2 已有 3 分子诊断） |
| WP2325 | P1 | AN/DME 环境稳定态（有限重试） | 待做（已有 2 次失败） |
| WP2326 | P1 | OR-P5 诊断（12–20） | 设计已存在（WP5）；有条件启动 |
| WP2327 | P0 | 接口更新（design05 读取） | 已写 |
| WP2328 | P1 | 分子对与局域关联（DESIGN-05 只读） | 已审计 design05 负结果 |
| WP2329 | P1 | 竞争理论/文献查新 | 已写（无系统 Web 检索） |
| WP2330 | 常驻 | 开放研究 | 持续 |

## 4. HPC 分阶段预算

- 第一批目标 40–60 个新增 ORCA 作业（本地 ORCA；记录 core-hours 于 HPC_RESOURCE_LEDGER.csv）。
  已执行：2.2=100（历史）；2.3 新增：ghost matched 12、WP2309 高层级 8（进行中）。
- 第一批结束后评估：物理合法性、机制区分能力、方法误差、预测验证价值、core-hours、剩余问题；
  再决定第二批（距离/方向、显式壳层、C3、OR-P5 诊断等）。
- 不无限追加同类计算；优化/频率与单点成本不同，以实际 core-hours 计。

## 5. 目录

`outputs/physics_completion/open_research_2_3/wp2301…wp2330/`；`predictions/`、`theory/`、
`cross_repo/`、`manifests/`、`hpc/`；草案报告与核心交付 md 在仓库根目录（沿用 2.1/2.2 约定）。

## 6. 交付清单（§16）

`OPEN_RESEARCH_2_3_MASTER_PLAN.md`、`OPEN_RESEARCH_2_2_INDEPENDENT_AUDIT.md`、
`ELECTROSTATIC_GAUGE_AND_REFERENCE.md`、`MATCHED_REACTION_FIELD_REPORT.md`、
`COMMON_SHIFT_CLOSURE_AUDIT.csv`、`ORBITAL_RESPONSE_DECOMPOSITION.md`、
`ION_SPECIFICITY_REPORT.md`、`FIELD_RESPONSE_THEORY.md`、
`RESPONSE_TRANSFERABILITY_THEORY_2_3.md`、`DIMENSIONLESS_RESPONSE_MAP.csv`、
`INDEPENDENT_PREDICTION_RESULTS_2_3.csv`、`DEC_MINIMUM_SEARCH_REPORT.md`、
`CONFORMATIONAL_SUFFICIENCY_C3.md`、`ELECTRON_BINDING_DIAGNOSTICS.md`、
`MANY_BODY_IDENTIFIABILITY_REPORT.md`、`ORP5_DIAGNOSTIC_REPORT.md`、
`CROSS_REPO_HANDOFF_2_3.md`、`NOVELTY_AND_COMPETING_THEORIES_2_3.md`、
`HYPOTHESIS_REGISTER_2_3.md`、`OPEN_RESEARCH_2_3_GATE_STATUS.csv`、
`OPEN_RESEARCH_2_3_NEGATIVE_RESULTS.md`、`OPEN_RESEARCH_2_3_FINAL_REPORT.md`、
`REPRODUCIBILITY_MANIFEST.json`、`SHA256SUMS.txt`。

## 7. 执行记录/持久状态

- `RESEARCH_STATE.json`、`ACTIVE_TASKS.csv`、`BLOCKED_TASKS.csv`、`DECISION_LOG.md`、
  `MODEL_CALL_LEDGER.csv`、`HPC_RESOURCE_LEDGER.csv`、`HYPOTHESIS_REGISTER_2_3.csv`、
  `PREDICTION_REGISTER_2_3.csv`。
