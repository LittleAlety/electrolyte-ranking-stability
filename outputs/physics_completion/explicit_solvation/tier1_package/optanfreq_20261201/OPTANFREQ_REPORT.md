# t43 / WP6 Opt+AnFreq 收割报告

## 0. 主结论（Lead 2026-12-04 口径 v2，原文照写）

> 对原先关注的两组配位倒序，DME|DOL 在加入一个显式 DME 后，单构象点估计回到了游离分子的次序；DEC|SL 因缺少有效的 DEC 正一价腿，尚无法比较。两对的系综 Gibbs 判决都应保留为 `UNRESOLVED`。

补充：三分子间其余成对次序亦未确立；现有证据足以说系综排序尚未确立，不足以说简并。

### 定稿数值表述（Lead 定稿，原文照写）

> 对 DME−DOL，S2 口径下的游离分子差值为 −0.4887 eV，冻结生产几何上的 Li⁺ 配位差值为 +0.3177 eV。C2 单构象 Gibbs 差值为 −0.0781 eV，较配位值移动 −0.396 eV，跨过零点，与游离分子差值同号；其绝对值仅为游离分子差值的 16.0%。该位移反映两个建模层级的总差异。显式 DME 的独立贡献尚未分离，预注册的系综判决仍为 `UNRESOLVED`。

表注：复算参考：`D_Li − D_f = +0.8064 eV`；`D_LiR − D_Li = −0.3957 eV`；回移比例 `(D_LiR−D_Li)/(D_f−D_Li) = 49.1%`；令 `|D_LiR|/|D_f| = 16.0%`、`|D_LiR|/|D_Li| = 24.6%`。各比例分母不同，不得互相替代或合并为“抵消比例”。


- **三符号判读**：判定原配位倒序是否保留需要 D_f 与 D_Li 定义原倒序（本例 S2/S4 都翻转、区间排除零），再看 D_LiR 落在哪一侧；两个参照物都必须保留。该框架是看到 C2 结果后才明确写下的（post-hoc framing）。表见 `s_lir_three_sign_table.csv`。
- **时间口径**：WP5 早期总表 0/66；随后 Wave 1 对 DEC|SL 与 DME|DOL 两对补 method+numerical 核验，冻结生产几何、两种设定均保留倒序、区间排除零（n_certified=2）；Wave 1 适用范围为 `certified on the method+numerical basis AT THE PRODUCTION GEOMETRIES; the geometry/motif axis is NOT covered`（item B 因输入错误失败）。几何/构象仍开放——C2 说明该限定有实际意义。
- **两类发现不可合并**：DOL|SL 是同一微溶剂化模型内冻结起点 SP vs 弛豫后单构象 Gibbs，绝对差 0.0231→0.0461（增大，不是压缩）；差值压缩只发生在 DME|DOL(0.166→0.078) 与 DME|SL(0.189→0.032)。
- **禁止**：三分子简并 / 统计上简并 / 设计上不可能分辨 / 把差值压缩用于 DOL|SL。**允许且须写**：三对均未触发 |D|<0.03；DME|DOL 0.0781 超过 0.05 且不含跨 tier SL；真正缺失的量是两种电荷态的构象修正对分子对差值的净影响（未测定）。
- **JobID**：DEC+ r2 = 4861698（在跑，包自洽）；4861692 已取消（provenance 冲突），存档 job.out.cancelled_4861692_184701；不再提交 r2。

## 0.1 八腿虚频实测（VIBRATIONAL 块）

| 腿 | 虚频 | 最低真实模 | Gibbs (Eh) | 标签 |
|---|---|---|---|---|
| DOL+ | −8.24 | 27.64 | −584.94679167 | `plus_leg_1_small_imaginary_mode`（噪声级） |
| DOL2+ | 0 | 37.36 | −584.66898866 | ✅ |
| DME+ | 0 | 16.92 | −625.47697213 | ✅ |
| DME2+ | 0 | — | −625.20203750 | ✅（VeryTight 设定 / HURRAY_STRICT_UNMET） |
| SL+ | 0 | 22.64 | −1022.53080791 | ✅ |
| SL2+ | 0 | — | −1022.25470034 | ✅（Normal 收尾） |
| DEC+ | −61.36（r1 −51.59） | 40.88 | 无效 | 真实鞍点 |
| DEC2+ | 0 | — | −738.61082397 | ✅（Normal） |

## 0.2 机器可读表

- `s_lir_final_table.csv`（4 分子 × 13 列）与 `s_lir_pair_table.csv`（3 对 × 4 列）。
- 下游直接按文件名取用；两表已入 `SHA256SUMS.txt`。

## 0.3 逐腿原始收割表

| set | leg | tier | 状态 | E(Eh) | opt 圈 | SCF 圈 | 虚频 | 模式/3N | Gibbs | 连通性 | 失败项 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| first_attempt | DEC_LiMR_plus | VeryTight | **FAIL** | -739.173755084285 | 33 | 12 | None | None/105 | None | True | ['ORCA not normal (TIMEOUT)', 'no Gibbs'] |
| first_attempt | DEC_LiMR_2plus | VeryTight | **FAIL** | -738.855081782318 | 28 | 12 | None | None/105 | None | True | ['ORCA not normal (TIMEOUT)', 'no Gibbs'] |
| first_attempt | DME_LiMR_2plus | VeryTight | **FAIL** | -625.445737039884 | 25 | 10 | None | None/99 | None | True | ['ORCA not normal (TIMEOUT)', 'no Gibbs'] |
| first_attempt | SL_LiMR_2plus | VeryTight | **FAIL** | -1022.466535187324 | 25 | 12 | None | None/96 | None | True | ['ORCA not normal (TIMEOUT)', 'no Gibbs'] |
| restart | DEC_LiMR_plus | VeryTight | **FAIL** | -739.175515390389 | 141 | 9 | None | None/105 | None | True | ['ORCA not normal (TIMEOUT)', 'no Gibbs'] |
| restart | DEC_LiMR_2plus | VeryTight | **FAIL** | -738.857622001827 | 113 | 10 | None | None/105 | None | True | ['ORCA not normal (TIMEOUT)', 'no Gibbs'] |
| restart | DME_LiMR_2plus | VeryTight | **PASS_HURRAY_STRICT_UNMET** | -625.446551621951 | 98 | 3 | 0 | 99/99 | -625.2020375 | True | [] |
| restart | SL_LiMR_2plus | VeryTight | **FAIL** | -1022.479295492726 | 130 | 10 | None | None/96 | None | True | ['ORCA not normal (TIMEOUT)', 'no Gibbs'] |
| normal | DEC_LiMR_plus | Normal | **FAIL** | -739.175515173078 | 5 | 6 | 1 | 105/105 | -738.91769742 | True | ['imaginary 1'] |
| normal | DEC_LiMR_2plus | Normal | **PASS** | -738.85763509755 | 10 | 6 | 0 | 105/105 | -738.61082397 | True | [] |
| normal | SL_LiMR_2plus | Normal | **PASS_HURRAY_STRICT_UNMET** | -1022.479362534404 | 15 | 9 | 0 | 96/96 | -1022.25470034 | True | [] |
| escape | DEC_LiMR_plus | Normal | **FAIL** | -739.175515151437 | 16 | 5 | 1 | 105/105 | -738.91854446 | True | ['imaginary 1'] |
| escape | DEC_LiMR_plus | Normal | **FAIL** | -739.175498941352 | 23 | 4 | None | None/105 | None | True | ['ORCA not normal (TIMEOUT)', 'no Gibbs'] |
