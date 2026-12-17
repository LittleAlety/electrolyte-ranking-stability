# CROSS_REPO_EXPORT — Repo A → Repo B 标准化物理信息交接（2026-12-17）

- 生成：`scripts/production/analysis/build_open_research_wp_a1.py`（数据）＋
  `outputs/physics_completion/open_research/wp_a1_20261217/cross_repo_export.csv`（导出表）
- 版本：`wp_a1_20261217/v1`
- 接收仓库：`LittleAlety/electrolyte-solvent-dielectric-ml`（Repo B）

## 1. 交付内容（23 个中性溶剂 × 23 列）

| 列 | 含义 | 单位/口径 |
|---|---|---|
| `molecule`, `family`, `cohort` | 身份 | 12 main + 11 extension |
| `smiles`, `inchikey` | 标准结构 | 与 `dielectric_v04` 的 InChIKey 对齐 |
| `charge_neutral`, `multiplicity_neutral` | 中性态 | 0 / 1 |
| `method`, `protocol_version` | 计算协议 | wB97X-D4/def2-TZVPD SMD(acetonitrile) AnFreq qRRHO (298.15 K), v1.3 |
| `dipole_debye_xtb`, `polarizability_bohr3_xtb` | 偶极/极化率（**xTB 层**） | D / bohr³；**不是** DFT 偶极 |
| `S_f_ev`, `S_Li_ev`, `D_coord_ev` | 氧化/配位响应 | eV；`S_f_kind` 标明 ensemble / single_conformer |
| `S_f_kind` | 层级 | `ensemble`（主集 12）或 `single_conformer`（扩展 11） |
| `dG_attach_neutral_ev`, `dG_attach_cation_ev` | Li⁺ 附着自由能差 | eV；**含 Li⁺ 电子能**，只在差中抵消（`D_coord`） |
| `Li_min_donor_plus_ang`, `Li_n_donors_plus`, `Li_closest_donor_plus` | 配位几何（[LiM]⁺） | Å / 计数（2.6 Å 内）/ 元素 |
| 同上 `2plus` | 配位几何（[LiM]²⁺） | 同上 |
| `ensemble_labeled`, `method_band_ev`, `D_ens_ev` | 质量标志/误差锚 | 见 `response_catalog.json` |
| `usage_boundary` | 适用边界（逐行） | 见 §3 |

## 2. 单位与换算

- 能量：Eh → eV 用 27.211386245988；Eh → kJ/mol 用 2625.4996394799。
- 偶极：xTB 输出 Debye；极化率：bohr³（1 bohr³ = 0.1481847 Å³）。
- 频率：cm⁻¹；温度 298.15 K；压力 1 atm（qRRHO 标准态）。

## 3. 禁止使用的场景（逐行写入 `usage_boundary`）

1. **不得**把 `S_f`/`S_Li`/`D_coord` 当作液相溶剂化自由能——它们是 SMD 连续介质里的
   **孤立分子**氧化/配位自由能差。
2. **不得**把 `S_f` 当作电解液的电化学窗口——没有盐、阴离子、电极界面、动力学。
3. **不得**把 `dG_attach_*` 当作配体结合能（含 Li⁺ 电子能，绝对值不可比；差才是 D_coord）。
4. **不得**把 `dipole_debye_xtb` 当 DFT 偶极（是 GFN2-xTB）。
5. 扩展 11 无系综/无 Li 电荷/无方法带 → **不得**把其 `S_f_kind=single_conformer`
   当作与主集同层级。
6. `D_ens_ev` 对扩展 11 为 0 是构造上的（无系综），不是“实测为 0”。

## 4. 版本与哈希

- 数据文件：`outputs/physics_completion/open_research/wp_a1_20261217/{unified_physical_response.csv, response_catalog.json, error_propagation.json, build_manifest.json, cross_repo_export.csv}`
- 生成器：`scripts/production/analysis/build_open_research_wp_a1.py`
- 交接方式：Repo B 按 `inchikey` 对齐其 `dielectric_v04.csv` / `innov2_expanded_g_eff.csv`；
  建议只取 `S_f`/`D_coord` 作为**氧化/配位**侧信息，与 Repo B 的介电/混合模型分开评估。
