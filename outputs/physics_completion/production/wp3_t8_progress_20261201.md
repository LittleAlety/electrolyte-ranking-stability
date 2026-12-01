# t8 进度与收口状态（2026-12-01）

## 1. 结论（先给判定）

**t8 未完成，不能 submit complete。** 生产口径是 **Tier 1 = 180 腿**（manifest `wp3_manifest_v1`，180 腿 / 981.5 core-h + 20% 救援 = 1177.8 core-h 授权上限）；当前**已执行 0/180 条生产腿**，0 条在跑、0 条排队。已完成的是**独立的 pilot 8 腿校准包**（2 分子 × 4 腿，用于成本模型与协议验证），pilot 的 leg_id（`DMC_gas_M_opt_freq` 等）**不在** 180 条生产腿清单里。

## 2. 为什么不是「已完成」

| 口径 | 数量 | 状态 |
|---|---|---|
| 生产腿（manifest Tier 1，`C01|M_minus|opt_freq|P1|c02` 这种逐腿 id） | **180** | **0 已提交** |
| pilot 校准腿（独立包） | 8 | 8/8 COMPLETED（3 可用带标记 + 4 单点可用 + 1 鞍点不可用） |
| 诊断/技术重试腿（非生产） | 5 | 5/5 COMPLETED（只进失败账） |
| 在跑 / 排队 | 0 / 0 | 队列里只有他人的 `b761_cont` |
| 实测消耗 | ≈40.4 core-h | 可用腿 4.699 + 失败/重试 35.715（上限 1177.8，余量 96.6%） |

## 3. 精确卡点（按顺序）

1. **缺少生产包 builder（硬阻断）**：现有 `build_wp3_pilot_package.py` 只服务 2 分子/8 腿的 pilot；180 条生产腿的 id 形如 `C01|M_minus|opt_freq|P1|c02`，需要按 **manifest 逐腿展开**（分子/态/job/介质/构象）生成 job 目录、job.inp、sbatch、inputs.sha256，并与 manifest 逐腿对账。
2. **构象选择未落账（硬阻断）**：manifest 的 `c02/c03/primary` 需要映射到 `work/sampling/<mol>/<state>/r*/xtbopt.xyz`（12 分子 × 128 构象目录已就绪），并执行已登记协议：6 kcal/mol 窗 + RMSD 0.35 Å/10° 去重、每态保留 3–10 个低能构象。该选择账本尚未生成。
3. **DME 阴离子支路需 Lead 一句确认**：DME SMD M− 已判无稳定极小点（排除）；其气相 M− 单点有数但溶液侧 EA 无定义。生产清单里 DME 的 M− SMD 腿（opt_freq/P2）是否整体排除，需要裁决——这会影响 180 腿中的具体条数。
4. 资源/预算：16 CPU GrpTRES，他人 b761 当前占 8 CPU；pilot 实测 17.73 vs 模型 32.73（−45.8%）、wave B 1.057 vs 2.0 → **+25% 门槛已通过**，预算不是卡点。t26 F5 口径已由 `8a0e6a4` 修复（第四态读 terminated/scf），不是卡点。

## 4. 下一步动作与时间（可验收）

| # | 动作 | 产出 | 预计 |
|---|---|---|---|
| 1 | 写 `build_wp3_production_package.py`：manifest 180 腿 → 逐腿 job 包（含 P1/P2、SMD/gas、per-leg geometry） | `work/wp3_production_v1/**` + `production_manifest_check.json` | **1 个工作日（12-02）** |
| 2 | 写构象选择账本：6 kcal/mol + RMSD 0.35 Å/10° 去重，3–10 个/态 | `work/wp3_production_v1/conformer_selection.csv` | 与 1 同日 |
| 3 | 首批提交 4 腿（≤16 CPU，不抢占他人作业） | JobID + 提交记录入库 | **12-03** |
| 4 | 后续按 4 腿/批滚动，逐批 QC（五项 + AnFreq + 热化学 + 连通性） | 逐腿 QC 账本 | 首批后 5–8 天 |

**t8 完成预计：2026-12-10 前后**（从首批提交起按 16 CPU 满配额 61.3 wall-h 估算；考虑他人作业竞争给 1.5–2× 余量）。若 DME 阴离子支路裁决在 12-02 前给出，不影响上述时间。

## 5. 当前可审议的既有产物

- [wp3_tier1_leg_status_v1.md](wp3_tier1_leg_status_v1.md)：pilot 8 腿状态与排除项
- [wp3_pilot_qc_v1.md](wp3_pilot_qc_v1.md)、[wp3_wave_b_qc_v1.md](wp3_wave_b_qc_v1.md)：pilot/单点 QC
- [wp3_hpc_environment_report_v1.md](wp3_hpc_environment_report_v1.md)：HPC 环境（t31）
