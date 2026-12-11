# 审计报告 A 部分：DEC 成本取证（Member A / t45）

独立审计员：Member C。本文件是 `AUDIT_REPORT.md` §1.3 + §2 F-A1/F-A2/F-A4/F-A5 的独立成篇版，
可单独阅读、单独复跑。**未修改 A 的任何交付物。**

## 结论

A 的物理与算术**全部成立**；缺陷集中在**表格语义**与**裁决落地**两处。

| 检查项 | 结论 |
|---|---|
| 15 列齐全 | ✅ 12 行 × 15 列，无缺列无多列 |
| `evidence_path` 存在 | ✅ 12/12 存在 |
| `source_hash` 与 `evidence_path` 匹配 | ⚠️ **10/12 匹配，2 行不匹配（F-A1）** |
| 是否出现"墙钟×核数=实际CPU" | ✅ **没有**。用的全是 sacct `TotalCPU`；`CPUTimeRAW` 被明确拒绝 |
| COMPLETE/PARTIAL/MISSING 与证据一致 | ✅ 一致（本地段 MISSING、HPC 段 KNOWN_SEGMENT、腿 PARTIAL） |
| `core_hours = TotalCPU/3600` | ✅ 6/6 逐位精确 |
| 无 0 / 无替代 / 无平均 | ✅ 6 条禁令逐条核对，一条未犯 |
| Lead 裁决的 caveat 是否落地 | ❌ **未落地（F-A4）** |

## 1. 六个数：`core_hours = TotalCPU/3600`

```
python docs/handoffs/wpb5_d3_1_d4_20261211/audit_probes.py cost
```

| job | sacct TotalCPU | TotalCPU/3600 | A 表值 | |
|---|---:|---:|---:|---|
| 3650157_0 (rejected) | 8 271 s | 2.297500 | 2.297500 | ✅ |
| 3650157_1 (rejected) | 24 595 s | 6.831944 | 6.831944 | ✅ |
| 3657089_0 (NumFreq, cost basis) | 60 895 s | 16.915278 | 16.915278 | ✅ |
| 3657089_1 (NumFreq, cost basis) | 61 819 s | 17.171944 | 17.171944 | ✅ |
| 3713652_12 (AnFreq, accepted) | 6 463 s | 1.795278 | 1.795278 | ✅ |
| 3713652_13 (AnFreq, accepted) | 5 242 s | 1.456111 | 1.456111 | ✅ |

我把 `dec_cost_sacct_readonly.txt` 的 `h:mm:ss` 独立解析为秒再算一遍，与 CSV 的 `total_cpu` 逐位相同。

## 2. `CPUTimeRAW = Elapsed × AllocCPUS`（A 拒绝它的理由成立）

| job | Elapsed | AllocCPUS | 乘积 | sacct CPUTimeRAW |
|---|---:|---:|---:|---:|
| 3657089_0 | 15 492 | 4 | 61 968 | 61 968 ✅ |
| 3657089_1 | 15 709 | 4 | 62 836 | 62 836 ✅ |
| 3713652_12 | 1 639 | 4 | 6 556 | 6 556 ✅ |

⇒ 它恒等于 `Elapsed×AllocCPUS`，用它当 CPU 就是铁律禁止的冒充。A 的判断正确。

## 3. 账本 `hpc_core_hours` 不是实测 CPU（A §3.2 成立）

| 腿 | wall_sec | ×4/3600 | 账本值 | 与 TotalCPU 口径差 |
|---|---:|---:|---:|---:|
| M_plus | 15 490.564 | 17.211738 | 17.211738 | +1.753% |
| LiM_plus | 15 707.493 | 17.452770 | 17.452770 | +1.635% |

## 4. 本地段 MISSING 判定成立（A 最有价值的新发现）

```
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_local_logs.py
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_input_line.py
```

| 项 | A 称 | 我实测 |
|---|---|---|
| M_plus stdout sha256 | `d74c8905…f46a` | 同 ✅ |
| M_plus 行数/字节 | 29 922 / 1 582 433 | 同 ✅ |
| LiM_plus stdout sha256 | `32333887…4e64c` | 同 ✅ |
| LiM_plus 行数/字节 | 26 146 / 1 401 113 | 同 ✅ |
| `TOTAL RUN TIME` / `CPU time` 命中 | 0 / 0（两腿都是） | 0 / 0 ✅ |
| Opt 圈数 | 38 / 34 | 38 / 34 ✅ |
| HURRAY | 各 1 | 各 1 ✅ |
| 逐圈计时条数 | 37 / 33 | 37 / 33 ✅ |
| 逐圈合计 | 21 888.195 / 6 714.771 s | 同 ✅ |
| median / min / max | 208.300 / 123.134 / **12 984.900**；205.818 / 122.621 / 266.254 | 同 ✅ |
| 剔除 2 离群后 | 35 圈 7 263.596 s | 同 ✅ |
| 中断位置 | 94 (of 102) / 67 (of 108) | 末行正是这两句 ✅ |
| `Number of displacements` | `108 - 6` / `114 - 6` | 同 ✅ |
| 输入行 | `! wB97X-D4 def2-TZVPD Opt NumFreq SMD(acetonitrile) TightOpt TightSCF SlowConv` | 逐字相同 ✅ |
| `%pal nprocs 4` | 4 线程 | 命中，nprocs 4 ✅ |

⇒ 本地 Opt 确实收敛、NumFreq 确实被杀、**没有合规成本数**。`MISSING` 正确；A 明确不采用逐圈墙钟求和也正确。

## 5. 归因分裂成立（A 第二个实质发现）

| 判据 | NumFreq 3657089 | AnFreq 3713652 | 已安装值 | 指向 |
|---|---|---|---|---|
| canonical log sha | `39b597de` | `b09cf22c` / `3c85273a` | `b09cf22c` / `3c85273a` | AnFreq |
| .hess sha | `df7815a0` / `1b201a94` | `9867604a` / `ba88b466` | `9867604a` / `ba88b466` | AnFreq |
| lowest_freq_cm1 | **71.42 / 39.45** | **61.38 / 57.67** | 61.38 / 57.67 | AnFreq |
| 账本 hpc_wall_sec | **15 490.564 / 15 707.493** | 1 637.034 / 1 329.291 | 15 490.564 / 15 707.493 | NumFreq |

赔率复算：9.4626× / 11.8164×（A 写 9.46× / 11.82×）✅

## 6. A 自己的 pin 文件

```
python docs/handoffs/wpb5_d3_1_d4_20261211/_probe_pins.py
→ pins checked: 27, mismatches/missing: 0
```
27 条 pin（交付物 + 账本 + 本地 stdout + superseded 拼接日志 + `.opt` + `.hess` + `.json` + AnFreq job.log）**全部匹配**。

## 7. 发现的问题

### F-A1（MEDIUM）两行的 `source_hash` 不是 `evidence_path` 的哈希

- 位置：`dec_cost_reconciliation.csv` 第 **6** 行（M_plus）、第 **12** 行（LiM_plus），stage = `hpc_anfreq_3713652_accepted_science`
- `evidence_path` 是 `work/hpc_anfreq_cohort_20261016/hpc_runs/DEC_*/job.log`
- `source_hash` 填的却是 **`.hess`** 哈希：
  - 第 6 行 `9867604a…` → 属于 `work/wp2prod/DEC/M_plus/DEC_M_plus.hess`（134 751 B）
  - 第 12 行 `ba88b466…` → 属于 `work/wp2prod/DEC/LiM_plus/DEC_LiM_plus.hess`（149 747 B）
  - 而 job.log 的真实哈希是 `b09cf22c…` / `3c85273a…`
- **不是造假**：两个哈希都真实存在、都指向同一次 AnFreq 执行；A 的 `dec_cost_evidence_index.json` 里把 job.log 与 job.hess 分列两条，各自哈希正确。问题是**同一行内路径与哈希不同源**。
- 按 t47 验收的字面标准（"逐行验 evidence_path 真实存在且 sha256 匹配"），这 2/12 **不过**。
- 修法（一行）：`evidence_path` 换成 `.hess`，或 `source_hash` 换成 job.log 哈希并加 `hess_sha256`。

### F-A2（LOW-MEDIUM）同名文件两种 schema

- A：`docs/handoffs/.../dec_cost_reconciliation.csv`（15 列 / 12 行）
- B：`outputs/.../wpb5_full12_20261211/cost_provenance/dec_cost_reconciliation.csv`（8 列 / 2 行，由 `build_wp5_target_pool.py:431` 生成，写进 manifest）
- 同名不同义，后者**不含** `evidence_path`/`source_hash`，无法自证。建议 B 改名。

### F-A4（MEDIUM，流程）Lead 裁决的 caveat 未落地

- Lead 要求 `cost_scope` 写明 `superseded-attempt charge … Do not present it as the cost of the accepted evidence.`
- 实测账本 C03 两行 `cost_scope` 仍是原文（只讲 HPC-only / 不要填 0）。
- A 的 `dec_cost_evidence_index.json` 的 `attribution_split.decision` 仍写 `"NOT made by this forensics. Escalated to Lead."` —— 裁决已下，A 的产物停在"待裁决"。
- 不改账本正确；但应在 A 的 `audit_note` / index 里补 `lead_ruling`，账本 `cost_scope` 改动单独走变更控制。

### F-A5（信息）历史表里仍有一个当前代码拒绝产生的成本数

见 `AUDIT_REPORT.md` F-A5：`blind_replay/AB_round_summary.csv` 的 B 前置成本恒为 `244.440`，而修复后的代码返回 `(24, None)`；`244.440 − 227.229 = 17.211` 正好是 DEC M_plus 的 `hpc_core_hours`，证明该历史表是旧 fallback 产物。**不是 A 的错**，但任何引用 244.440 的下游都在用一个当前代码判定为不可追溯的数。

## 8. 未验证（UNVERIFIED）

- **UNVERIFIED** 亲自 ssh 复跑 `sacct`（用的是 A 的只读捕获，但对它的算术做了独立复算与 ORCA 交叉验证）
- **UNVERIFIED** 本地段的真实墙钟（A 已证明不可用，我也认可不可用；**没有**尝试估算）
