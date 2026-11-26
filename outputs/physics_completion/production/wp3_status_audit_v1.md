# WP3 状态链审计 v1（零新增计算）

生成时间（UTC）：`2026-11-26T11:13:41.284764+00:00`

口径：本报告只读账本与 ORCA 日志，不产生新计算；所有状态按 fail-closed 三态（PASS / FAIL / UNKNOWN）登记，证据缺失记 UNKNOWN。

## 1. 六个 redox 量的可交付性

| 量 | 轴 | 介质 | 状态分布 |
| --- | --- | --- | --- |
| `P1a_ox` | oxidation | P1 | missing:12 |
| `P1a_red` | reduction | P1 | missing:12 |
| `P1v_ox` | oxidation | P1 | missing:12 |
| `P1v_red` | reduction | P1 | missing:12 |
| `P2_ox` | oxidation | P2 | accepted:11, limited:1 |
| `P2_red` | reduction | P2 | missing:12 |

## 2. 逐分子矩阵

| 分子 | 量 | 状态 | 门控 | 原因 |
| --- | --- | --- | --- | --- |
| C01 DMC | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C01 DMC | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C01 DMC | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C01 DMC | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C01 DMC | `P2_ox` | limited | - | SMD legs present with acceptance=limited |
| C01 DMC | `P2_red` | missing | - | no SMD M_minus leg registered |
| C02 EMC | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C02 EMC | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C02 EMC | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C02 EMC | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C02 EMC | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C02 EMC | `P2_red` | missing | - | no SMD M_minus leg registered |
| C03 DEC | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C03 DEC | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C03 DEC | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C03 DEC | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C03 DEC | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C03 DEC | `P2_red` | missing | - | no SMD M_minus leg registered |
| C04 EC | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C04 EC | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C04 EC | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C04 EC | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C04 EC | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C04 EC | `P2_red` | missing | - | no SMD M_minus leg registered |
| C05 PC | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C05 PC | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C05 PC | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C05 PC | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C05 PC | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C05 PC | `P2_red` | missing | - | no SMD M_minus leg registered |
| C08 DME | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C08 DME | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C08 DME | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C08 DME | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C08 DME | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C08 DME | `P2_red` | missing | - | no SMD M_minus leg registered |
| C09 DOL | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C09 DOL | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C09 DOL | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C09 DOL | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C09 DOL | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C09 DOL | `P2_red` | missing | - | no SMD M_minus leg registered |
| C13 GBL | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C13 GBL | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C13 GBL | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C13 GBL | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C13 GBL | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C13 GBL | `P2_red` | missing | - | no SMD M_minus leg registered |
| C14 SL | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C14 SL | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C14 SL | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C14 SL | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C14 SL | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C14 SL | `P2_red` | missing | - | no SMD M_minus leg registered |
| C15 DMSO | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C15 DMSO | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C15 DMSO | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C15 DMSO | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C15 DMSO | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C15 DMSO | `P2_red` | missing | - | no SMD M_minus leg registered |
| C16 AN | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C16 AN | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C16 AN | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C16 AN | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C16 AN | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C16 AN | `P2_red` | missing | - | no SMD M_minus leg registered |
| C17 TMP | `P1v_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C17 TMP | `P1v_red` | missing | - | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C17 TMP | `P1a_ox` | missing | - | no production gas-phase M_plus leg; legacy phase2_p1a is r2SCAN-3c pilot |
| C17 TMP | `P1a_red` | missing | unbound_anion_rule | no production gas-phase M_minus leg; legacy phase2_p1a is r2SCAN-3c pilot；且该量受门控：anion_binding=not_evaluated: identity or energy evidence missing |
| C17 TMP | `P2_ox` | accepted | - | SMD legs present with acceptance=accepted |
| C17 TMP | `P2_red` | missing | - | no SMD M_minus leg registered |

## 3. 现有腿的成员 QC（按段三态）

登记腿总数：246

| 段 | PASS | FAIL | UNKNOWN | 其他 |
| --- | --- | --- | --- | --- |
| scf | 209 | 2 | 35 | - |
| geometry | 13 | 75 | 158 | - |
| frequency | 204 | 5 | 37 | - |
| identity | 0 | 0 | 246 | - |
| member_qc | 68 | 34 | 2 | PENDING:51, SUPERSEDED:91 |

| slot | 登记状态 |
| --- | --- |
| LiM_2plus | computed:14, failed:2, pending:3, ready:12, superseded:23, technical_complete_qc_failed:16 |
| LiM_plus | computed:16, ready:12, superseded:20, technical_complete_qc_failed:6 |
| M | computed:18, ready:12, superseded:22, technical_complete_qc_failed:2 |
| M_plus | computed:20, ready:12, superseded:26, technical_complete_qc_failed:10 |

## 4. 历史 P1a / P1v 记录的 pilot 属性

- 行数：12
- Opt 关键字：`! r2SCAN-3c Opt`
- 电荷/多重度行：`* xyz 1 2`
- 阴离子极小个数：0

- 气相 Opt 只有 r2SCAN-3c 级别，不是 wB97X-D4/def2-TZVPD 生产协议
- 没有 AnFreq / 热化学：只能给电子能差，不能给 Gox
- anion_opt_eh 全空：P1a 还原轴从未真正弛豫，历史 EA 只是垂直单点
- 因此 phase2_p1a 的 ip_p1a / ea_p1v 只能作为 pilot 诊断，不得进入 P1 生产标签

## 5. 已测成本

| 态 | n | mean core-h | median core-h | min | max |
| --- | --- | --- | --- | --- | --- |
| LiM_2plus | 12 | 12.434 | 11.375 | 2.275 | 27.489 |
| LiM_plus | 11 | 10.012 | 9.775 | 0.835 | 20.006 |
| M_plus | 11 | 11.254 | 11.646 | 1.364 | 23.481 |
| M_tzvpd | 12 | 8.620 | 6.805 | 0.560 | 31.922 |

## 6. 缺口

- P1v / P1a 没有任何 wB97X-D4/def2-TZVPD 生产腿（气相 0 腿）
- M_minus（阴离子）在气相与 SMD 都没有生产腿 -> Sred/EA 轴完全空缺
- SMD M/M_plus 腿存在，但五项阈值的逐项数值未入账本，几何段只能记 UNKNOWN；Opt 证据源是 outputs/week4/t2_opt_freq/<MOL>/<MOL>_optfreq.out（12 个含 OPTIMIZATION RUN 的生产者日志，Lead 已并入 t13 作为 Opt 证据），数值解析归 t13，本审计不重复实现解析器
- M 的中性腿在成本账本里只有 def2-TZVP（pilot）与 def2-TZVPD 两类，相减前必须按 label_eligibility_rule 确认基组一致
- 身份段在腿账本里没有逐腿字段，需从 state_identity/state_identity_qc.csv 回填

