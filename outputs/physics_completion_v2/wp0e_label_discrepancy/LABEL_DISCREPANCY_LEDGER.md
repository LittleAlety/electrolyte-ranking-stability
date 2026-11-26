# WP0-E 冻结标签与文档化规则冲突——裁决策

> 本文件由 `scripts/build_wp0e_label_discrepancy.py` 确定性生成，请勿手改。

## 1. 权威与范围

- **权威**：`config/scientific_definitions.yaml`（`chelating` 第 358 行、`flexible` 第 359 行、`rotatable_bonds` 第 385 行）。
- **赋值记录**：`data/metadata/{core_set,broad_pool}.csv` 的 58 行冻结标签。
- **本文件不改冻结文件**。修订另存版本文件；冻结输入的前后 sha256 见 §5。

## 2. 年代判定（git 证据）

| 事实 | 证据 |
|---|---|
| 仓库根提交 | `e90be88fe648` |
| `core_set.csv` 的提交 | `e90be88fe648` |
| `broad_pool.csv` 的提交 | `e90be88fe648` |
| 规则文本在根提交中已存在 | flexible=`True`，chelating=`True` |
| 冻结 CSV 自根提交未变 | core=`True`，broad=`True` |

**结论：规则与冻结赋值出自同一个提交**，所以「规则早于冻结 ⇒ 赋值错误 / 规则晚于冻结 ⇒ 不追溯」这两个分支在这里退化，不能靠提交先后判定。改用**赋值记录自身的内部一致性**定案：

同一个提交引入的 **58 行冻结数据**里，`rotatable_bonds >= 4` 的分子共 **8** 个（跨 core 与 broad 两个文件），其中 **5 个带 `flexible`**（C10 TEGDME rot=12、B10 G2 rot=6、B11 G3 rot=9、B31 TBP rot=12、B40 OMTS rot=4），**3 个不带**（B16 DEE2 rot=5、B30 TEP rot=6、B32 TFP rot=6）。同一批赋值对同一条阈值规则执行了 5 次、漏了 3 次，说明作者**手里有规则却没执行**——这是赋值错误，不是另一套约定，也不是事后改规则。故走**版本化修订**分支。

## 3. 逐条裁决

| mol_id | 分子 | 字段 | 问题 | 冻结值 | 按文档化规则应取 | 裁决 | 修订 |
|---|---|---|---|---|---|---|---|
| B16 | DEE2 | functionalization_tags | rotatable_bonds=5 >= 4 but tag 'flexible' absent | `linear|chelating` | `linear|chelating|flexible` | **REVISE_ASSIGNMENT_ERROR** | versioned revision (frozen file untouched) |
| B30 | TEP | functionalization_tags | rotatable_bonds=6 >= 4 but tag 'flexible' absent | `linear|phosphorus_containing` | `linear|flexible|phosphorus_containing` | **REVISE_ASSIGNMENT_ERROR** | versioned revision (frozen file untouched) |
| B32 | TFP | functionalization_tags | rotatable_bonds=6 >= 4 but tag 'flexible' absent | `linear|fluorinated|phosphorus_containing` | `linear|flexible|fluorinated|phosphorus_containing` | **REVISE_ASSIGNMENT_ERROR** | versioned revision (frozen file untouched) |
| B28 | MPN | functionalization_tags | graph O...N distance 4 bonds would imply 'chelating'; frozen only 'mixed_donor' | `linear|mixed_donor` | `linear|mixed_donor` | **RETAINED_GEOMETRY_REFUTES** | none |

## 4. B28 的几何证据（chelating 不得只看图距离）

| 来源 | 构象 | n | O…N 距离 (Å) | 咬合角 @ d(Li–X)=1.9 Å | @ 2.0 Å | @ 2.1 Å |
|---|---|---|---|---|---|---|
| p0_xtb_opt_single_conformer | outputs/_week3_scratch/B28/xtbopt.xyz | 1 | 4.728 | 不可闭合 | 不可闭合 | 不可闭合 |
| etkdg_mmff_ensemble | rdkit ETKDGv3 seed=12648430 + MMFF, n=50 | 50 | 3.884 | 不可闭合 | 152.4° | 135.3° |

几何约束：若两个 Li–X 键都是 `r`，则 O…N 距离 `d` 强制咬合角 `θ = 2·arcsin(d/(2r))`；`d ≥ 2r` 时三角形无法闭合。

- `d(Li–O)=d(Li–N)=2.0 Å` 时，想要一个**正常的 6 元螯合环**（咬合角约 80–100°）需要 O…N ≈ **2.8–3.1 Å**。
- 实测最紧凑构象 O…N = **3.884 Å**（50 个 ETKDG+MMFF 构象的最小值），对应咬合角 **152.3°**；P0 用的 xTB 构象更是 4.728 Å。
- 即便把容忍度放宽到 130°，也仍不够。**几何不支持双齿配位**，因此按规则 3 不翻转 `chelating`；图距离 4 键只能算 candidate，不能定标签。

成环规模：Li–O–C–C–C–N 为 **6 元环**（图上的 O…N 间距确实是 4 键），问题不在成环可能，而在**几何上够不着**。

## 5. 版本化修订（冻结文件未改）

| 文件 | sha256（本次运行前后一致） |
|---|---|
| `data/metadata/core_set.csv` | `630b0ee8c09dc4141124e335181572bf27a63f297a8df95f9c774683a10cf91b` |
| `data/metadata/broad_pool.csv` | `a6ca215e8e217e24c036a4c3571c8096e949b9f46e51571749c7581b9584e346` |

修订内容写入 **`frozen_label_revision_v1.csv`**（独立版本文件），冻结 CSV 保持原字节；旧字节另存 `frozen_byte_snapshot/`。

| mol_id | old | new | 依据 | 生效范围 |
|---|---|---|---|---|
| B16 | `linear|chelating` | `linear|chelating|flexible` | rotatable_bonds=5 >= 4 (documented flexible rule) | broad_pool row B16 only; core_set unaffected |
| B30 | `linear|phosphorus_containing` | `linear|flexible|phosphorus_containing` | rotatable_bonds=6 >= 4 (documented flexible rule) | broad_pool row B30 only; core_set unaffected |
| B32 | `linear|fluorinated|phosphorus_containing` | `linear|flexible|fluorinated|phosphorus_containing` | rotatable_bonds=6 >= 4 (documented flexible rule) | broad_pool row B32 only; core_set unaffected |

## 6. 对分层与覆盖统计的影响

| 指标 | 修订前 | 修订后 | 差 |
|---|---|---|---|
| n_rows | 58 | 58 | 0 |
| n_tag_flexible | 5 | 8 | 3 |
| n_tag_chelating | 10 | 10 | 0 |
| n_families | 11 | 11 | 0 |
| n_cells | 30 | 30 | 0 |
| role_counts | {"additive": 17, "co-solvent": 35, "solvent": 6} | {"additive": 17, "co-solvent": 35, "solvent": 6} | 0 |

**分层（core / broad）不受影响**：4 个分子全部在 broad pool，`family`、`role`、`donor_atoms`、`rotatable_bonds` 一个都没变，修订只动 `functionalization_tags` 一个字段。

**覆盖统计不受影响**：`flexible` / `chelating` 两个标签**不参与**任何轴——家族覆盖用 `family`，配位能力用 `donor_count`，柔性用 `rotatable_bonds` 派生的 `flexibility_class`（B16/B30/B32 的 rot 本就是 5/6/6，分类早已是 `very_flexible`）。所以 cell 数（30）与家族数（11）在修订前后完全不变，只有「带 flexible 标签的行数」从 5 变成 8。

## 7. 连带发现：图距离判据只能当候选生成器

B28 的结果对 WP2 有直接含义：WP2 的自动标签推导（`scripts/build_wp2_pool.py` 的 `_has_chelating_pair`）用的正是「非孪位、图距离 3–8 键」这一条纯图规则，**没有几何过滤**。按本文件对 B28 的判定，这类长程给体对被标成 `chelating` 属**候选级**结论，不构成「几何允许」的证据。

影响评估：`chelating` 标签不参与 WP2 的任何覆盖统计与 core 分层（两者用的是 `family` / `donor_count` / `rotatable_bonds`），所以**不影响 t7 的任何数字**；但下游若直接拿 `chelating` 当「能螯合」用，须先做几何核验。已在该处登记为后续项，未在 t15 内改动。

## 8. 未做 / 边界

- 未改 `data/metadata/{core_set,broad_pool}.csv`（规则 5）。
- 未改 `config/scientific_definitions.yaml`：规则文本本身正确且是权威，无需改动。
- B28 未做 Li⁺ 配位优化（那属 WP4 的 C1 计算），因此结论是「**几何不支持**」而不是「已证明不能配位」——后者需要真实 [Li·MPN]⁺ 极小点。
- 修订文件是**待生效记录**，是否把标签写回任何消费方由 Lead 决定；本文件不推送。
