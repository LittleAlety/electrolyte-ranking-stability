# 优化 tier 修正登记 v1（Lead 2026-12-04 口径 v2）

## 主结论（原文照写）

> 对原先关注的两组配位倒序，DME|DOL 在加入一个显式 DME 后，单构象点估计回到了游离分子的次序；DEC|SL 因缺少有效的 DEC 正一价腿，尚无法比较。两对的系综 Gibbs 判决都应保留为 UNRESOLVED。

补充：三分子间其余成对次序亦未确立；现有证据足以说系综排序尚未确立，不足以说简并。

## 定稿数值表述（Lead 定稿，原文照写）

> 对 DME−DOL，S2 口径下的游离分子差值为 −0.4887 eV，冻结生产几何上的 Li⁺ 配位差值为 +0.3177 eV。C2 单构象 Gibbs 差值为 −0.0781 eV，较配位值移动 −0.396 eV，跨过零点，与游离分子差值同号；其绝对值仅为游离分子差值的 16.0%。该位移反映两个建模层级的总差异。显式 DME 的独立贡献尚未分离，预注册的系综判决仍为 `UNRESOLVED`。

表注：复算参考：`D_Li − D_f = +0.8064 eV`；`D_LiR − D_Li = −0.3957 eV`；回移比例 `(D_LiR−D_Li)/(D_f−D_Li) = 49.1%`；令 `|D_LiR|/|D_f| = 16.0%`、`|D_LiR|/|D_Li| = 24.6%`。各比例分母不同，不得互相替代或合并为"抵消比例"。

删除的表述：抵消约 80% 及任何形式的抵消 X%；完全回到游离分子次序之类的措辞

## 三符号判读

- 判定原配位倒序是否保留需要三个符号：先用 D_f 与 D_Li 定义原倒序（本例 S2/S4 都翻转、区间排除零），再看 D_LiR 落在哪一侧；两个参照物都必须保留，不得只报一个。该框架是看到 C2 结果之后才明确写下的，须注明为 post-hoc framing。
- 表：`s_lir_three_sign_table.csv`
- 此前引用的 D_f = -0.4103 eV 与 Wave 1 两值同号但来源/口径不同，不在 wave1_s4_result.json 中；正式表以 Wave 1 的 -0.488727/-0.430385 为准，-0.4103 仅作历史引用并标注出处待查。

## 时间口径修正

- WP5 早期总表口径为 0/66；随后 Wave 1 对 DEC|SL 与 DME|DOL 两对补了 method+numerical 核验，在冻结生产几何、两种设定下均保留倒序、区间排除零（n_certified=2）。Wave 1 适用范围：certified on the method+numerical basis AT THE PRODUCTION GEOMETRIES; the geometry/motif axis is NOT covered（Wave 1 item B 因输入错误失败）。几何与构象仍是开放问题——C2 恰说明这一限定有实际意义。

## 两类发现不可合并

- DOL|SL：同一微溶剂化模型内，冻结起点单点 vs 弛豫后单构象 Gibbs；绝对差 0.0231→0.0461（增大，不是压缩），点估计对几何弛豫+热校正敏感。差值压缩只发生在 DME|DOL(0.166→0.078) 与 DME|SL(0.189→0.032)，不得概括到三对。

## 禁止 / 允许的表述

禁止：
- 三分子简并
- 统计上简并
- 设计上不可能分辨
- 差值压缩用于 DOL|SL

允许且须写：
- 系综排序尚未确立（足以说），不足以说简并
- 三对均未触发 |D|<0.03；DME|DOL 0.0781 超过 0.05 且不含跨 tier SL
- 真正缺失的量：两种电荷态的构象修正对分子对差值的净影响（未测定；可能削弱也可能加强现有次序）

## 标签

- DOL：S_LiR_single / PROVISIONAL
- DME：S_LiR_single / PROVISIONAL
- SL：S_LiR_single / PROVISIONAL / mixed-tier (SL+ VeryTight, SL2+ Normal)
- DEC：差值保留缺失（DEC+ 鞍点；DEC2+ = -738.61082397 Eh 有效但无法配对）
- ensemble：预注册 S_LiR = G_ens(2+) − G_ens(+) 仍按系综验收；正式系综标签待定；本轮不启动方案 B

## 数值

| 分子 | S_LiR_single (eV) |
|---|---|
| DOL | 7.559405 |
| DME | 7.481352 |
| SL | 7.513270 |

| 分子对 | 单构象 Gibbs 差 (eV) | 冻结起点 SP 差 (eV) |
|---|---|---|
| DOL − SL | +0.04614 | -0.0231 |
| DME − DOL | -0.07805 | -0.1663 |
| DME − SL | -0.03192 | -0.1894 |

## DEC 写法

- 正一价腿（[DEC·Li·DME]+）在已测试起点与协议下未验证到极小点；S_LiR 缺值。不得推广为整个组成无稳定构型，不得据此否定 2+ 物种；保留虚频模式对应结构运动（配位重排/解离倾向/数值软模）。2+ 腿已有 Normal-tier Gibbs(-738.61082397 Eh)，不受影响。

## 价值陈述

> 本工作的价值在于划出筛选结论的适用边界：DME|DOL 的配位倒序经受住了冻结几何上的方法切换（Wave 1 certified），但换成当前微溶剂化单构象模型后点估计回转。两层之间同时改变了局部环境、几何、热力学处理，现有数据支持排序对建模层级敏感，尚不能把回转单独归因于显式 DME。该结论足以写入第一仓库并支持本轮停算。

## 目录写入纪律

- optanfreq_20261201/ 下的交付文件只由 wp3 一方写入；Lead 2026-12-04 不再插手该目录。原因：两边同时写 s_lir_*.csv 发生竞争（最终 wp3 版本落地）。

## 后续触发条件

- 若将来要把任一分子对写成预注册系综排序或宣称稳健翻转，针对该分子对单独启动方案 B（系综协议），不需要全队重算。

## r2 终结判定（SADDLE_PERSISTS）

- Opt 23 圈 HURRAY + OPTIMIZATION RUN DONE；AnFreq 在 `SCF RESPONSE`/`CISDoLRCPCM` 处 signal 11，无频率无 Gibbs；
- 起点 vs r1 终点 MAX 0.3000 Å/RMS 0.1178 Å；**终点 vs r1 终点 MAX 0.0335 Å/RMS 0.0141 Å**；能量差 0.44 meV；
- 两次独立扰动（0.20 Å；0.30 Å、cos=+0.48 不平行）均回同一驻点（r1 AnFreq 显示 −51.59 cm⁻¹）⇒ `SADDLE_PERSISTS`。

## 技术风险

- ORCA 6.1.1 AnFreq 在本体系 SCF RESPONSE/CISDoLRCPCM 处段错误(signal 11)；后续重算需降级 NumFreq 或换版本，并保留崩溃记录
