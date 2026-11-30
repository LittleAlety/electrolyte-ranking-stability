# WHU-HPC 环境报告 v1（t31 / Step 6 HPC Pilot）

日期：2026-12-01
范围：环境检查 + 软件栈确认 + 调度兼容性 + 成本口径 + 小规模测试。**不启动未核算的大任务**。

## 1. 集群与分区

| 项 | 实测 |
|---|---|
| 登录 | `pengqihang@202.114.96.180`（密钥 `~/.ssh/id_ed25519_whu`），controller cluster `swarm` |
| 可用分区 | **仅 `hpxg`**（其余 `hpib/pub/xh321/9a14a/a100x4/fat/h240/gpu/sd530` 全部 "Invalid account or account/partition"） |
| 节点 | 25 × 16 核 / 90 GB（`90000` MB）/ 节点 |
| 墙钟 | `1-00:00:00`（24 h）；`MaxNodes=UNLIMITED`，`MaxCPUsPerNode=UNLIMITED` |
| QoS | 默认 `free`；账号 assoc `Account=pengqihang Partition=hpxg QOS=normal` |
| 账号上限 | `GrpTRES=cpu=16`、`MaxSubmit=20`（全账号共享；数组任务按元素计记录数） |

## 2. 软件栈

| 软件 | 版本/位置 | 验证 |
|---|---|---|
| ORCA | 6.1.1（shared，OpenMPI 4.18），`$HOME/project/soft/orca/env.sh` → `$ORCA_DIR/orca` | `Opt/VeryTightOpt/AnFreq/NumFreq/TightSCF/VeryTightSCF/SMD/TightSCF` 均实际跑通（见 §4） |
| xTB | **6.7.1**（edcfbbe，2024-07-22），`$HOME/project/soft/xtb/env.sh` → `$HOME/project/soft/xtb/bin/xtb` | `xtb --version` 实测；GFN2 采样可用 |
| CREST | **未安装** | 构象采样走「xTB 路线 / 备选构象」，不依赖 CREST |
| 并行 | `%pal nprocs N` + `--ntasks=N --cpus-per-task=1` | 4 核/腿、2 核/腿均跑通 |

## 3. 调度兼容性

- `sbatch` 支持：数组（`--array=1-4`）、依赖（`afterany:4592244_*`）、`--time`、`--output`、`-p/--partition`、`--ntasks/--cpus-per-task`；
- 作业脚本要求：`cd ${SLURM_SUBMIT_DIR}`、`source env.sh`、`$ORCA_DIR/orca job.inp > job.out 2>&1`，退出码/`ORCA TERMINATED NORMALLY` 自检；已用 `sbatch --test-only` 做过纯校验探测（不产生作业）；
- 实测坑：`--output` 里用相对路径会写到提交目录；`+` 出现在目录名会破坏硬编码路径（已改为 joblist 驱动）。

## 4. 小规模测试作业（全部为经批准的小任务）

| JobID | 内容 | 结果 |
|---|---|---|
| 4624847 | pilot wave A 4 腿（气相 M Opt+AnFreq、SMD M− Opt+AnFreq），4 核/腿 | 4/4 COMPLETED，exit 0:0；实测 17.73 core-h |
| 4662751 | SMD M− 重跑（MaxIter 800，SMD 中性起点），4 核/腿 | 2/2 COMPLETED；DMC 几何 HURRAY，DME 鞍点 |
| 4666761 | 同几何 VeryTightSCF AnFreq 重启（A 档诊断），4 核/腿 | 2/2 COMPLETED；DMC 出频率、DME 虚频 −43.12 |
| 4667848 | DME 模式位移重优化（C 档），4 核 | COMPLETED；虚频 −42.78，判 SADDLE_PERSISTS |
| 4704463 | wave B 4 条气相单点，2 核/腿 | 4/4 COMPLETED；实测 1.057 core-h |

提交前均校验 `inputs.sha256`；运行后核对 `sacct` 与 `job.out` 关键行，无旧产物污染。

## 5. 成本口径

- 计费 = **core-hours**：`Elapsed × AllocCPUS`（无独立收费项）；
- 实测对照（模型 → 实测）：pilot wave A 32.73 → **17.73**（−45.8%）、wave B 2.0 → **1.057**；
- 失败尝试/技术重试单独记「失败账」（35.715 core-h），**不认证成本模型**；
- 约束：16 CPU 并发上限意味着同一时刻最多 4 个 4 核作业（或 4 腿数组 ×4 核）。

## 6. 限制与风险

1. hpxg 墙钟 24 h：Opt+AnFreq 大体系需确认 <24 h（本批最慢 1h48m）；
2. 队列竞争：其他人大批量数组会占满 16 CPU（`b742/b750` 系列），提交可能长时间 PENDING（`QOSMaxCpuPerUserLimit`）；
3. 无 CREST：构象采样不能依赖 CREST；
4. 无 `aliyun-qc` 分区/第二集群：本账号只有 hpxg（该名字在 swarm/priv 均不存在，2026-11-30 已核实）。

## 7. 结论

环境满足 WP3 pilot/Tier 1 全部需求；软件栈（ORCA 6.1.1 + xTB 6.7.1）与小规模作业已验证；成本口径与并发上限明确；可以按「先报批后提交」的纪律继续。
