# CONFORMATIONAL_DECOMPOSITION_REPORT — OPEN RESEARCH 2.1 (WP4)

- 日期：2026-12-17
- 数据：Repo A 严格系综产物（12 分子 × 4 态 = 48 状态）；零新计算。
- 定义（kcal/mol；换算 eV）：
  - `C_reference = G_min − G_primary`
  - `C_statistical = G_ensemble − G_min`
  - `C_total = C_ensemble − G_primary = C_reference + C_statistical`
  - 历史 `D_ens = D_primary − D_ensemble = −C_total_D`
- 输出：`outputs/physics_completion/open_research_2_1/wp4_20261217/`

## 1. 验证

- `D_coord_primary` 与历史 `D_coord_single` 最大残差 **4.67e-7 eV**。
- `D_coord_ensemble` 与历史 `D_coord` 最大残差 **4.77e-7 eV**。
- `−C_total_D` 与历史 `D_ens` 最大残差 **4.67e-7 eV**。

## 2. 核心结果

| 指标 | 结果 |
|---|---:|
| 参考构象选择主导（|C_ref_D|>|C_stat_D|） | **7/12** |
| 真实统计主导（|C_stat_D|>|C_ref_D|） | **5/12** |
| 历史 |D_ens| 大于 |C_stat_D| | **8/12**（最大差 0.232 eV） |
| 状态级 n_eff 中位 | 1.000（范围 1.00–2.20） |
| 状态级 |C_statistical|<0.01 eV | 31/48 |
| 最大 |C_ref_D| | 0.253 eV（TMP） |
| 最大 |C_stat_D| | 0.0275 eV |
| Top-6 Jaccard primary vs ensemble | 0.714 |
| primary→ensemble 翻转 | 8/66 |
| min→ensemble 翻转 | 3/66（Top-6 不变） |

- 历史 `D_ens` 不能全部解释为“真实统计系综”：在 8/12 分子上其幅度大于真实统计贡献；
  在 TMP/DME/SL 等上参考构象选择是主因。
- 以 G_min 为参考后，真实统计只造成 3/66 翻转，Top-6 不变；历史 8/66 主要来自参考选择。

## 3. TMP 专项

| TMP 状态 | n_eff | G_primary (kcal) | G_min | G_ensemble | C_ref | C_stat | C_total |
|---|---:|---:|---:|---:|---:|---:|---:|
| M | 1.86 | -478369.614 | -478369.945 | -478370.213 | -0.331 | -0.268 | -0.599 |
| M_plus | 1.00 | -478186.998 | -478186.998 | -478186.998 | 0.00005 | -0.00013 | -0.00008 |
| LiM_plus | 2.00 | -483045.245 | -483052.901 | -483053.308 | **-7.656** | **-0.407** | **-8.063** |
| LiM_2plus | 2.15 | -482854.578 | -482856.070 | -482856.456 | -1.492 | -0.386 | -1.878 |

- TMP `D_primary=0.349`、`D_min=0.602`、`D_ensemble=0.591 eV`。
- `C_ref_D=+0.253`、`C_stat_D=-0.0107`、`C_total_D=+0.242 eV`；
  历史 `D_ens=-0.242 eV` 几乎完全来自参考构象选择；真实统计小且方向相反。
- TMP LiM+ `G_primary−G_min=7.656 kcal`，`G_min−G_ensemble=0.407 kcal`。

## 4. 构象搜索完整性

- `coverage_status`：`not_reviewed` 34/48、`resolved_by_review` 14/48；
  `pool_limited=true` 23/48。
- primary 是最低自由能构象：25/48；最低电子能=最低自由能：40/48（8 个不同）。
- 因此 `C_statistical` 是“已注册构象池内”的统计贡献，不是完整构象空间；
  TMP 4 态覆盖相对好（3 个 resolved_by_review），但整体仍受 pool_limited 限制。
- 适用域：当前冻结轨迹与构象搜索协议；不能外推为“真实系综统计总是很小”。

## 5. 对历史结论的修正与保留

- **修正**：历史 `D_ens` 的物理解释应拆成参考构象选择与真实统计；TMP/SL 的“系综修正”
  主要是 primary 不是最低构象的选择效应，不是真实统计系综。
- **保留**：原始数值、历史文件与 D_ens 数值未被改写；WP3C 的 66 对与 Top-6 结果保留。
- **未解决**：完整构象搜索/覆盖不足；n=12；不能预测哪些新分子会被参考选择主导
  （已作为 WP8 冻结预测 P4.1/P4.2）。

## 6. 下一步

- 独立严格系综样本 + 完整构象搜索，检验 P4.1/P4.2。
- 在 Repo B / ML 标签中区分 primary/min/ensemble，避免把参考选择误差当物理系综效应。
