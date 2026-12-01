# WP6 Tier 1 — 8 x PBE0 D4/def2-TZVPD SP on frozen start geometries (t41)

- 执行：2026-12-01T09:05Z 提交，17:23 CST 前全部完成；**8/8 COMPLETED**，正常终止、无 SCF 失败。
- 设定：`PBE0 D4 def2-TZVPD SP SMD(acetonitrile) TightSCF SlowConv`（ORCA 6.1.1 不认 `PBE0-D4`，用空格写法）。
- 几何：**各腿冻结起始几何** `tier1_package/<leg>/geom.xyz`（sha256 与 `tier1_manifest.json` 逐条核对一致）；**未做任何几何优化**。
- 并发：4 核/作业，Slurm 按 16-CPU 上限自动保证 ≤4 并发（4 个运行 + 4 个短暂 PENDING，无错误）。
- 提交前核对：`squeue` 我的队列为空、`sacctmgr` assoc `hpxg normal MaxSubmit 20 GrpTRES cpu=16`、b742 作业数 0（未抢占/取消任何作业）。

## 结果

| leg | 态 | 电荷/多重度 | S4 SP (Eh) | job | 用时 | core-h |
|---|---|---|---|---|---|---|
| DEC_LiMR_plus | LiMR_plus | 1/1 | -738.061590934644 | 4759931 | 00:09:00 | 0.6000 |
| DEC_LiMR_2plus | LiMR_2plus | 2/2 | -737.774185808192 | 4759932 | 00:11:24 | 0.7600 |
| DME_LiMR_plus | LiMR_plus | 1/1 | -624.755807328551 | 4759933 | 00:06:22 | 0.4244 |
| DME_LiMR_2plus | LiMR_2plus | 2/2 | -624.473688753154 | 4759935 | 00:09:42 | 0.6467 |
| DOL_LiMR_plus | LiMR_plus | 1/1 | -584.264920494350 | 4759937 | 00:04:20 | 0.2889 |
| DOL_LiMR_2plus | LiMR_2plus | 2/2 | -583.976262375161 | 4759938 | 00:07:23 | 0.4922 |
| SL_LiMR_plus | LiMR_plus | 1/1 | -1021.657889702156 | 4759939 | 00:06:45 | 0.4500 |
| SL_LiMR_2plus | LiMR_2plus | 2/2 | -1021.364275336584 | 4759942 | 00:11:33 | 0.7700 |

- 合计实测：**15956 CPU-s = 4.4322 core-h**（≤165.16 上限的 2.7%）。

## 口径与限制

1. 8 个 SP 全部在**同一几何基准（冻结起始几何）**上，因此横向可比；但它们**不是** Opt 极小点，不得当作 `S_LiR` 的 G 量（G 需要 Opt+AnFreq，只有 DME+/DOL+/DOL2+/SL+ 具备）。
2. 任务书写的「× 2 settings」若指在同一冻结几何上再做 S2（wB97X-D4）SP 以自洽地给出方法轴，则需额外 8 个同几何 S2 SP（约 4 core-h、约 12 分钟）；本轮按「8 个 SP 作业」的字面执行，未擅自加单。
3. 未触碰 Tier 2/3；未新增几何优化。

## 证据

- `<leg>/job.out` + `<leg>/inputs.sha256`（8 份完整日志与输入 pin）
- `pbe0_sp_results_20261201.csv`（逐腿能量/严格成本/job id/sha256）
- `SHA256SUMS.txt`（全部文件 pin）

## 预算回填

`wp6_budget_request.json` 已追加 `actual_consumption_20261201`：本轮 8 SP = 4.4322 core-h；累计实测 = 678.66 core-h（此前 Opt/AnFreq 667.37 + 已收敛腿 S4 SP 1.40 + SL AnFreq 5.46 + 本轮 4.4322）。原始 165.16 上限已由 2026-11-28 续算修正案覆盖，超限事实如实登记。
