# A 档诊断 QC（job 4666761）

- 腿数 2；状态分布：{'CONVERGED_HURRAY_STRICT_TABLE_UNMET': 1, 'FAIL': 1}
- A 档核时合计：4.149 core-h（只作记录，不进成本模型）
- 下一步：C（DME 真鞍点，≤2 次模式位移）；B 未用

| 编号 | 设置 | 耗时（重跑/A 档） | 核时（重跑/A 档） | HURRAY | 五项 | 虚频数 | 结论 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DMC_smd_M_minus_diagA | 同几何 AnFreq 重启：VeryTightSCF + Moread(gbw) + %scf MaxIter 500；不重做 Opt | 00:54:31 / 00:26:27 | 3.634 / 1.763 | Y | 4/5 | 0 | **CP-SCF 不再失败：AnFreq 完整、虚频 0 → 频率证据可用** |
| DME_smd_M_minus_diagA | 同几何 AnFreq 重启：VeryTightSCF + Moread(gbw) + %scf MaxIter 500；不重做 Opt | 02:00:00 / 00:35:47 | 8.0 / 2.386 | Y | 4/5 | 1 [-43.12] | **虚频稳定（−41.02→-43.12，漂移 2.1 cm⁻¹ <5）：**真鞍点**，走 C 档** |

## 逐腿明细

### DMC_smd_M_minus_diagA

- 判定：CONVERGED_HURRAY_STRICT_TABLE_UNMET / HURRAY_STRICT_TABLE_UNMET
- SCF 档：TightSCF->VeryTightSCF；能量差 -2.3514019176218426e-08 Eh（-6.4e-07 eV）
- 频率：36 模式、虚频 0、Gibbs -343.82731847、<S**2> 0.75013
- STRICT_TABLE_UNMET: Energy change = 2.796e-07（阈值 2e-07）

### DME_smd_M_minus_diagA

- 判定：FAIL / HARD_QC_FAIL
- SCF 档：TightSCF->VeryTightSCF；能量差 1.1643009543149674e-06 Eh（3.1682e-05 eV）
- 频率：48 模式、虚频 1、Gibbs -309.03097815、<S**2> 0.750142
- HARD: 虚频 1（[-43.12] cm**-1）
- STRICT_TABLE_UNMET: Energy change = -1.51991e-05（阈值 2e-07）

## 说明

- 失败尝试 25.726 core-h（14.092+11.634）与 A 档技术重试的核时都只作记录，不认证成本模型。
- SCF 档提升的能量差已实测：见每腿 scf_energy_delta_eh/eV（均远小于 0.01 eV 判据量级）。

