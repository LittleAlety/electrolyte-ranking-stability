# WP2C 结果：还原轴状态合法性与可判定性（Q1）

- 日期：2026-12-17；预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP2C_20261217.md`
- 数据：Repo B @ `617be6c`（只读）；零新计算
- 定义：unbound = 阴离子 HOMO>0；EA = 中性几何上的垂直 dSCF 差；legal = geom_ok ∧ homo_bound ∧ ea>0（W33/W34 门禁）

## 0. 判定汇总

| 假设 | 判据 | 结果 | 判定 |
|---|---|---|---|
| H2C-1 | GFN2 的 legal 比例与 EA 中位数随 ε 非减 | legal 比例：0.211, 0.626, 0.626, 0.654；EA 中位：1.75, 3.57, 3.77, 4.07 | **PASS** |
| H2C-2 | ORCA gas legal≥5 且跨层 legal 一致率≥0.90、κ≥0.60 | ORCA gas legal=0/28；paired：GFN2 legal 1/22，ORCA legal 0/22；一致率 0.955，κ 0.000 | **FAIL** |
| H2C-3 | GFN2 的 bound 与 EA>0 一致率≥0.90 | 一致率 0.877 | **FAIL** |

## 1. GFN2 四介质：合法还原态集合

| 介质 | ε | n | geom_ok | unbound=yes | bound | EA>0 | legal | legal 比例 | EA 中位 (eV) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gas | 1.0 | 246 | 241 | 188 | 53 | 151 | 52 | 0.211 | 1.75 |
| thf | 7.58 | 246 | 242 | 86 | 156 | 159 | 154 | 0.626 | 3.57 |
| benzaldehyde | 18.0 | 246 | 242 | 87 | 155 | 160 | 154 | 0.626 | 3.77 |
| water | 80.4 | 246 | 241 | 80 | 161 | 169 | 161 | 0.654 | 4.07 |

## 2. ORCA 层（w24_2，28 分子）

| 介质 | n | geom_ok | unbound=yes | bound | EA>0 | legal | legal 比例 | EA 中位 (eV) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| gas | 28 | 27 | 27 | 0 | 1 | 0 | 0.000 | -2.83 |
| smd_acetonitrile | 28 | 27 | 19 | 8 | 6 | 4 | 0.143 | -0.70 |

## 3. 跨层 paired（22 个 gas 分子）

- legal：GFN2 1/22；ORCA 0/22；一致率 0.955，κ 0.000。
- EA 正性：一致率 0.318，κ -0.000。
- 结论：ORCA 层没有足够的合法还原态（gas 0/22）以支撑还原轴；跨层一致率/κ 也不满足预注册门槛。

## 4. EA 符号 vs 阴离子束缚态（H2C-3）

- GFN2 全体 246×4 行：一致率 **0.877**（阈值 0.90）。
- 逐介质：
  - gas: n=240，一致率 0.588；unbound=yes 188，EA>0 151，legal 52
  - thf: n=240，一致率 0.979；unbound=yes 86，EA>0 159，legal 154
  - benzaldehyde: n=241，一致率 0.975；unbound=yes 87，EA>0 160，legal 154
  - water: n=241，一致率 0.967；unbound=yes 80，EA>0 169，legal 161
- “阴离子 HOMO 未束缚”与“EA>0”同时出现（或反之）的样本很多，说明当前 EA 与束缚态判据**不是同一物理量的两种等价表达**。

## 5. 几何/状态身份/缺失证据

- 电荷/多重度：neutral 0/1，cation +1/2，anion −1/2（见 `state_identity_audit.csv`）。
- 几何失败数：GFN2 {'gas': 5, 'thf': 4, 'benzaldehyde': 4, 'water': 5}；ORCA {'gas': 1, 'smd_acetonitrile': 1}。
- **缺失证据（不猜）**：
  - 弥散基组敏感性：MISSING_NOT_COMPUTED
  - 波函数稳定性分析：MISSING_NOT_COMPUTED
  - 绝热 EA（含弛豫/ZPE）：MISSING_NOT_COMPUTED
  - 显式溶剂 EA：MISSING_NOT_COMPUTED

## 6. 最终判定：可靠还原轴是否建立？

- 条件：{"legal_subset_ge_5": false, "cross_level_legal_agreement": false, "ea_bound_consistency": false, "diffuse_basis_present": false, "wavefunction_stability_present": false}
- **Reliable reduction axis NOT established; only conditional GFN2 legal subsets exist, not cross-level validated; diffuse/stability evidence missing.**
- 按预注册决策规则：任一条件不满足即“不可判定”；不得用 GFN2 的 legal 子集补足到 ORCA 层，也不得用扩大样本掩盖定义域问题。
- GFN2-only 的 legal 子集（gas/thf/benzaldehyde/water 分别为 52/154/154/161）只能作**条件性描述**，不是可靠还原轴。

## 7. 诚实结论

1. 连续介质确实扩大了 GFN2 的合法还原态集合（H2C-1 PASS）：ε 从 1 到 80.4，legal 比例与 EA 中位数单调上升。
2. 但 ORCA 层的 legal 集合太小（gas 0/28 完整、0/22 配对；完整 w24_2 的 SMD 也仅 4/28，配对 22 中 2/22），跨层一致率/κ 不达标（H2C-2 FAIL）。
3. GFN2 内部 EA>0 与阴离子束缚态不自洽（H2C-3 FAIL，一致率 0.877 < 0.90；其中 gas 仅 0.588）；当前“EA”“anion_unbound”“legal”不是同一物理量的等价表达。
4. 弥散基组、波函数稳定性、绝热/显式溶剂 EA 均无证据；因此**还原轴仍不可判定**，只能保留为待解决问题。
5. 未启动新计算；H701–H703、OR-P6、Gate 1、T6 历史判定不变。

