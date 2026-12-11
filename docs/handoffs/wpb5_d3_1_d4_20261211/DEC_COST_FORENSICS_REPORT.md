# DEC 成本取证报告（t45 / D3.1，Member A 独立复核版）

- 任务：查清 `production_cost_ledger.csv` 中 `C03|M_plus|opt_numfreq` 与 `C03|LiM_plus|opt_numfreq`
  两行缺失的「本地 Opt/NumFreq 成本」能否恢复。
- **本版覆盖 commit `eb29f0d` 的结论。** `eb29f0d` 的核心前提（"本地段没有任何本地 `.out`/`.log`"）
  经复核**不成立**；其最终三态判定（本地段 MISSING）**结论对、理由错**，且腿级判定需由
  MISSING 改为 **PARTIAL**。逐条差异见 §7。
- 本次只读取证：**未修改账本、未修改任何原始证据、未提交任何 Slurm/ORCA 作业**。

## 0. 结论（三态，逐层）

| 对象 | 判定 | 依据 |
|---|---|---|
| `C03\|M_plus` 本地 Opt/NumFreq 段 | **MISSING** | 本地段 ORCA 从未打印 `TOTAL RUN TIME`（进程被杀）；无 scheduler、无 CPU 计时 |
| `C03\|LiM_plus` 本地 Opt/NumFreq 段 | **MISSING** | 同上 |
| `C03\|M_plus` 腿总计 | **PARTIAL** | HPC 段可精确追溯（两个候选 run 均有 sacct `TotalCPU`）；本地段 MISSING ⇒ 总计不完整 |
| `C03\|LiM_plus` 腿总计 | **PARTIAL** | 同上 |

> **PARTIAL 不等于"可以回填"。** 账本 `wall_sec`/`core_hours` 继续留空、
> `cost_status=incomplete` 是**正确状态**；`cost_scope` 原始禁令
> 「do not substitute zero or HPC runtime」继续有效。

## 1. 一句话发现

**本地 Opt/NumFreq 的 ORCA 输出其实被完整保留下来了**——
`work/wp2prod/DEC/{M_plus,LiM_plus}/DEC_*.log.stdout.tmp`（host `LAPTOP—AEWM`，
29,922 / 26,146 行，1,582,433 / 1,401,113 B）。它能证明本地 Opt **确实收敛**、
本地 NumFreq **确实跑到一半被杀**，但**没有 `TOTAL RUN TIME`**，也没有任何 CPU 计时，
因此**仍然不能给出合规的成本数字**。

`eb29f0d` 之所以判"无本地日志"，是因为按 `\.(log|out|err)$` 后缀筛选成员/文件——
而真实文件名是 `DEC_M_plus.log.stdout.tmp`（`.log.stdout.tmp` 结尾，`.tmp` 收尾），
**被后缀过滤整类漏掉**。这是一次过滤器假阴性，不是档案缺失。

## 2. 本地段（MISSING）证据链

### 2.1 文件身份
| 项 | `M_plus` | `LiM_plus` |
|---|---|---|
| 本地 ORCA stdout | `work/wp2prod/DEC/M_plus/DEC_M_plus.log.stdout.tmp` | `.../LiM_plus/DEC_LiM_plus.log.stdout.tmp` |
| sha256 | `d74c8905…f46a` | `32333887…4e64c` |
| 行数 / 字节 | 29,922 / 1,582,433 | 26,146 / 1,401,113 |
| `Host name` | `LAPTOP—AEWM` | `LAPTOP—AEWM` |
| `Working dir` | `E:\…\work\wp2prod\DEC\M_plus` | `E:\…\work\wp2prod\DEC\LiM_plus` |
| `INPUT FILE` 首行 | `! wB97X-D4 def2-TZVPD Opt NumFreq SMD(acetonitrile) TightOpt TightSCF SlowConv` | 同（`* xyzfile 1 1`） |
| stderr | `DEC_*.log.stderr.tmp`（0 B，sha `e3b0c442…`）| 同 |

> 关键：输入行含 `Opt NumFreq` ⇒ 这份日志**就是**账本里"缺失的本地 Opt/NumFreq"那一段本体。
> 拼接日志 `superseded_numfreq/DEC_*.log` 的前 1,582,484 / 1,401,164 字节
> **逐字节等于**该 stdout（已用 `IndexOf("=== HPC CONTINUATION SOURCE ===")` 切片 + `EndsWith` 验证），
> 即官方拼接日志并没有新增信息，只是把同一份本地 stdout 加了标签。

### 2.2 本地 Opt 确实收敛
- `M_plus`：`GEOMETRY OPTIMIZATION CYCLE` 38 个 banner，第 38 圈出现
  `***********************HURRAY********************` / `THE OPTIMIZATION HAS CONVERGED`。
- `LiM_plus`：34 个 banner，第 34 圈同样 HURRAY。
  ⇒ 本地 Opt 段是**完整执行过**的，不是"未开始"。

### 2.3 本地 NumFreq 被中断
- `M_plus`：`Number of displacements ... 108 - 6`（=102），最后一行是
  `<< Calculating gradient on displaced geometry 94 (of 102) >>`，文件以换行结束（非半行截断）。
- `LiM_plus`：`114 - 6`（=108），停在 `67 (of 108)`。

### 2.4 为什么仍不能给数
- 全文 `TOTAL RUN TIME` 命中数 = **0**（两条腿都是 0）；`CPU time` 命中数 = **0**。
- 唯一可得的时序是 ORCA 每圈打印的 `Time for complete geometry iter : N s`：

| | 圈数 | 有耗时的圈数 | 合计 (s) | 中位数 (s) | 最小 (s) | 最大 (s) |
|---|---|---|---|---|---|---|
| `M_plus` | 38 | 37 | **21,888.195** | 208.300 | 123.134 | **12,984.900** |
| `LiM_plus` | 34 | 33 | **6,714.771** | 205.818 | 122.621 | 266.254 |

  **这些数不能当成本用**，三个理由：
  1. 是**墙钟**，不是 CPU；`%pal nprocs 4` ⇒ 墙钟×4 属本任务明令禁止的换算（铁律 4）。
  2. `M_plus` 有 2 个明显停顿异常：1,639.699 s 与 **12,984.900 s**（该圈
     `Total SCF time: 0 days 2 hours 5 min 50 sec`，单圈仍耗 3.6 h）——
     与笔记本休眠/挂起一致，属**含空闲**，不是计算时间。剔除二者后剩 35 圈合计 7,263.596 s，
     但"剔除"本身即主观，故不采用。
  3. 最后一圈（第 38/34 圈）**没有**打印 `Time for energy+gradient`（HURRAY 之后到
     NumFreq 起始之间只有 SCF/各模块耗时），故合计天然少一圈。
- 补充弱证据（同样不可用作成本）：本地 NumFreq 只残留 4 个 `D000xx.lastscf`，
  含 `Total time` 的分别 3 个（合计 692.301 s）与 1 个（212.683 s）；
  相对 102/108 个位移，这只是零头，**严重低估**，只能说明"本地 NumFreq 确实产生了计算"。
- 无本地 scheduler / 进程记账：`work/_compute_progress.log` 仅 1 行且无 DEC；
  `work/wp2prod/_queue_DEC_{M_plus,LiM_plus}.out` 均为 **0 字节**。

### 2.5 本地段的时间边界（仅边界，非成本）
- 起始几何 mtime：`M_plus` 2026-10-11 16:16:15；`LiM_plus` 2026-10-11 22:01:13。
- 最后一次写入：`M_plus` 2026-10-12 02:15:43；`LiM_plus` 2026-10-12 02:19:56。
- 02:21:28 生成 partial 快照 `work/wp2_dec_partial_20261012.tar`（3,136,003,584 B，sha `cd15c717…9752`）。
- ⇒ 窗口约 10h00m / 4h19m，但**含空闲、含 Opt 前后空转**，且被 §2.4 的休眠污染。
  **不得**当作 wall_sec。

## 3. HPC 段：可精确追溯，但**账本记的不是产出该结果的 run**

三条 HPC run 全部在 `sacct` 里可查（只读；原始记录见 `dec_cost_sacct_readonly.txt`）。

| run | Slurm job | 腿 | 用途 | Elapsed(s) | AllocCPUS | **TotalCPU(s)** | TotalCPU→core-h | ORCA `TOTAL RUN TIME` |
|---|---|---|---|---|---|---|---|---|
| `3650157_0` | wp2-dec-resume | M_plus | Opt+NumFreq 续算，**被科学拒收** | 2,148 | 4 | 8,271 | 2.297500 | 2,111.542 |
| `3650157_1` | wp2-dec-resume | LiM_plus | 同上 | 6,535 | 4 | 24,595 | 6.831944 | 6,517.221 |
| `3657089_0` | wp2-dec-clean-freq | M_plus | **NumFreq**（干净重做）| 15,492 | 4 | **60,895** | **16.915278** | **15,490.564** |
| `3657089_1` | wp2-dec-clean-freq | LiM_plus | **NumFreq** | 15,709 | 4 | **61,819** | **17.171944** | **15,707.493** |
| `3713652_12` | wp2-anfreq-cohort | M_plus | **AnFreq**（protocol v1.3 采用）| 1,639 | 4 | **6,463** | **1.795278** | 1,637.034 |
| `3713652_13` | wp2-anfreq-cohort | LiM_plus | **AnFreq** | 1,330 | 4 | **5,242** | **1.456111** | 1,329.291 |
| `3657089_2` | wp2-dec-clean-freq | LiM_2plus | 节点 /tmp 满，FAILED | 1 | 4 | 0.391 | 0.000109 | — |
| `3657099_2` | wp2-dec-clean-freq | LiM_2plus | 上述失败的重试 | 16,739 | 4 | 66,145 | 18.373611 | 未读取（超出本任务范围） |

> `3657099_2` 只是 LiM_2plus 的技术重试，**不参与** C03 两腿判定；列此仅为证明
> `3657089_2`→`3657099_2` 的重试关系真实存在（`3657089_2` 因节点 /tmp 满 FAILED，ExitCode 1:0）。

### 3.1 归因交叉验证（这是本报告第二个实质发现）

`production_cost_ledger.csv` 里这两行的 `hpc_wall_sec` = **15,490.564 / 15,707.493**，
与 `3657089_0` / `3657089_1` 的 ORCA 总时长**逐位相等**，与 AnFreq cohort 的
1,637.034 / 1,329.291 **差 9.46× / 11.82×**。而**产出被采用数值的那次 run 是 AnFreq**：

| 判据 | 3657089（NumFreq） | 3713652（AnFreq） | 账本/已安装值 | 指向 |
|---|---|---|---|---|
| 已安装 canonical log sha | `39b597de…`（hpc.out） | `b09cf22c…`（job.log） | `b09cf22c…` | **AnFreq** |
| 已安装 `.hess` sha | `df7815a0…` | `9867604a…` | `9867604a…` | **AnFreq** |
| `lowest_freq_cm1`（M_plus） | 71.42 | **61.38** | **61.38** | **AnFreq** |
| `lowest_freq_cm1`（LiM_plus） | 39.45 | **57.67** | **57.67** | **AnFreq** |
| `anfreq_log` 字段 | — | `hpc_runs/DEC_M_plus/job.log` | 同 | **AnFreq** |
| 节点 | n0334 / — | n0367（`_12`）/ n0337（`_13`） | job.log host n0367 / n0337 | **AnFreq** |
| 几何 sha | `4073046f…` / `137b0726…` | 同 | 同 | 两者同几何 |

⇒ **该行的"科学值"来自 AnFreq（3713652，TotalCPU 1.795278 / 1.456111 core-h），
而该行的"成本值"来自被 v1.3 取代的 NumFreq（3657089，TotalCPU 16.915278 / 17.171944 core-h）。**

两种读法都能自圆其说，但**必须由 Lead 裁决**，不能默认：
- (a) **记"实际发生"**：NumFreq 确实烧掉了 16.9/17.2 core-h，即使被取代也是真实支出 ⇒ 账本现值合理，
  但需在 `cost_scope` 写明"this is a superseded-attempt charge, not the accepted-evidence cost"。
- (b) **记"产出采用证据的成本"**：则应是 1.795278 / 1.456111 core-h，现值高约 9.5×/11.8×。

本报告**不裁决**、**不改账本**，只把两条口径并列钉在 `dec_cost_reconciliation.csv`
（`calculation_stage` = `hpc_numfreq_3657089_superseded_cost_basis` 与
`hpc_anfreq_3713652_accepted_science`，`duplication_group` 分别标注）。

### 3.2 口径纪律（重要）
- **`CPUTimeRAW` 不能用**：它恒等于 `Elapsed × AllocCPUS`（实测 15,492×4 = 61,968，与
  `3657089_0` 的 `CPUTimeRAW` 逐位吻合），正是铁律 3 禁止的"Elapsed×AllocCPUS 冒充实际 CPU"。
- 本报告一律用 sacct 的 **`TotalCPU`**（真实 CPU 时间）换算 core-h（`TotalCPU/3600`）。
- 账本现有 `hpc_core_hours`（17.211738 / 17.452770）= `ORCA wall × 4 / 3600`，
  属**声明的记账约定**，不是 CPU 消耗；与 `TotalCPU` 口径相差 1.75% / 1.64%（`wall×4` 略高）。
  引用账本数值时必须同时说明这一点，不得宣称它是实测 CPU。

## 4. 检索路径与结果（P0→P3）

| 级别 | 检索 | 结果 |
|---|---|---|
| P0 | `work/wp2prod/DEC/{M_plus,LiM_plus}/` 全文件枚举（含 `*.tmp`） | **命中本地 ORCA stdout**（§2.1）；另有 `.opt` 轨迹、`.opath` 无、`D000xx` scratch、`.hess` |
| P0 | `superseded_numfreq/DEC_*.log` | 拼接日志：本地段 = §2.1 那份 stdout（逐字节）＋`=== HPC CONTINUATION SOURCE ===`＋3657089 的 NumFreq 输出；全文**只有一条** `TOTAL RUN TIME`（属 HPC 段） |
| P0 | `work/wp2_dec_partial_20261012.tar`（3.14 GB，2,841 成员） | **确实没有** `*.log`/`*.out`/`*.err` **后缀**成员——但**含** `M_plus/DEC_M_plus.log.stdout.tmp`、`LiM_plus/DEC_LiM_plus.log.stdout.tmp`、`LiM_2plus/…` 三个本地 stdout（正是后缀过滤漏掉的那类）。tar 内 M_plus 成员 1,406 / LiM_plus 1,075 |
| P1 | 本地 shell/提交记录 | `work/wp2prod/_queue_DEC_{M_plus,LiM_plus}.out` **0 字节**；`_compute_progress.log` 无 DEC；无本地运行时长记录 |
| P2 | HPC 只读 `sacct`（`3650157`/`3657089`/`3657099`/`3713652`） | 全部可查，见 §3；**本地段无 job id（不是 Slurm 作业）** |
| P3 | `review_R3.md` R3-C19、`remaining_local_sources.json`、A03 cost audit | R3-C19 已判"口径禁止回填、总量设计上不可知"；本次取证与其一致，并补上 R3-C19 当时缺的 AnFreq/NumFreq 归因 |

## 5. 被禁止的替代（本次一条都没用）
0 / HPC 运行时冒充总量 / 平均值 / P90 / 其他分子 / `Elapsed×AllocCPUS` / `ORCA wall×线程数` /
本地 mtime 差 / 本地每圈墙钟求和。账本 `wall_sec` 与 `core_hours` 两列**保持空白**。

## 6. 建议（均需另行授权，本次不动）
1. **不改账本数字**。两行保持 `wall_sec`/`core_hours` 空、`cost_status=incomplete`。
2. **裁决 §3.1 的归因口径 (a) 还是 (b)**，并在 `cost_scope` 写清该数是"被取代尝试的实付"
   还是"采用证据的造价"。这是 R3-C19 遗留可读性问题的正解，且不涉及改任何测量值。
3. 若要闭合这两条腿的**总**成本，唯一诚实路径是**重新测量本地段**（新跑，另行授权）。
4. 归档纪律：今后审计"有没有日志"**不得只按后缀匹配**；`*.log.stdout.tmp` 这类
   ORCA 重定向残留必须显式纳入模式（本报告 §7 就是该缺陷的实例）。

## 7. 对 `eb29f0d` 的逐条更正

| # | `eb29f0d` 的说法 | 复核结果 |
|---|---|---|
| 1 | "P0 … **无本地 `.out`/`.log`**"；"本地段没有可恢复的执行记录" | **错**。本地 stdout 存在（§2.1），且含 37/33 圈实测与 HURRAY。 |
| 2 | "tar … `.log/.out/.err` 成员 0 个" | **技术上真、结论误导**。按后缀确为 0，但 tar 内**含 3 个 `*.log.stdout.tmp`**；该筛选正是漏检根因。 |
| 3 | "本地 Opt 收敛（38/34 圈，日志里有 HURRAY）" 却同时说"无本地日志" | **自相矛盾**：HURRAY 只可能来自 §2.1 那份本地 stdout。 |
| 4 | 腿级判定 **MISSING** | **应改为 PARTIAL**：HPC 段（两个候选 run）都能用 `TotalCPU` 精确追溯。本地段仍是 MISSING。 |
| 5 | HPC 段 = `3657089` 且"账本 HPC 段 = 干净 AnFreq 段" | **半错**。3657089 是 **NumFreq**；采用值的 run 是 **3713652 AnFreq**。账本成本属前者、科学值属后者（§3.1）。该表述把两件事混成一件。 |
| 6 | 未提 `sacct TotalCPU` | 遗漏。`TotalCPU` 是唯一合规的实际 CPU 口径，现已补全（§3）。 |
| 7 | hash 引用（ledger `94cf07a1`、`.opt` `c1614654`/`f236f45f`、tar `cd15c717`） | **正确**，本次复核一致，予以沿用。 |

## 8. 交付物与可复现命令
- `dec_cost_reconciliation.csv`（15 列，12 行：每腿 6 段）——**每行都有 `evidence_path` + `source_hash`**
- `dec_cost_evidence_index.json`（逐条证据：路径/sha256/字节/角色/原文引语）
- `dec_cost_sha256sums.txt`（交付物 + 关键证据的 pin）
- `dec_cost_sacct_readonly.txt`（只读 sacct 原始输出，含命令）
- 复现：`ssh -i ~/.ssh/id_ed25519_whu pengqihang@202.114.96.180 "sacct -j 3650157,3657089,3657099,3713652 --format=JobID,JobIDRaw,JobName%24,State,AllocCPUS,Elapsed,ElapsedRaw,TotalCPU,CPUTimeRAW,ExitCode,NodeList%8,Partition%8 -P"`

*生成时间 2026-12-11（+08:00）。只读取证；未修改账本与任何原始证据；未提交任何计算。*
