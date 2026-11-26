# WP3 pilot 包（8 腿，待提交）

- 模型合计：34.73 core-h（Lead 估计 35 core-h）
- 继续门槛：pilot 实测单腿核时在模型 +25% 内才继续其余 Tier 1

| 波 | 腿 | 态 | 任务 | 起点 | 模型核时 |
| --- | --- | --- | --- | --- | --- |
| A | `DMC_gas_M_opt_freq` | M | gas_m_opt_freq | work/sampling/DMC/M/r2_c08/xtbopt.xyz | 5.784 |
| A | `DMC_smd_M_minus_opt_freq` | M_minus | smd_anion_opt_freq | work/wp3_production_20261126/xtb_anion/DMC/xtbopt.xyz | 10.580 |
| B | `DMC_gas_M_plus_sp_at_gasM` | M_plus | gas_sp | wave_A:DMC_gas_M_opt_freq/geom_final.xyz | 0.500 |
| B | `DMC_gas_M_minus_sp_at_gasM` | M_minus | gas_sp | wave_A:DMC_gas_M_opt_freq/geom_final.xyz | 0.500 |
| A | `DME_gas_M_opt_freq` | M | gas_m_opt_freq | work/sampling/DME/M/r2_c14/xtbopt.xyz | 5.784 |
| A | `DME_smd_M_minus_opt_freq` | M_minus | smd_anion_opt_freq | work/wp3_production_20261126/xtb_anion/DME/xtbopt.xyz | 10.580 |
| B | `DME_gas_M_plus_sp_at_gasM` | M_plus | gas_sp | wave_A:DME_gas_M_opt_freq/geom_final.xyz | 0.500 |
| B | `DME_gas_M_minus_sp_at_gasM` | M_minus | gas_sp | wave_A:DME_gas_M_opt_freq/geom_final.xyz | 0.500 |

## 提交顺序

1. 等 b742 数组作业结束（不抢占、不取消）；
2. `scp -r` 本包到集群，`sbatch --array=1-4 run_wave_a.sbatch`；
3. wave A 完成后，用 `*.xyz` 末几何生成 wave B 的 4 个单点输入并提交；
4. 用 `sacct` 逐腿取 Elapsed/AllocCPUS 算实测核时，与模型比对 +25% 门槛。

