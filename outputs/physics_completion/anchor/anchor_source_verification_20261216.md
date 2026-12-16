# 外部锚点原始文献核验与物理可比性（P0-3，2026-12-16）

范围：`data/anchors/within_series_ordering.csv` 的 14 行 tier-2 序列锚点；不做新 DFT。

## 1. 文献层面的核验（已核实）

| 项 | 结果 | 依据 |
|---|---|---|
| 测量来源 | **Ue M., Ida K., Mori S., J. Electrochem. Soc. 141 (11) 2989–2996 (1994)**, DOI 10.1149/1.2059270 | IOPscience 文章页（作者/卷期/页码/DOI 一致） |
| 测量内容 | “electrolytic conductivities and **limiting reduction and oxidation potentials** for various organic liquid electrolytes based on quaternary onium salts”（EDLC 用电解液） | 同页摘要 |
| 转录载体 | **Okoshi M., Ishikawa A., Kawamura Y., Nakai H., ECS Electrochem. Lett. 4 (9) A103 (2015)**, DOI 10.1149/2.0051509eel（开放获取） | IOPscience 全文 |
| 载体性质 | Fig. 1 给出 **14 个溶剂**的“experimental oxidation potentials”（其 refs 1–2 即两篇 Ue 论文）与 HOMO；本文自身是理论计算论文 | 全文 Results 首段与 Fig. 1 图注 |
| 标度换算 | 式 (2)：`V(Li+/Li) = V(SCE) + E°(SCE/SHE) − E°(Li+/Li)/SHE`，取 **E°(SCE/SHE)=0.24 V、E°(Li+/Li)/SHE=−3.04 V → 偏移 +3.28 V** | 全文 Computational Details |
| 条件声明 | “experimental values are dependent on the experimental conditions, such as species and concentration of salt, while the reference experimental values were obtained under an identical experimental condition” | 全文 Results |
| 数值本身 | **仍为 `transcription_only`**：Fig. 1 的数值在图片中，无法从文本层重读；Ue 1994 全文在本机构订阅外（付费墙），无法逐值对照原表 | IOPscience 页面访问状态 |

结论：**归属（Ue 实测 / Okoshi 转录）与 +3.28 V 换算约定已核实**；14 个数值本身仍
不能声称已对原文逐值核验，`repo_verification` 保持
`transcription_only_not_reverified_against_primary`，不作升级。

## 2. 物理可比性评估（为什么这不是 Gate 1 意义下的“实验验证”）

| 维度 | 计算侧（本仓库） | 实验侧（tier-2 序列） | 是否可比 |
|---|---|---|---|
| 物理量 | 绝热单电子氧化自由能差 `ΔG(M → M⁺)`（`S_f`） | **limiting oxidation potential / onset**（不可逆分解边界） | **否**：平衡态热力学量 vs 扫描/判据依赖的不可逆分解电位 |
| 介质 | SMD 连续介质（乙腈），无盐、无阴离子、无显式溶剂 | 季鏻/季铵盐有机电解液，具体盐与浓度 | 否：盐/浓度未进入模型 |
| 分子性 | 单分子 → 阳离子 | 可能伴随分解、质子转移、二聚 | 否：机理不同 |
| 标度 | 气相 1 atm 理想气体热化学 → 参考换算 | SCE 实测 → 按 +3.28 V 换算到 Li⁺/Li | 部分：换算约定已核实，但两套标准态不同 |
| 温度 | 298.15 K | 室温附近，条件随实验 | 部分 |
| 样本 | 12 分子主集（可覆盖 7 个 tier-2 物种 → 21 对） | 14 个溶剂（同系列，同装置同判据） | 仅可作**系列趋势**比较 |

Okoshi 2015 自己也把这类实验值称为 “intrinsic oxidation potentials”，并指出
热化学修正（IGM）在**溶剂量子数变化（如分解反应）**时会放大误差——这正是本仓库
`S_f` 与 onset 不可等量齐观的原因。

**Gate 1 判定维持不变**：当前 tier-1 可定量热力学验证条目 = **0**；tier-2 仅 14 行
（7 个模型覆盖物种，21 对），τ_b = **0.4286**（15 concordant / 6 discordant，来自
`outputs/week41/wp4_anchor_comparability.json`）；tier-3 73 行不可用。

## 3. 该结论怎么引用

引用这批实验值时的正确格式（沿用 2026-10-02 裁决）：

> Ue et al. (J. Electrochem. Soc. 141, 2989, 1994) 实测，经 Okoshi et al.
> (ECS Electrochem. Lett. 4, A103, 2015) Fig. 1 转录并按该文式 (2)（E°SCE/SHE =
> 0.24 V，E°Li+/Li/SHE = −3.04 V，偏移 +3.28 V）换算至 Li⁺/Li 标度；实验值依赖盐种与
> 浓度，仅可作为同条件下的系列趋势比较。

**不得**写成“生产 DFT 排序已被溶液实验验证”；**也不得**把不一致简单归因于 DFT 算错
（两边不是同一个物理量）。

## 4. 要升级到 Gate 1 需要什么（目前都不具备，未因此追加计算）

1. 得到条件匹配的**可逆**电极过程或热力学 E°（而非不可逆 onset），且实验条件（盐/浓度/
   温度/参比）与模型可对应；
2. 或把模型扩展到同一条件（显式溶剂 + 盐 + 分解路径），这属于 Phase II 之后的工作；
3. 数值层面：取得 Ue 1994 原表或 Okoshi Fig. 1 的原始图，逐值核对（当前付费墙/图像）。

## 5. 产物

- 本文档；`anchor_source_verification_20261216.json`（可机读的核验状态）
- 未改动 `data/anchors/within_series_ordering.csv` 的数值与 `repo_verification` 字段
  （核对结论：仍是 transcription_only）
