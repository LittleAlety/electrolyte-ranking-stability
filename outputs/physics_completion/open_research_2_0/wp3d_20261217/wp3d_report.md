# WP3D 结果：显式局域化学环境（Q2）

- 日期：2026-12-17；预注册：`docs/OPEN_RESEARCH_2_0_PREREG_WP3D_20261217.md`
- 数据：Repo A WP6 C2 显式 DME 微溶剂化 + Repo B C1/C2 第二壳层；零新计算
- **PROVISIONAL**：Repo A C2 的 `S_LiR` 无 method audit；且 `S_LiR` 多一个显式 DME，不是溶剂化自由能。

## 0. 判定汇总

| 假设 | 判据 | 结果 | 判定 |
|---|---|---|---|
| H3D-1 | 3 分子中位 |S_LiR−S_Li| ≥0.10 eV | 0.214 eV | **PASS** |
| H3D-2 | ≥1/3 对稳健翻转（符号翻转且 |D_S_LiR|>0.05 eV） | 1/3；翻转对：DME|DOL, DOL|SL | **PASS** |
| H3D-3 | gas 中位 |ΔIP|、|ΔEA| 均≥0.10 eV | |ΔIP|=1.369，|ΔEA|=0.893 eV | **PASS** |
| H3D-4 | gas IP/EA 排序改变（ρ<0.95 或 Top-10 变） | ρ_IP=0.963，ρ_EA=0.913，Top10 Jaccard IP/EA=0.667/0.667 | **PASS** |
| H3D-5 | DME 不挤掉 M（0/12）且 36/36 腿 ok | 0/12 挤掉；36/36 ok | **PASS** |

## 1. Repo A：显式 DME 第一壳层的 S_Li 变化

| 分子 | S_Li 隐式 (eV) | S_LiR 显式 (eV) | Δ | 状态 | n(+)/n(2+) |
|---|---:|---:|---:|---|---|
| DEC | 8.448 | NA | NA | MISSING_STATE | 0/3 |
| DME | 7.621 | 7.407 | -0.214 | COMPUTED | 1/4 |
| DOL | 7.407 | 7.585 | 0.178 | COMPUTED | 3/2 |
| SL | 8.251 | 7.543 | -0.708 | COMPUTED | 3/2 |

| 对 | D_S_Li 隐式 | D_S_LiR 显式 | 符号翻转 | |D_S_LiR| (eV) | 稳健翻转 |
|---|---:|---:|---|---:|---|
| DME|DOL | 0.214 | -0.178 | 是 | 0.178 | 是 |
| DME|SL | -0.630 | -0.136 | 否 | 0.136 | 否 |
| DOL|SL | -0.844 | 0.042 | 是 | 0.042 | 否 |

## 2. Repo B：C1→C2 第二显式溶剂（GFN2/ALPB）

| 介质 | n | median|ΔIP| | median|ΔEA| | ρ_IP | ρ_EA | Top10 J(IP/EA) |
|---|---:|---:|---:|---:|---:|---|
| gas | 203 | 1.369 | 0.893 | 0.963 | 0.913 | 0.667/0.667 |
| thf | 207 | 0.507 | 0.623 | 0.972 | 0.925 | 0.818/0.429 |
| benzaldehyde | 203 | 0.545 | 0.627 | 0.976 | 0.929 | 1.000/0.667 |
| water | 208 | 0.341 | 0.466 | 0.977 | 0.924 | 0.818/0.818 |

## 3. 配位竞争（GFN2 step0，12 分子×3 腿）

- `dme_displaces_M=yes`：0/12；`xtb_status=ok`：36/36；verdict 计数：{'M_BOUND_R_BOUND': 36}。
- 这支持“在本 step0 的 12 个分子中，DME 不把 M 挤掉”；仅为 GFN2 筛，不是 DFT/液相结论。

## 4. 诚实结论

1. Repo A 的显式 DME 第一壳层使 S_Li 变化 0.18–0.71 eV（H3D-1），且 DME|DOL 出现稳健翻转（0.178 eV）；DOL|SL 虽然符号翻转但幅度 0.042 eV 低于 0.05 eV 地板，按 WP6 仍是 UNSOLVED（H3D-2）。
2. Repo B 的第二显式溶剂（C2）在 GFN2 层显著改变垂直 IP/EA 与排序（H3D-3/4 PASS）；这说明“第一/第二配位壳层”不是小修正。
3. 但显式 C2 的 `S_LiR` 与隐式 `S_Li` 组成不同（多一个 DME），差值不是“纯连续介质 vs 显式”的溶剂化自由能；且 C2 无 method audit，只有 PROVISIONAL。
4. 不预测液相介电常数或宏观物性；不启动新计算；历史负结果不变。

