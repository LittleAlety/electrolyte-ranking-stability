# WP6 S_LiR 最终报告（单构象，PROVISIONAL；Lead 2026-12-04 口径 v2）

## 0. 主结论（原文照写）

> 对原先关注的两组配位倒序，DME|DOL 在加入一个显式 DME 后，单构象点估计回到了游离分子的次序；DEC|SL 因缺少有效的 DEC 正一价腿，尚无法比较。两对的系综 Gibbs 判决都应保留为 `UNRESOLVED`。

补充（非主句）：三分子间其余成对次序亦未确立；现有证据足以说**系综排序尚未确立**，不足以说简并。

**禁止**："三分子简并"/"统计上简并"/"设计上不可能分辨"/把"差值压缩"用于 DOL|SL。
**允许且须写**：三对均**未触发** `|D|<0.03`；DME|DOL 的 0.0781 **超过** 0.05，且不含跨 tier 的 SL；真正缺失的量是**两种电荷态的构象修正对分子对差值的净影响**（未测定；可能削弱也可能加强现有次序）。

## 1. 标签

| 分子 | 标签 |
|---|---|
| DOL / DME / SL | `S_LiR_single`，`status=PROVISIONAL` |
| SL | 额外 `mixed-tier`（SL+ = VeryTight，SL2+ = Normal） |
| DEC | 差值**保留缺失**（DEC+ 为鞍点；DEC2+ = −738.61082397 Eh 有效但无法配对） |

## 2. 数值

| 分子 | S_LiR_single (eV) |
|---|---|
| DOL | 7.559405 |
| DME | 7.481352 |
| SL | 7.513270 |

| 分子对 | 单构象 Gibbs 差 (eV) | 冻结起点 SP 差 (eV) |
|---|---|---|
| DOL − SL | **+0.04614** | −0.0231 |
| DME − DOL | **−0.07805** | −0.1663 |
| DME − SL | **−0.03192** | −0.1894 |

## 2.1 三符号表（本次最关键的产出）

固定方向 **DME − DOL**（`wave1_s4_result.json` 已逐行核验）：

| 量 | S2 (eV) | S4 (eV) | 来源与口径 |
|---|---|---|---|
| `D_f`（游离分子） | −0.488727 | −0.430385 | Wave 1，冻结生产几何，`verdict=certified` |
| `D_Li`（Li⁺ 配位） | +0.317663 | +0.333373 | 同上 |
| `D_LiR,single`（加一个 DME，C2） | **−0.07805** | — | 本轮单构象，方向 DME−DOL |

DEC|SL 同构表（备查）：

| 量 | S2 (eV) | S4 (eV) | 来源 |
|---|---|---|---|
| `D_f` | −0.529306 | −0.494280 | Wave 1 certified |
| `D_Li` | +0.198370 | +0.113966 | Wave 1 certified |
| `D_LiR` | **缺值** | — | DEC⁺ 无有效极小点 |

**判读规则（必须写明）**：判定"原配位倒序是否保留"需要**三个符号**——先用 `D_f` 与 `D_Li` 定义原倒序（本例 S2/S4 两设定都翻转、区间排除零），再看 `D_LiR` 落在哪一侧。**两个参照物（`D_f` 与 `D_Li`）都必须保留，不得只报其中一个。**

**框架性质**：该三符号判读框架是在**看到 C2 结果之后**才明确写下的；若预注册原文未把此关系写清，须注明为**事后解释（post-hoc framing）**。

**关于 `D_f = −0.4103 eV`**：该值与此前引用与 Wave 1 的两个值**同号但来源与口径不同**；它**不在** `wave1_s4_result.json` 中。正式表以 Wave 1 的 **−0.488727 / −0.430385** 为准，−0.4103 仅作历史引用并标注"出处与口径待查"。

## 2.2 定稿数值表述（Lead 定稿，原文照写）

> 对 DME−DOL，S2 口径下的游离分子差值为 −0.4887 eV，冻结生产几何上的 Li⁺ 配位差值为 +0.3177 eV。C2 单构象 Gibbs 差值为 −0.0781 eV，较配位值移动 −0.396 eV，跨过零点，与游离分子差值同号；其绝对值仅为游离分子差值的 16.0%。该位移反映两个建模层级的总差异。显式 DME 的独立贡献尚未分离，预注册的系综判决仍为 `UNRESOLVED`。

表注（只此一处）：复算参考：`D_Li − D_f = +0.8064 eV`；`D_LiR − D_Li = −0.3957 eV`；回移比例 `(D_LiR−D_Li)/(D_f−D_Li) = 49.1%`；令 `|D_LiR|/|D_f| = 16.0%`、`|D_LiR|/|D_Li| = 24.6%`。各比例分母不同，不得互相替代或合并为"抵消比例"。

## 3. 必须单列的观察（两类发现，禁止合并）

- **DOL|SL**（−0.0231 → +0.0461）：比较的是**同一微溶剂化模型内**的"冻结起点单点能 vs 弛豫后单构象 Gibbs" ⇒ 说明点估计对**几何弛豫 + 热校正**敏感；绝对差**由 0.0231 增至 0.0461（不是压缩）**。不得把"差值压缩"用于此对。
- **差值压缩只发生在** DME|DOL（0.166→0.078）与 DME|SL（0.189→0.032）；**不得概括到三对**。

## 3.1 时间口径修正

> WP5 早期总表口径为 0/66；随后 **Wave 1 对 DEC|SL 与 DME|DOL 两对补了 method+numerical 核验，在冻结生产几何、两种设定下均保留倒序、区间排除零（`n_certified=2`）**。Wave 1 的适用范围明确写为 `certified on the method+numerical basis AT THE PRODUCTION GEOMETRIES; the geometry/motif axis is NOT covered`（Wave 1 item B 因输入错误失败）。几何与构象仍是开放问题——**C2 恰说明这一限定有实际意义**。

## 4. 逐腿 QC（单构象）

| 分子 | 态 | 输入设定 | 实际状态 | 虚频 | Gibbs (Eh) | 可用 |
|---|---|---|---|---|---|---|
| DEC | + | Normal | `1_imaginary_mode (−61.36；r1 −51.59)` | 1 | −738.91769742 / −738.91854446（参考） | ❌ |
| DEC | 2+ | Normal | COMPLETED | 0 | −738.61082397 | ✅ |
| DME | + | VeryTight | COMPLETED (t41) | 0 | −625.47697213 | ✅ |
| DME | 2+ | **VeryTight（输入）** | **CONVERGED_HURRAY_STRICT_UNMET（未过 {ΔE, MAX step}）** | 0 | −625.20203750 | ✅ |
| SL | + | VeryTight | COMPLETED (t41) | 0 | −1022.53080791 | ✅ |
| SL | 2+ | Normal | COMPLETED_HURRAY_STRICT_UNMET（MAX step） | 0 | −1022.25470034 | ✅ |
| DOL | + | VeryTight | COMPLETED (t41) | **1（−8.24，噪声级）** | −584.94679167 | ⚠️ `1_small_imaginary_mode` |
| DOL | 2+ | VeryTight | COMPLETED (t41) | 0 | −584.66898866 | ✅ |

注：DME2+ 的**输入设定（VeryTight）与实际收敛状态（HURRAY_STRICT_UNMET）分开记录**，不得合并写成"satisfies VeryTight"。

## 4.1 虚频判据更正与 DOL 裁决（Lead 2026-12-04）

- **虚频判据**：VIBRATIONAL FREQUENCIES 块内 `***imaginary mode***` 行数 = 0。（`Total number of imaginary perturbations` 是 SCF 扰动计数，不是模式计数；旧账本 DME+ 的那句推理已改写。）
- **DOL+ 的 −8.24 cm⁻¹** 接受为数值噪声（<20；gap 到最低真实模 35.9；DME −41/−43 与 DEC −61 才是真鞍点，本值小 5 倍）→ DOL = `S_LiR_single / PROVISIONAL` + `plus_leg_1_small_imaginary_mode(-8.24, numerical)`，不重算。
- **撤销「DOL 精度最高」**。新表述：**DME 与 SL 两腿均 0 虚频，是当前最干净的两条；DOL+ 有噪声级单虚频；DEC+ 为真实鞍点。**

## 5. 鞍点逃逸追踪（DEC+）

| 轮次 | 起始 | 幅度/方向 | Opt 圈 | HURRAY | 虚频 | Gibbs (Eh) | 结论 |
|---|---|---|---|---|---|---|---|
| 原始 | TIMEOUT 几何 | — | 141 | 0 | −61.36 | −738.91769742 | 鞍点 |
| r1 | 原始 gbw | 0.20 Å, + | 16 | 1 | **−51.59** | −738.91854446 | 未逃出（改善 16%） |
| r2 | escape_r1 末几何 + gbw | 0.30 Å，沿 r1 mode6(−51.59) 质量加权→笛卡尔、归一化 max 0.3000 Å；r2 mode6 变 C/O 主导（C19 0.300/C0 0.282/O20 0.219），cos(r2,r1)=+0.481（方向不平行） | — | — | — | — | **SADDLE_PERSISTS（Opt 23 圈收敛、AnFreq 段错误、几何回归 RMS 0.0141 Å）** |

若 r2 仍虚频 ⇒ `SADDLE_PERSISTS`，DEC 差值永久保留缺失，不追加第 3 轮。


**r2 终结证据**：r2 起点 vs r1 终点 MAX 0.3000 Å / RMS 0.1178 Å（确认 0.30 Å 已施加）；**r2 终点 vs r1 终点 MAX 0.0335 Å / RMS 0.0141 Å**（远小于 0.35 Å 去重阈），能量差 0.44 meV；两次独立扰动（0.20 Å；0.30 Å 且方向 cos=+0.48 不平行）均回到同一驻点，而该驻点在 r1 AnFreq 下为 −51.59 cm⁻¹ 虚频 ⇒ `SADDLE_PERSISTS`。

## 6. DEC 的写法（r2 若仍为鞍点）

> 正一价腿（[DEC·Li·DME]⁺）在已测试起点与协议下未验证到极小点；`S_LiR` 缺值。

- **不得**推广为"整个组成无稳定构型"，更**不得**据此否定 2+ 物种。
- 保留虚频模式对应的结构运动（便于日后区分：配位重排 / 解离倾向 / 数值软模）。
- 2+ 腿已有 Normal-tier Gibbs（−738.61082397 Eh），不受影响。

## 7. r2 provenance 说明

- r2 由 Lead 远端 `~/build_escape_r2.py` 构建：`job.inp` sha256 `07946c81…ba6`、`geom.xyz` sha `22051227…832`、`old.gbw` sha `889bc0de…5328`；job 4861698。
- 4861692 为重复提交：18:45:40 启动时读到旧输入，Lead 18:46 覆盖包 → 已 scancel，半成品存档 `job.out.cancelled_4861692_184701`；不再由我方提交 r2。

## 7.1 技术风险登记（ORCA 6.1.1 AnFreq 段错误）

- 4861698 在 AnFreq 的 `ORCA SCF RESPONSE CALCULATION` → `CISDoLRCPCM` 处 **signal 11 (Segmentation fault)**，rank 1 挂掉；`vib=0`、`term=0`，无频率无 Gibbs；
- 后续若重算：先降级为 `NumFreq`，或更换 ORCA 版本；保留本崩溃记录（job 4861698、`job.out` sha 在 SHA256SUMS 中）。

## 8. 机器可读表

- `s_lir_final_table.csv`：4 行（DOL/DME/SL/DEC），列 molecule,G_plus_eh,G_2plus_eh,S_LiR_single_eh,S_LiR_single_ev,label,status,tier_plus,tier_2plus,plus_imag_cm1,plus_state,minus_state,caveat。
- `s_lir_pair_table.csv`：3 对，列 pair,D_single_gibbs_ev,D_frozen_start_sp_ev,note。
- `s_lir_three_sign_table.csv`：三符号表（DME−DOL / DEC|SL），列 pair,quantity,S2_eV,S4_eV,source,note。

## 9. 价值陈述

> 本工作的价值在于**划出筛选结论的适用边界**：DME|DOL 的配位倒序经受住了冻结几何上的方法切换（Wave 1 certified），但换成当前微溶剂化单构象模型后点估计回转。两层之间同时改变了**局部环境、几何、热力学处理**，现有数据支持"排序对建模层级敏感"，**尚不能把回转单独归因于显式 DME**。该结论足以写入第一仓库并支持本轮停算。
