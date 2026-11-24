# R2 来源与证据审查报告（A / v2 closeout）

**审查员**：R2（来源与证据审查）
**审查日期**：2026-11-24
**仓库**：`E:\Claude Code\电解液溶剂-HB\电解液溶剂HB-Code`
**基准**：分支 `codex/coverage-v4-freeze-20261107`，HEAD `93a09e9ab3f941599f5babeb4d6ffbb57d381110`
**解释器**：`.venv/Scripts/python.exe`
**性质**：只读审计。未提交任何 HPC 作业，未运行任何 ORCA / xTB，未修改任何冻结文件、阈值或正式生产表，未删除任何证据。

> 本报告全部数字均为本次**重新读取磁盘与 git 对象**所得，不采信任何上游摘要（包括 `INITIAL_AUDIT.md` 与 A13 的 `verdict` 块）。
> 凡与上游不一致处，均单列并在 §8 汇总。

---

## 0. 总体裁决

| 裁决 | 条数 | 含义 |
|---|---:|---|
| PASS | 10 | 主张成立，可独立复现 |
| PASS_WITH_LIMITATION | 7 | 成立，但限定条件必须在论文/收口件中显式写出 |
| HOLD | 3 | 数字或机制未定，须冻结工作树或由人裁决后才能定稿 |
| FAIL | 10 | 主张**按其字面表述不成立**，必须改写 |

**一句话总体裁决**：72 个源文件的**内容完整性**是本次审计中唯一完全没有瑕疵的一环（72/72 逐字节匹配，且有第二个独立编码交叉验证）；真正的风险不在"哈希对不对"，而在**证据的可保存性与账本的代际一致性**——72 个源文件 **0 个**在版本控制内，48 个主集原始 ORCA 日志与 13 个父目录日志**全部不在任何 git 仓库中**；同时 `work/evidence18_strict_closure_20261116_codex/` 的 18 个权威文件在 A00-v1.3 冻结**之后**（2026-11-24 07:42）被重写，使 A00 的 6 条主张引用失去字节锚点。文档层则残留在三个不同代际（44/4/0、45/3/0、45/2/1），HEAD 提交本身还**新写入**了一条过期数字。

---

## 1. 复现入口（全部只读）

本次新增的复现脚本放在本次交接目录内，不触碰 `outputs/**` 与 `work/**`：

| 脚本 | 作用 |
|---|---|
| [`_r2_verify.py`](_r2_verify.py) | 重新计算 72 个位置的 live SHA256，按两个证据根分列，输出 13 个父目录位置 |
| [`_r2_manifest.py`](_r2_manifest.py) | 72 个源文件在 A00 manifest 中的覆盖率、审计后 mtime 漂移、ORCA 原始性签名 |
| [`_r2_ext.py`](_r2_ext.py) | 独立复算扩展集 24/24 正常终止与 23/24 频率，并定位缺失频率的具体位置 |
| [`_r2_tbl.py`](_r2_tbl.py) | 校验本报告的 markdown 表列一致性 + 汇总 verdict 计数（当前 10/7/3/10 = 30） |

```bash
cd 电解液溶剂HB-Code
.venv/Scripts/python.exe docs/handoffs/a_v2_closeout_20261124/_r2_verify.py
.venv/Scripts/python.exe docs/handoffs/a_v2_closeout_20261124/_r2_manifest.py
.venv/Scripts/python.exe docs/handoffs/a_v2_closeout_20261124/_r2_ext.py
.venv/Scripts/python.exe scripts/build_github_readme.py --check      # 期望 MISMATCH
.venv/Scripts/python.exe scripts/build_final_conclusions.py --check  # 期望 OK
.venv/Scripts/python.exe scripts/production/ensembles/build_strict_recovery_report.py --check  # 期望 CHECK OK
```

---

## 2. 逐主张审查表

`verdict` 只取 `PASS` / `PASS_WITH_LIMITATION` / `HOLD` / `FAIL`。
`evidence_id` 指向本次实测所用的**一手对象**（文件 + 字段 / git 对象 / 磁盘事实）。

| claim_id | evidence_id | verdict | reason | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|
| S-01 | A13 `evidence_roots.by_root`；`A13_evidence_roots.csv` 72 行 `evidence_root` 列 | PASS | 独立复算：`repo_root=59`、`parent_root=13`，合计 72；CSV 逐行 root 标签与路径前缀一致（59 个以 `work/` 起头，13 个以 `../` 起头） | `outputs/physics_completion_v2/a00_v1_3/A13_evidence_roots.csv` | 低 | 维持 | `_r2_verify.py` 输出 `by_root{repo_root:59, parent_root:13}` |
| S-02 | 同上 + 磁盘存在性 | PASS | 13 个父目录位置全部可解析到父目录真实文件，size 与 CSV 一致（见 §3 清单） | 同上；父目录 `docs/handoffs/evidence18_20261107/**`、`work/acceptance_4new_20261117/**`、`work/tegdme_*` | 低 | 维持，父目录位置须在 A00-v2 注册表里带 root 字段 | `_r2_verify.py` 打印 13 行清单 |
| S-03 | A13 `full_source_hash.sha_matched=72`；CSV `recorded_sha256` vs 实时重算 | PASS | 72/72 逐字节匹配，0 缺失，0 尺寸不符。这是本次审计最干净的一环 | `A13_evidence_roots.csv`；72 个源文件 | 低 | 维持 | `_r2_verify.py` → `ok:72, mismatch:[], missing:[]` |
| S-04 | `work/evidence18_strict_closure_20261116_codex/EVIDENCE_MATRIX_18x4.csv`（11-22T09:10:38Z 生成）`source_sha256` 列 vs A13 `recorded_sha256` | PASS_WITH_LIMITATION | 两个**独立生成**的编码 72/72 一致（矩阵 09:10Z 早于 A13 15:38Z），且 `source_path` 72/72 相同 ⇒ 哈希结论不是自我循环。限定：两个编码出自同一台机器、同一操作者、同一 6 小时窗口，均无外部签名/时间戳锚 | 同上 | 中 | A00-v2 冻结时对 72 行落一次独立清单并（可选）外部时间戳 | 比对脚本见 §1；`matrix_sha==a13_recorded: 72/72` |
| S-05 | `git check-ignore -v` 对 59 个 `repo_root` 路径 | FAIL | "repo_root" 一词按其字面含义（仓库内、受版本控制）**不成立**：59 个 `repo_root` 位置**全部**位于 `.gitignore:76 work/*` 之下，`git ls-files` 命中 0。它只表示"路径字符串在仓库目录内" | 59 个 `work/wp2prod/**`、`work/fec_execution_*`、`work/vc_execution_*`、`work/sn_execution_*`、`work/sn_li_execution_*` | 高 | 把字段改名为 `path_under_repo_dir` / `tracked=false`，另立 `tracked_in_git` 布尔列；A00-v2 不得再用 "repo_root" 暗示可复现性 | `git check-ignore -v <path>` → `.gitignore:76:work/*` |
| S-06 | `git ls-files` ∩ 72 条路径；`test -d ../.git` | HOLD | 72 个源文件中 **0 个**受版本控制：59 个被 `work/*` 忽略，13 个所在父目录**根本不是 git 仓库**。唯一防篡改记录是 CSV 里自记的一列哈希 | 72 个源文件（合计 48.1 MB） | **高（本项目最高）** | 由用户裁决：把 72 个源文件（48.1 MB，压缩后更小）纳入受控存储，或至少在父目录建立 `SHA256SUMS` + 离线副本；在此之前任何"证据已冻结"的表述都要加"仅本机单副本" | `_r2_manifest.py` → `72 sources tracked by git: 0`；`parent is git repo: False` |
| S-07 | `A00_evidence_manifest.csv`（10,099 行）对 72 个路径的覆盖 | HOLD | 声称"manifest holds 10099 files and verifies all delivered artifacts"，实测只有 **11/72** 在 manifest 内（FEC×4、VC×4、SN×3）。48 个主集原始日志 + 13 个父目录日志**全部缺失**；`work/wp2prod/` 在 manifest 中只有一条**目录级**记录、无逐文件行 | `outputs/physics_completion_v2/a00_v1_3/A00_evidence_manifest.csv` | 高 | A00-11 的措辞须改为"覆盖 manifest 所列对象"；A00-v2 必须对 72 个 canonical 位置逐文件登记（含父目录根） | `_r2_manifest.py` → `in_manifest=11 not_in_manifest=61` |
| S-08 | 72 个文件头尾签名（`O   R   C   A` 横幅 + `ORCA TERMINATED NORMALLY`） | PASS | 72/72 都是 ORCA 原始标准输出，无一为 xTB 输出，无一为派生表格；主集为 `*.log`，扩展集为 Slurm 捕获的 `job.out`（内容同为纯 ORCA stdout，无调度器噪声前缀） | 72 个源文件 | 低 | 在注册表中区分 `orca_log` 与 `orca_stdout_captured` 两种容器类型 | `_r2_manifest.py` 签名统计 → 72 个全部同签名 |
| S-09 | A13 `full_source_hash.extension_*`；`_r2_ext.py` 独立扫描 | PASS_WITH_LIMITATION | 独立复算：`24/24 ORCA TERMINATED NORMALLY`、`23/24 ` 含 `VIBRATIONAL FREQUENCIES` 块，与 A13 完全一致。限定：A13 未点名缺频率的是哪一个，且"缺频率"被写成"该位置没有频率"的读法会误导（见 S-10） | `A13_refinement_verification.json` | 中 | 在 A13 中显式写入缺失位置 ID = `EA\|LiM_2plus` 及其原因 | `_r2_ext.py` 逐行输出 |
| S-10 | `A13_evidence_roots.csv` 中 `EA\|LiM_2plus` 的 `declared_source_path`；`work/acceptance_4new_20261117/ACCEPTANCE_4NEW_SUMMARY.json` | FAIL | 该位置的 canonical source 被登记为 `EA_parent_opt_4359476/job.out`（5,052,227 B），实测该日志**只有 Opt + SCF Gradient、无频率块**。而频率证据真实存在：`EA_LiM_2plus/job.out`（141,276 B，job 4363501，`kind=freq-only`、19 项检查 0 失败）含完整频率。⇒ "23/24 频率"是**证据映射缺陷**（选错载体），不是"缺一次计算" | `work/acceptance_4new_20261117/EA_parent_opt_4359476/job.out`、`work/acceptance_4new_20261117/EA_LiM_2plus/job.out`、`work/acceptance_4new_20261117/ACCEPTANCE_4NEW_SUMMARY.json`、`A13_evidence_roots.csv` | 中 | 该位置登记为**双载体**（opt 腿 4359476 + freq-only 腿 4363501），扩展频率计数改为 24/24 并注明载体 | `grep -c 'VIBRATIONAL FREQUENCIES' EA_LiM_2plus/job.out` → 1；`job.inp` 含 `AnFreq` |
| S-11 | `sha256(outputs/physics_completion/ensembles/production_ensemble_labels.csv)` | PASS | 现值为 `c21003f5e18a2faaf4e3c8e91c379ea3ab16659706d13786ed25df0038ae0c80`，与声称前缀 `c21003f5e18a2faa…` 完全一致；48 行，分布 accepted 45 / limited 2 / provisional 1 | `outputs/physics_completion/ensembles/production_ensemble_labels.csv` | 低 | 维持 | 见 §1 复现段 |
| S-12 | `git show 06fca61:…labels.csv`、`git show 3a8f092:…`、`git show 93a09e9 -- …labels.csv` | **FAIL** | "历史标签未被覆盖/该文件保持冻结"**不成立**。该文件在 `06fca61`（A00-v1.3 的基线）与 `3a8f092` 上均为 `c454fb7b…`（45 accepted / 3 limited / 0 provisional），在 HEAD `93a09e9`（2026-11-24）被改写为 `c21003f5…`：`C04,EC,LiM_2plus` 由 `sampling_limited/limited/n_reg=2/n_unresolved=0` 改为 `in_progress/provisional/n_reg=4/n_unresolved=2`。该改写**未在提交信息中提及**（提交信息只谈 index hygiene） | 同上 | **高** | 提交信息与交接件必须写明该行变更、依据与日期；"保持 sha256 c21003f5"不能当作"未变更"的证据（该值是**变更后**的值） | `git show 93a09e9 -- outputs/physics_completion/ensembles/production_ensemble_labels.csv` |
| S-13 | 上述改写的配套证据：`production_ensemble_candidates.csv` +2 行、`production_ensemble_dispositions.csv` +2 行、`production_ensemble_structures.csv` +4 行；`work/hpc_ec_recovery_v2_p4_authorized_20261029/snapshots/3853042_0/job.log`（1,156,931 B）、`…_p7_…/snapshots/3885000_0/job.log`（1,539,602 B）；两个包内 `AUTHORIZATION.json` 均存在 | PASS_WITH_LIMITATION | 改写**不是**凭空手改：两条 TRUE 逐点候选（`ec_v2_p4`、`ec_v2_p7`）有 job_id、final_geometry_sha256、日志路径与授权包；两条腿均为 `technical_complete_qc_failed → strict_reopt_required`，因此 `unresolved=2 ⇒ provisional` 符合既有规则。限定：全部支撑日志位于 gitignored `work/`，与 S-06 同源风险 | `outputs/physics_completion/ensembles/production_ensemble_{candidates,dispositions,structures}.csv`；`work/hpc_ec_recovery_v2_p4_authorized_20261029/**`；`work/hpc_ec_recovery_v2_p7_authorized_20261029/**` | 中 | 主集标签变更必须配一条"变更单"（谁/何时/依据/复算命令），否则下游无法与 S-12 区分 | `git show 93a09e9 -- …ensembles/`；`ls` 两个 AUTHORIZATION.json |
| S-14 | 四源交叉：labels CSV、`strict_recovery_v1_report.md`（45/1/2）、`plan_compliance.md`（`wp2_conformer_ensemble` accepted=45/48; provisional=1; limited=2）、A00-05 | PASS | 45/2/1 由我**逐行复算**并三源一致；`strict_recovery` 报告 `--check` 可**从活数据重算通过**；`plan_compliance.md` 生成时刻（11-02 18:38）晚于标签变更（18:36），属同代 | 上述四文件 | 低 | 维持；论文中必须写分母（45/48 vs 45/72） | `_r2_verify.py`；`build_strict_recovery_report.py --check` → `CHECK OK` |
| S-15 | `core18_v2_state_registry.csv` `registry_disposition` 计数；`science_claim_correction_matrix.csv` `status` 计数 | PASS | 三布尔量的**理由**逐项可核：`AUDIT_CLOSED_ENSEMBLE_ACCEPTED=45`、`AUDIT_OPEN_ENSEMBLE_MISSING=26`、`AUDIT_OPEN_TARGET_SPECIES_FAILED=1` ⇒ 27 个 `AUDIT_OPEN_*`，且 27/27 的 `missing_reason` 非空（A13 的"27 个都带明确理由"成立）；`HOLD_NEEDS_DECISION` 恰好 7 条且 ID = C04/C08/C09/C17/C21/C22/C26，与 A13 逐一对应 | `core18_v2_state_registry.csv`、`science_claim_correction_matrix.csv` | 低 | 维持 | 见 §1 复现段（计数脚本内联于报告生成） |
| S-16 | `work/…/METHOD_AXIS.json#functional_axis_{adiabatic,vertical}.rows`；`CLOSURE_REPORT_20261117.md` L2 系综表 | PASS | OP2 复算 `max\|shift\|=3.851481`，pair = **C04–C08**；OP3 复算 `5.970929`，pair = **C01–C16**；OP1 `2.906` 见于 CLOSURE_REPORT 的 "主集 12 分子（66 对），L2 系综层 d1" 表（EC–PC）。三者 cohort（12 vs 8）、pair（EC–PC vs EC–DME）、layer（L2 系综 vs 泛函轴）确实互不相同 ⇒ `INCOMPARABLE_OPERANDS` 判定成立 | `work/…/METHOD_AXIS.json`、`work/…/CLOSURE_REPORT_20261117.md` | 低 | 维持 A13 的 "must not be used as significance/causal comparison"；A09 重建同 cohort 算子 | `_r2_ext.py` 同族脚本可复算（`max\|shift_kcal\|` 直接取行） |
| S-17 | `sha256(EVIDENCE_MATRIX_18x4.csv)`、mtime、`v1_v2_baseline_reconciliation.csv` R009/R013/R014 | PASS | 72 位置锚点文件自 2026-11-22T09:10:38Z 起**未被再改**（mtime 仍为 11-22 17:10 本地），sha `94760956…` 与对账 pin 一致 ⇒ S-03/S-04 的结论不因后续扰动而失效 | `work/…/EVIDENCE_MATRIX_18x4.csv` | 低 | 维持；把该文件列为 A00-v2 的第一顺位冻结对象 | `sha256sum` + `ls --time-style=full-iso` |
| S-18 | mtime 普查 `work/evidence18_strict_closure_20261116_codex/`；`sha256(FINAL_VERDICT.json)`=14dc460e…；6 条 claim pin 复核 | **FAIL** | 该目录 **18 个文件**在 **2026-11-24 07:42**（A00-v1.3 冻结于 11-22 23:35–23:44 之**后**）被重写，含 `FINAL_VERDICT.json`、`CLAIM_LEDGER.csv`、`README.md`、`COMPLIANCE_CHECK.csv`、`CROSSDOC_CONSISTENCY.csv`。后果：`science_claim_correction_matrix` 的 26 条主张里 **6 条 pin 失效**（C10/C11/C12/C14/C15 指向 `FINAL_VERDICT.json` 的 `56e42784…`，现为 `14dc460e…`；C16 指向 `README.md` 的 `795d9422…`，现为 `97419bc7…`）。**A00-12 的 PASS（"每条引用与冻结时逐字节相同"）现已不成立**，且 A00-07 的 51 项哈希检查有 6 项不能再复现 | `work/evidence18_strict_closure_20261116_codex/{FINAL_VERDICT.json,README.md,CLAIM_LEDGER.csv,COMPLIANCE_CHECK*,CROSSDOC_CONSISTENCY*}`、`outputs/physics_completion_v2/a00_v1_3/science_claim_correction_matrix.csv` | **高** | ① A00-v1.3 降级为 `A00_HOLD` 并**显式**声明"6/26 引用已漂移"；② 在静止工作树上重取快照后再冻结；③ 该目录不得再有写者 | `sha256sum work/…/FINAL_VERDICT.json`；`ls -la --time-style=full-iso work/evidence18_strict_closure_20261116_codex/` |
| S-19 | `A00_evidence_manifest.csv` 行数 10,099；`A00_validation.json` A00-09 "9751 files"；`A00_review_report.md` §1 "9,749 文件级 SHA256" | FAIL | 三处口径互相矛盾（9,749 / 9,751 / 10,099），且都没有说明分母（是否含目录级记录、是否含 4 类之外的排除项）。这是审计件内部的数字不自洽，不是被审对象的问题 | `A00_evidence_manifest.csv`、`A00_validation.json`、`A00_review_report.md` | 中 | 统一为"manifest 行数 + 其中文件级行数 + 类别分布"三数并列 | `wc -l A00_evidence_manifest.csv` → 10100（含表头） |
| S-20 | `build_github_readme.py --check`；内存 diff | **FAIL** | README **过期**且可精确定位：① L16 `provisional 0 · limited 3` → 应为 `provisional 1 · limited 2`（accepted 45 正确）；② L19、L33、L34、L97 共 4 处脚本路径仍为 `scripts/wp_production/…`，生成器已改为 `scripts/production/validation/…` 与 `scripts/production/release/…`。`--check` 报 `MISMATCH: 9989 vs 10012 bytes` | `README.md`（生成物） | 中 | 重跑 `build_github_readme.py`（不改数字，只重建），再 `--check` 至 OK；这是**唯一**允许的修法 | `build_github_readme.py --check` → MISMATCH；diff 见 §4 |
| S-21 | `docs/PROJECT_GUIDE.md` L33、L34–36 | **FAIL** | 写 `系综 44 accepted / 0 provisional / 4 limited`（旧代际），并把 `DOL/LiM_2plus` 列为未 accepted——该态自 2026-10-28（`aafec18`）起已 accepted；`EC/LiM_2plus` 也不是 limited 而是 provisional。四项里三项定性错误 | `docs/PROJECT_GUIDE.md` | 中 | 该页是手写导航页：只保留"去账本看"的指针，删除所有易腐数字，或每次标签变更时同步 | 直接读 L33 |
| S-22 | `计划.md` L5、L60、L68、L235 | **FAIL** | L5（**HEAD 提交新增**）"已核验快照为 45 accepted／3 limited"；L60 "accepted 44/48 · provisional 0 · limited 4"；L68 "44/48"；L235 "44 accepted / 4 limited"。四种写法与权威 45/2/1 全部不符。**特别注意：L5 是本提交 `93a09e9` 新写入的**，即同一次提交一边把账本改成 45/2/1、一边在计划里写 45/3 | `计划.md` | 中 | L5 改为 45/2/1（或改为"以账本为准，不写数字"）；L60/L68/L235 标注为历史快照 | `git show 93a09e9 -- 计划.md` |
| S-23 | `FINAL_CONCLUSIONS.md` 全文；`build_final_conclusions.py --check` | PASS_WITH_LIMITATION | 该文件**不载** accepted/limited/provisional 数字（只答 10 个问题），因此不存在残留旧代际统计；且 `--check` **逐字节 OK**（12,278 B）。限定：Q9 的 Limitation 写"仓库内**没有** CPU-core-hours / p90 作业成本字段"，该表述**现已为假**（`production_ledger.csv` 有 `core_hours`/`hpc_core_hours`；A13 `cost_audit` 给出 legacy p90 15.213/18.406/20.006 CH/leg） | `FINAL_CONCLUSIONS.md` | 低 | 修正 Q9 的限制表述（改为"week25 批次的预算账本无此字段"，不要写成全仓库） | `build_final_conclusions.py --check` → OK |
| S-24 | `docs/physics_completion_final_report.md` L27、L31、L51 | **FAIL** | 写 `accepted 34 / limited 14 / provisional 0`（两处）与"需系综 48/48…前者 34/48"，属最老一代。而 `FINAL_CONCLUSIONS.md` L134–135 把该文件指为 `physics_completion_v1` 批次的"研究问题→结果→证据→限制"权威入口 ⇒ 读者会被导向 34/48 | `docs/physics_completion_final_report.md` | **高**（对外可读） | 加顶部横幅"数字代际：v1.3 中期；当前以系综标签账本为准"，或重写该章节 | 直接读 L27 |
| S-25 | `scripts/production/ensembles/build_strict_recovery_report.py --check` | PASS | `strict_recovery_v1_report.md` 的 45 / 1 / 2 可由活数据重算复现，`CHECK OK`；报告显式写明"provisional = 有登记补救，limited = 首轮搜索耗尽"，与 S-13 的 EC 处置一致 | `outputs/physics_completion/recovery/strict_recovery_v1_report.md` | 低 | 维持 | 见 §1 |
| S-26 | `git status --porcelain`、`git rev-list --left-right --count origin/…HEAD`、`git for-each-ref` | PASS_WITH_LIMITATION | 工作树对**受控文件**干净（仅 2 条未跟踪：误建 `./.py` 与本次交接目录）；HEAD 与 `origin/codex/coverage-v4-freeze-20261107` 完全同步（0/0）。限定：① 本地 `main`=`80933e5` 与 `origin/main`=`a0a31de` **已分叉**，不在本次范围内但应记录；② `git status` 看不到 72 个源文件与 `work/` 下 18 个被重写文件（全被忽略）——"干净"不等于"证据未变" | `.git/`、`.gitignore:76` | 中 | 收口件里禁止用"工作树干净"暗示"证据静止"；另立 `work/` 侧 mtime+hash 快照 | `git status --porcelain`；`git for-each-ref` |
| S-27 | `git ls-files -v work/coverage_fix_20261106 work/coverage_review_20261106`；`git log -- scripts/wp_production/wp1_audit_src.txt` | **FAIL** | A00 的主张 C26 写"54 个已跟踪文件在工作树上被删除、磁盘上没有字节"。实测：53 个（`coverage_fix` 50 + `coverage_review` 3）**全部存在、全部 `H` 标志、工作树干净** ⇒ 是 `.gitattributes` 引起的幻影删除（HEAD 提交已 `git restore --staged` 修好）；剩下 1 个 `scripts/wp_production/wp1_audit_src.txt` 是**真删除且已在 `93a09e9` 中提交**（恢复只能回到 `06fca61`）。C26 的"磁盘上没有字节"对 53/54 为假 | `work/coverage_fix_20261106/**`、`work/coverage_review_20261106/**`、`scripts/wp_production/wp1_audit_src.txt` | 中 | C26 须改写为"53 幻影 + 1 真实删除"，并结案；不得再把幻影删除当作证据缺失 | `git ls-files -v work/coverage_fix_20261106 \| wc -l` → 50，全部 H；`test -f` 全部 True |
| S-28 | `repo_snapshot.json.git.head.sha`=06fca61；`repo_snapshot.json.git.working_tree`（324 项）；`git diff --stat 06fca61 93a09e9` | HOLD | A00-v1.3 的"基线"其实是**两件事的混合**：git 头 `06fca61`（2026-11-07）**加上**一个 324 条目的脏工作树（180 改 / 54 删 / 90 未跟踪）。HEAD 之间只隔 **1 个提交**，却改了 **804 个文件、+604,122 / −36,336 行**。详见 §6 的逐项失效评估 | `outputs/physics_completion_v2/a00_v1_3/repo_snapshot.json`、`outputs/physics_completion_v2/a00_v1_3/**` | **高** | A00-v2 必须以**提交 + 干净树**为基线重取，并声明取数窗口 | `git diff --stat 06fca61 93a09e9`；`git rev-list --count 06fca61..93a09e9` → 1 |
| S-29 | `outputs/evidence18_reconciliation_20261114_codex/EVIDENCE72_RECONCILED_20261114.xlsx`（`Evidence72` 表 73 行） | PASS_WITH_LIMITATION | A13 称"v1.3 与 A00-v1.3 都假设单一证据根"。实测该说法**只对叙述层成立**：早在 **2026-11-14**（比 A13 早 8 天）入库的这份 workbook 已经 72 个唯一 position_id，且 `source_ref` 里 **68/72** 使用父目录相对路径；`EVIDENCE_MATRIX_18x4.csv` 的 `source_path` 也有 13 个 `../`。⇒ 双根是**早已存在于机器产物中的事实**，A13 的价值是把它变成显式计数（59/13）而非"纠错" | `outputs/evidence18_reconciliation_20261114_codex/*`、`work/…/EVIDENCE_MATRIX_18x4.csv` | 中 | A13 的 `corrected` 措辞改为"显式化（made explicit）"，避免被读成"A00 数据有错" | 读 xlsx 的 `.inspect.ndjson` 伴生文件 |
| S-30 | `plan_compliance.md` 头部 `scientific_ledger_sha256=1fa06256…` = `production_ledger.csv` | PASS_WITH_LIMITATION | 该合规台账的**新鲜度令牌只覆盖 `production_ledger.csv`**，而它的 `production_ensembles=45/48` 来自 `production_ensemble_labels.csv`。因此标签账本再次被改时 `stale=false` 仍会成立（本次 45/1/2 恰好同代，属幸运）。限定：令牌机制无法发现标签漂移 | `outputs/physics_completion/compliance/plan_compliance.md` | 中 | 令牌改为**输入哈希集合**（含 labels、coverage reviews、candidates） | 读头部两行元数据 |

---

## 3. 13 个父目录证据位置清单

父根 = `E:\Claude Code\电解液溶剂-HB\`（**不是 git 仓库**，`git rev-parse` → `fatal: not a git repository`）。以下 13 个位置在 `A13_evidence_roots.csv` 中 `evidence_root=parent_root`，`declared_source_path` 以 `../` 起头，本次已逐一重算 SHA256 **全部匹配**、size 全部一致、文件全部存在。

| # | position_id | 分子 | 相对父根路径 | size (B) | 容器 | 所在子树是否受控 |
|---:|---|---|---|---:|---|---|
| 1 | `EA\|M` | EA | `docs/handoffs/evidence18_20261107/batch1_recovery_20261109/EA_M/job.out` | 2,031,116 | ORCA stdout | 否（父目录无 VCS） |
| 2 | `EA\|M_plus` | EA | `docs/handoffs/evidence18_20261107/batch1_recovery_20261109/EA_M_plus/job.out` | 1,170,635 | ORCA stdout | 否 |
| 3 | `EA\|LiM_plus` | EA | `docs/handoffs/evidence18_20261107/batch2_EA_Li_20261110/recovery_4239715/job.out` | 128,610 | ORCA stdout | 否 |
| 4 | `EA\|LiM_2plus` | EA | `work/acceptance_4new_20261117/EA_parent_opt_4359476/job.out` | 5,052,227 | ORCA stdout（**Opt-only，无频率**，见 S-10） | 否 |
| 5 | `MA\|M` | MA | `docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4260451/job.out` | 1,345,510 | ORCA stdout | 否 |
| 6 | `MA\|M_plus` | MA | `docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4245538/job.out` | 3,413,228 | ORCA stdout | 否 |
| 7 | `MA\|LiM_plus` | MA | `docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4272013/job.out` | 1,921,575 | ORCA stdout | 否 |
| 8 | `MA\|LiM_2plus` | MA | `docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4279762/job.out` | 2,690,190 | ORCA stdout | 否 |
| 9 | `SN\|LiM_2plus` | SN | `work/acceptance_4new_20261117/SN_LiM_2plus/job.out` | 2,927,673 | ORCA stdout | 否 |
| 10 | `TEGDME\|M` | TEGDME | `work/tegdme_m_anfreq_result_20261118/TEGDME_M_ANFREQ/job.out` | 299,305 | ORCA stdout（AnFreq） | 否 |
| 11 | `TEGDME\|M_plus` | TEGDME | `work/tegdme_m_plus_anfreq_result_20261120/M_plus/job.out` | 328,532 | ORCA stdout（AnFreq） | 否 |
| 12 | `TEGDME\|LiM_plus` | TEGDME | `work/tegdme_lim_plus_anfreq_result_20261121/LiM_plus/job.out` | 309,307 | ORCA stdout（AnFreq） | 否 |
| 13 | `TEGDME\|LiM_2plus` | TEGDME | `work/tegdme_lim_2plus_anfreq_result_20261122/LiM_2plus/job.out` | 338,625 | ORCA stdout（AnFreq） | 否 |

**分布特征（可用于交叉验证 59/13 的划分不是随意切分）**：13 个父目录位置**全部**属于 extension6，且**只覆盖 4 个分子**——EA 4/4、MA 4/4、TEGDME 4/4、SN 1/4；FEC 0/4、VC 0/4 全在仓库内。⇒ 父目录依赖是"某个分子在某台机器上的历史批次所在位置"，不是随机分布。

**保护现状**：父目录内**未找到** `SHA256SUMS`（只有 `batch2_EA_Li_20261110/INPUTS.sha256`、`batch3_ext_20261110/EXTERNAL_ANCHOR.sha256` 两个批次级输入清单，均不覆盖上述 job.out）；`EA_parent_opt_4359476` 在父目录中**仅有一份**（无备份副本）。⇒ 13 个文件中任何一个被删，只能靠 `A13_evidence_roots.csv` 里自记的哈希"知道丢了什么"，**无法恢复**。

---

## 4. 过期的文档数字清单

权威账本：`outputs/physics_completion/ensembles/production_ensemble_labels.csv`（48 行，sha256 `c21003f5e18a2faaf4e3c8e91c379ea3ab16659706d13786ed25df0038ae0c80`）
**权威数字：accepted 45 / limited 2 / provisional 1**；未 accepted 三态 = `C01|M_plus`、`C01|LiM_2plus`、`C04|LiM_2plus`。

| # | 文件:行 | 文中写的 | 权威真实数字 | 差额 / 性质 | verdict |
|---:|---|---|---|---|---|
| D1 | `README.md:16` | accepted 45/48 · **provisional 0 · limited 3** | accepted 45/48 · **provisional 1 · limited 2** | accepted 数**正确**；两个分项互换错位 | FAIL |
| D2 | `README.md:21` | 未 accepted：`DMC/M_plus`、`DMC/LiM_2plus`、`EC/LiM_2plus` | 同 | 集合正确（只是前文把 EC 归类为 limited） | PASS |
| D3 | `README.md:19,33,34,97` | `scripts/wp_production/{strict_readiness_wiring.py,finalize_wp2.ps1}` | `scripts/production/validation/…`、`scripts/production/release/…` | 4 处**死链**（旧路径仅剩兼容入口；`wp1_audit_src.txt` 已删） | FAIL |
| D4 | `docs/PROJECT_GUIDE.md:33` | **44 accepted / 0 provisional / 4 limited** | 45 / 2 / 1 | 旧两代（44/4/0） | FAIL |
| D5 | `docs/PROJECT_GUIDE.md:34–36` | 四个未 accepted：DMC/M_plus、DMC/LiM_2plus、**DOL\|LiM_2plus**、EC/LiM_2plus | 三个：DMC×2（limited）+ EC/LiM_2plus（provisional） | `DOL\|LiM_2plus` 自 2026-10-28 `aafec18` 起已 accepted；EC 应为 provisional | FAIL |
| D6 | `计划.md:5`（**HEAD `93a09e9` 新增**） | "已核验快照为 **45 accepted／3 limited**" | 45 / 2 / 1 | 总和 48 但分项错；且与同提交内的账本改写互相矛盾 | FAIL |
| D7 | `计划.md:60` | **accepted 44/48 · provisional 0 · limited 4** | 45 / 2 / 1 | 旧代际 | FAIL |
| D8 | `计划.md:68` | `ensemble_not_48_accepted`（**44/48**） | 45/48 | 旧代际 | FAIL |
| D9 | `计划.md:235` | **44 accepted / 4 limited** | 45 / 2 / 1 | 旧代际 | FAIL |
| D10 | `docs/physics_completion_final_report.md:27` | accepted **34** / limited **14** / provisional 0 | 45 / 2 / 1 | 最老一代（v1.3 中期）；且被 `FINAL_CONCLUSIONS.md:134–135` 指为该批次权威入口 | FAIL |
| D11 | `docs/physics_completion_final_report.md:31` | "需系综 48/48 … 前者 **34/48**" | 45/48 | 同上 | FAIL |
| D12 | `docs/physics_completion_final_report.md:51` | accepted **34** / limited **14** / provisional 0 | 45 / 2 / 1 | 同上 | FAIL |
| D13 | `FINAL_CONCLUSIONS.md:103` | "仓库内**没有** CPU-core-hours / p90 作业成本字段（账本中 2 条 MISSING）" | `production_ledger.csv` 有 `core_hours` / `hpc_core_hours`；A13 `cost_audit` 有 legacy p90 = 15.213 / 18.406 / 20.006 CH/leg，TEGDME 实测 431.081 CH | 数据缺失表述**已过期**（应限定为 week25 批次口径） | PASS_WITH_LIMITATION |
| D14 | `A00_review_report.md:33` | "**9,749** 文件级 SHA256" | manifest 10,099 行；A00-09 写 9,751 | 三处口径互斥 | FAIL |
| D15 | `A00_validation.json` A00-12 | "every claim citation are byte-identical to what the artifacts recorded at build time" | 6/26 claim 引用现已不匹配 | 冻结后被重写所致（S-18） | FAIL |
| D16 | `README.md`（生成物） | `--check` → `MISMATCH: 9989 vs 10012 bytes` | 生成器从活账本读出 45/1/2 且用新脚本路径 | 幂等性已破 | FAIL |
| D17 | `docs/physics_completion_final_report.md:27` 引用的 "accepted Top-3 = EC>PC>SL" | 与 A13 的 EC–PC 2.906 kcal 边界一致但**不可作显著性结论** | A13 判 OP1/OP2/OP3 `INCOMPARABLE_OPERANDS` | 不属数字过期，但结论被 A13 削弱 | PASS_WITH_LIMITATION |

**未过期的文档（已核实）**：`outputs/physics_completion/recovery/strict_recovery_v1_report.md`（45/1/2，`--check` OK）、`outputs/physics_completion/compliance/plan_compliance.md`（45/48 + 1 provisional + 2 limited，与账本同代）、`docs/progress/05_current_production.md`（只放指针，不放数字）。

---

## 5. 原始数据 vs 派生数据的分层

本次审查把与 72 个位置相关的对象分成三层。**任何"数字"只能来自第 1 层经第 2 层重算，不能来自第 3 层叙述。**

### 5.1 第一层：ORCA / xTB 原始输出（唯一不可再生证据）

| 类别 | 数量 | 载体 | 位置 | VCS |
|---|---:|---|---|---|
| 主集 12 分子 × 4 态 | 48 | `*.log`（ORCA 直写） | `work/wp2prod/<MOL>/<STATE>/` | 无（gitignored） |
| 扩展集 24 态 | 24 | `job.out`（Slurm 捕获的 ORCA stdout） | FEC/VC/SN 在 `work/*_execution_*/recovery_*/`（11）；EA/MA/SN(Li2+)/TEGDME 在父目录（13） | 无 |
| **合计** | **72** | — | — | **0/72** |

- 72/72 均为 ORCA；72/72 出现 `ORCA TERMINATED NORMALLY`；扩展 24/24 正常终止，23/24 含频率块（缺者为 `EA|LiM_2plus` 的**已错配载体**，非缺计算，见 S-10）。
- 合计 **48.1 MB**。这个体量意味着"入库保管"在工程上完全可行（压缩后更小），当前不入库是**策略选择**而非容量限制。
- **无 xTB 原始输出进入 72 位置集合**。xTB 只出现在筛选层（如 `work/hpc_four_state_p4_xtb_screening_v1`、`candidate_gate_contract=validate_candidate_start_v2`），属"候选起点筛选"，**不得与生产证据混为一列**。

### 5.2 第二层：机械账本（可从第 1 层重算，但重算脚本本身也在 git 内）

| 对象 | 关系 | 可否从第 1 层复现 |
|---|---|---|
| `work/evidence18_strict_closure_20261116_codex/EVIDENCE_MATRIX_18x4.csv` | 72 行五轴登记 + `source_sha256` | 是（本次已复算哈希；轴值依赖 CLOSURE 脚本） |
| `outputs/physics_completion_v2/a00_v1_3/core18_v2_state_registry.csv` | 由上表 + labels 合成的 72 行注册表 | 是（哈希 72/72 一致） |
| `outputs/physics_completion/ensembles/production_ensemble_labels.csv` | aggregator 产物（48 行） | 是，但**只有 `work/` 候选池在时** |
| `outputs/physics_completion/free_states/production_ledger.csv` | 60 腿成本/能量账本 | 是（依赖 `work/wp2prod/**/*.json`） |
| `outputs/physics_completion/recovery/strict_recovery_v1_report.md` | 报告生成物 | 是（`--check` 通过） |
| `outputs/physics_completion_v2/a00_v1_3/{A13,A00}_*.csv/json` | 本次被审对象 | 部分（见 5.3） |

### 5.3 第三层：叙述层（**已发现引用旧代际或失去锚点**）

`README.md`、`docs/PROJECT_GUIDE.md`、`计划.md`、`docs/physics_completion_final_report.md` 属此层，问题见 §4。
`FINAL_VERDICT.json` / `CLAIM_LEDGER.csv` / `README.md`（`work/` 内）虽名为"判决"，实为**再生成物**，且已被再生成一次（S-18）⇒ 不能当第一层证据用。

---

## 6. A00-v1.3 使用旧提交 `06fca61` 的影响评估

### 6.1 版本差的真实形状

| 项 | A00-v1.3 的假设 | HEAD `93a09e9` 的实测 |
|---|---|---|
| git 头 | `06fca61`（2026-11-07） | `93a09e9`（2026-11-24），**只隔 1 个提交** |
| 工作树 | **324 项脏**（180 改 / 54 删 / 90 未跟踪） | 干净（2 项未跟踪，均非受控证据） |
| 变更规模 | — | **804 文件，+604,122 / −36,336 行** |
| 标签账本 | 工作树副本已是 `c21003f5`（未提交） | 已提交为 `c21003f5` |
| 引用锚点 | 冻结于 11-22 23:35–23:44 | `work/…` 18 个文件在 **11-24 07:42** 被重写 |

**关键认识**：A00-v1.3 审计的既不是 `06fca61`，也不是 `93a09e9`，而是"`06fca61` + 一个后来才被提交的脏树"。所以它既不能当旧提交的证书，也不能直接当新提交的证书。

### 6.2 因版本差而**失效/需重做**的结论

| A00 检查 | 原结论 | 现状 | 判定 |
|---|---|---|---|
| A00-07 | 26 主张 + 22 对账行、51 项哈希全过 | 6/26 claim pin 现不匹配（`FINAL_VERDICT.json`、`README.md` 已重写） | **失效** |
| A00-09 | 工作树四类分类，9,751 文件逐个哈希 | 该分类描述的脏树已不存在；804 文件已变 | **失效**（须在新树上重取） |
| A00-11 | manifest 10,099 文件覆盖全部交付物 | 建于脏树；且 61/72 canonical 源不在其中；`wp_production→production` 迁移使部分路径指向旧树 | **部分失效 + 覆盖不足** |
| A00-12 | 每条引用与冻结时逐字节相同 | 冻结后文件被重写 | **失效** |
| C26 | 54 个已跟踪证据文件"磁盘上没有字节" | 53 个幻影已修复、1 个真删除已入库 | **失效** |
| `repo_snapshot.git` 段 | HEAD=06fca61、324 项脏、三分叉 | 已被 `93a09e9` 与干净树取代 | **过期快照**（历史价值保留） |
| 引用 `scripts/wp_production/**` | 当时的正式实现路径 | 已迁 `scripts/production/**`；`wp1_audit_src.txt` 已删 | **路径漂移** |

### 6.3 因版本差而**不受影响**的结论（已核实仍然成立）

| A00 / A13 结论 | 复核方式 | 判定 |
|---|---|---|
| 72 个 canonical key 完整且唯一（A00-01） | 注册表 72 行、18×4、charge/mult 一致 | **成立** |
| 45 accepted / 2 limited / 1 provisional（A00-05） | 逐行复算 + 三源交叉 | **成立** |
| 24/24 扩展执行 vs 0/24 扩展系综（A00-06） | 矩阵 `A1=COMPLETED:72`；`A5` 扩展 24 全 MISSING | **成立** |
| 72/72 source_sha256（A13） | 实时重算 + 第二编码交叉 | **成立** |
| 27 个 `AUDIT_OPEN_*` 且全部带理由（A13） | 注册表计数 + `missing_reason` 非空 | **成立** |
| 7 条 `HOLD_NEEDS_DECISION`（A13） | 主张矩阵计数 + ID 逐一对应 | **成立** |
| OP1/OP2/OP3 不可比（A13） | 三个量独立复算 + cohort/pair/layer 三项判别 | **成立** |
| 旧 p90 不能预算扩展系综（A13） | legacy p90 15.213–20.006 vs TEGDME 431.081 CH | **成立** |
| A00-04 代际冲突 HOLD | `EVIDENCE_MATRIX_summary` 今天仍写 4 NOT_STARTED | **成立** |

### 6.4 结论

> **A00-v1.3 不能作为 `93a09e9` 的冻结证书**，但它的**科学内核（45/2/1、72/72 哈希、27 缺口、7 HOLD 主张、三项不可比）在当前 HEAD 上依然逐条成立**。失效的是**簿记层**（清单覆盖、引用锚点、工作树快照、删除清单），不是科学结论层。因此 A00-v2 的工作量应集中在"重取清单与锚点"，**不需要重做物理判断**。

---

## 7. 单点失效风险（本次最需要决策的一节）

| 风险 | 现状 | 触发后果 | 缓解 |
|---|---|---|---|
| **R-A 72 个原始证据 0/72 入库** | 59 个在 `.gitignore:76 work/*`；13 个在非 git 父目录 | 一次误 `rm -rf work/` 或磁盘故障 ⇒ 全部结论失去一手证据，只剩 CSV 里的哈希"证明曾经存在" | 48.1 MB 纳入受控存储（LFS / 加密归档 / 离线副本三选一） |
| **R-B 父目录零保护** | 无 `.git`、无 `SHA256SUMS`、`EA_parent_opt_4359476` 仅一份 | 13 个位置（含 4 个 TEGDME 全部）不可恢复 | 在父根建 `EVIDENCE_PARENT_SHA256SUMS`，与 `A13_evidence_roots.csv` 交叉校验 |
| **R-C A00 manifest 覆盖漏洞** | 48 主集日志 + 13 父目录日志不在 manifest | "manifest 校验通过"给出虚假安全感 | A00-v2 逐文件登记 72 行（含 root 与 tracked 字段） |
| **R-D 冻结后被重写** | `work/…/FINAL_VERDICT.json` 等 18 个文件 11-24 07:42 被重写 | 任何引用它的主张失去字节锚点（已发生 6 条） | 冻结后对该目录设只读（ACL）或移出可写区 |
| **R-E 标签账本静默变更** | `C04\|LiM_2plus` 行在 HEAD 被改写，提交信息未提 | 下游 README/计划/文档永久落后（已发生） | 标签变更必须走"变更单 + 同轮重建下游" |

---

## 8. 与 `INITIAL_AUDIT.md` 的差异（供总控纠正）

| # | INITIAL_AUDIT 的表述 | 本次实测 | 性质 |
|---|---|---|---|
| 1 | §5「证据根是两个，不是一个」 | 结论正确；但**双根早在 2026-11-14 的入库 workbook 中就有 68/72 父目录引用**，A13 是"显式化"而非"发现错误" | 措辞需下调 |
| 2 | §3 / §16「未修改该文件（sha256 `c21003f5…` 保持冻结）」 | `c21003f5` 是 HEAD **改写后**的值；`06fca61` 上是 `c454fb7b`。用"现值=现值"证明"未变更"是循环论证 | **必须纠正** |
| 3 | §1「工作树干净（仅 1 个未跟踪 `.py`）」 | 对受控文件成立；但 `git status` **看不到** 72 个源文件与 `work/` 下被重写的 18 个文件 | 加"不可见变更"提示 |
| 4 | §1「本地 vs 远端，两者同为 `93a09e9`」 | 当前分支成立（0/0）；但本地 `main`=`80933e5` 与 `origin/main`=`a0a31de` **已分叉** | 补一句 |
| 5 | §4「27 个位置是 `AUDIT_OPEN_*`」 | 成立，但注意 `EVIDENCE_MATRIX_18x4.csv` 的 `A5` 列用的是 `MISSING_EVIDENCE`，`AUDIT_OPEN_*` 只出现在 `core18_v2_state_registry.registry_disposition` | 补一句口径 |
| 6 | §2「A00-v1.3 不能作为当前提交的冻结证书」 | 成立，且本次给出更硬的证据：**A00-12/A00-07 已实质失效**（冻结后被重写） | 由"不能"升级为"已失效" |
| 7 | 全文未提 | `EA\|LiM_2plus` 的频率证据**存在**，只是登记在不同腿（S-10） | 新增 |

---

## 9. 建议动作（按优先级，全部不需要新计算授权）

**P0（阻断性，须在 A00-v2 开始前完成）**

1. **处置 R-D**：确认 2026-11-24 07:42 是谁、为什么重写了 `work/evidence18_strict_closure_20261116_codex/` 的 18 个文件；在 A00-v1.3 的 6 条漂移主张（C10/C11/C12/C14/C15/C16）上加"引用已漂移"标记，**不得**用新文件冒充旧锚点。
2. **更正 `INITIAL_AUDIT.md` §3/§16 的循环论证**，把标签变更单独立档（`limited→provisional`，两条 EC 腿 3853042 / 3885000）。
3. **重建 `README.md`**：`build_github_readme.py` 重跑至 `--check` OK（会同时修正 `provisional 1 · limited 2` 与 4 处脚本路径）。
4. **改写 `计划.md:5`**（HEAD 新增的 45/3）为 45/2/1 或去掉数字。

**P1**

5. **A00-v2 清单**：72 行注册表新增 `evidence_root`、`tracked_in_git`、`in_manifest`、`container_type` 四列；manifest 逐文件覆盖 72 canonical 源。
6. **R-A / R-B 处置方案**：向用户提交"48.1 MB 原始证据纳入受控存储 + 父目录 `SHA256SUMS`"的最小方案与风险对比，等裁决。
7. **`EA|LiM_2plus` 双载体登记**（opt 4359476 + freq-only 4363501），扩展频率计数改 24/24。
8. **`docs/PROJECT_GUIDE.md` / `docs/physics_completion_final_report.md`** 去数字或加代际横幅。

**P2**

9. `plan_compliance` 新鲜度令牌改为输入哈希集合（S-30）。
10. A00 manifest 三处计数口径统一（S-19）。
11. `docs/physics_completion_final_report.md` Q9 限制表述按 D13 收窄。

---

## 10. 明确声明

- **未做**：提交 HPC、运行 ORCA/xTB、修改任何冻结文件 / 阈值 / 正式生产表、删除任何证据、`git add/commit/push`、重建任何 `outputs/**` 或 `work/**` 产物。
- **新建文件**（均在未跟踪的交接目录内）：`review_R2.md`、`_r2_verify.py`、`_r2_manifest.py`、`_r2_ext.py`。
- **BLOCKED 声明**：A00-v1.3 冻结时（2026-11-22 23:35–23:44）的 `FINAL_VERDICT.json`（`56e42784…`）、`CLAIM_LEDGER.csv`、`work/…/README.md`（`795d9422…`）**原始字节已不可访问**——`work/` 不受版本控制、目录内无备份，当前只能取到 2026-11-24 07:42 的再生成版本（`14dc460e…` / `97419bc7…`）。按规则，**已标记为不可恢复，未用任何摘要或叙述重建其原始内容**；受影响的 6 条主张（C10/C11/C12/C14/C15/C16）按"引用锚点失效"处理，而非按"主张被推翻"处理。
- **未访问**：`C:\Users\Little Alety\Downloads\双仓库统一科研计划_v1.3_详细执行规格书.md`（`v1_v2_baseline_reconciliation.csv` R006/R008 的 plan 来源，仓库外绝对路径）。因此 R006/R008 中"计划 v1.3 已写 45/2/1"这一条**本次未独立验证**，标记为外部依赖。
