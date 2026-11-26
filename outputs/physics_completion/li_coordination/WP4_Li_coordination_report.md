# WP4 — Li⁺ 条件配位态（C1）：电子态身份与配位位移的判定性证据

**工作包：** WP4（任务板 t9）
**日期：** 2026-11-26
**对象：** `physics_completion_set.csv` 的 12 个 `in_main` 分子 × C1 两个生产态（[LiM]⁺ / [LiM]²⁺）+ 已登记的 pilot [LiM]⁰

> **cohort 声明：本报告与附录 A 全程使用 cohort P —— 含 DEC、不含 SN（C18）的 12 分子队列，与 WP5 的 A2 轴同一队列。它不是 cohort R（含 SN、不含 DEC）。文中所有"12 分子 / 66 pair"均指 cohort P。**
**新增电子结构计算：** **零**。本报告全部数字来自已完成的 ORCA 作业、已冻结的账本/系综表、已登记的 xTB motif 筛选和已完成的 128 点方法审计。
**预算状态：** §8 的清单是**请求**，未提交任何作业。

---

## 0. 一句话结论

在 **cohort P**（12 分子，含 DEC 不含 SN）上，Li⁺ 条件态把一电子氧化热力学量 **系统性地抬高 0.35–1.17 eV**（单构象 G 级；系综级 0.40–1.13 eV），使 **7/66 个 pair 的次序翻转**（单构象级 Kendall τ_b = 0.788；系综级 0.8485、5/66），其中 **4 个在两种构造下都翻**（DEC|GBL、DEC|SL、DME|DOL、GBL|SL），**3 个翻转大于实测几何来源灵敏度带（0.531 eV）**——"配位确实重排中低段排序"是**可判定**的；DEC|SL 与 DME|DOL 同时被 WP5 的独立区间分析判为 ROBUST_INVERSION，但两者**仍是 `provisional / NOT_CERTIFIABLE`**（附录 A）。
但 **"配位是否改变决策"本身仍是 unresolved**：Top-k 选集（k=2/3/4）在已算的两个层级上完全相同、regret = 0.000 eV，然而选集**边界间距只有 0.078 eV（Top-2/3）与 0.194 eV（Top-3/4）**，前者小于实测功能轴带（≤0.183 eV），后者只略大，且边界分子 PC 不在方法审计队列内、其带无法估计——所以"选集不变"是**观察到的**，不是**可认证的**。
还原方向则不是同一个故事：pilot [LiM]⁰ 上 9/9 分子的自旋有 0.92–0.98 落在 Li 上，C1 的"还原"是 **Li 中心**过程（Li⁺→Li⁰ 型），与自由分子 M→M⁻ 的分子中心还原**不可**放进同一个连续描述符——这是"配位何时改变决策"的**适用域边界**，不是数值噪声。

---

## 1. 数据与层级

| 项 | 内容 | 证据路径 |
|---|---|---|
| 生产 Li 态 | 12 分子 × {LiM_plus, LiM_2plus} = 24 条腿，wB97X-D4/def2-TZVPD SMD(ACN)，AnFreq | `work/wp2prod/<NAME>/<STATE>/<NAME>_<STATE>.log` |
| 自由态 | 同集 × {M, M_plus, M_tzvpd}；**C0 腿一律用 def2-TZVPD 的 `M_tzvpd`**，不用 def2-TZVP 的 `M` | 同上 + `free_states/production_ledger.csv` |
| 冻结账本 | 60 条腿的单构象 G、ZPE、热修正、频率数、虚频 | `outputs/physics_completion/free_states/production_ledger.csv` |
| 系综标签 | 每态的 accepted/provisional/limited、成员数、limitation_reason | `outputs/physics_completion/ensembles/production_ensemble_labels.csv` |
| motif 筛选 | 24 腿 / 198 候选 / 31 保留 motif，气相 GFN2-xTB | `outputs/physics_completion/li_motif_sampling/li_motif_screen.{json,csv,md}` |
| 方法审计 | 8 分子 × 4 态 × 4 设定 = 128 单点（含 Li 态） | `outputs/physics_completion/method_audit/job_matrix.csv` |
| pilot 还原方向 | 9 个分子的 r2SCAN-3c 气相 Opt + SMD(ACN) 单点 [LiM]⁰ | `outputs/week5/c1/<NAME>/<NAME>_m1_reduced_{opt.xyz,sp_smd.out}` |

**本报告重新解析了全部 60 条生产腿的原始 log**（不是读派生表；12 分子 × {M, M_tzvpd, M_plus, LiM_plus, LiM_2plus}）：

- 60/60 条腿解析成功；
- 解析出的末次单点能与冻结账本逐条对上，**max |ΔE| = 4.9×10⁻⁹ Eh**（表 `c1_leg_evidence.csv`）；
- 24 条 Li 腿虚频数 **0/24**、重原子连通性 **0/24 断裂**（`molecule_fragmented = false` 全为假）。

> 层级纪律：本文所有 Δ 都是**同层级相减**。`e_sp`（电子级）与 `g_single`（qRRHO 自由能级）并列报告，从不相加；C0 与 C1 都是单构象值（C1 生产腿每腿只有一个冻结 motif），这一条在 §5 里量化。

---

## 2. 状态身份：五类分类与冻结标签的坐标依赖（核心）

### 2.1 判据（由 v3.0 §8.3 的定义导出；不是盲预注册，见 §11.9）

WP4 的问题有两个正交轴，v2.1 的五类词表把它们混在一起，所以本文把两轴都写出，再用明确的优先级导出主标签：

| 轴 | 判据 |
|---|---|
| 电子（pair 级） | **开壳产物的 Li 自旋份额** = Li 原子自旋 / 全分子自旋。≥0.50 → `Li_centered`；0.20–0.50 → `mixed`；<0.20 → `molecule_centered`。Mulliken 与 Löwdin 两个分割落在 0.20 两侧则记 `ambiguous`，不强行归类 |
| 结构（态级） | Li 与分子是否相连：项目登记的 Li 接触规则 3.0 Å 决定"有没有接触"；紧判据 1.20×(r_Li+r_X) 决定"是不是真键"。→ `intact` / `intact_long_contact` / `dissociated`；另报重原子是否裂成多片段 |
| 主标签优先级 | `dissociated`（任一端）→ `dissociated_optimized_product`；虚频>0 → `no_intact_minimum_found`；电子类为 Li/mixed → `Li_centered_or_mixed_redox`；给体集合改变 → `motif_switch`；否则 `molecule_centered_redox` |

`motif_change_flag` 与主标签**独立**报告：把 motif 切换说成身份失败是错的（v3.0 §8.3：纯 motif 切换在连接与身份仍合格时是合法的条件结构响应）。

### 2.2 氧化方向 [LiM]⁺ → [LiM]²⁺：12/12 分子中心

| 指标 | 实测范围 | 含义 |
|---|---|---|
| [LiM]⁺ 电荷/多重度 | q=+1, m=1（**闭壳**） | 没有未成对电子可谈 |
| [LiM]⁺ Li Mulliken 电荷 | **0.9219 – 0.9666** | 形式 +1 几乎全在 Li 上 |
| [LiM]⁺ Li Löwdin 电荷 | 0.8351 – 0.9089 | 同上 |
| [LiM]²⁺ Li 自旋份额（Mulliken） | **−0.00017 – 0.00107** | 取下电子的地方**不是** Li |
| [LiM]²⁺ Li 自旋份额（Löwdin） | −0.00151 – 0.00061 | 两个分割一致 |

⇒ **12/12 氧化对判为 `molecule_centered_redox`**，连续回归**适用**。这与冻结表 `state_identity_qc.csv` 里 `LiM_2plus = solvent_centered`（12/12，max spin_share_li = 0.001083）**同结论**，本报告只是把判据换成"pair 级 + 开壳产物"，使它在还原方向也能用。

### 2.3 还原方向 [LiM]⁺ → [LiM]⁰：9/9 Li 中心（**生产级缺腿**）

生产集**没有 [LiM]⁰**，所以 §2.1 的判据对 12 条还原对全部返回 `child_leg_not_computed`（fail-visible，不静默跳过）。唯一的证据是已登记的 pilot：

| 分子 | [LiM]⁰ Li 自旋（Mulliken） | Li 自旋份额（Mull） | Li 自旋份额（Löwdin） | 还原最优结构 |
|---|---|---|---|---|
| DMC | 0.9991 | 0.981 | 0.982 | intact, Li–O 1.854 |
| EC | 0.9968 | 0.977 | 0.985 | intact, Li–O 1.867 |
| DME | 0.9919 | 0.936 | 0.934 | intact, Li–O 1.980/1.984 |
| DOL | 0.9670 | 0.949 | 0.937 | intact, Li–O 2.227/2.236 |
| GBL | 0.9986 | 0.977 | 0.985 | intact, Li–O 1.849 |
| SL | 0.9713 | 0.952 | 0.963 | intact, Li–O 2.219、Li–S 2.645 |
| DMSO | 0.9821 | 0.955 | 0.973 | intact, Li–O 1.828 |
| AN | 0.9980 | 0.923 | 0.984 | intact, Li–N 2.020 |
| TMP | 0.9978 | 0.970 | 0.981 | intact, Li–O 1.817 |
| EMC / DEC / PC | — | — | — | **pilot 未算** |

⇒ **9/9 判为 `Li_centered_or_mixed_redox`（Li 中心）**。level = r2SCAN-3c Opt + SMD 单点，**不是**生产级；但"新增电子进 Li 2s 型轨道"是电子结构定性事实，不随泛函改变。

这些 [LiM]⁰ 极小不是"把 Li 放在旁边硬凑出来的"：以 EC 为例，还原态优化的**起点** Li 距最近 O 约 4.17 Å（`outputs/week5/c1/EC/EC_m1_reduced_opt.inp`），优化后收敛到 **1.867 Å** 的成键极小 —— 说明"电子上加到 Li"确实会把 Li 拉进配位壳层，是一个真实的吸引子。

**三条独立证据互相印证：**

1. frontier 轨道分析（Löwdin，独立流程）：19/19 条 [LiM]⁺ 的 LUMO 被判 `li_localized`，Li 权重 **0.775 – 0.913**（`frontier/frontier_localization.csv`）；
2. 实际把电子加上去（pilot [LiM]⁰）：自旋 **0.92–0.98** 落在 Li 上（本文表）；
3. Mulliken 在同一轨道给出 **1.06–2.11 > 1** 的非法值 —— 说明这一类弥散虚拟轨道上 Mulliken 不可用，Löwdin 与"真的加上电子"两条才可靠。

**推论（这是 WP4 的核心科学结论）：**

- ΔΔG_ox^coord = ΔG_ox^Li − ΔG_ox^free 的两端**都是**分子中心氧化 ⇒ 它是一个合法的连续条件位移；
- 还原侧 ΔΔG_red^coord 的一端是 [LiM]⁰ = Li(0)·M（Li 中心），另一端是 M⁻（分子中心）⇒ **两端不是同一类过程**，把它当"同一个候选在另一条件下的还原"是错的。C1 还原量只能作为 Li⁺/Li⁰ 型辅助量，必须单列；
- 若要给还原方向一个分子中心的 C1 量，需要**换定义**（例如只取把电子放进分子 π\* 的受限解，或在 [LiM]⁰ 上做 fragment 约束），这属于新方法，需 lead 批准，不在本报告内。

### 2.4 motif_switch 与长接触边界

| ID | 分子 | 1+ 给体（3.0 Å） | 2+ 给体（3.0 Å） | 结构 | motif | 主标签 |
|---|---|---|---|---|---|---|
| C01 | DMC | O3 1.821 | O3 1.927 | intact/intact | same | molecule_centered_redox |
| C02 | EMC | O4 1.816 | O4 1.901 | intact/intact | same | molecule_centered_redox |
| C03 | DEC | O4 1.810 | O4 1.905 | intact/intact | same | molecule_centered_redox |
| C04 | EC | O4 1.834 | O4 1.903 | intact/intact | same | molecule_centered_redox |
| C05 | PC | O5 1.833 | O5 1.896 | intact/intact | same | molecule_centered_redox |
| C08 | DME | O1 1.906 + O4 1.907 | O1 1.903 | intact/intact | **changed** | motif_switch |
| C09 | DOL | O2 2.083 + O4 2.090 | O2 **2.415** | intact/**intact_long_contact** | **changed** | motif_switch |
| C13 | GBL | O0 1.833 | O0 1.923 | intact/intact | same | molecule_centered_redox |
| C14 | SL | O0 2.053 + O2 2.054 (+S 2.503) | O0 **2.439** | intact/**intact_long_contact** | **changed** | motif_switch |
| C15 | DMSO | O3 1.778 | O3 1.990 | intact/intact | same | molecule_centered_redox |
| C16 | AN | N2 1.935 | N2 2.180 | intact/intact | same | molecule_centered_redox |
| C17 | TMP | O4 1.988 + O6 1.996 (+P 2.728) | O3 1.834 | intact/intact | **changed** | motif_switch |

- **4 个 motif_switch**：DME（双齿→单齿）、DOL（双齿→长接触单齿）、SL（双齿→长接触单齿）、TMP（双齿→另一单齿）。
- **DOL 2.415 Å / SL 2.439 Å 是阈值敏感态**：在项目登记的 3.0 Å 接触规则内算"有接触"，在 1.20×共价半径（Li–O 2.328 Å）判据下会裂成两片段。冻结表把它记成"intact"（R1-P63 已指出这一点），本报告记 `intact_long_contact` 并单列，**不**把这两个态当作正常条件位移的等权成员。
- **C08 DME / C16 AN 的 2+ 态是"层级依赖"的**：pilot（GFN2 弛豫）里 Li 跑掉（Li–O 11.298 / 10.953 Å），生产腿却保持成键（1.903 / 2.180 Å），且 xTB 筛选对 C16|LiM_2plus 判 **unresolved**（只有 2 个起点、0 个保留 motif）。这两条腿的 2+ 身份**未定**，已写入 `pilot_vs_production` 列。

### 2.5 关键键长与连接关系变化（氧化对）

**12/12 没有任何共价键被拉断**（`n_covalent_broken = 0`），所以生产级**没有** `dissociated_optimized_product`。但有三个分子的共价键伸长 >0.25 Å，属"起始解离"信号：

| ID | 分子 | 最大共价键伸长 (Å) | 键 | 最大配位键变化 (Å) | 键 |
|---|---|---|---|---|---|
| C02 | EMC | **0.2755** | C0–C1 1.511→1.786 | 0.0849 | O4–Li 1.816→1.901 |
| C05 | PC | **0.2568** | C0–C1 1.510→1.767 | 0.0633 | O5–Li 1.833→1.896 |
| C14 | SL | **0.2868** | S1–C6 1.779→2.066 | —（双齿塌缩，3 条配位键判定断裂） | — |
| C15 | DMSO | 0.0564 | S1–O3 | **0.2121** | O3–Li 1.778→1.990 |
| C16 | AN | 0.0750 | C0–C1 | **0.2450** | N2–Li 1.935→2.180 |
| 其余 7 个 | — | 0.0315–0.1337 | — | 0.0027–0.1055 | — |

完整表：`c1_bond_changes.csv`（含断裂/生成键清单、共价/配位分列）。EMC、PC 的 C–C 伸长与 SL 的 S–C 伸长都超过 0.25 Å，在碳酸酯/砜的阳离子自由基里是已知的裂解前兆；**它们会改变"这个态还能不能代表同一个物种"的判断**，必须在任何机理叙述里同时报出。

---

## 3. ΔΔG_ox^coord 数值（回账本）

定义（v3.0 §4）：`S_f = G(M⁺)−G(M)`，`S_Li = G([LiM]²⁺)−G([LiM]⁺)`，`ΔΔG_ox^coord = S_Li − S_f`。

**两把尺子并列**（互不替代）：
- **单构象级**（单构象 `g_single`，电子级用 `e_sp`，C0 侧一律 `M_tzvpd`）——保守尺；
- **系综级**（`G_ens`，即 v3.0 §4 定义的 `Gox_free_ensemble` / `Gox_Li_ensemble`，用 `production_ensemble_labels.csv`）——定义尺；C1 系综多为 1 成员，所以它只部分吸收了采样项。

| ID | 分子 | IP(C0, e) | IP(C1, e) | **ΔΔG(e)** | GOx(C0) | GOx(C1) | **ΔΔG(G)** | ΔΔG(G) kJ/mol | **ΔΔG(系综 G)** |
|---|---|---|---|---|---|---|---|---|---|
| C01 | DMC | 8.4962 | 9.0277 | **0.5316** | 8.3048 | 8.8301 | **0.5253** | 50.7 | 0.5254 |
| C02 | EMC | 8.1910 | 8.6375 | **0.4465** | 8.1274 | 8.4938 | **0.3665** | 35.4 | 0.3954 |
| C03 | DEC | 7.3757 | 8.6855 | **1.3098** | 7.2822 | 8.4516 | **1.1695** | 112.8 | 1.1321 |
| C04 | EC | 8.5044 | 8.9672 | **0.4628** | 8.2966 | 8.7520 | **0.4554** | 43.9 | 0.4713 |
| C05 | PC | 8.3072 | 8.7036 | **0.3964** | 8.1716 | 8.5583 | **0.3867** | 37.3 | 0.3987 |
| C08 | DME | 6.6463 | 7.9302 | **1.2839** | 6.5941 | 7.7645 | **1.1703** | 112.9 | 1.0235 |
| C09 | DOL | 7.1350 | 7.6126 | **0.4775** | 7.0217 | 7.4147 | **0.3931** | 37.9 | 0.3994 |
| C13 | GBL | 7.7544 | 8.6344 | **0.8800** | 7.6847 | 8.3960 | **0.7113** | 68.6 | 0.6667 |
| C14 | SL | 7.9050 | 8.4871 | **0.5821** | 7.7678 | 8.3209 | **0.5531** | 53.4 | 0.5003 |
| C15 | DMSO | 6.3955 | 7.2530 | **0.8575** | 6.3507 | 7.1783 | **0.8275** | 79.8 | 0.8156 |
| C16 | AN | 9.2380 | 9.9031 | **0.6651** | 9.0601 | 9.6488 | **0.5887** | 56.8 | 0.6057 |
| C17 | TMP | 7.9818 | 8.4401 | **0.4583** | 7.9190 | 8.2681 | **0.3492** | 33.7 | 0.5914 |

- 单构象级范围 **0.349 – 1.170 eV**；系综级范围 **0.395 – 1.132 eV**。
- 两级的差（即"系综修正"项）中位 **0.023 eV**、最大 **0.242 eV（TMP）**；TMP 是唯一被系综修正改变量级（0.349→0.591）的分子（它的两条 Li 腿各有 3 个成员）。

**回账本核对（`verify_wp4.py` 自动执行）：** 上表 6 列与已发布的 `free_states/production_redox.csv` 逐格一致，max |Δ| = 1.0×10⁻⁶ eV（仅末位舍入）；表内每个数又都能从 `production_ledger.csv` 的原始 Eh 重算出来（§1 的 4.9×10⁻⁹ Eh）。

**符号方向提醒：** ΔΔG > 0 表示**氧化变难**。代数上它等于"氧化时 Li⁺ 结合能的损失"：`ΔΔG = B(Li⁺→M) − B(Li⁺→M⁺)`。物理上是 Li⁺ 把中性分子稳定得比阳离子自由基更多，与 Li–O 键在 2+ 态普遍伸长（+0.06 ~ +0.25 Å，§2.5）一致。

---

## 4. 配位能：相对配体交换（R = DME），绝对量只作诊断

按 v3.0 §9.3，固定 R = DME：

`ΔΔG_bind(M;DME) = G([LiM]⁺) + G(DME) − G([LiDME]⁺) − G(M)`

两端分子数相同（2→2），标准态项抵消，不依赖裸 Li⁺ 参考。

| ID | 分子 | ΔΔG_bind (G 级, kJ/mol) | ΔΔG_bind (电子级, kJ/mol) | 生成的 Li–给体 |
|---|---|---|---|---|
| C08 | DME | **0.000**（自交换，构造上恒 0） | 0.000 | O1 1.906 + O4 1.907 |
| C15 | DMSO | 24.65 | 32.44 | O3 1.778 |
| C13 | GBL | 42.18 | 49.98 | O0 1.833 |
| C16 | AN | 45.84 | 54.26 | N2 1.935 |
| C02 | EMC | 46.26 | 52.53 | O4 1.816 |
| C03 | DEC | 46.62 | 51.81 | O4 1.810 |
| C04 | EC | 46.67 | 55.02 | O4 1.834 |
| C05 | PC | 46.92 | 53.96 | O5 1.833 |
| C01 | DMC | 47.62 | 53.40 | O3 1.821 |
| C14 | SL | 48.52 | 55.16 | O0/O2 2.053/2.054 |
| C17 | TMP | 55.90 | 62.95 | O4/O6 1.988/1.996 |
| C09 | DOL | 67.97 | 70.20 | O2/O4 2.083/2.090 |

- 符号：正值 = 交换 `[LiDME]⁺ + M → [LiM]⁺ + DME` 吸热，即 **M 结合 Li⁺ 弱于 DME**；DME 是本队列最强结合者（双齿小分子）。
- **自交换 = 0.000000 kJ/mol 在两级上都成立，并由 `assert` 强制**（week-5 审计的第 3-1 条发现该模块声称 assert 但实际没有；本模块真加了）。
- 与 pilot 交叉核对：r2SCAN-3c SMD 电子级给出 DOL 62.5、DMSO ≈25、TMP 34.1 kJ/mol（`outputs/week5/c1_ligand_exchange.csv`），量级与符号一致；差异来自方法/几何层级，**不能**互相替代。
- **绝对结合量未采用为核心量**。若需要，`G([LiM]⁺) − G(M) − G(Li⁺)` 必须单独登记单离子参考、腔体与平动熵约定；本报告不给该数。

---

## 5. 不确定性：三条轴，只有两条能估

| 轴 | 估计值 | 来源 | 状态 |
|---|---|---|---|
| **功能轴**（wB97X-D4 → PBE0-D4，同基组同几何） | **0.008 – 0.183 eV** | 128 点审计的 S2 vs S4，8 分子 | 已测 |
| **几何/物种来源轴**（同 S2 级别，pilot 几何 vs 生产几何） | **0.049 – 0.531 eV，中位 0.175** | 审计 S2 的 ΔΔG 与生产电子级 ΔΔG 之差，8 分子 | 已测（混杂成分：pilot 几何本身来自 r2SCAN-3c 极小，DME/AN 的 2+ 更是解离几何） |
| **基组轴** | **不可估** | Li 态在 S1/S3（无弥散）被标 `valid_for_decision=false` | 缺失，须披露 |
| **C1 构象/motif 系综** | 单构象级 vs 系综级之差 **0.000–0.242 eV，中位 0.023** | 冻结系综表的两个 rung（§3） | 部分已测（只覆盖已登记的系综成员；多数 C1 系综 1 成员） |
| **数值轴** | **未认证** | 58/58 生产腿用 TightOpt、`opt_converged` 曾被硬编码（WP0 C05/R3-C08）；OD-2 定为 NOT_VERIFIED | 继承 WP0 的限制 |
| C0 系综项 | ≤ 0.0176 eV（已登记最大 lowering） | `production_ensemble_labels.csv` | 已登记 |

**要点：几何/物种来源的不确定性（中位 0.175 eV，最大 0.531 eV）比功能轴（≤0.183 eV）更能左右结论**，而它恰好是 C1 单冻结 motif 直接缺掉的那一块。

---

## 6. 决策层：配位改变了什么、什么不能判定

### 6.1 排序变了

- Kendall τ_b（C0 vs C1，n=12，无精确 ties）：单构象级 **0.788**，系综级 **0.8485**；
- C0 跨距 2.709 eV，C1 跨距 2.471 eV；
- **翻转数**：单构象级 **7/66**，系综级 **5/66**，**两把尺子都翻的只有 4 个**（DEC|GBL、DEC|SL、DME|DOL、GBL|SL）——只有这 4 个不依赖"用哪把尺子"；三个涉及 TMP 的翻转（DEC|TMP、GBL|TMP、SL|TMP）在系综级**不成立**，因为 TMP 的位移在两把尺子间差 0.24 eV（§3）；
- 这些翻转（单构象级，`c1_pair_stability.csv`）**全部发生在 Top-3 成员之外**（C01/C04/C16 未参与任何翻转），涉及的是 C1 排名的第 6–11 位（DEC/GBL/SL/TMP/DME/DOL）：

| 翻转 pair | C0 差 (eV) | C1 差 (eV) | 位移差 (eV) | 分层（对几何轴带 0.531 / 中位 0.175） |
|---|---|---|---|---|
| C03 DEC ↔ C17 TMP | −0.637 | +0.183 | **0.820** | 超出几何带 |
| C08 DME ↔ C09 DOL | −0.428 | +0.350 | **0.777** | 超出几何带 |
| C03 DEC ↔ C14 SL | −0.486 | +0.131 | **0.616** | 超出几何带 |
| C03 DEC ↔ C13 GBL | −0.403 | +0.056 | 0.458 | 带内、高于中位 |
| C13 GBL ↔ C17 TMP | −0.234 | +0.128 | 0.362 | 带内、高于中位 |
| C14 SL ↔ C17 TMP | −0.151 | +0.053 | 0.204 | 带内、高于中位 |
| C13 GBL ↔ C14 SL | −0.083 | +0.075 | **0.158** | 带内 |

⇒ **3/7 的翻转超过实测几何轴带；另外 4/7 落在带内或中位附近，属 unresolved。** 这是一个**实测灵敏度带**，不是校准过的 per-pair 误差；基组轴与 C1 系综仍缺，所以即便那 3 个也只能说"大于已知几何灵敏度"，不能说"已认证"。

**与 WP5 的独立交叉核对（两套独立构造）：** WP5 的 A2 轴（生产 S_f vs S_Li，系综级、自带六类独立源区间，**cohort P**）给出 **τ_b = 0.848485**、**2 个临时 ROBUST_INVERSION：DEC|SL（D_Sf −0.4344±0.0524 → D_SLi +0.1974±0.0433）与 DME|DOL（−0.4103±0.0583 → +0.2138±0.0209）**，其余 pair 未解析或 STABLE。本报告用同一批冻结表独立复算的**系综级**结果与它**逐位相同**（τ_b = 0.8485；DEC|SL 的 D_Sf/D_SLi 与上列数字一致到 4 位）。两套构造的差别只在本报告没有构造区间、而是用两把尺子 + 实测灵敏度带做分层；**结论同向**：DEC|SL 与 DME|DOL 是本队列最稳的配位诱导翻转，且都在 Top-3 之外。**但对外只能写 `provisional ROBUST_INVERSION / NOT_CERTIFIABLE (method axis missing on cohort P)`**——不得写成"已认证稳健翻转"，也不得进入"可认证翻转"计数（该计数当前为 0）。WP5 另指出 A2 全部 66 对 `NOT_CERTIFIABLE`（缺方法轴 basis），与本报告 §5 的"基组轴不可估"一致。

> **这两个翻转的必做案例见附录 A：[`WP4_addendum_flip_cases.md`](WP4_addendum_flip_cases.md)**。要点：四分子（DEC/SL/DME/DOL）的两态生产级标签与身份已逐条给出，**四个分子的 2+ 态全部是 `molecule_centered_redox`（Li 自旋份额 ≤0.00107）⇒ 两个翻转都不是"电子态身份变了"**；DEC|SL 是"SL 侧配位结构变化（双齿→长接触单齿 + S–C 起始裂解 0.287 Å）+ DEC 侧未被结构解释的强电子响应"，DME|DOL 是"两侧都换配位结构（DME 氧化时丢掉一个真实 Li–O 键）"。两者**仍为 provisional / NOT_CERTIFIABLE**（A2 的 method 覆盖 = 0/66），补 method 轴需 16 个 S4 单点、实测成本 **0.975 core-h（中位）/ 1.643（最坏）**，manifest 已登记但**未提交**。

### 6.2 决策：选集相同，但边界不可分辨

| k | C0 Top-k | C1 Top-k | Overlap | Jaccard | regret（以 C1 为目标、C0 为模型） | C0 边界间距（k vs k+1） | C1 边界间距 | 边界 pair |
|---|---|---|---|---|---|---|---|---|
| 2 | DMC, AN | DMC, AN | 1.0000 | 1.0000 | 0.000000 eV | **0.0082** | **0.0781** | DMC \| EC |
| 3 | DMC, EC, AN | DMC, EC, AN | 1.0000 | 1.0000 | 0.000000 eV | 0.1250 | **0.1937** | EC \| PC |
| 4 | DMC, EC, PC, AN | DMC, EC, PC, AN | 1.0000 | 1.0000 | 0.000000 eV | 0.0442 | 0.0645 | PC \| EMC |

C0 的 Top-3 = {AN, DMC, EC} 与项目已登记的主集 Top-3 一致，说明本报告的 C0 侧与冻结口径对齐；C1 侧给出**同一个** Top-3。

**但"不变"不能升级为"已认证"：**

1. Top-2/3 的边界是 DMC 8.8301 vs EC 8.7520，间距 **0.078 eV**；C0 侧同一对只差 **0.0082 eV**（本来就是平局）。这两个数都**小于**实测功能轴带的最大值 0.183 eV，也小于几何来源带的中位 0.175 eV。⇒ 这对分子的次序在 C0 和 C1 下都属 **unresolved**。
2. Top-3/4 的边界是 EC 8.7520 vs PC 8.5583，间距 **0.1937 eV**，只比功能轴带最大值（0.1825 eV）大一点；而 **PC（C05）不在 8 分子方法审计队列内**（`axis_sensitivity.csv` 只有 C01/C02/C04/C08/C13/C14/C16/C17），它的功能轴与几何轴带**都不可估计**。⇒ 这条边界同样**不可认证**。
3. 因此 k=2 与 k=3 的"选集不变"结论**不能被当作决策稳定性的证据**；它只是"两个已算层级给出同一选集"这一观察。
4. **Top-3/4 边界的升级规则已预注册**（附录 A §9，在任何 PC 结果之前）：t6 给出 PC 的 method band 后，(a) 若 `H_PC + H_EC < 0.1937 eV` 则 method 轴可判；(b) 完整可判还需 PC 的几何来源项（4 个 S2 单点 ≈0.27 core-h，与 EC 的 0.1752 eV 一起保守相加）。任一条件未满足前，Top-3/4 保持 **unresolved**。

### 6.3 可判定结论（对"配位何时改变决策"）

**可判定（有实测支撑）：**

1. **Li⁺ 配位系统性抬高氧化量**：12/12 位移为正，0.349–1.170 eV（G 级），几何级与功能级都不能把它抹成 0。机制上它等于"氧化时 Li⁺ 结合能的损失"。
2. **配位重排中低段排序**：单构象级 7/66 pair 翻转（τ_b = 0.788），系综级 5/66（τ_b = 0.8485），**两把尺子都翻的 4 个**（DEC|GBL、DEC|SL、DME|DOL、GBL|SL）；其中 DEC|TMP 0.820、DME|DOL 0.777、DEC|SL 0.616 三个**大于**实测几何来源带最大 0.531 eV。DEC|SL 与 DME|DOL 同时被 WP5 的独立区间分析判为 ROBUST_INVERSION → 这两个是本队列最可信的配位诱导翻转。
   **但它们的认证状态是 `provisional / NOT_CERTIFIABLE`**（A2 轴 method 覆盖 0/66）——不得写成"已认证""稳健翻转已确认"，也不得进入"可认证翻转"计数（该计数当前为 0）。归属见附录 A。
3. **身份的适用域边界**：C1 氧化是分子中心（12/12），C1 还原是 Li 中心（9/9 pilot）。⇒ ΔΔG_ox^coord 可用作连续条件位移；ΔΔG_red^coord **不可**，除非先把 C1 还原态分子中心化（新方法，需授权）。

**unresolved（不能给结论）：**

4. **"配位是否改变 Top-k 决策"**：选集相同，但两条边界（0.078 / 0.194 eV）落在或贴近已测灵敏度带内，且边界分子之一（PC）缺方法审计。⇒ 报告为 **unresolved**，不写成"稳定"也不写成"翻转"。
5. **其余 4 个翻转**（DEC↔GBL 0.458、GBL↔TMP 0.362、SL↔TMP 0.204、GBL↔SL 0.158）：位移差落在几何来源带（中位 0.175 / 最大 0.531）之内或附近 ⇒ unresolved。
6. **文件级 unresolved 清单**（不是"噪声"，是待办）：
   - C16|AN|LiM_2plus：motif 筛选 unresolved，pilot 解离 / 生产成键，2+ 身份未定；
   - C09|DOL|LiM_2plus、C14|SL|LiM_2plus：长接触边界（2.415 / 2.439 Å）；
   - EMC / DEC / PC：无 pilot [LiM]⁰，还原方向无任何证据；
   - 全部 12 个：生产级 [LiM]⁰ 缺失；C1 系综轴缺失；几何收敛未按冻结五阈值认证。

---

## 7. C04 / C17 HOLD：证据定位与处置建议

### 7.1 C17|LiM_plus —— 值–结构错配，**不需要重算**

| 项 | 证据 |
|---|---|
| 冻结账本写的配位距离 | `li_o_ang = 1.769 Å`（`free_states/production_ledger.csv`，C17|LiM_plus） |
| 该腿真实几何 | `work/wp2prod/TMP/LiM_plus/anfreq_rescue/geom.xyz`（18 原子，注释 `job 3704628_3, VeryTightOpt`，SHA256 `0fa42c38…`） |
| 实测 | Li=18 号原子；最近两个 O = 5 号 **1.987573 Å**、7 号 **1.996320 Å**；次近 P 2.728 Å；**双齿** |
| 1.769 的来源 | `work/wp2prod/TMP/LiM_plus/superseded_numfreq/TMP_LiM_plus.pre_rescue.json`（status=failed, imaginary_modes=2），在 `TMP_LiM_plus_opt.xyz` 上可复现 1.769170；那是**另一个（单齿）结构** |
| 结论 | `g_single` 与 `geometry_start` 已更新为双齿结构，只有 `li_o_ang` 与 `geometry_producer_input` 没跟着更新；**能量不需重算** |
| 权威记录 | `outputs/physics_completion_v2/a02_claim_reconciliation/claim_review.md:299-315`（七点核验）、`a00_v2/four_agent_review/review_R1.md:186`（R1-P53） |

**处置建议（零计算）：** ①`li_o_ang` 改为双值 1.988/1.996；②`geometry_producer_input` 改为 c04/rescue 几何；③配位重述为双齿。这三项是账本层的元数据修正，属于 lead/owner 的裁决范围；本报告**不**修改冻结账本。

本报告的独立复算与之一致：C17 1+ 的 3.0 Å 内给体为 `O4:1.988; O6:1.996; P2:2.728`，2+ 为 `O3:1.834` → motif 由双齿变单齿（`motif_switch`），与七点核验的"双齿"一致。

### 7.2 C04 —— 两个不同对象，**都不要盲目加算**

项目里 `C04` 指两件不同的事（`claim_review.md:24-36` 明确警告）：

**(a) 分子 C04 = EC 的 [LiM]²⁺ 腿**（A00-v2 的 OD-4）
- 冻结标签：`acceptance_status = provisional`、`sampling_status = in_progress`、`limitation_reason = rescue_budget_exhausted`、`n_qc_failed = 2`（`production_ensemble_labels.csv`）；
- FINAL_VERDICT 对同一条腿记 `E_single_screened_QC_failed`，并给出"与保留成员几何重复 RMSD 0.043–0.077 Å"的证据；
- 两种读法回答的是**两个不同问题**："再给预算" vs "这条路已经走不通"；`claim_review.md:34-35` 明确：OD-4 只裁 EC 这条，但**至今没有 owner 裁决**。
- **建议：暂不重算。** 先做零计算的对账——把 2 个 qc_failed 候选的 RMSD 与保留成员核对一遍：若确实是同一盆地的重复，正确标签是"池内无新极小（pool_limited, no new basin）"，不需要新预算；若确实存在新盆地，才进入重算队列。这两条互斥，先裁后用钱。

**(b) A00-v1.3 的主张 C04 = DMC 两态（`C01|M_plus`、`C01|LiM_2plus`）**
- 同样三种互斥说法并存：冻结表 `sampling_limited + rescue_budget_exhausted`；FINAL_VERDICT `E_single_screened_QC_failed` + RMSD 0.035–0.048 / 0.043–0.077 Å 的重复证据；记录在案的失败其实是 VeryTightOpt 收敛判据（ΔE 4.344e-7 > 2e-7）+ max_cycles + 候选 QC（`claim_review.md:69-74`）；
- **建议：同上，先裁后用钱。**

本报告对这两条腿的**数值使用**：C01|LiM_2plus 与 C04|LiM_2plus 都出现在 §3 的表里。它们的 `g_single` 是单构象可复算值（`numerical_status = available`），但**系综轴未闭合**，因此：C01 的 ΔΔG 已用于 §6 的对比（它不参与任何翻转，所以不影响 §6.1 的翻转清单；其位移 +0.53 eV 与全部 12 个同向）；C04 的 ΔΔG 亦同。若 lead 最终判这两条腿的候选池"没有新盆地"，标签应升为 `pool_limited`，数值不变；若判"有新盆地"，则这两行需重算后才能用于论文数字。**本报告不把它们标为 accepted。**

---

## 8. motif 枚举清单与预算请求（**未执行**）

### 8.1 已登记的枚举结果（零新增计算）

- 24 条 Li 腿全部有筛选记录（23 计算完成 + 1 unresolved），候选 **198** 个，保留 motif **31** 个（`li_motif_screen.json`，cutoffs：接触 2.4 Å、窗口 25 kJ/mol、每腿 ≤3）。
- 按"是否已有生产 DFT 腿"分：**23 条腿的生产 motif 就是最低 motif（或 1 kJ 内）**；**7 条腿另有一个可分辨的第二 motif**（同盆地判重后）：

| 腿 | 判定 | 可分辨第二 motif 的相对能 (kJ/mol) | 生产覆盖面 |
|---|---|---|---|
| C01\|LiM_plus | production_motif_is_lowest | 24.62 | 已覆盖 |
| C02\|LiM_plus | within_1kj | 19.89 | 已覆盖 |
| C03\|LiM_plus | is_lowest | 10.92 | 已覆盖 |
| C09\|LiM_2plus | within_1kj | **0.011** | 未覆盖 |
| C14\|LiM_2plus | is_lowest | **0.004**（另 +9.09） | 未覆盖 |
| C17\|LiM_2plus | within_1kj | **0.018** | 未覆盖 |
| C17\|LiM_plus | is_lowest | 14.74 | 未覆盖 |
| C16\|LiM_2plus | **unresolved**（2 起点 / 0 保留） | — | **未覆盖** |

### 8.2 几何可达的给体对（独立于 xTB 试点的枚举）

以生产自由分子几何（def2-TZVPD `M_tzvpd`）为基准，给体 = O/N/S/P/F，双齿可达窗口 **2.30–3.40 Å**（本文登记；仅作可达性过滤，不构成稳定性判断）：

- 12 分子共 32 个给体位点、32 个给体对，其中 **8 个给体对落在可达窗口**：
  DME `O1+O4 2.934`；SL `O0+O2 2.480`；TMP 6 对（`O1+O4 2.467`, `O1+O6 2.467`, `O4+O6 2.466`, `O1+O3 2.579`, `O3+O4 2.579`, `O3+O6 2.580`）。
- 全部数据：`motif_geometric_enumeration.csv`（含每个给体的 Löwdin 电荷）。
- **给体位点 ESP 极小已补算（零新增 SCF）**：用 `orca_vpot` 读既有生产波函数，得到 **6/12 分子 / 19 个给体位点**的 ESP_min（`esp_site_basicity.{csv,json}`；另 6 个分子波函数未保留，fail-visible）。**交叉验证：DMC/EMC/DEC/GBL/SL 五个分子上，ESP 最强站点 = 生产几何实际结合的给体，5/5 一致**；TMP 的 ESP 最强站点是 **O3**，而 2+ 态恰好结合 O3、1+ 态用 O4/O6 —— 与 §2 的 TMP `motif_switch` 互相印证。详见附录 A §10。
- 观察：碳酸酯（DMC/EMC/DEC/EC/PC）、内酯（GBL）、腈（AN）、亚砜（DMSO）、环醚（DOL）都**没有**可达双齿对（其 O···O 要么 <2.30 Å 的偕位对，要么 >3.40 Å）；醚类里只有 **DME** 有（O1+O4 2.934 Å）。这与生产几何里这些分子都是单齿一致。**TMP 的 6 个可达对里生产只用了一对（O4+O6）**，其余 5 对从未在 DFT 层试过。

### 8.3 预算请求（以实测成本计）

成本模型：已完成的 23 条 Li 腿 Opt+AnFreq 实测 **中位 10.824 core-h / p90 20.006 / 最大 27.489**，24 腿合计 259.34 core-h（`cost/production_cost_ledger.csv`；C03|LiM_plus 仍 incomplete，按 0 计）。

| 优先级 | 项 | 腿数 | core-h（中位） | core-h（p90） | 理由 |
|---|---|---|---|---|---|
| **P0** | `[LiM]⁰` 还原腿，12 分子 × 1（Opt+AnFreq，SMD，def2-TZVPD） | 12 | 129.9 | 240.1 | C1 设计里唯一缺的氧化还原态；没有它还原方向的结论只能停在 r2SCAN-3c pilot |
| **P1** | 关键翻转分子上"带可分辨第二 motif 且在灵敏度带内"的腿做 DFT motif 核查（C03\|LiM_plus、C09\|LiM_2plus、C14\|LiM_2plus、C17\|LiM_plus、C17\|LiM_2plus） | 5 | 54.1 | 100.0 | 这 5 条腿的第二 motif 距最低 ≤14.7 kJ（≤0.15 eV），落在 §5 的几何轴带内，足以移动 §6.1 的翻转 |
| **P1** | `C16\|AN\|LiM_2plus` 定向重筛（xTB，约 30 s）+ 1 条新 DFT 腿 | 1 | 10.8 | 20.0 | 筛选 unresolved、pilot 解离而生产成键，2+ 身份未定 |
| **P2** | 自由分子 ESP_min 扫描（给体碱性排序） | 0 | 0 | 0 | **已用零新增 SCF 的方式完成 6/12**（`orca_vpot` 读既有波函数）；余 6 个需一次单点补波函数，非必需 |
| | **合计** | **18** | **194.8** | **360.1** | 相对已完成 24 条 Li 腿（259.3 core-h）约 +75% |

> **Lead 裁决已落成授权文件**：`wp4_authorization_v1.{json,md}` —— 总额上限 194.8 core-h（中位），**强制两段**：Stage A = 4 条 `[LiM]⁰`（DEC/SL/DME/DOL，约 43.3 core-h）+ ESP（**已执行**）；Stage B 仅在 Stage A 实测在模型 +25% 内时继续；p90 360.1 仅应急、需再次报批；配额纪律 = 不抢占/不取消 b742、≤4 并发腿（≤16 CPU）、提交前核对 squeue/sacctmgr。
> **Stage A 的 4 条 DFT 腿状态 = 已备包、未提交**（`work/wp4_li_m0_v1/`，逐腿 sha256），因为有两个协议项需要签核后才动冻结驱动：P1 生产驱动的 `STATES` 只有四态、新增 `LiM_0` 需改冻结驱动或另写 WP4 驱动；P2 `[LiM]⁰` 的起点规则（pilot `[LiM]⁰` 最优点优先，缺则用该分子自己的生产 `[LiM]⁺` 几何）。细节见授权文件 §1。

**明确不在请求内：**

- C17|LiM_plus：账本元数据修正即可（§7.1），**不买计算**；
- C04|EC|LiM_2plus 与 DMC 两态：互斥读法未裁决（§7.2），裁决前加算不解决任何问题；
- 任何"为了完成率"的补齐：本报告没有把 `not_classifiable` / `unresolved` 写成已解决。

机器可读：`motif_budget_request.json`（`status = REQUEST_ONLY`，`authorisation_required = true`）。

---

## 9. 与既有冻结结论的关系（不覆盖，只标注）

| 既有条目 | 本报告的关系 |
|---|---|
| 冻结 `state_identity_qc.csv`：LiM_plus 12/12 `Li_centered`（charge basis，share 0.9219–0.9666） | **不矛盾但不可用作 redox 身份**。闭壳 [LiM]⁺ 的 +1 形式电荷必然落在 Li 上，`charge_share_li ≈ 1` 是构造性的，区分不了"Li⁺ 配位的中性分子"与"Li 中心自由基阳离子"。`thresholds.json` 自己写明规则是"闭壳→charge"。**建议**：闭壳母态的 redox 身份必须由**配对产物**判定，不能由母态形式电荷判定 |
| 冻结 `state_identity_qc.csv`：LiM_2plus 12/12 `solvent_centered`，max spin_share_li = 0.001083 | **一致**。本报告的 pair 级判据给出同一结论（molecule_centered），并把该结论推广到还原方向 |
| A02 主张 C12「LiM2+ 的第二次氧化是锂氧化 → CORRECTED」 | **一致**（`claim_review.md:127-132`） |
| R1-P63：C09\|LiM_2plus Li–O 2.415 Å 对阈值敏感 | **一致并扩展**：本文把它与 C14 2.439 Å 一起记为 `intact_long_contact` 单列 |
| WP5 t10 的 A2 轴（生产 S_f vs S_Li，系综级 + 六类独立源区间）：τ_b 0.848485；2 个 ROBUST_INVERSION = DEC\|SL、DME\|DOL；66 对全部 `NOT_CERTIFIABLE` | **独立复现且一致**：本报告的系综级 τ_b 与同一对分子的 D_Sf/D_SLi 与 WP5 逐位相同；DEC\|SL、DME\|DOL 也落在本报告"两把尺子都翻的 4 个"之内。WP5 的"缺方法轴 basis"与本报告"基组轴不可估"是同一条缺口 |
| C05 / R3-C08：58/58 生产腿 TightOpt、`opt_converged` 曾硬编码 | **继承**：本报告所有 Δ 的数值轴因此是 NOT_VERIFIED，已在 §5 披露 |
| `free_states/pilot_coordination_shift.csv` 的 `d_ip_ev` 与 `frozen_c1_d_ip_smd_ev` | 前者与本报告 §3 的电子级 ΔΔG 同族但**不同层级**（pilot 几何 + pilot 单点），逐格不等价（例：DMC 0.5548 vs 本文 0.5316；pilot 的 `li_ip_ev` 9.512 与生产 9.028 差 0.48 eV，来自几何与单点层级），以其自身 level 说明为准，**不得混用**；后者列已被其自身 note 标注"mixes conventions（gas-phase free IP 作 SMD 参考）"，**不应再被引用** |

---

## 10. 复现与产物清单

```bash
cd 电解液溶剂HB-Code
.venv/Scripts/python.exe scripts/wp4_li_coordination/verify_wp4.py
```

`verify_wp4.py` 会重建全部产物、比对 SHA256（确定性）、并检查 12 条不变量：60/60 腿解析、账本能量一致（<1e-5 Eh）、已发布 redox 表 6 列复现、自交换 = 0、12/12 氧化对已分类、12/12 还原对 fail-visible、生产 Li 腿无解离/无分子裂断、pilot 9 条 Li 自旋份额 ≥0.90、预算文件为 REQUEST_ONLY、附录 A 的 2/2 翻转在三档构造上都反向且无电子身份变化、缺口分解自洽、认证 manifest 为 16 单点且 16/16 几何存在、`submitted_jobs = 0`。当前结果：**12 项通过 / 0 失败**。

| 产物 | 内容 |
|---|---|
| `c1_leg_evidence.csv` | 60 条腿逐条：log 路径/哈希/字节、q/m、E 复核、Li 电荷与自旋（Mulliken+Löwdin）、fragment 电荷/自旋、HOMO/LUMO、给体接触、连通性、结构分类、冻结标签对照 |
| `c1_state_identity_v3.csv` | 24 个 redox 对（12 氧化 + 12 还原）的两轴分类、motif 切换、长接触标记、键伸长、pilot 对照 |
| `c1_bond_changes.csv` | 共价/配位键变化的完整明细（含断裂/生成清单） |
| `pilot_reduction_evidence.csv` | 9 个 pilot [LiM]⁰ 的自旋分割与还原最优几何 |
| `c1_redox_labels.csv` / `c1_redox_summary.json` | ΔΔG（e/G 两级）、配体交换、回账本残差、τ_b、Top-k、翻转清单、相关性 |
| `c1_pair_stability.csv` / `c1_topk_selection.csv` | 66 个 pair 的 C0/C1 差值；k=2/3/4 选集、overlap、Jaccard、regret |
| `c1_method_band.csv` / `c1_geometry_sensitivity.csv` / `c1_flip_tiers.csv` | 功能轴与几何来源轴灵敏度；每个翻转的分层 |
| `c1_ensemble_caveat.csv` | 48 个 Li/自由态的系综验收状态与 lowering（缺口量化） |
| `motif_candidates.csv` / `motif_leg_coverage.csv` / `motif_geometric_enumeration.csv` | motif 枚举清单、每腿覆盖、几何可达给体对 |
| `motif_budget_request.json` | §8.3 的预算请求（REQUEST_ONLY） |
| `flip_case_four_molecules.csv` / `flip_case_identity.csv` | 附录 A：DEC/SL/DME/DOL 两态逐腿标签与身份（含 log sha256） |
| `flip_case_pair_decomposition.csv` / `flip_case_attribution.csv` | 附录 A：两个翻转的三档分解、缺口同层级分解、六因归因 |
| `flip_certification_manifest.json` / `.csv` | 附录 A：16 个 S4 单点的认证 manifest（REQUEST_ONLY，含预注册判据与配额纪律） |

脚本：`scripts/wp4_li_coordination/{orca_c1.py, build_c1_state_evidence.py, build_c1_redox_labels.py, build_c1_method_band.py, build_motif_enumeration.py, build_flip_cases.py, verify_wp4.py}`。

---

## 11. 未做与限制（逐条）

1. **没有提交任何 HPC 作业，没有运行 ORCA/xTB。** §8 的 18 条腿是请求。
2. **没有修改任何冻结表**：`production_ledger.csv`、`production_redox.csv`、`production_ensemble_labels.csv`、`state_identity_qc.csv`、`config/*`、阈值均未改；C17/C04 的处置**只给建议**，等 lead 裁决。
3. **ΔΔG_ox^coord 是单构象值**，不是系综差；缺的系综项已在 §5 量化（C0 侧 ≤0.0176 eV，C1 侧未登记）。
4. **还原方向只有 pilot 级证据**（9/12 分子，r2SCAN-3c），且 pilot 不含 EMC/DEC/PC。
5. **基组轴不可估**（Li 态在无弥散基组下被判 invalid）。
6. **几何收敛未按冻结五阈值认证**（继承 WP0 的 NOT_VERIFIED）。
7. **ESP_min 已算 6/12**（`orca_vpot` 读既有波函数，零新增 SCF）；余 6 个分子波函数未保留、fail-visible，补算需一次单点。ESP 是气相无 Li 的量，只作位点排序，不是结合能。
8. **未做密度差（Δρ）分析**：判据用的是自旋份额 + 轨道权重 + 几何，三者一致；密度差需要额外的 cube/wavefunction 处理，属可选加强项。
9. 本文的判据是在**读过既有标签之后**写下的（这是再分析，不是盲预注册）；判据本身来自 v3.0 §8.3 的定义而非对结果的拟合，但这一顺序差异必须披露。
