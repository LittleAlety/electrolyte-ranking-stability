# WP6 Tier 1 — S2/S4 method axis h_method (t42)

定义：`h_method = |D(S4) − D(S2)| / 2`。逐腿对（分子 plus/2plus）：`D = E(LiMR2+) − E(LiMR+)`；t17 同构（分子对）：`D(a,b) = S_LiR(a) − S_LiR(b)`。

设定：S2 = wB97X-D4/def2-TZVPD SP SMD(MeCN)；S4 = PBE0-D4/def2-TZVPD SP SMD(MeCN)；同一 frozen package start geometry，无优化；8/8 正常终止，0 SCF 失败。

## 逐 leg-pair（分子 plus/2plus）

| leg_pair | D_S2 (eV) | D_S4 (eV) | h_method (eV) |
|---|---:|---:|---:|
| DEC_LiMR_plus|DEC_LiMR_2plus | 9.310423 | 7.820692 | 0.744865 |
| DME_LiMR_plus|DME_LiMR_2plus | 8.164268 | 7.676838 | 0.243715 |
| DOL_LiMR_plus|DOL_LiMR_2plus | 8.330603 | 7.854788 | 0.237908 |
| SL_LiMR_plus|SL_LiMR_2plus | 8.353687 | 7.989654 | 0.182016 |

## t17 同构（分子对）

| pair | D_S2 (eV) | D_S4 (eV) | h_method (eV) | t17 h_Sf | t17 h_SLi |
|---|---:|---:|---:|---:|---:|
| DEC|SL | 0.956736 | -0.168962 | 0.562849 | 0.017513 | 0.042202 |
| DME|DOL | -0.166335 | -0.177950 | 0.005807 | 0.029171 | 0.007855 |

## 验证结论（必须如实报告）

- t17 Wave 1 的 h_method(Sf/SLi) 范围 = [0.007855, 0.042202] eV（LiM 物种、production 几何、分子对量）。
- 本次 S_LiR（LiMR）逐分子 h_method = 0.182016–0.744865 eV；分子对 h_method = 0.005807–0.562849 eV。
- **不匹配**：S_LiR 的 h_method 远大于 t17 的 Sf/SLi 范围（DEC|SL 尤甚）。原因：(a) quantity 不同（S_LiR 是 LiMR 双阳离子 redox，Sf/SLi 是 LiM 物种）；(b) 几何不同（本批是 frozen start geometry，8 腿中 4 条 Opt 未收敛；t17 是 production 收敛几何）；(c) DEC 的 S_LiR 方法位移 −1.4897 eV 远大于其 S_Li（−0.33 eV）。
- 因此 **不能** 把 t17 的 0.017–0.042 eV 当作 S_LiR 的 method axis；WP6 C2 的 method 轴应按本表（或按收敛几何重算）单独登记，不得借用 t17 的数。
- 附加：DOL pair 在**已收敛 Opt 几何**上（`s4sp_results_20261201.csv`）的 h_method = 0.122365 eV（D_S2=7.610474, D_S4=7.365744）——仍高于 t17 范围，说明不匹配不是单纯 frozen-start 几何造成的。

## 成本

- S2 8 SP: **9.4078 core-h**（t41 campaign 33868 CPU-s / 3600；逐腿四舍五入求和 9.4077）；S4 8 SP: 4.4322 core-h；本批合计 13.8400 core-h。

## 证据

- `s2sp_20261201/s2sp_results_20261201.csv`、`pbe0_sp_20261201/pbe0_sp_results_20261201.csv`
- `h_method_table.csv`、`h_method_pair_table.csv`、`h_method_verification.json`
