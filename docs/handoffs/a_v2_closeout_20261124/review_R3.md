# review_R3 — 计算与协议审查

**角色：** R3 计算与协议审查员
**仓库：** `电解液溶剂-HB-Code`（分支 `codex/coverage-v4-freeze-20261107`，HEAD `93a09e9`）
**性质：** 只读审计。未提交 HPC、未运行 ORCA/xTB、未改动任何冻结文件、正式生产表或阈值。
**日期：** 2026-11-24
**可复现脚本：** `_r3_freq_reparse.py`、`_r3_threshold_audit.py`、`_r3_ensemble_accounting.py`、`_r3_species_chk.py`（同目录）

> 本报告中每个数字均为本轮**重新读取机器账本 / 原始 ORCA 日志**所得，未采信任何既有报告的快照结论。
> 凡与 A13 / INITIAL_AUDIT 一致处标注「已复核一致」；凡不一致处单列。
> **未放宽任何阈值**，所有失败保持失败。

---

## 0. 摘要（先看这一段）

七个审查项里，**结论方向都成立**，但成立的方式与官方表述不同。**判定 FAIL 的 4 条**落在三项上：方法冻结（`DEC|M` 用 xTB 几何）、Opt 收敛（`opt_converged` 空值转真值）、扩展集验收（两份正式表互相矛盾 + `sampling_limited→accepted` 违反裁定）。其余各项为 PASS / PASS_WITH_LIMITATION / HOLD：

| # | 审查项 | 一句话结论 |
|---|---|---|
| 1 | 方法冻结一致性 | 48 条生产腿的 `level` 与冻结一致；**但 12 条 `M` 行是 def2-TZVP，违反 `basis_by_state`，且未被标记为 legacy/pilot**；**另有 `DEC|M`/`DEC|M_tzvpd` 的几何是 xTB 极小点，不是 DFT 极小点，`level` 未披露** |
| 2 | Opt 收敛 vs 真实极小 | 60/60 的 `imaginary_modes=0` **独立复算成立**；但 `production_qc` 的 `opt_converged=true` 是**硬编码常量、不是日志解析所得**——60 条规范日志里没有一条含 Opt 段或收敛标记 |
| 3 | 扩展集频率缺口 | 缺口是 **`EA|LiM_2plus`**（不是 MA）。而它**实际有**合规 AnFreq（job 4363501，45 模、0 负），只是 `source_path` 指向了父 Opt 作业 ⇒ **属于证据指针错误，不是真缺频率** |
| 4 | `MA|LiM_2plus` 物种失败 | 官方分类**正确**：真实化学问题（Li 由 1.818 Å 解离到 3.956 Å），非输入错误、非结构错误；电子态方面本轮从 `job.inp` 复核 `* xyzfile 2 2` 正确，但来源矩阵 `charge_multiplicity` 列为空（见 R3-C18） |
| 5 | 成本 `incomplete` 2 行 | **既非「真缺成本」，也非「口径未回填」**：HPC 段精确已知（17.211738 / 17.452770 = `hpc_wall_sec×cores/3600`），但总计按冻结口径**故意留空**——`cost_segments()` 明文禁止用 HPC 段顶替本地段。真问题是 `cost_scope` 解释被 fold 抹掉，账本已看不出这只是 HPC 段 |
| 6 | TEGDME 成本尺度 | 431.08111 CH **精确核实**；但 6.03× 是**均值之比**，逐腿比值为 4.75×–7.61×。「用 p90 估算扩展集」**确实错误**，且实际错得更严重（四腿全是 AnFreq-only 单点，真实生产腿只会更贵） |
| 7 | 结构搜索覆盖 | 0.35 Å 规则**全管线一致**（6 处常数全部为 0.35，且有断言）；但 `n_registered` **不含 primary**，导致 3 个位置 `n_registered=0` 仍被判 `accepted/complete`，口径与语义不符 |

**最重的三个发现（按风险降序）**

1. **`production_qc.csv` 的 `opt_converged` 60/60 全为 `true`，但 60 条规范日志无一条含 Opt 段。** 归档清单自己记录的是 `opt_converged=""`（60/62 空），唯一为 `true` 的 2 条是**被淘汰的** `_saddle_attempt1` 作业。空值被转成了「真」。
2. **冻结的 VeryTightOpt 阈值从未在生产位置上被满足过。** 58 条几何生产者日志**全部**是 `TightOpt`，**58/58 至少违反 1 项冻结阈值**（ΔE 违反 53/58）。而严格恢复批却因为 `ΔE=3.13e-7 > 2e-7` 判了 5 条腿失败。**同一阈值，两套执行：恢复腿从严、生产腿从不适用。**
3. **`DEC|M` 与 `DEC|M_tzvpd` 的几何是 `work/pilot12/C03/xtb_M/xtbopt.xyz`（xTB 6.7.1pre，gnorm 8.85e-4），目录内没有任何 DFT Opt 日志。** 该几何进入 `production_redox` 的 DEC 中性腿，DEC 的 `eox_adiabatic_ev=7.375665` 因此不是 DFT 绝热值。

---

## 1. 逐条裁定表

**verdict 取值：** PASS / PASS_WITH_LIMITATION / HOLD / FAIL
**risk：** 高 / 中 / 低（对科学结论或可交付性的影响）

| claim_id | evidence_id | verdict | reason | affected_files | risk | proposed_action | reproducibility |
|---|---|---|---|---|---|---|---|
| R3-C01 | `production_ledger.csv` 48 条生产行 `level` | **PASS** | 48 行 `level` 均为 `wB97X-D4 def2-TZVPD SMD(acetonitrile) AnFreq (qRRHO=True)`，与冻结的 wB97X-D4 / def2-TZVPD / SMD(acetonitrile) / AnFreq / qRRHO 逐项一致。`level` 未声明 `Opt VeryTightOpt`，与日志（AnFreq-only）一致，属**诚实标注**。 | `outputs/physics_completion/free_states/production_ledger.csv` | 低 | 无需动作；A00-v2 应把「level 只描述 Hessian，不描述几何」写成显式口径 | `_r3_freq_reparse.py` 输出 keyword 列 |
| R3-C02 | 同上，12 条 `M` 行 | **HOLD** | 12 行 `basis=def2-TZVP`、`level=wB97X-D4 def2-TZVP SMD(...)`，**违反冻结 `basis_by_state.M = def2-TZVPD`**。冻结原文只说「existing M/def2-TZVP jobs are pilot diagnostics and must not be subtracted from def2-TZVPD charged legs」，但账本里它们与生产行同样 `status=computed` / `cost_status=complete`，无 `superseded` 或 `pilot` 字段。真正的生产中性腿是 `M_tzvpd` 行。 | `production_ledger.csv`；`core18_v2_state_registry.csv`（`legacy_ledger_record_ids` 已写 `C0x|M;C0x|M_tzvpd`） | 中 | 在账本加 `role` 列（`production` / `legacy_pilot`），或把 12 条 TZVP 行移入 `legacy/`；不得删除 | 行计数 48+12=60；`basis` 列直接可查 |
| R3-C03 | `production_ledger.csv`、`production_ensemble_labels.csv`、`production_redox.csv` | **PASS** | 三个正式表中 **PBE0 零命中**（全库 grep `PBE0\|pbe0` 在 `free_states/*.csv`、`ensembles/*.csv` 无匹配）。PBE0-D4 仅存在于方法轴敏感性证据目录，未混入生产标签。 | 同上 | 低 | 无需动作 | `grep -ri pbe0 outputs/physics_completion/free_states/ outputs/physics_completion/ensembles/` |
| R3-C04 | `production_ledger.csv` `geometry_start`；`work/pilot12/C03/xtb_M/xtbopt.xyz` | **FAIL** | `C03|M` 与 `C03|M_tzvpd` 的 `geometry_start` 均为 `work/pilot12/C03/xtb_M/xtbopt.xyz`。该文件头为 `energy: -28.036 gnorm: 0.000885 xtb: 6.7.1pre` ⇒ **xTB 极小点**。目录内只有 `xtb.log` / `xtbopt.log`，无任何 DFT Opt 日志；仅有 `sp_C03_M`、`sp_C03_M_tzvpd` 单点/频率子目录。冻结要求 DFT `Opt VeryTightOpt`（或 legacy DFT `TightOpt`），xTB 几何两者皆不满足。`level` 未披露。 | `production_ledger.csv:10,52`；`work/pilot12/C03/xtb_M/`；连带 `production_redox.csv` DEC 行（`eox_adiabatic_ev=7.375665`） | **高** | 单列 DEC|M 为协议缺陷；`production_redox.csv` 的 `note`「adiabatic」对 DEC 不成立，须改写或标注；修法需新计算授权，**不得用现有数据改写成通过** | `head -2 work/pilot12/C03/xtb_M/xtbopt.xyz`；`ls work/pilot12/C03/xtb_M/*.log` |
| R3-C05 | 60 条 `imaginary_modes` + 60 份原始 ORCA 日志 | **PASS** | 账本 60 行 `imaginary_modes` **字面值均为 `"0"`，无一行是空串**（已区分「值为 0」与「字段为空」）。按 `job_archive_manifest.csv` 的 `raw_output_path` 独立重解 60/60 份日志：`n(<0)=0`、`n(<-1.0)=0`，与账本逐行一致，**无一例不符**。 | `production_ledger.csv`；`provenance/job_archive_manifest.csv`；`work/wp2prod/**/*.log` | 低 | 该结论可直接进 v2 冻结证书 | `_r3_freq_reparse.py .` → `flagged: 0`，`joined 60 of 60` |
| R3-C06 | 同上 | **PASS_WITH_LIMITATION** | **`n_freq` 在 60/60 上精确等于 3N**（N 取自日志 `Number of atoms`），且每行恰好 **6 个精确 0.0000 模**。即账本记录的 `n_freq` 是 ORCA `VIBRATIONAL FREQUENCIES` 块的**全部 3N 行**（含 6 个平动/转动零模），真实振动模数是 **3N−6**。因此 `n_freq==3N` 是「频率块解析完整」的门（`import_hpc_numfreq.py:205` 硬校验 `len(freqs) != 3*len(final)` 即报错），**不是**「3N−6 个振动模都算出来了」。 | 同上；`scripts/production/ingest/import_hpc_numfreq.py:205` | 中 | 报告与验收表必须写 `n_freq=3N（含 6 个零模）`，禁止把 `n_freq==3N` 当作「振动模完整」的充分证据；核查表见 §3 | `_r3_freq_reparse.py` 的 `3N` 列；`exact zeros=6` 见 `_r3_species_chk.py` |
| R3-C07 | 60 条日志的 `Cut-Off Frequency` | **PASS_WITH_LIMITATION** | 全部 60 份日志 `Cut-Off Frequency = 1.00 cm⁻¹`，`production_ledger.cutoff_cm1` 亦为 1.00。ORCA 把 \|ν\| < 1.00 cm⁻¹ 的模打印为 `0.00`，解析器以 `v < -1.0` 计虚频。故 `imaginary_modes=0` 的**严格含义是「无低于 −1.00 cm⁻¹ 的模」**，不是「无低于 0 的模」。区间 (−1.00, 0) 物理上不可分辨。 | `production_ledger.csv`（`cutoff_cm1`）；`run_wp2_production.py:67,131-137`；`fold_anfreq_into_ledger.py:80` | 低 | 在方法节写明检测下限为 ±1.00 cm⁻¹；这是 ORCA 自身截止，非本仓库放宽 | 同上，`cutoff cm-1` 列 |
| R3-C08 | `free_states/production_qc.csv` × 60 份日志 | **FAIL** | `production_qc.csv` 的 `opt_converged` **60/60 全为 `true`**；但 60 条规范日志**全部是 AnFreq-only**（`! wB97X-D4 def2-TZVPD AnFreq SMD(...)`），**无一条含 `THE OPTIMIZATION HAS CONVERGED`**。源头：`import_hpc_numfreq.py:232` 把 `opt_converged="true"` 写死；`emit_wp2.py:286` 的验收门正是 `all(r["opt_converged"]=="true" ...)`。归档清单本身记录 `opt_converged=""`（60/62 空），唯一 `true` 的 2 条是被淘汰的 `_saddle_attempt1` **Opt NumFreq** 作业。**空值被系统性地转成了「真」。** | `outputs/physics_completion/free_states/production_qc.csv`；`scripts/production/ingest/import_hpc_numfreq.py:232`；`scripts/production/ingest/emit_wp2.py:284-289`；`provenance/job_archive_manifest.csv` | **高** | `opt_converged` 必须改为从日志解析（无 Opt 段 ⇒ `not_applicable` / `inherited_from_producer`），并把几何生产者的 job_id + 收敛表哈希写进账本后才可为 `true`。**不得**为了让门通过而保留常量 | `_r3_freq_reparse.py` 的 `Opt`/`CONV` 列全为 `freq`/`NO` |
| R3-C09 | 58 份 `work/wp2prod/*/*/superseded_numfreq/*.log` 末次收敛表 | **HOLD** | 58 条几何生产者日志**全部 `TightOpt`**，**58/58 至少违反 1 项冻结 VeryTightOpt 阈值**：ΔE 53/58、RMSg 49/58、MAXg 37/58、RMSd 53/58、MAXd 55/58。样本 `DEC|M_plus`：ΔE=4.392e-7（限 2e-7，2.20×）、RMSg=8.0918e-6（限 8e-6，1.01×）、MAXg=3.56233e-5（限 3e-5，1.19×）、MAXd=2.055205e-4（限 2e-4，1.03×）。对照：严格恢复批把 `ΔE=3.13e-7 / 2.63e-7 / 4.344e-7 > 2e-7` 判为 `verytight_convergence` 失败且**拒绝复位**。**同一冻结阈值，恢复腿从严、生产腿从不适用。** | `config/production_method_freeze_v1.json`（`thresholds`）；`work/wp2prod/**/superseded_numfreq/*.log`；`core18_v2_state_registry.csv`（`geometry_producer_level`、`a4=PROTOCOL_CLEAN` 48/48）；`recovery/strict_recovery_v1_report.md` | **高** | 必须二择一并写进 v2：(a) 明确「生产位置适用 legacy_policy 的 TightOpt 档，冻结 `thresholds` 只约束 VeryTightOpt 腿」，且 `a4` 不得再写 `PROTOCOL_CLEAN`；(b) 承认 46/48 未达冻结阈值。**禁止**在报告里声称生产腿满足 VeryTightOpt 阈值 | `_r3_threshold_audit.py .` → `legs: 58 … failing >=1: 58` |
| R3-C10 | `core18_v2_state_registry.csv` `geometry_producer_level` | **PASS_WITH_LIMITATION** | 46/48 主集位置的几何来自 `Opt NumFreq ... TightOpt`，仅 `C08|M`、`C09|M` 为 `VeryTightOpt`（来自 `work/hpc_verytight_rescue_20261015`，仅含 `M_tzvpd`）。冻结 `legacy_policy` **明确允许**保留「零虚频且其余 QC 通过」的 TightOpt 腿 ⇒ 保留**在授权范围内**；但 48/48 标 `a4=PROTOCOL_CLEAN`、`geometry_leg_status=PRODUCTION_SMD_STATIONARY_POINT` **掩盖了这一档位差**。 | 同上 | 中 | `a4` 区分 `PROTOCOL_CLEAN_VERYTIGHTOPT`（2 条）与 `PROTOCOL_LEGACY_TIGHTOPT`（46 条，实际已是 EXTENSION 里 `a4` 的既有枚举） | 注册表按 `geometry_producer_level` 分组：46 vs 2 |
| R3-C11 | `freeze.imaginary_mode_workflow` vs 6 条 NumFreq 分歧腿 | **HOLD** | 冻结 `imaginary_mode_workflow` 要求「restart from latest converged geometry with VeryTightOpt, then NumFreq and paired AnFreq ... before mode displacement or sampling-limited classification」。`anfreq_paired_audit.md` 的 6 条分歧腿中，**只有 `TMP/LiM_plus` 拿到了 VeryTightOpt 重优化**（`geometry_start=work/wp2prod/TMP/LiM_plus/anfreq_rescue/geom.xyz`，来自 3704628_3 VeryTightOpt）。其余 5 条（`AN/LiM_2plus`、`TMP/LiM_2plus`、`TMP/M`、`TMP/M_plus`、`TMP/M_tzvpd`）**直接在 TightOpt 几何上做 AnFreq 后入库**。它们与冻结 `legacy_policy`（零虚频即可保留）相容，但与 `imaginary_mode_workflow` 的「必须 VeryTightOpt 重启」冲突，冲突未被裁决。 | `config/production_method_freeze_v1.json:56-57`；`outputs/physics_completion/method_audit/anfreq_paired_audit.md`；`production_ledger.csv:48` | 中 | 由用户裁决两条条款的优先级；建议以 `legacy_policy` 为准并显式作废 `imaginary_mode_workflow` 的 VeryTightOpt 前置，或补 5 条 VeryTightOpt 重启（**需新授权**） | 读 `anfreq_paired_audit.md` 分歧表 + 5 条腿的 `geometry_start` |
| R3-C12 | `freeze.geometry_convergence_policy.legacy_policy` | **HOLD** | 该条对「suspicious-low-mode」腿课以 VeryTightOpt 义务，但**全仓不存在该类的可操作定义**：`config/physics_completion_v1.yaml:36` 与 `freeze` 同文重复，脚本里唯一相关常数是 `run_c1_freq_check.py:67 LOW_MODE_CUTOFF_CM = -10.0`（且只用于虚频，不用于低实频）。**没有阈值 ⇒ 该义务不可审计、事实上未执行**（最低实频到 23.78 cm⁻¹ 的 `C09|M_tzvpd` 也未触发）。 | `config/production_method_freeze_v1.json:57`；`config/physics_completion_v1.yaml:36`；`scripts/run_c1_freq_check.py:67` | 中 | 冻结层须补一个数值化定义（例：最低实频 < X cm⁻¹ ⇒ 必须 VeryTightOpt）并回填历史裁决；在定义之前，任何「已按 legacy_policy 处理低模腿」的表述都不可采信 | `grep -rn "suspicious.low\|LOW_MODE" config scripts` 仅 3 处且无数值定义 |
| R3-C13 | A13 `full_source_hash.extension_with_frequencies=23`；`EVIDENCE_MATRIX_18x4.csv` | **PASS_WITH_LIMITATION** | **缺口位置 = `EA|LiM_2plus`（C11）**。A13 的判据只是 `"VIBRATIONAL FREQUENCIES" in text`（`scripts/v2/a13_verify.py:170`），且仅当后缀为 `.out/.log` 才计算，否则留空串。该位置的登记源是 `../work/acceptance_4new_20261117/EA_parent_opt_4359476/job.out`，检验结果 `has_frequencies=False`。**其余 23 个（含 `MA|LiM_2plus`）为 True** ⇒ 频率缺口与物种失败**不是同一个位置**。 | A13 JSON；`work/evidence18_strict_closure_20261116_codex/EVIDENCE_MATRIX_18x4.csv`（`EA|LiM_2plus` 行） | 中 | 在 A05 报告中把「23/24」改写为「23/24 的**登记产物**含频率串；缺口=EA|LiM_2plus」，并说明其成因见 R3-C14 | 自写重算：24 条扩展位置逐条 `has_frequencies`（脚本已内联） |
| R3-C14 | `work/acceptance_4new_20261117/EA_LiM_2plus/job.{inp,out,hess}`；`failure_ledger.txt` | **HOLD** | `EA|LiM_2plus` **实际存在合规 AnFreq**：job 4363501，`! wB97X-D4 def2-TZVPD AnFreq SMD(acetonitrile) TightSCF SlowConv`，`n_freq=45=3N`（15 原子）、负频 0、6 个零模、最低实频 70.41、`G=-315.00882351`（**与注册表 `G_qRRHO_eh` 逐位相同**）；`failure_ledger.txt` 记 `n_freq_lines=45, min_printed_freq=0.00, has_gibbs=1`。而登记源 `EA_parent_opt_4359476/job.out` 是 `Opt VeryTightOpt` **无 AnFreq**，故 A13 判其「无频率」。**⇒ 这是证据指针错误（指向父作业），不是真缺频率。** | `work/evidence18_strict_closure_20261116_codex/EVIDENCE_MATRIX_18x4.csv`；`work/acceptance_4new_20261117/EA_LiM_2plus/`；`work/acceptance_4new_20261117/EA_parent_opt_4359476/` | 中 | 修正矩阵 `source_path` 指向 job 4363501（**只改指针，不改数值**），并复算 A13 的 23→24；此修正会**加强**而非削弱结论，不构成放宽阈值 | `_r3_species_chk.py .` 的 B 段（两份日志并列） |
| R3-C15 | 同上 | **PASS_WITH_LIMITATION** | 逐条检查扩展 24 位置：**没有任何一处把「缺频率」写成「无虚频」**。但注册表 `C11|LiM_2plus` 的 `a2_numerical=VERIFIED` 与 `a4=PROTOCOL_CLEAN_VERYTIGHTOPT` 在读者眼里极易被读成「频率 QC 通过」。措辞风险成立，事实性误用未发生。 | `core18_v2_state_registry.csv` | 中 | `a2_numerical` 需给出其判据字段（几何收敛？频率？），否则不得与「无虚频」并列陈述 | 注册表逐字段可查 |
| R3-C16 | `MA|LiM_2plus`：job 4279762 的 inp/out/xyz | **PASS** | 分类为「真实化学问题」**正确**。证据：inp = `! wB97X-D4 def2-TZVPD Opt VeryTightOpt AnFreq SMD(acetonitrile) TightSCF SlowConv`（方法合规）、`* xyzfile 2 2`（电荷 +2 / 多重度 2，与 41 电子奇偶一致）、MaxIter 500、TightSCF SlowConv。out：`THE OPTIMIZATION HAS CONVERGED` + `ORCA TERMINATED NORMALLY`、`n_freq=36=3N`（12 原子）、负频 0、`G=-275.67679062`。**数值收敛且是真实极小点，但目标物种不存在。** | `docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_4279762/` | 中 | 保持 `A3=FAILED` / `target_quantity_available=none`；报告中必须写「技术完成、科学失败」，不得并入「不适用」 | `_r3_species_chk.py .` 的 A 段 |
| R3-C17 | 4272013 / 4279762 的 `geom.xyz`、`job.xyz` | **PASS** | **排除输入错误与结构错误。** `4279762/geom.xyz` 的坐标与 `4272013/job.xyz`（已 VERIFIED 的 `MA|LiM_plus` 极小点）**逐位完全相同**（脚本比对 `True`）；起始 Li–O_min = **1.8176 Å**（成键）；终点 Li–O_min = **3.9561 Å**（另一个 O 为 6.146 Å）⇒ Li 确实解离成 MA + Li 两个片段。**起点是化学合理的结合态，不是坏起点。** | 同上 | 低 | 「bounded candidate scan 未发现实质不同的起点」这一官方说法与「起点本是结合态」并不矛盾：问题在 +2 态本身，不在起点多样性 | `_r3_species_chk.py` A 段三行 Li–O 距离 |
| R3-C18 | `EVIDENCE_MATRIX_18x4.csv` `charge_multiplicity` 列 | **HOLD** | MA 四行的 `charge_multiplicity` **全为空**，`basis` 在 `MA|LiM_2plus` 行亦为空；而注册表把它们填成 `charge_mult_consistent=not_evaluated`、`basis=def2-TZVPD`、`open_gap_classes=...;charge_multiplicity_absent_in_source`。**basis 与电荷/多重度是推断值，不是来源记录值。** 本轮从 `job.inp` 独立确认 `2 2` 正确，但该确认**不在任何冻结证据链内**。 | `EVIDENCE_MATRIX_18x4.csv`；`core18_v2_state_registry.csv` | 中 | A07 电子态身份复审必须把 inp 的 `* xyzfile <q> <m>` 作为一手证据入册；不得以注册表的推断值充当已验证身份 | 矩阵空列 + `MA|LiM_2plus/job.inp` |
| R3-C19 | `production_ledger.csv` 的 C03 两行 + `import_hpc_numfreq.py:95-102` | **HOLD** | **既不是「真缺成本」，也不是 INITIAL_AUDIT 所说的「口径未回填」，而是「口径禁止回填」。** 算术上 HPC 段是精确已知的：`C03|M_plus` `15490.564×4/3600 = 17.2117378`、`C03|LiM_plus` `15707.493×4/3600 = 17.4527700`，与 `hpc_core_hours` 逐位吻合。但 `cost_segments()` 对「本地 Opt/NumFreq 被中断、只有 HPC 续算段」的腿**故意**返回 `cost_status="incomplete"`、`wall_sec=""`，其 `cost_scope` 原文为 *“HPC segment only; interrupted local Opt/NumFreq runtime unknown. Total wall_sec intentionally blank; **do not substitute zero or HPC runtime**.”* 账本拓扑可验证此设计自洽：35 行 `core_hours==hpc_core_hours`（单段 HPC 作业，HPC 即总计）、23 行只有 `core_hours`（纯本地）、2 行 `incomplete`（本地+HPC 两段，本地不可知）。**⇒ 总量在设计上不可知，INITIAL_AUDIT「A03 可直接修好，不需新计算」若执行会违反冻结成本口径。** 真正的问题是：AnFreq fold 把 `notes` 整段替换，**`cost_scope` 解释文本被抹掉**（两行 `notes` 均不含 `COST INCOMPLETE`），读者无法从账本看出 17.211738 只是 HPC 段。 | `production_ledger.csv:11,12`；`scripts/production/ingest/import_hpc_numfreq.py:95-102,241`；`scripts/production/ingest/fold_anfreq_into_ledger.py`（notes 覆盖） | 中 | ① **撤销**「回填 `core_hours`」的建议（会违反 `do not substitute ... HPC runtime`）；② 在账本恢复 `cost_scope` 文本或新增 `cost_basis` 列（`hpc_segment_only` / `local_only` / `single_hpc_total`），并把 `cost_status=incomplete` 改名为 `total_unknown_hpc_known`；③ 若确需总量，须新授权重跑或从上游调度记录取本地段 wall time | 两行算术精确吻合；拓扑计数 35 / 23 / 2 可由 `core_hours`、`hpc_core_hours` 两列直接复现 |
| R3-C20 | `EVIDENCE_MATRIX_18x4.csv` DEC 四行 vs A13 `cost_audit` | **HOLD** | A13 的 DEC `total_ch=55.853627` = 矩阵两条有值行之和（`C03|M_tzvpd=31.921889` + `C03|LiM_2plus=23.931738`），两条无值行进 `unknown[]`。这在 A13 自身口径内是**自洽**的（不知道就排除并列出），不构成「低估」。真正的缺陷是 **`unknown[]` 把两类完全不同的未知混成一类**：(a) `C03|M_plus`、`C03|LiM_plus` —— HPC 段精确已知、仅总计未知；(b) 20 个扩展位置 —— 矩阵里什么都没有。二者在成本表里无法区分，预算侧会把 (a) 当成 (b) 处理。另：A13 每分子总成本是 **HPC-only 口径**，而账本 23 行 `core_hours` 是 **local-only**、35 行是 `single_hpc_total` —— **三套口径**并存（例：`C03|M` 账本 22.977444 CH 在矩阵中根本不存在）。 | A13 JSON `cost_audit`；`EVIDENCE_MATRIX_18x4.csv`；`production_ledger.csv` | 中 | A03 先定义成本口径三元组（段 / 口径 / 是否含被中断段），再重算；`unknown[]` 拆成 `total_unknown_hpc_known[]` 与 `no_cost_source[]`。在统一之前，A13 的每分子成本数字**不得**进入任何预算表 | 矩阵 DEC 求和 55.853627；`_r3` 拓扑计数见 R3-C19 |
| R3-C21 | `EVIDENCE_MATRIX_18x4.csv` TEGDME 四行 | **PASS** | 四腿成本 `88.985555 + 87.494445 + 102.405555 + 152.195555 = 431.081110`，**与 A13 的 431.08111 精确一致**（已复核一致）。 | 同 A13 `cost_audit` | 低 | 可直接引用 | 逐项相加 |
| R3-C22 | A13 `tegdme_ratio_over_legacy_p90=6.03` | **PASS_WITH_LIMITATION** | `6.03` 的定义是 **(总成本/4) ÷ (三项 p90 的算术平均)** = `107.770278 / 17.875 = 6.0291`（`a13_verify.py:292`）。**这是均值之比，不是逐腿倍数。** 正确的逐腿对照为：M 88.986/15.213 = **5.85×**；M_plus 87.494/18.406 = **4.75×**；LiM_plus 102.406/20.006 = **5.12×**；LiM_2plus 152.196/20.006 = **7.61×**。A13 正文「4–7x」是对的，单独的 `6.03` 若被当作「每腿乘数」用则错。 | A13 JSON；`scripts/v2/a13_verify.py:289-300` | 中 | 预算表只允许用逐腿区间 4.75–7.61×，**禁止**用单一 6.03 外推 | 除法如上；`_r3` 未单独成脚本，可在 A13 JSON 上复算 |
| R3-C23 | TEGDME 四份 `job.inp` + `failure_ledger.txt` | **PASS** | 「用 p90 估算扩展集系综预算」**确实错误**，且理由比 A13 更强：四腿 `job.inp` **全是 `! wB97X-D4 def2-TZVPD AnFreq SMD(...)`，无 `Opt`**，即 431.08 CH 只买到「在别人给的几何上做一个频率点」。真实生产腿还需 DFT `Opt VeryTightOpt` + 系综多构象 ⇒ **431.08 CH 是下界，不是腿价**。更深一层的不可比：p90 来自 12 分子（6–17 原子）的 `Opt+NumFreq` 腿，TEGDME 是 37/38 原子。 | `work/tegdme_*_anfreq_result_*/`；A13 `cost_audit` | 中 | A06 预算按分子分列，且必须另行测量「TEGDME 的 Opt 腿」成本；**不得**把 431.08/4 当作单腿报价 | `head -1 work/tegdme_*/**/job.inp` 四份均无 Opt |
| R3-C24 | 矩阵扩展六分子成本列 | **PASS_WITH_LIMITATION** | 20/24 扩展位置在矩阵中 `cost_core_hours` 为空（FEC/VC/EA/MA/SN 各 4），仅 TEGDME 4 条有值 ⇒ `extension_positions_without_cost=20` 对**矩阵**成立。但这些作业的 `sacct_*.txt` 在部分目录里存在（如 `batch3_ext_20261110/recovery_*/sacct_*.txt`），且 `EVIDENCE_MATRIX` 可能是同一「未回填」问题（对照 R3-C19/C20）。**未逐一验证，故不判 FAIL。** | `EVIDENCE_MATRIX_18x4.csv`；`docs/handoffs/evidence18_20261107/batch3_ext_20261110/recovery_*/sacct_*.txt` | 中 | A03 必须对 20 个位置逐条查 `sacct` 原件，区分「真无成本」与「未回填」；在此之前「20 个位置无成本」只能写成「矩阵未登记」 | `ls …/sacct_*.txt`；矩阵空列 |
| R3-C25 | 6 处去重常数 | **PASS** | 0.35 Å **全管线一致且被断言**：`build_production_ensemble_aggregator.py:79 DUP_RMSD_A=0.35`、`build_production_ensemble_manifest.py:92`、`screen_li_motifs.py:78 DUPLICATE_RMSD_A=0.35`、`run_strict_recovery_search.py:63 RMSD_THRESHOLD=0.35`、`build_second_search_preregistration.py:8`、`build_p4_screening_adjudication.py:572`（`eq["tolerances"]["DUP_RMSD_A"] == 0.35` 直接断言）。且 `build_torsion_probe_package.py:469` 明确声明 `1e-4 A identity tolerance is NOT the production-minimum 0.35 A rule` ⇒ 不存在张冠李戴。**未发现放宽。** | 上述 6 文件 | 低 | 无需动作 | `grep -rn "0\.35" scripts/` |
| R3-C26 | `production_ensemble_labels.csv` `n_registered` vs `n_unique` | **HOLD** | `n_registered` **不含 primary 成员**，故它不是「系综候选数」。三个位置 **`n_registered=0` 却 `n_unique=1 / n_qc_passed=1 / sampling_status=complete / acceptance_status=accepted`**：`C08|LiM_plus`、`C16|LiM_2plus`、`C02|LiM_2plus`。即**零个登记候选 = 单构象点估计，却被判「采样完成 + 接受」**。同时 `n_unique > n_registered` 普遍出现（如 `C08|M`: reg=2, uniq=3），因为 primary 在池内不在 `n_registered` 内。 | `outputs/physics_completion/ensembles/production_ensemble_labels.csv`；`build_production_ensemble_aggregator.py:861-872` | **高** | `n_registered` 改名为 `n_extra_registered`，另设 `n_pool_members`；3 个 `n_registered=0` 的 accepted 必须改判为 `single_structure_point`（这 3 个位置的「系综」不存在）。**这不是阈值问题，是标签语义问题** | `_r3_ensemble_accounting.py .` → `n_registered` 分布 `{1:26, 2:11, 3:5, 4:3, 0:3}` |
| R3-C27 | `A5_EVIDENCE.csv` 的键 vs `production_ensemble_labels.csv` 的键 | **HOLD** | A5 证据表用 **`C0x|M_tzvpd`** 作位置键，系综标签表用 **`mol_id=C0x, state=M`**。同名位置的键不同 ⇒ **12 个 M 位置无法直接 join**（本轮首次 join 时全部落空）。这与 R3-C02（账本同时存在 `M` 与 `M_tzvpd` 两行）叠加，构成「按 state 取值时可能取到错误腿」的实际风险。 | `work/evidence18_strict_closure_20261116_codex/A5_EVIDENCE.csv`；`production_ensemble_labels.csv`；`production_ledger.csv` | 中 | 统一位置键（建议 `position_id` 全局唯一且等于 `mol|state|basis_role`），并在两张表各加 `position_id` 列 | `_r3_ensemble_accounting.py` 的 `no A5 row for …` 12 行 |
| R3-C28 | `production_ensemble_labels_extension_v1.csv` vs A13 `verdict.confirmed` | **FAIL** | 扩展标签表（2026-11-17 23:13）只有 **4 行（全是 SN/C18）**，`acceptance_status` **4/4 = `accepted`**，`n_registered` 1–2、`n_unique` 1–2、`n_modes` 30/33、`members_protocol_identical=true`。而 A13（2026-11-22 23:38，**更新**）`confirmed` 写「24/24 extension ensemble missing」，`STRICT_ENSEMBLE_COMPLETE=false` 依据 0/24。**两份正式工件对同一事实给出相反结论，且没有一份文件说明谁作废谁。** | `outputs/physics_completion/ensembles/production_ensemble_labels_extension_v1.csv`；A13 JSON；`core18_v2_state_registry.csv`（C18 四行 `a5=MISSING_EVIDENCE`、`AUDIT_OPEN_ENSEMBLE_MISSING`） | **高** | 必须显式裁决：若 A13 正确，则扩展标签表须标 `superseded`（**保留不删**）；若标签表正确，则 A13 与注册表 4 行错。在裁决前，「0/24 已接受」与「4/24 已接受」**都不得写入报告** | 两文件行数 4 vs 24；mtime 17:13 vs 22:23 |
| R3-C29 | 扩展标签表的 `sampling_limited` + `accepted` | **FAIL** | 该表 3 行 `sampling_status=sampling_limited` 却 `acceptance_status=accepted`。冻结裁定（`acceptance_decision`，2026-10-21 strict-recovery ruling）明确规定：`if n_limited and not cov_resolved: return ("limited","sampling_limited")` ⇒ **`sampling_limited` 必然对应 `limited`，不可能是 `accepted`**。这是**验收规则在同一仓库内两套执行**。 | `build_production_ensemble_aggregator.py:625-663`；`production_ensemble_labels_extension_v1.csv` | **高** | 扩展表须按同一 `acceptance_decision` 重判；`sampling_limited_by_design` 若要作为「可接受」的理由，必须**先**进入 `coverage_reviews.csv` 走复核通道，不能旁路 | 函数第 661-663 行 vs 扩展表 3 行 |
| R3-C30 | A13 `STRICT_ENSEMBLE_COMPLETE.detail = "45/72 actual accepted"` | **PASS_WITH_LIMITATION** | `45` 的分母是 **48**（主集 12×4），不是 72：`production_ensemble_labels.csv` 48 行、`accepted 45 / limited 2 / provisional 1`（已复核一致）。写成「45/72」把主集分子数与含扩展的 72 混用。`strict_recovery_v1_report.md` 用的是正确的「45/48」。 | A13 JSON；`production_ensemble_labels.csv`；`recovery/strict_recovery_v1_report.md` | 低 | 统一为「45/48 主集已接受；扩展 24 位置另计」 | 两张表行数 |
| R3-C31 | `recovery/strict_recovery_v1_report.md` 的失败腿 | **PASS** | **阈值未被放宽。** 报告逐条保留 `verytight_convergence`：`TMP|M_plus|c10`（ΔE=3.13e-7 > 2e-7）、`DME|LiM_2plus|r3m_c03`（2.63e-7）、`DMC|LiM_2plus|tors_7_0_1_2`（4.344e-7）、`DMC|M_plus|tors_8_0_1_2`、`EC|LiM_2plus|p4_02_ring_pucker_twist`；且 `n_limited` 作为历史计数**保留不清零**。 | `outputs/physics_completion/recovery/strict_recovery_v1_report.md` | 低 | 作为「未放宽阈值」的正面证据引用 | 该报告 §「尝试预算已用尽的腿」 |
| R3-C32 | TEGDME 四份 `ACCEPTANCE_STAGE4.json` | **PASS** | 这是**全库唯一真正独立验证过频率的工件**：25–26 项检查，含 `n_modes == 3N`（111/111、114/114）、`C_zero_numeric_negative`（`negatives=[]`）、**`C_six_zero_modes=6`（显式确认 3N 含 6 零模）**、`E_hessian_binding_to_final_geom`（max dev 6.9e-13 Å）、`E_hessian_symmetric`（0.00e+00）、**`E_redagonalisation_reproduces_orca`（max \|calc−ORCA\| = 0.000 cm⁻¹）**、`n_electrons` 与组成、`F_no_fragmentation`、`F_five_ether_oxygens`、LiM_2plus 的 `F_li_coordination: O4,O7,O10`。`PASS_STAGE4`。 | `work/tegdme_*_anfreq_result_*/ACCEPTANCE_STAGE4.json` | 低 | 建议把 `ACCEPTANCE_STAGE4` 的检查集反向移植到 12 分子主集（这是**收紧**，非放宽） | 四份 JSON 可直读 |
| R3-C33 | `work/tegdme_lim_2plus_anfreq_result_20261122/LiM_2plus/ACCEPTANCE_STAGE4.json` | **PASS_WITH_LIMITATION** | 该文件的 `"job": "anfreq-for-4369786"`、`"segment": "④ frequency-only acceptance for TEGDME|M"` 与 **M 腿完全相同**，即 LiM_2plus 的验收件自我标识为 `TEGDME|M`。检查项本身（114 模、电荷 2、多重度 2、NEL=123、Li 配位 3 个 O）是对 LiM_2plus 的，**结论不受影响**，但 `job`/`segment` 字段是复制残留。 | 同上 | 低 | 修正 `job`/`segment` 字段（只改标签）；A00-v2 哈希冻结时此文件会带着错误标签入册，须先修正 | `diff` 四份 JSON 的 `job` 字段 |
| R3-C34 | `strict_recovery_v1_report.md`「pending 行 2 条」 | **HOLD** | 报告自述：`EC|LiM_2plus` 的 `tors_2_3_4_10`、`tors_5_3_4_10` 为 `pending`，**「本报告不校验它是否真的提交过」** ⇒ 「在飞 / 从未提交 / 已被预检拒收」三者不可区分。而这正是 `C04|LiM_2plus` 停在 `provisional` 的唯一原因。 | `recovery/strict_recovery_v1_report.md`；`production_ensemble_labels.csv`（`C04|LiM_2plus` in_progress/provisional） | 中 | 必须与 `squeue`/提交日志交叉核对后才可把 `C04|LiM_2plus` 的任何状态写进 v2 证书 | 报告原文第 3 节 |

---

### 1.1 读表说明

`_r3_ensemble_accounting.py` 会对几乎每一行打印 `UNBALANCED(-1)`。**这不是数据损坏**：因为 `n_registered` 不含 primary 成员，恒等式实际是
`n_pool = n_registered + 1(primary)`、`n_pool = n_deduplicated + n_qc_passed + n_qc_failed + n_pending`。
只有 `C04|LiM_2plus` 显示 `UNBALANCED(+1)`——因为它的 4 个登记里有 2 个 `pending`，primary 之外的计数口径在这一行不一致。**该 -1 本身即是 R3-C26 的证据**：`n_registered` 的语义不是「候选数」。

---

## 2. 技术完成 vs 科学验收的差异清单

这一节回答「哪些位置是**算完了但没验过**」。判据分三层，**三层不可互相替代**：

- **L1 执行完成**：作业 `ORCA TERMINATED NORMALLY`、频率块可解析（`n_freq==3N`）。
- **L2 数值验证**：无虚频、`G = E_el + (G−E_el)` 自洽、Hessian 与几何一致。
- **L3 科学验收**：端点物种正确、几何达冻结阈值、采样覆盖成立、验收规则自洽。

| 对象 | L1 | L2 | L3 | 差在哪 | 证据 |
|---|---|---|---|---|---|
| 12 分子 × 4 态 = 48 条生产腿的**频率** | ✅ 48/48 | ✅ 48/48（本轮独立重解，虚频 0、`n_freq=3N`、6 零模） | — | L3 不适用于频率本身 | R3-C05、§3 |
| 同上 **几何收敛** | ✅ | ⚠️ | ❌ | **算完了但没验过**：60 条规范日志无 Opt 段；`opt_converged=true` 是硬编码；58/58 生产者不满足冻结 VeryTightOpt 阈值 | R3-C08、R3-C09 |
| **`DEC|M` / `DEC|M_tzvpd`** | ✅ | ✅（有频率、无虚频） | ❌ | **算完了但用的是 xTB 几何**；`adiabatic` 一词不成立 | R3-C04 |
| **`MA|LiM_2plus`（C12）** | ✅ | ✅（36=3N、0 虚频、G 完备） | ❌ | 教科书式的「数值收敛 + 结构化真实，但目标物种没了」：Li 1.818 → 3.956 Å | R3-C16、R3-C17 |
| **`EA|LiM_2plus`（C11）** | ✅（有 job 4363501） | ✅（45=3N、0 虚频） | ⚠️ | 算完了、验过了，**但登记的证据指针指错了**（指向父 Opt 作业）⇒ 外部审计读到的「23/24 有频率」是簿记缺陷 | R3-C13、R3-C14 |
| **TEGDME 四态** | ✅ | ✅✅（唯一做到重对角化到 0.000 cm⁻¹） | ❌ | L2 是全院最强，L3 却是空的：无系综、无成本登记口径、几何来自上游作业且未记录其收敛档 | R3-C32、R3-C23 |
| **另外 5 个扩展分子（FEC/VC/EA/MA/SN）× 4** | ✅ | ⚠️ 23/24 有频率串 | ❌ | 无系综（或按扩展标签表有 SN 4 条 accepted，两表冲突）、20 个位置成本未登记 | R3-C28、R3-C24 |
| **48 条系综标签** | ✅ | ✅ 45 accepted 有 `coverage_reviews` 背书 | ❌ | ① `n_registered=0` 的 3 个位置仍 `accepted/complete`；② `n_registered` 语义与「候选数」不符 | R3-C26 |

**一句话**：**「算完了」在频率层是可信的（本轮独立复算 60/60 通过）；「验过了」在几何收敛层与系综语义层不成立。**

---

## 3. 频率完整性核查表

**判据**：`N` = 日志 `Number of atoms`；`3N` = ORCA `VIBRATIONAL FREQUENCIES` 块行数（本仓库约定的完整性门）；`3N−6` = 真实振动模数；`imaginary_modes` 取账本字面值；`neg(<−1)` / `neg(<0)` / `six_zero` 为本轮**独立重解原始日志**所得。

### 3.1 主集 60 行（12 分子 × 4 态 + 12 条 `M_tzvpd`）

全部 60 行：`imaginary_modes` 字面值 = `"0"`（**无空串**）；`neg(<−1)=0`；`neg(<0)=0`；`six_zero=6`；`n_freq == 3N`。

| record | N | 3N | 3N−6 | n_freq | n_freq==3N | imaginary_modes | neg(<−1) | neg(<0) | 6 zero | lowest real |
|---|---:|---:|---:|---:|:--:|---:|---:|---:|:--:|---:|
| `C01|M` | 12 | 36 | 30 | 36 | YES | 0 | 0 | 0 | 6 | 117.74 |
| `C01|M_plus` | 12 | 36 | 30 | 36 | YES | 0 | 0 | 0 | 6 | 62.07 |
| `C01|LiM_plus` | 13 | 39 | 33 | 39 | YES | 0 | 0 | 0 | 6 | 79.31 |
| `C01|LiM_2plus` | 13 | 39 | 33 | 39 | YES | 0 | 0 | 0 | 6 | 106.30 |
| `C02|M` | 15 | 45 | 39 | 45 | YES | 0 | 0 | 0 | 6 | 80.52 |
| `C02|M_plus` | 15 | 45 | 39 | 45 | YES | 0 | 0 | 0 | 6 | 53.04 |
| `C02|LiM_plus` | 16 | 48 | 42 | 48 | YES | 0 | 0 | 0 | 6 | 70.19 |
| `C02|LiM_2plus` | 16 | 48 | 42 | 48 | YES | 0 | 0 | 0 | 6 | 45.98 |
| `C03|M` ⚠️xTB | 18 | 54 | 48 | 54 | YES | 0 | 0 | 0 | 6 | 55.38 |
| `C03|M_plus` | 18 | 54 | 48 | 54 | YES | 0 | 0 | 0 | 6 | 61.38 |
| `C03|LiM_plus` | 19 | 57 | 51 | 57 | YES | 0 | 0 | 0 | 6 | 57.67 |
| `C03|LiM_2plus` | 19 | 57 | 51 | 57 | YES | 0 | 0 | 0 | 6 | 71.38 |
| `C04|M` | 10 | 30 | 24 | 30 | YES | 0 | 0 | 0 | 6 | 160.31 |
| `C04|M_plus` | 10 | 30 | 24 | 30 | YES | 0 | 0 | 0 | 6 | 145.98 |
| `C04|LiM_plus` | 11 | 33 | 27 | 33 | YES | 0 | 0 | 0 | 6 | 72.82 |
| `C04|LiM_2plus` | 11 | 33 | 27 | 33 | YES | 0 | 0 | 0 | 6 | 39.33 |
| `C05|M` | 13 | 39 | 33 | 39 | YES | 0 | 0 | 0 | 6 | 98.93 |
| `C05|M_plus` | 13 | 39 | 33 | 39 | YES | 0 | 0 | 0 | 6 | 101.34 |
| `C05|LiM_plus` | 14 | 42 | 36 | 42 | YES | 0 | 0 | 0 | 6 | 77.57 |
| `C05|LiM_2plus` | 14 | 42 | 36 | 42 | YES | 0 | 0 | 0 | 6 | 86.22 |
| `C08|M` | 16 | 48 | 42 | 48 | YES | 0 | 0 | 0 | 6 | 54.48 |
| `C08|M_plus` | 16 | 48 | 42 | 48 | YES | 0 | 0 | 0 | 6 | 40.80 |
| `C08|LiM_plus` | 17 | 51 | 45 | 51 | YES | 0 | 0 | 0 | 6 | 74.56 |
| `C08|LiM_2plus` | 17 | 51 | 45 | 51 | YES | 0 | 0 | 0 | 6 | 58.80 |
| `C09|M` | 11 | 33 | 27 | 33 | YES | 0 | 0 | 0 | 6 | 50.96 |
| `C09|M_plus` | 11 | 33 | 27 | 33 | YES | 0 | 0 | 0 | 6 | 170.91 |
| `C09|LiM_plus` | 12 | 36 | 30 | 36 | YES | 0 | 0 | 0 | 6 | 139.09 |
| `C09|LiM_2plus` | 12 | 36 | 30 | 36 | YES | 0 | 0 | 0 | 6 | 79.87 |
| `C13|M` | 12 | 36 | 30 | 36 | YES | 0 | 0 | 0 | 6 | 155.26 |
| `C13|M_plus` | 12 | 36 | 30 | 36 | YES | 0 | 0 | 0 | 6 | 176.55 |
| `C13|LiM_plus` | 13 | 39 | 33 | 39 | YES | 0 | 0 | 0 | 6 | 59.80 |
| `C13|LiM_2plus` | 13 | 39 | 33 | 39 | YES | 0 | 0 | 0 | 6 | 63.94 |
| `C14|M` | 15 | 45 | 39 | 45 | YES | 0 | 0 | 0 | 6 | 42.96 |
| `C14|M_plus` | 15 | 45 | 39 | 45 | YES | 0 | 0 | 0 | 6 | 69.78 |
| `C14|LiM_plus` | 16 | 48 | 42 | 48 | YES | 0 | 0 | 0 | 6 | 50.08 |
| `C14|LiM_2plus` | 16 | 48 | 42 | 48 | YES | 0 | 0 | 0 | 6 | 61.08 |
| `C15|M` | 10 | 30 | 24 | 30 | YES | 0 | 0 | 0 | 6 | 198.76 |
| `C15|M_plus` | 10 | 30 | 24 | 30 | YES | 0 | 0 | 0 | 6 | 141.78 |
| `C15|LiM_plus` | 11 | 33 | 27 | 33 | YES | 0 | 0 | 0 | 6 | 65.68 |
| `C15|LiM_2plus` | 11 | 33 | 27 | 33 | YES | 0 | 0 | 0 | 6 | 51.09 |
| `C16|M` | 6 | 18 | 12 | 18 | YES | 0 | 0 | 0 | 6 | 406.88 |
| `C16|M_plus` | 6 | 18 | 12 | 18 | YES | 0 | 0 | 0 | 6 | 301.84 |
| `C16|LiM_plus` | 7 | 21 | 15 | 21 | YES | 0 | 0 | 0 | 6 | 117.74 |
| `C16|LiM_2plus` | 7 | 21 | 15 | 21 | YES | 0 | 0 | 0 | 6 | 37.07 |
| `C17|M` | 17 | 51 | 45 | 51 | YES | 0 | 0 | 0 | 6 | 49.46 |
| `C17|M_plus` | 17 | 51 | 45 | 51 | YES | 0 | 0 | 0 | 6 | 42.17 |
| `C17|LiM_plus` | 18 | 54 | 48 | 54 | YES | 0 | 0 | 0 | 6 | 36.61 |
| `C17|LiM_2plus` | 18 | 54 | 48 | 54 | YES | 0 | 0 | 0 | 6 | 26.77 |
| `C01|M_tzvpd` | 12 | 36 | 30 | 36 | YES | 0 | 0 | 0 | 6 | 117.72 |
| `C02|M_tzvpd` | 15 | 45 | 39 | 45 | YES | 0 | 0 | 0 | 6 | 80.01 |
| `C03|M_tzvpd` ⚠️xTB | 18 | 54 | 48 | 54 | YES | 0 | 0 | 0 | 6 | 55.53 |
| `C04|M_tzvpd` | 10 | 30 | 24 | 30 | YES | 0 | 0 | 0 | 6 | 160.59 |
| `C05|M_tzvpd` | 13 | 39 | 33 | 39 | YES | 0 | 0 | 0 | 6 | 98.67 |
| `C08|M_tzvpd` | 16 | 48 | 42 | 48 | YES | 0 | 0 | 0 | 6 | 39.12 |
| `C09|M_tzvpd` | 11 | 33 | 27 | 33 | YES | 0 | 0 | 0 | 6 | **23.78** |
| `C13|M_tzvpd` | 12 | 36 | 30 | 36 | YES | 0 | 0 | 0 | 6 | 153.79 |
| `C14|M_tzvpd` | 15 | 45 | 39 | 45 | YES | 0 | 0 | 0 | 6 | 44.18 |
| `C15|M_tzvpd` | 10 | 30 | 24 | 30 | YES | 0 | 0 | 0 | 6 | 202.59 |
| `C16|M_tzvpd` | 6 | 18 | 12 | 18 | YES | 0 | 0 | 0 | 6 | 405.64 |
| `C17|M_tzvpd` | 17 | 51 | 45 | 51 | YES | 0 | 0 | 0 | 6 | 53.34 |

> ⚠️xTB = 几何为 `work/pilot12/C03/xtb_M/xtbopt.xyz`（见 R3-C04）。频率本身是 DFT AnFreq 的合法结果，**但频率点不在 DFT 极小上**。
> 最低实频 `23.78 cm⁻¹`（`C09|M_tzvpd`）与 `26.77`（`C17|LiM_2plus`）、`36.61`（`C17|LiM_plus`）、`37.07`（`C16|LiM_2plus`）都低于常规「柔性分子可接受」区间，但**冻结文件没有给低模阈值**（见 R3-C12），故本轮不据此判失败，只登记。

### 3.2 扩展集 24 位置

| 位置 | 登记源 | 频率块 | n_freq | 3N | 负频 | 判读 |
|---|---|:--:|---:|---:|---:|---|
| `FEC|*` (4) | `work/fec_execution_20261113_codex/recovery_*/job.out` | 有 | 未逐条计 3N | — | 未检 | 有频率串 |
| `VC|*` (4) | `work/vc_execution_20261114_codex/recovery_*/job.out` | 有 | 同上 | — | 未检 | 有频率串 |
| `EA|M`、`EA|M_plus`、`EA|LiM_plus` | parent_root `batch1/batch2…/job.out` | 有 | 同上 | — | 未检 | 有频率串 |
| **`EA|LiM_2plus`** | `../work/acceptance_4new_20261117/EA_parent_opt_4359476/job.out` | **无** | 0 | 45 | — | **A13 的「1/24 缺口」= 此位置**（父 Opt 作业） |
| ↳ 同一位置的**真实** AnFreq | `../work/acceptance_4new_20261117/EA_LiM_2plus/job.out`（job 4363501） | **有** | **45 = 3N** | 45 | **0** | 6 零模，最低实频 70.41，`G=-315.00882351` 与注册表一致 |
| `MA|M`、`MA|M_plus`、`MA|LiM_plus` | parent_root `batch3_ext_…/job.out` | 有 | 同上 | — | 未检 | 有频率串 |
| **`MA|LiM_2plus`** | `…/recovery_4279762/job.out` | **有** | **36 = 3N** | 36 | **0** | 6 零模，最低实频 40.18；**有频率，且无虚频** —— 与「频率缺口」无关 |
| `SN|*` (4) | `work/sn_*_execution_*/…` + `../work/acceptance_4new_20261117/SN_LiM_2plus/job.out` | 有 | SN|LiM_2plus: 33 = 3N（11 原子） | 33 | 0 | 6 零模，最低实频 40.83 |
| `TEGDME|M` | `../work/tegdme_m_anfreq_result_20261118/…/job.out` | 有 | **111 = 3N** | 111 | **0** | 6 零模，最低实频 12.19；`ACCEPTANCE_STAGE4` 25 项全过 |
| `TEGDME|M_plus` | `…_m_plus_anfreq_result_20261120/…/job.out` | 有 | **111 = 3N** | 111 | **0** | 6 零模，最低实频 14.59 |
| `TEGDME|LiM_plus` | `…_lim_plus_anfreq_result_20261121/…/job.out` | 有 | **114 = 3N** | 114 | **0** | 6 零模 |
| `TEGDME|LiM_2plus` | `…_lim_2plus_anfreq_result_20261122/…/job.out` | 有 | **114 = 3N** | 114 | **0** | 6 零模，最低实频 9.84 |

**关键结论：`MA|LiM_2plus` 与「23/24 频率缺口」是两个不同位置。** A13 的聚合数字把它们混在同一句里，最容易被误读为「MA 那个位置缺频率，所以没验虚频」。事实相反：MA 有完整频率且无虚频，它是**结构上真实、物种上失败**；真正只有指针缺陷的是 EA。

---

## 4. 与 INITIAL_AUDIT / A13 表述的差异（需更正项）

| # | 既有表述 | 本轮实测 | 性质 |
|---|---|---|---|
| 1 | 「23/24 有频率，缺的那一个必须查明」 | 缺的是 **`EA|LiM_2plus`**；其**实际有**合规 AnFreq（job 4363501），缺口是 `source_path` 指向父 Opt 作业 | **更正 + 降级**：簿记缺陷，非计算缺口 |
| 2 | 「`imaginary_modes` 非零 0 行 ⇒ 无虚频」 | 成立，且已**独立重解原始日志 60/60 复核**；但含义是「无低于 −1.00 cm⁻¹ 的模」 | **加强 + 限定** |
| 3 | 「`opt_converged` 是 QC 项」 | `production_qc` 60/60 为 `true`，但 60 条规范日志无 Opt 段；归档清单为 `""` | **新增 FAIL** |
| 4 | 「几何 VeryTightOpt / `a4=PROTOCOL_CLEAN`」 | 46/48 为 `TightOpt`；58/58 不满足冻结阈值；`C08|M`/`C09|M` 的 VeryTightOpt 来自 `M_tzvpd` 救援 | **新增 HOLD** |
| 5 | 「`level` 与冻结一致」 | 48 条生产腿一致；**12 条 `M` 行是 def2-TZVP，违反 `basis_by_state`** | **补充 HOLD** |
| 6 | 「成本不完整 2 行 = 口径未回填，A03 可直接修好」 | **该结论错误，且照做会违反冻结口径**：`cost_segments()` 的 `cost_scope` 明文 `do not substitute zero or HPC runtime`。正解是「HPC 段已知、总计不可知、有意留空」；应撤销回填建议，改为补 `cost_basis` 列 | **更正（削弱 INITIAL_AUDIT §7）** |
| 7 | 「TEGDME 431.08 CH 是旧 p90 的 6.03 倍」 | 431.08 精确；6.03 是**均值之比**，逐腿 4.75–7.61× | **限定** |
| 8 | 「扩展 accepted 0/24」 | 与 `production_ensemble_labels_extension_v1.csv`（SN 4 条 accepted）**直接矛盾**；且该表的 `sampling_limited→accepted` 违反冻结裁定 | **新增 FAIL ×2** |
| 9 | 「`MA|LiM_2plus` 是目标物种失败」 | 成立，且本轮进一步**排除**输入错误/电子态错误/结构错误（起点 Li–O 1.8176 Å 来自已验证极小） | **加强** |
| 10 | 「`DEC|M` 无异常」 | **几何为 xTB 极小点**，无 DFT Opt 日志 | **新增 FAIL** |

---

## 5. 本轮明确未做与不可做

- 未提交任何 HPC 作业，未运行 ORCA / xTB。
- 未修改 `production_ledger.csv`、`production_qc.csv`、`production_ensemble_labels*.csv`、`core18_v2_state_registry.csv`、`A13_refinement_verification.json`、`config/production_method_freeze_v1.json` 或任何阈值。
- 未删除任何失败记录、未把任何 `limited`/`provisional` 升为 `accepted`、未把任何 HOLD/FAIL 改写成 PASS。
- **未运行** `scripts/v2/a13_verify.py`（它会 `write_json` 覆写 A13 正式产物）；23/24 的结论由等价的只读重算得到。
- 扩展集 24 位置中 FEC/VC/EA(M,M_plus,LiM_plus)/MA(M,M_plus,LiM_plus)/SN(M,M_plus) 等 20 个位置的 `n_freq`、负频**未逐条重算**（只做了 `VIBRATIONAL FREQUENCIES` 存在性检查）；已重算的 5 个（MA|LiM_2plus、EA|LiM_2plus、SN|LiM_2plus、TEGDME 四腿）见 §3.2。
- 20 个扩展位置「无成本」未逐条核对 `sacct`（故 R3-C24 停在 PASS_WITH_LIMITATION）。

---

## 6. 复现命令

```bash
cd 电解液溶剂HB-Code
PY=.venv/Scripts/python.exe
D=docs/handoffs/a_v2_closeout_20261124

# 频率完整性 + 虚频独立复算（60/60，输出 flagged: 0）
$PY $D/_r3_freq_reparse.py .

# 冻结 VeryTightOpt 阈值 vs 58 条几何生产者日志
$PY $D/_r3_threshold_audit.py .

# 系综账本口径（n_registered / n_unique / acceptance）
$PY $D/_r3_ensemble_accounting.py .

# 物种身份 / EA 频率指针 / TEGDME / DEC xTB 几何
$PY $D/_r3_species_chk.py .

# A13 的 23/24 从何而来
grep -n "has_frequencies" scripts/v2/a13_verify.py

# opt_converged 的硬编码来源
sed -n '230,236p' scripts/production/ingest/import_hpc_numfreq.py
sed -n '284,289p' scripts/production/ingest/emit_wp2.py

# 验收规则：sampling_limited ⇒ limited
sed -n '625,663p' scripts/production/ensembles/build_production_ensemble_aggregator.py
```

---

## 7. 总体裁决

**PASS 10 / PASS_WITH_LIMITATION 9 / HOLD 11 / FAIL 4**（共 34 条主张）

**可以在 v2 冻结证书中直接引用的（PASS）**：60/60 无虚频（独立复算）、`n_freq==3N`（含 6 零模的限定）、48 条生产腿 `level` 与冻结一致、PBE0 未混入、0.35 Å 规则一致、TEGDME 431.08 CH、`MA|LiM_2plus` 的物种失败定性与其起点清白、严格恢复未放宽阈值。

**必须挂在 HOLD/FAIL 上、不得写成「已完成」的**：

1. **`opt_converged` 是空值转真值（FAIL）** —— 这是全审计最硬的缺陷，因为它同时污染了验收门（`emit_wp2.py` 的 QC 检查）与账本字段。
2. **冻结阈值从未在生产位置被执行（HOLD，实质 FAIL 级）** —— 58/58 生产者不达标，而恢复腿因 4.4e-7 被判死；同一把尺子两套用法。
3. **`DEC|M` 用 xTB 几何（FAIL）** —— 单点缺陷，但直接进入 `production_redox` 的 DEC 数值。
4. **扩展集两份正式表互相矛盾（FAIL ×2）** —— 0/24 vs 4/24 accepted，且后者违反 `sampling_limited→limited` 裁定。
5. **`n_registered` 语义（HOLD）** —— 3 个 `n_registered=0` 的位置被判 `accepted/complete`，「系综」实际是单构象点估计。
6. **EA 证据指针 + A13 丢掉 per-position details（HOLD）** —— 23/24 不可从发布产物复现，且指向错误的作业。

**未发现任何放宽阈值的证据**；反过来，本轮发现的是**阈值执行的不对称**（恢复腿从严、生产腿豁免），这与「放宽」方向相反，但同样破坏可审计性，必须由用户在 v2 前裁决口径。
