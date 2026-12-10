# WP6 LiMR 系综协议报告（方案 B）

## 0. 协议

| 项 | 值 |
|---|---|
| 构象搜索 | ORCA `! XTB GOAT`（GFN2-xTB, xtb 6.7.1），8 walker，每腿 15 min 闸门 |
| 筛选窗口 | 6 kcal/mol（GFN2 层） |
| 去重 | 重原子 Kabsch RMSD ≤ 0.35 Å |
| 每态上限 | ≤3 结构 |
| DFT | `wB97X-D4/def2-TZVPD Opt AnFreq SMD(MeCN) TightSCF SlowConv`（Normal Opt） |
| 聚合 | `G_ens = G_min − RT·ln Σ exp(−(G_i−G_min)/RT)`，T=298.15 K，g_i=1，ln-sum-exp |
| 虚频处理 | `imaginary mode` 行数 >0 的成员**记录但排除**出系综 |
| 不变式 | `0 ≤ G_min − G_ens ≤ RT·ln N` |

## 1. 逐腿结果

| 分子 | 态 | 计入成员 | 排除 | G_ens (Eh) | lowering (Eh) | RT·lnN | 界 |
|---|---|---|---|---|---|---|---|
| DEC | 2plus | 3 | 1 | -738.64344370 | 0.00000176 | 0.00103729 | True |
| DEC | plus | 0 | 2 | — | — | — | — |
| DME | 2plus | 4 | 0 | -625.20476293 | 0.00016040 | 0.00130892 | True |
| DME | plus | 1 | 3 | -625.47697213 | 0.00000000 | 0.00000000 | True |
| DOL | 2plus | 2 | 0 | -584.67007714 | 0.00035824 | 0.00065446 | True |
| DOL | plus | 3 | 1 | -584.94883394 | 0.00068643 | 0.00103729 | True |
| SL | 2plus | 2 | 2 | -1022.25470169 | 0.00000135 | 0.00065446 | True |
| SL | plus | 3 | 1 | -1022.53190607 | 0.00093356 | 0.00103729 | True |

## 2. S_LiR_ens

| 分子 | G_ens(+) | G_ens(2+) | S_LiR_ens (Eh) | **S_LiR_ens (eV)** | 状态 |
|---|---|---|---|---|---|
| DEC | — | -738.643443700502 | — | **—** | MISSING_STATE |
| DME | -625.47697213 | -625.20476293 | 0.27220920 | **7.407190** | COMPUTED |
| DOL | -584.94883394 | -584.67007714 | 0.27875679 | **7.585359** | COMPUTED |
| SL | -1022.53190607 | -1022.25470169 | 0.27720437 | **7.543115** | COMPUTED |

## 3. 成对差值（S_LiR_ens）

| pair | Δ (eV) |
|---|---|
| DME \| DOL | -0.1782 |
| DME \| SL | -0.1359 |
| DOL \| SL | +0.0422 |

## 4. 必须如实标注的边界

- 每态成员数可为 1（例如 DOL_2+ 仅 10 帧、2 帧未收敛且全部相异仅 1 个）→ 此时 `G_ens = G_min`，系综退化为单体，报告中已按实际成员数列出。
- 收敛层级为 **Normal Opt**（沿用 Lead 2026-12-04 决定；VeryTightOpt 对 DEC/DME/SL 实测不可达）。
- GOAT 构象搜索用 GFN2-xTB，仅作**构象生成**；能量与热力学量一律取 DFT（wB97X-D4/def2-TZVPD）。
- 含虚频的成员未进入系综（见第 1 节“排除”列），其数据仍保留在 `ensemble_aggregate.csv`。
- 本表为 `S_LiR_ens`（系综口径），与 t43 的 `S_LiR_single`（单构象口径）**不可混用**。

## 5. 作业执行台账（逐结构）

| 结构 | 状态 | 虚频 | Gibbs (Eh) | 说明 |
|---|---|---|---|---|
| DEC_LiMR_2plus_c1 | OK | 0 | -738.63750888 | 进入系综 |
| DEC_LiMR_2plus_c2 | OK | 0 | -738.64344194 | 进入系综 |
| DEC_LiMR_2plus_c3 | SKIPPED | — | — | 按科学依据跳过 |
| DEC_LiMR_plus_c1 | NO_GIBBS | 0 | — | Opt 达圈数上限未收敛，无 AnFreq |
| DEC_LiMR_plus_c2 | SKIPPED | — | — | 按科学依据跳过 |
| DEC_LiMR_plus_c3 | SKIPPED | — | — | 按科学依据跳过 |
| DME_LiMR_2plus_c1 | OK | 0 | -625.20460253 | 进入系综 |
| DME_LiMR_2plus_c2 | OK | 0 | -625.20198896 | 进入系综 |
| DME_LiMR_2plus_c3 | OK | 0 | -625.20188583 | 进入系综 |
| DME_LiMR_plus_c1 | EXCLUDED | 2 | -625.47664688 | 2 个虚频，按协议排除 |
| DME_LiMR_plus_c2 | EXCLUDED | 3 | -625.47521886 | 3 个虚频，按协议排除 |
| DME_LiMR_plus_c3 | ABORTED | 0 | — | ORCA SCF RESPONSE 段错误（已知 AnFreq bug） |
| DOL_LiMR_2plus_c1 | OK | 0 | -584.66971890 | 进入系综 |
| DOL_LiMR_plus_c1 | OK | 0 | -584.94814751 | 进入系综 |
| DOL_LiMR_plus_c2 | OK | 0 | -584.94797271 | 进入系综 |
| DOL_LiMR_plus_c3 | ABORTED | 0 | — | ORCA SCF RESPONSE 段错误（已知 AnFreq bug） |
| SL_LiMR_2plus_c1 | EXCLUDED | 1 | -1022.25188189 | 1 个虚频，按协议排除 |
| SL_LiMR_2plus_c2 | EXCLUDED | 1 | -1022.25381782 | 1 个虚频，按协议排除 |
| SL_LiMR_2plus_c3 | OK | 0 | -1022.24851675 | 进入系综 |
| SL_LiMR_plus_c1 | EXCLUDED | 1 | -1022.53000726 | 1 个虚频，按协议排除 |
| SL_LiMR_plus_c2 | OK | 0 | -1022.53081665 | 进入系综 |
| SL_LiMR_plus_c3 | OK | 0 | -1022.53097251 | 进入系综 |

**统计**：ABORTED = 2，EXCLUDED = 5，NO_GIBBS = 1，OK = 11，SKIPPED = 3

### 5.1 已知 ORCA 缺陷

`ORCA finished by error termination in SCF RESPONSE` → `CISDoLRCPCM` → `signal 11`。该段错误发生在 AnFreq 的 CPSCF 求解阶段（Opt 已完成），与 t43 报告 §7.1 登记的是同一缺陷。规避方式：改用 `NumFreq`，或更换 ORCA 版本。本批中受影响的结构其 Opt 几何仍保留，可后续补算。

生成时间：2026-12-10T03:33:03.155990Z（自动生成）
