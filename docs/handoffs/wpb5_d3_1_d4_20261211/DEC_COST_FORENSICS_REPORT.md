# DEC 成本取证报告（t45 / D3.1）

- 任务：查清 `production_cost_ledger.csv` 中 `C03|M_plus|opt_numfreq` 与 `C03|LiM_plus|opt_numfreq`
  两行缺失的“本地 Opt/NumFreq 成本”能否恢复。
- 结论：**MISSING**——本地段的运行时**没有任何可恢复的执行记录**；HPC 段精确已知且早已写入账本 `hpc_*` 字段。
  因此账本 `wall_sec`/`core_hours` 继续留空是**正确状态**，不是“忘了回填”。
- 本次只读取证：**未修改账本、未提交任何作业、未新增任何计算**。

## 1. 事实链（证据见第 4 节）

1. 本地工作站跑 `wB97X-D4/def2-TZVPD/SMD(MeCN) Opt NumFreq`（host `LAPTOP-AEWM`）：
   起始几何 `work/wp2prod/DEC/<state>/geom.xyz` mtime = 2026-10-11 16:16:15 / 2026-10-11 22:01:13；
   本地 Opt 收敛（38/34 圈，日志里有 HURRAY），但**本地段没有 `TOTAL RUN TIME`**；
   本地 NumFreq 被中断，scratch 一直写到 2026-10-12 02:21 前。
2. 02:21:28 生成 **3.1 GB partial 快照** `work/wp2_dec_partial_20261012.tar`（2841 个成员，**0 个 .log/.out**）上传 HPC。
3. HPC 续算 **3650157**（`wp2-dec-resume`，任务 `_0/_1/_2`）完成，但被科学拒收（`DO_NOT_ACCEPT.md`：
   几何被重优化/旧位移复用）；其 ORCA 总时长分别 **35:11.542 / 1:48:37.221**（Slurm 35:48 / 1:48:55）。
4. 在冻结几何上重做干净 **AnFreq-only**（**3657089**）：`_0` M_plus、`_1` LiM_plus 的 ORCA 总时长
   **4:18:10.564 / 4:21:47.493**，Slurm elapsed 4:18:12 / 4:21:49；
   这两个数与账本 `hpc_wall_sec`（15490.564 / 15707.493）**逐位一致** ⇒ 账本 HPC 段 = 干净 AnFreq 段。
5. `superseded_numfreq/DEC_*.log` 是**拼接日志**（hosts `LAPTOP-AEWM` + `n0334`）：含本地 Opt 的 38/34 圈，
   但全文只有一条 `TOTAL RUN TIME`（属于 n0334 的 AnFreq 段），**本地段无时长**。
6. 最终接受记录 `DEC_<state>.json`：`wall_sec=""`、`local_wall_sec=""`、`cost_status="incomplete"`，
   `cost_scope` 原文：“HPC segment only; interrupted local Opt/NumFreq runtime unknown... do not substitute zero or HPC runtime.”

## 2. 检索路径与结果（P0→P3）

| 优先级 | 检索 | 结果 |
|---|---|---|
| P0 | `work/wp2prod/DEC/{M_plus,LiM_plus}/`（`.opt`、`.xyz`、scratch `D000xx`） | 只有二进制 ORCA `.opt` 轨迹与 scratch；**无本地 `.out`/`.log`** |
| P0 | partial 快照 tar | 2841 成员，`.log/.out/.err` 成员 **0 个** |
| P0 | `superseded_numfreq/DEC_*.log` | 拼接日志：本地 LAPTOP Opt 段 + HPC n0334 段；只有一条总时长（HPC AnFreq） |
| P1 | 本地 shell 日志/提交输出 | 仅 `dec_clean_numfreq.sbatch`、`resume_dec_hpc.sbatch`、`unpack_dec_partial.sbatch`、`_fetch_dec_clean.sh`、`_build_dec_reopt.py`；**无本地运行记录** |
| P2 | HPC 只读 `sacct`（3650157/3657089/3657099） | 见 §1；**本地段不是 Slurm 作业**，无 job id |
| P3 | `review_R3.md` R3-C19、`remaining_local_sources.json` | R3-C19 已判定“口径禁止回填、总量设计上不可知”；清单确认 tar 无 log 成员 |

## 3. 为什么不能给数字

- 本地段没有 ORCA 总时长（本地段无 `TOTAL RUN TIME`），没有本地 CPU 核数/进程账；tar 的 mtime 差
  （2026-10-11 22:01 → 2026-10-12 02:21 ≈ 4h20m）只是**含空闲的下界**，不是执行记录。
- 全部被禁止的替代：0、HPC 运行时、平均/P90/其他分子、`Elapsed×AllocCPUS`、`ORCA wall×线程数`。
- 因此两行总量 `wall_sec`/`core_hours` 在设计上不可知；R3-C19 的结论与本次取证一致。

## 4. 证据索引（完整清单与 sha256 见 `dec_cost_evidence_index.json` / `dec_cost_sha256sums.txt`）

- 账本：`outputs/physics_completion/cost/production_cost_ledger.csv`（sha256 `94cf07a19b1b411f0692509a72157296f2bd15e25f747126bdc4f04ce394c03f`，未改动）
- 本地段（MISSING）：`work/wp2prod/DEC/<state>/DEC_*.opt`、`geom.xyz`、`D000xx/`、
  `work/wp2_dec_partial_20261012.tar`（sha256 `cd15c71761b6b362fe67ded685b70788d8e0455e26e86105ef6e255264939752`，2841 成员，0 日志）、
  `work/wp2prod/DEC/<state>/superseded_numfreq/DEC_*.log`（拼接日志，本地段无时长）
- HPC 续算（被拒）：`work/hpc_results/3650157/DO_NOT_ACCEPT.md`、`DEC_*.hpc.out`（35:11.542 / 1:48:37.221）
- HPC 干净 AnFreq（账本已记录的段）：`work/hpc_results/3657089/<state>/DEC_*.hpc.out`（4:18:10.564 / 4:21:47.493）
- 历史审计：`docs/handoffs/a_v2_closeout_20261124/review_R3.md` 的 R3-C19；`remaining_local_sources.json`

## 5. 建议（不改账本、不改口径）

1. 两行保持 `wall_sec`/`core_hours` 为空、`cost_status=incomplete`；**不要**回填任何数。
2. 账本层建议（另立任务执行）：新增 `cost_basis` 列（`hpc_segment_only` / `local_only` / `single_hpc_total`），
   让读者一眼看出 17.211738 只是 HPC 段（R3-C19 遗留的可读性问题，不涉及数值）。
3. 若要真正闭合这两条腿的总成本，唯一诚实路径是**重新测量**（新本地/新作业），需另行授权，不属于“追溯”。

## 6. 三态结论

| 对象 | 结论 | 说明 |
|---|---|---|
| `C03|M_plus` 本地 Opt/NumFreq | **MISSING** | 无本地执行记录；HPC 段已精确在账本 |
| `C03|LiM_plus` 本地 Opt/NumFreq | **MISSING** | 同上 |
| 两行合计成本 | **MISSING（由设计）** | 总量不可知；不可用 HPC 段或任何估计替代 |

*生成时间 2026-12-11（UTC），只读取证；未修改任何原始证据。*
