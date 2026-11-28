# WP3 pilot wave A QC（4624847）

## 总判

- 腿数：4；**PASS 0 / FAIL 4**
- 实测核时合计：**17.734 core-h**（其中收敛腿 0.000）
- **Tier 1 放行：NO**

## 逐腿

| 腿 | Slurm | Elapsed | 核时 | 模型 | τ | ORCA | OPT DONE | 五项 | 虚频 | 模式数/3N | Gibbs | 连通性 | 判定 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DMC_gas_M_opt_freq | COMPLETED | 00:16:51 | 1.123 | 5.784 | -80.6% | Y | Y | 4/5 | 0 | 36/36 | Y | Y | **FAIL** |
| DMC_smd_M_minus_opt_freq | COMPLETED | 01:48:01 | 7.201 | 10.580 | -31.9% | Y | N | 0/5 | - | 0/36 | - | Y | **FAIL** |
| DME_gas_M_opt_freq | COMPLETED | 00:37:47 | 2.519 | 5.784 | -56.4% | Y | Y | 3/5 | 0 | 48/48 | Y | Y | **FAIL** |
| DME_smd_M_minus_opt_freq | COMPLETED | 01:43:22 | 6.891 | 10.580 | -34.9% | Y | N | 0/5 | - | 0/48 | - | Y | **FAIL** |

## 失败明细（不静默）

### DMC_gas_M_opt_freq（4624847_1）

- Energy change 1.05e-06 > 2e-07

### DMC_smd_M_minus_opt_freq（4624847_2）

- 无 OPTIMIZATION RUN DONE（Opt 未收敛）
- 撞到优化循环上限/未收敛警告
- Energy change 1.6e-06 > 2e-07
- RMS gradient 2.21e-05 > 8e-06
- MAX gradient 7.78e-05 > 3e-05
- RMS step 0.000231 > 0.0001
- MAX step 0.000779 > 0.0002
- 无 AnFreq 频率块
- 虚频数缺失
- 无热化学 Gibbs

### DME_gas_M_opt_freq（4624847_3）

- Energy change 6.98e-06 > 2e-07
- MAX step 0.000299 > 0.0002

### DME_smd_M_minus_opt_freq（4624847_4）

- 无 OPTIMIZATION RUN DONE（Opt 未收敛）
- 撞到优化循环上限/未收敛警告
- Energy change 2.58e-06 > 2e-07
- RMS gradient 5.71e-05 > 8e-06
- MAX gradient 0.000232 > 3e-05
- RMS step 0.0126 > 0.0001
- MAX step 0.067 > 0.0002
- 无 AnFreq 频率块
- 虚频数缺失
- 无热化学 Gibbs

## 口径说明

- Slurm COMPLETED / ORCA TERMINATED NORMALLY 都不等于 accepted：判据是五项几何阈值 + AnFreq 完整 + 热化学 + 连通性。
- 未收敛腿（SMD M−）的核时只代表一次失败尝试，不能当作收敛腿成本。
- ORCA 对气相腿打出了 OPTIMIZATION RUN DONE，但最后一块收敛表仍有 ΔE/MAX step 超差 —— 与冻结五项阈值口径不一致，需裁决。

