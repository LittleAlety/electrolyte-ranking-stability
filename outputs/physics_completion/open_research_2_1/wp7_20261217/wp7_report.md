# WP7 结果：显式局域环境与多体响应审计（零新计算）

- 日期：2026-12-17；数据：Repo A explicit_solvation / tier1 method-axis + Repo B C1/C2；零新计算
- 历史 C2 `S_LiR` 仍为 **PROVISIONAL**；DEC `MISSING_STATE`；不把 C2 推广为液相规律。

## 0. 显式第一壳层 C2

| 分子 | S_Li implicit | S_LiR explicit | Δ | status | n(+)/n(2+) |
|---|---:|---:|---:|---|---|
| DEC | 8.448 | NA | NA | MISSING_STATE | 0/3 |
| DME | 7.621 | 7.407 | -0.214 | COMPUTED | 1/4 |
| DOL | 7.407 | 7.585 | 0.178 | COMPUTED | 3/2 |
| SL | 8.251 | 7.543 | -0.708 | COMPUTED | 3/2 |

- DME/DOL/SL 的 Δ 为 −0.214/+0.178/−0.708 eV；DEC 无 LiMR+，不能插补。
- `S_LiR` 比 `S_Li` 多一个 DME，组成不同；这不是“连续介质 vs 显式”的纯溶剂化自由能。

## 1. 历史 method audit（S2 vs S4，冻结几何 SP）

| 分子 | D_S2 | D_S4 | Δ(S4−S2) | h_method | sign flip |
|---|---:|---:|---:|---:|---|
| DEC | 9.310 | 7.821 | -1.490 | 0.745 | no |
| DME | 8.164 | 7.677 | -0.487 | 0.244 | no |
| DOL | 8.331 | 7.855 | -0.476 | 0.238 | no |
| SL | 8.354 | 7.990 | -0.364 | 0.182 | no |

- S2=wB97X-D4/def2-TZVPD，S4=PBE0-D4/def2-TZVPD；方法变化使 D 变化 0.36–1.49 eV，h_method 0.18–0.74 eV。
- 配对层面：DEC|SL 的 C2 方法轴 D 由 +0.957 变为 −0.169（符号翻转）；DME|DOL 保持同号（−0.166→−0.178）。
- 含义：C2 的排序/响应不是 method-robust；不能称 certified；历史 PROVISIONAL 必须保留。

## 2. Repo B C1→C2 第二显式溶剂（GFN2/ALPB 垂直 dSCF）

| medium | n | median |ΔIP| | median |ΔEA| | ρ_IP | ρ_EA | Top-10 J_IP | Top-10 J_EA |
|---|---:|---:|---:|---:|---:|---:|---:|
| gas | 203 | 1.369 | 0.893 | 0.963 | 0.913 | 0.667 | 0.667 |
| thf | 207 | 0.507 | 0.623 | 0.972 | 0.925 | 0.818 | 0.429 |
| benzaldehyde | 203 | 0.545 | 0.627 | 0.976 | 0.929 | 1.000 | 0.667 |
| water | 208 | 0.341 | 0.466 | 0.977 | 0.924 | 0.818 | 0.818 |

- C1→C2 改变垂直 IP/EA 与排序（gas 中位 |ΔIP|=1.369、|ΔEA|=0.893 eV；Top-10 J=0.667/0.667）；但这是 GFN2/ALPB 的 2:1 antipodal 第二壳层，不是 ORCA/Gibbs。

## 3. 配位竞争 / 非加和性

- step0：12 分子 × 3 leg = 36/36 xtb ok；DME 挤掉 M 的次数 **0/12**；leg verdict 全 `M_BOUND_R_BOUND`。
- 当前数据不足以识别 `Δ_nonadditive = Δ_AB − Δ_A − Δ_B`：没有同参考态、同协议的单独 A/B 与 AB 显式簇；C1→C2 只是一个第二壳层增量；配位数只有 1/2 两级，无阈值扫描。
- 需要的最小区分性设计：固定分子/方法，做 1/2/3 配位或 A/B/AB 显式簇，统一热力学循环、系综与组成；否则不能把多体极化/非加和作为结论。

## 4. 诚实结论

1. 显式第一壳层 DME/DOL/SL 改变 `S_Li`，DME|DOL 稳健翻转；但 C2 组成多一个 DME，且方法轴 S2/S4 显示 0.36–1.49 eV 方法变化、DEC|SL 符号翻转 → **PROVISIONAL**。
2. DEC `S_LiR` 缺 LiMR+，不能补数/插补；需要新计算（优化 LiMR+）才能完成 C2。
3. 第二显式溶剂在 GFN2 层也显著改变 IP/EA/排序，但它是不同的方法/定义层，不能与 ORCA C2 混算。
4. 局域环境效应是否可加/是否存在配位数阈值：当前数据不可识别；需专门对照。
5. 未启动新计算；历史负结果与 PROVISIONAL/MISSING 状态全部保留。

