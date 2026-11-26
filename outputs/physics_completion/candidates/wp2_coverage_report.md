# WP2 cheap-pool 化学空间覆盖分析

> 本文件由 `scripts/build_wp2_pool.py` 确定性生成，请勿手改。

## 1. 规模与分层

| 层级 | 分子数 | 来源 |
|---|---|---|
| 第一层：已冻结 seed core | 18 | `data/metadata/core_set.csv` |
| 已冻结 broad pool | 40 | `data/metadata/broad_pool.csv` |
| **第三层：WP2 cheap pool 合计** | **310** | 本脚本 |
| 其中新增候选 | 252 | 显式 187 + 同系物 65 |

去重与拒收：声明候选 277 条，按 InChIKey 与已注册 58 个分子及彼此去重，剔除重复 25 条、拒收 0 条，接受 252 条。

## 2. family 覆盖

| family | pool n | 占比 | core18 n | 新增 n | fluorinated | unsaturated | cyclic |
|---|---|---|---|---|---|---|---|
| cyclic_carbonate | 28 | 9.0% | 4 | 19 | 6 | 4 | 28 |
| ester | 69 | 22.3% | 3 | 62 | 8 | 8 | 6 |
| ether | 60 | 19.4% | 3 | 46 | 11 | 5 | 19 |
| linear_carbonate | 38 | 12.3% | 3 | 32 | 8 | 6 | 0 |
| nitrile | 35 | 11.3% | 2 | 28 | 2 | 2 | 2 |
| phosphate | 15 | 4.8% | 1 | 11 | 1 | 0 | 0 |
| siloxane | 10 | 3.2% | 0 | 8 | 0 | 1 | 0 |
| sulfite | 10 | 3.2% | 0 | 9 | 0 | 0 | 6 |
| sulfone | 21 | 6.8% | 1 | 17 | 0 | 5 | 6 |
| sulfoxide | 17 | 5.5% | 1 | 14 | 0 | 1 | 4 |
| sultone | 7 | 2.3% | 0 | 6 | 0 | 1 | 7 |

## 3. 配位能力轴（donor_count）

| donor_count bin | pool n | core18 n |
|---|---|---|
| 1 | 75 | 2 |
| 2 | 103 | 7 |
| 3 | 90 | 7 |
| 4+ | 42 | 2 |

## 4. 柔性轴（flexibility_class）

| class | rotatable_bonds | pool n | core18 n |
|---|---|---|---|
| rigid | 0 | 84 | 11 |
| semi_flexible | 1-2 | 106 | 4 |
| flexible | 3-4 | 62 | 2 |
| very_flexible | 5+ | 58 | 1 |

## 5. 三轴联合覆盖（family × donor_count × flexibility）

联合单元（cell）总数：pool 62 个，core18 13 个。

- pool 相对 core18 **新增覆盖**的 cell 数：**49**
- pool **未覆盖**而 core18 已有的 cell 数：0

新增覆盖的 cell（family / donor_bin / flexibility）：

| family | donor_bin | flexibility | pool 中有几个 |
|---|---|---|---|
| cyclic_carbonate | 3 | flexible | 1 |
| cyclic_carbonate | 3 | semi_flexible | 6 |
| cyclic_carbonate | 4+ | rigid | 1 |
| cyclic_carbonate | 4+ | semi_flexible | 3 |
| ester | 2 | flexible | 11 |
| ester | 2 | very_flexible | 7 |
| ester | 3 | flexible | 4 |
| ester | 3 | semi_flexible | 3 |
| ester | 4+ | flexible | 5 |
| ester | 4+ | rigid | 1 |
| ester | 4+ | semi_flexible | 2 |
| ester | 4+ | very_flexible | 4 |
| ether | 1 | flexible | 7 |
| ether | 1 | rigid | 10 |
| ether | 1 | semi_flexible | 12 |
| ether | 1 | very_flexible | 6 |
| ether | 2 | semi_flexible | 2 |
| ether | 2 | very_flexible | 3 |
| ether | 3 | very_flexible | 1 |
| ether | 4+ | rigid | 3 |
| linear_carbonate | 3 | flexible | 9 |
| linear_carbonate | 3 | very_flexible | 6 |
| nitrile | 1 | flexible | 2 |
| nitrile | 1 | semi_flexible | 5 |
| nitrile | 1 | very_flexible | 1 |
| nitrile | 2 | flexible | 3 |
| nitrile | 2 | rigid | 1 |
| nitrile | 2 | very_flexible | 2 |
| nitrile | 3 | flexible | 1 |
| nitrile | 3 | very_flexible | 1 |
| phosphate | 4+ | very_flexible | 13 |
| siloxane | 1 | flexible | 2 |
| siloxane | 1 | semi_flexible | 2 |
| siloxane | 2 | flexible | 1 |
| siloxane | 2 | semi_flexible | 1 |
| siloxane | 3 | very_flexible | 1 |
| siloxane | 4+ | flexible | 1 |
| siloxane | 4+ | very_flexible | 2 |
| sulfite | 3 | flexible | 1 |
| sulfite | 3 | rigid | 5 |
| sulfite | 3 | semi_flexible | 2 |
| sulfite | 3 | very_flexible | 2 |
| sulfone | 2 | flexible | 4 |
| sulfone | 2 | semi_flexible | 8 |
| sulfone | 2 | very_flexible | 2 |
| sulfoxide | 1 | flexible | 3 |
| sulfoxide | 1 | semi_flexible | 7 |
| sulfoxide | 1 | very_flexible | 2 |
| sultone | 3 | rigid | 7 |

## 6. 结构冗余度量（到最近 pool 成员的 Tanimoto 距离）

新增候选 252 个；到最近 pool 成员距离：min=0.097，median=0.409，max=0.760。

距离 < 0.10（近重复预警）的新增候选：2 个。

| mol_id | name | nearest_pool_id | distance |
|---|---|---|---|
| P180 | AzN | P186 | 0.0968 |
| P186 | SuN | P180 | 0.0968 |

## 7. 与已冻结 18 分子集的关系（结构距离）

新增候选到 core18 的最小距离：min=0.173，median=0.703，max=0.957。

到 core18 距离 > 0.70（化学空间显著外推）的新增候选：128 个，它们是最能检验 cheap proxy 外推能力的点。

| mol_id | name | family | nearest_core_id | distance |
|---|---|---|---|---|
| P103 | DVE | ether | C12 | 0.957 |
| P201 | PhTMDS | siloxane | C17 | 0.942 |
| P221 | DVS | sulfone | C14 | 0.941 |
| P220 | DPhSO2 | sulfone | C07 | 0.929 |
| P236 | DPhSO | sulfoxide | C07 | 0.926 |
| P108 | HFE7000 | ether | C12 | 0.917 |
| P194 | TPhP | phosphate | C17 | 0.914 |
| P110 | HFPM | ether | C12 | 0.912 |
| P200 | DVTMDS | siloxane | C17 | 0.907 |
| P097 | DAlE | ether | C08 | 0.906 |
| P228 | MPhSO2 | sulfone | C07 | 0.900 |
| P109 | HFE7200 | ether | C11 | 0.896 |
| P112 | TFEME | ether | C12 | 0.889 |
| P176 | PhN | nitrile | C16 | 0.885 |
| P222 | DiPS | sulfone | C15 | 0.885 |
| P175 | PhCH2CN | nitrile | C18 | 0.865 |
| P208 | DMESite44 | sulfite | C15 | 0.864 |
| P111 | MFE | ether | C12 | 0.857 |
| P225 | EVS | sulfone | C11 | 0.857 |
| P232 | DPeS | sulfone | C10 | 0.853 |
| P164 | 2MePhN | nitrile | C16 | 0.852 |
| P166 | 4MePhN | nitrile | C16 | 0.852 |
| P070 | HxF | ester | C03 | 0.850 |
| P234 | 3MeTHTO | sulfoxide | C05 | 0.849 |
| P246 | DPeSO | sulfoxide | C10 | 0.849 |

## 8. 第二层 core 集（72 个）选择依据

### 8.1 分层构成

| tier | n | 入选依据 |
|---|---|---|
| Tier1 | 18 | 第一层 18 个 seed core 全部保留，保证与已发布 P0 结果及历史审计链逐分子可比 |
| Tier2 | 5 | `physics_completion_v1_extension` 已冻结待算分子（B09/B24/B37/B38/B39），不进 core 会使已冻结的扩展定义失效 |
| Tier3 | 45 | 贪心填补 (family × donor_bin × flexibility) 联合单元，优先覆盖 core18 尚缺的 cell，同增益时取成本低且离 core18 远的点 |
| Tier4 | 4 | 家族均衡与结构多样性补足（优先当前家族计数少、到 core18 距离大的点） |

### 8.2 与已有 18 / 12 分子集的关系

| 集合 | n | 与 core 的关系 |
|---|---|---|
| physics_completion_v1 主集 | 12 | 全部包含在 core 中（Tier1），P0 数字直接复用账本 |
| 第一层 seed core | 18 | 全部包含在 core 中（Tier1） |
| physics_completion extension | 5 | 其中 5 个新增（B09/B24/B37/B38/B39）以 Tier2 进入 core；另 6 个本就在 18 seed 内 |
| 本 core 集 | 72 | 18 seed + 5 冻结扩展 + 49 新增 |

主集 12 个之外的 6 个 seed（C06、C07、C10、C11、C12、C18）本就在 18 个之内，因此 core 与已发布结果的交集是完整的前 18 个分子，不存在口径漂移。

### 8.3 覆盖度

- 联合单元（family × donor_bin × flexibility）cell 数：pool **62**，core 集覆盖 **62**（core18 仅 13）。
- core 覆盖的家族数：**11 / 11**。
- core 家族分布：cyclic_carbonate 8，ester 11，ether 11，linear_carbonate 5，nitrile 10，phosphate 4，siloxane 7，sulfite 4，sulfone 4，sulfoxide 5，sultone 3。

### 8.4 成本约束

成本代理 `cost_proxy = n_heavy + 2 × rotatable_bonds`（重原子数主导 SCF/几何成本，可旋转键放大构象搜索）。

| 集合 | n | 成本代理中位数 | 总量 |
|---|---|---|---|
| 第一层 18 seed | 18 | 7 | 164 |
| **本 core 集** | 72 | 12 | **1009** |
| 全 cheap pool | 310 | 12 | 4499 |

core 集把配对计算量控制在 pool 的 22%（成本代理口径），同时拿到 62/62 的联合单元覆盖。

### 8.5 预算紧张时的确定性降级

`wp2_core_selection.csv` 的 `priority_rank` 就是优先级顺序，直接截断即可得到一个仍然合法的 core 集：

| 预算档 | 取法 | n | 家族覆盖 | 联合单元 cell |
|---|---|---|---|---|
| 满额 | priority_rank ≤ 72 | 72 | 11/11 | 62 |
| 紧张 | priority_rank ≤ 60 | 60 | 11/11 | 54 |
| 最低（仍保全家族） | Tier1 + Tier2 | 23 | 11/11 | 17 |

`included_in_core60` 列直接标出了 60 档成员，共 60 个。不能只保留 Tier1（18 个）：那样会丢掉 sulfite / sultone / siloxane 三个家族，家族覆盖降到 8/11——这也是把 5 个已冻结扩展分子放进 Tier2 的原因。该分层与 v2.1 突发预案“新分子计算成本超预算时先保证 60 个 core”一致。

## 9. 已知局限

- 不含阴离子/盐（LiPF6、LiFSI 等）；对象是候选小分子/共溶剂/添加剂（v2 §2.1）。
- `structural_distance` 是 2D 指纹量，不含构象依赖的极性/极化率；后者由 xTB P0 层产出。
- `chelating` 由几何图规则（非孪位、3-8 键）导出；与冻结 58 个分子的一致性见 manifest。
- `structural_distance_to_core` 对 18 个 core 分子本身恒为 0（到自身），它衡量的是**新增候选**离已有 benchmark 多远，不要跨这两类混用。
- `smiles` 列保留作者手写串（与冻结 CSV 的字节约定一致），`canonical_smiles` 是 RDKit 规范化结果；两者只差书写形式，InChIKey 相同。
- `formal_charge` 全为 0：候选池只含中性母分子，阴离子/盐按 v2 §2.1 不在范围内。
- ether 家族占比偏高是刻意的（甘醇醚配位数序列 + 氟化醚弱给体轴），做 family 级统计时必须显式加权说明，不得按分子数直接加权。

## 10. 勘误：数值口径修正

t7 报告早期引用的下列数值取自**历史中间态构建**，**已作废**，不应再被引用。右列由当前产物直接计算，可用一条命令复算：

```bash
python scripts/build_wp2_pool.py --stats
```

| 项目 | 曾引用（作废，附来源） | 现行（可复算） |
|---|---|---|
| `structural_distance_to_pool` min（新增层） | 0.083 — 320 分子版本（裁 C7–C10 链之前，计数指纹） | **0.0968** |
| `structural_distance_to_pool` median（新增层） | 0.398 — 同上 320 分子版本 | **0.4088** |
| pool 的 donor_count 分布 1/2/3/4+ | 77/111/90/42 — 320 分子版本（四项合计 320） | **75/103/90/42**（合计 310） |
| pool 的柔性分布 rigid/半/柔/极柔 | 84/106/62/68 — 320 分子版本（四项合计 320） | **84/106/62/58**（合计 310） |
| 到 core18 距离 >0.70 的新增候选 | 95 — 320 分子版本**且用位向量指纹**（该版本 min=0.000，是位向量对链长不敏感造成的假重复） | **128** |

作废原因：① 320 分子版本包含后被裁掉的 C7–C10 长链同系物，池规模与所有分布随之变化；② 早期用 Morgan **位向量** 指纹，对链长不敏感、会把不同的同系物算成距离 0，已改为**计数型**指纹。现行口径见第 6、7 节。

纪律：本文件与任何汇报中引用的数值，必须能由 `--stats` 或本文件的生成过程复算；无法复现的数字不得引用。

**口径分工**（免得后人拿 4 位去对 3 位报「不一致」）：`--stats` 是**唯一复算入口**，打印未取整的合值（如 0.0968 / 0.4088）；本文件是**渲染值**，按 3 位小数呈现（0.097 / 0.409）。两者是同一口径的两种精度，不是两个数——要判定一致性，以 `--stats` 的输出为准，或把本文件的渲染值四舍五入后比对。
