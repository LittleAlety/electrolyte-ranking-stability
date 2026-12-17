# WP3C 结果：OR-P6 的 66 对系综边界与状态会计（Q2）

- 日期：2026-12-17；预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP3C_20261217.md`
- 数据：Repo A 已冻结的主集 12 数据；零新计算
- **OR-P6 总判定保持 FAIL**；本 WP 只做后续机制分析，不改写判据或负结果。

## 0. 判定汇总

| 假设 | 判据 | 结果 | 判定 |
|---|---|---|---|
| H3C-1 | E→S 翻转 ≤10/66 | 6/66 | **PASS** |
| H3C-2 | S→Ens 翻转 ≤10/66 | 8/66 | **PASS** |
| H3C-3 | ≥6/12 分子的主导状态 ∈ {LiM+,LiM2+} | 9/12 | **PASS** |

## 1. 排序转移（12 分子；Top-6/Top-3）

| 转移 | Spearman | Top-6 Jaccard | Top-6 改变 | Top-3 Jaccard | Top-3 改变 |
|---|---:|---:|---|---:|---|
| E_to_S | 0.951 | 1.000 | 否 | 0.500 | 是 |
| S_to_Ens | 0.839 | 0.714 | 是 | 1.000 | 否 |
| E_to_Ens | 0.902 | 0.714 | 是 | 0.500 | 是 |

翻转对列表：
- E→S：DEC|DME, DMSO|GBL, DOL|EC, EMC|PC, EMC|TMP, PC|TMP
- S→Ens：DEC|DME, DMC|SL, DMC|TMP, DOL|TMP, EC|TMP, EMC|TMP, PC|TMP, SL|TMP

## 2. D_ens 的逐状态会计恒等式

- 恒等式：`D_ens = δ_M − δ_Mp − δ_Li1 + δ_Li2`（δ = G_primary − G_ensemble）；12 分子最大残差 0.000000 eV。
- S→Ens 翻转与恒等式条件的不一致数：0。
> 这是精确会计/恒等式，不是独立预测理论；不把翻转条件包装成预测规律。

| 分子 | D_ens (eV) | δ_M | δ_Mp | δ_Li1 | δ_Li2 | 主导状态 |
|---|---:|---:|---:|---:|---:|---|
| AN | -0.017 | 0.000 | 0.000 | 0.017 | 0.000 | LiM_plus |
| DEC | 0.037 | 0.034 | 0.000 | 0.001 | 0.004 | M |
| DMC | -0.000 | 0.000 | 0.000 | 0.000 | 0.000 | LiM_plus |
| DME | 0.147 | 0.015 | 0.012 | 0.000 | 0.144 | LiM_2plus |
| DMSO | 0.012 | 0.000 | 0.000 | 0.004 | 0.016 | LiM_2plus |
| DOL | -0.006 | 0.002 | 0.016 | 0.008 | 0.016 | LiM_2plus |
| EC | 0.002 | 0.002 | 0.017 | 0.000 | 0.018 | LiM_2plus |
| EMC | -0.029 | 0.026 | 0.046 | 0.009 | 0.000 | M_plus |
| GBL | 0.045 | 0.018 | 0.000 | 0.003 | 0.029 | LiM_2plus |
| PC | -0.012 | 0.000 | 0.017 | 0.010 | 0.015 | M_plus |
| SL | 0.053 | 0.000 | 0.018 | 0.003 | 0.073 | LiM_2plus |
| TMP | -0.242 | 0.026 | 0.000 | 0.350 | 0.081 | LiM_plus |

主导状态计数：LiM_plus=3；M=1；LiM_2plus=6；M_plus=2。

## 3. 系综修正与排序裕量（66 对）

- 对每一对：`|ΔD_ens|`、`margin_single=|D_single,i−D_single,j|`、比值 `|ΔD_ens|/margin_single`。
- 翻转仅在 `|ΔD_ens| > margin_single` 且同号时发生（恒等式）；表中 `ratio>1` 的对不必然翻转，需同号条件。
- 翻转对：
  - DEC|DME: flip_E→S=1, flip_S→Ens=1, margin_single=0.001, |ΔD_ens|=0.109, ratio=124.695
  - DMC|SL: flip_E→S=0, flip_S→Ens=1, margin_single=0.028, |ΔD_ens|=0.053, ratio=1.906
  - DMC|TMP: flip_E→S=0, flip_S→Ens=1, margin_single=0.176, |ΔD_ens|=0.242, ratio=1.374
  - DMSO|GBL: flip_E→S=1, flip_S→Ens=0, margin_single=0.116, |ΔD_ens|=0.033, ratio=0.281
  - DOL|EC: flip_E→S=1, flip_S→Ens=0, margin_single=0.062, |ΔD_ens|=0.009, ratio=0.142
  - DOL|TMP: flip_E→S=0, flip_S→Ens=1, margin_single=0.044, |ΔD_ens|=0.236, ratio=5.370
  - EC|TMP: flip_E→S=0, flip_S→Ens=1, margin_single=0.106, |ΔD_ens|=0.245, ratio=2.304
  - EMC|PC: flip_E→S=1, flip_S→Ens=0, margin_single=0.020, |ΔD_ens|=0.017, ratio=0.835
  - EMC|TMP: flip_E→S=1, flip_S→Ens=1, margin_single=0.017, |ΔD_ens|=0.213, ratio=12.326
  - PC|TMP: flip_E→S=1, flip_S→Ens=1, margin_single=0.038, |ΔD_ens|=0.230, ratio=6.131
  - SL|TMP: flip_E→S=0, flip_S→Ens=1, margin_single=0.204, |ΔD_ens|=0.295, ratio=1.447

## 4. TMP / SL / DME 的逐状态统计（重点）

### TMP

| 状态 | n_members | offset(primary−min) kcal | lowering(min−ens) kcal | δ(primary−ens) kcal | Q | n_eff |
|---|---:|---:|---:|---:|---:|---:|
| M | 2 | 0.331 | 0.268 | 0.599 | 1.572 | 1.862 |
| M_plus | 3 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 |
| LiM_plus | 3 | 7.656 | 0.407 | 8.063 | 1.988 | 2.000 |
| LiM_2plus | 3 | 1.492 | 0.386 | 1.878 | 1.918 | 2.154 |

### SL

| 状态 | n_members | offset(primary−min) kcal | lowering(min−ens) kcal | δ(primary−ens) kcal | Q | n_eff |
|---|---:|---:|---:|---:|---:|---:|
| M | 1 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 |
| M_plus | 2 | 0.000 | 0.406 | 0.406 | 1.986 | 2.000 |
| LiM_plus | 1 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 |
| LiM_2plus | 2 | 1.657 | 0.035 | 1.692 | 1.061 | 1.122 |

### DME

| 状态 | n_members | offset(primary−min) kcal | lowering(min−ens) kcal | δ(primary−ens) kcal | Q | n_eff |
|---|---:|---:|---:|---:|---:|---:|
| M | 3 | 0.000 | 0.346 | 0.346 | 1.794 | 2.057 |
| M_plus | 3 | 0.000 | 0.270 | 0.270 | 1.577 | 2.089 |
| LiM_plus | 1 | 0.000 | 0.000 | 0.000 | 1.000 | 1.000 |
| LiM_2plus | 2 | 3.308 | 0.002 | 3.311 | 1.004 | 1.008 |

**TMP|SL 对**：{"pair": "SL|TMP", "a": "SL", "b": "TMP", "D_elec_a_ev": 0.582131, "D_elec_b_ev": 0.458318, "D_single_a_ev": 0.553076, "D_single_b_ev": 0.349154, "D_ens_a_ev": 0.052821, "D_ens_b_ev": -0.242238, "D_ensemble_a_ev": 0.500255, "D_ensemble_b_ev": 0.591392, "margin_elec_ev": 0.12381299999999995, "margin_single_ev": 0.203922, "margin_ensemble_ev": 0.09113700000000002, "delta_D_ens_ev": 0.295059, "abs_delta_D_ens_ev": 0.295059, "ratio_delta_ens_over_margin_single": 1.44692088151352, "flip_E_to_S": 0, "flip_S_to_Ens": 1, "identity_S_to_Ens": 1}

## 5. 诚实结论

1. E→S 与 S→Ens 的翻转对都很少（若 H3C-1/2 PASS）：排序变化集中在少数边界对，不是全局洗牌。
2. D_ens 的大小可由逐状态 δ 精确会计（δ=offset+lowering）；TMP 的 LiM+ 态（primary 远离最低构象、且 ensemble lowering 大）是其主要贡献之一。
3. 这些会计关系是恒等式；**不构成预测理论**；OR-P6 的 FAIL 与量级不成立结论不变。
4. 仅适用于主集 12；扩展 11 没有系综标签，不做推断。
5. 未启动新计算；历史负结果不变。

