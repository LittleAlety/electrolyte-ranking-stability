# t40 验收清单（逐条对照任务要求）

> 每一条都给出**可复核的证据位置**，不写"已完成"三个字了事。

| # | t40 要求 | 状态 | 证据（可复核） |
|---|---|---|---|
| 1 | **DME 是否出现 `Li(DME)₂ + 游离 M`** | ✅ **不会** | `dme_displacement_screen.csv`：36 腿全部 `M_BOUND_R_BOUND`；`step0_summary.json.answers.dme_displaces_M = false`、`li_dme2_plus_free_M_observed = 0` |
| 2 | **12 分子单/双齿 motif 清单** | ✅ | `motif_screen_summary.csv`（12 行：配位数/齿型/给体/给体类别）+ `motif_list_12molecules.csv`（1:1 明细，取自**冻结生产几何**） |
| 3 | **若 DME 被挤出，Tier 1 替代设计** | ✅ 不需要启用；预案已写 | `step0_report.md` §0③；`step0_summary.json.tier1_alternative_design_if_ever_needed` |
| 4 | 输出目录 `…/step0_xtb_motif_screen/` | ✅ | 本目录 |
| 5 | **每分子 2–3 个起始构象（A-start + B-start）** | ✅ 每分子 **3** 个：`A0`、`A1`、`B` | `dme_displacement_screen.csv` 的 `leg` 列：A0=12、A1=12、B=12 |
| 6 | 局部极小点筛选结果 | ✅ | 按 **A/B 能量差**判定（≤0.10 eV 记同一极小），逐腿能量在 `dme_displacement_screen.csv` |
| 7 | motif 分类（单齿/双齿/挤出）与几何文件 | ✅ | 分类见两张 CSV；几何见 [`../wp6_step0_structures/`](../wp6_step0_structures/)（36 个收敛 xyz）+ `structures_sha256.csv`（逐文件 sha256+字节） |
| 8 | **成本 ≤ 0.2 core-h** | ✅ **≈0.0174 core-h**（62.6 s × 1 线程），用掉预算 **8.7%** | `RUN_LOG_t40.md` |
| 9 | **xTB 收敛 36/36 legs** | ✅ | `dme_displacement_screen.csv` 的 `xtb_status` 列：`ok` × **36**，无一条异常终止 |
| 10 | motif 分类一致性 | ✅ | 12 个分子的 1:1 齿型与 DME 筛判定在两张 CSV 中一致；36 腿判定全为 `M_BOUND_R_BOUND`，与 `step0_summary.json` 的逐分子 verdict 表一致 |
| 11 | **DME 挤出判定明确** | ✅ | 判定链：A 起点 M 保持结合 → B 起点（Li 先占 DME、M 推远 3.6–6.0 Å）M 自己走回 → 且「游离态更低」的分子数 = **0** |

## 12 分子逐条结论（PC / TMP 两条也不是挤出）

| 分子 | DME 筛判定 | 说明 |
|---|---|---|
| DMC / EMC / DEC / EC / DME / DOL / GBL / SL / DMSO / AN | `SINGLE_MINIMUM_M_BOUND` | 单一极小，M 始终结合 |
| PC | `M_REBINDS_BUT_HIGHER` | M 回来了但落点高 0.28 eV（较差构象，非更低位点） |
| TMP | `M_REBINDS_LOWER_CONFORMER` | M 回来且落点低 0.15 eV（A 起点非最优构象），两者都是 M 结合态 |

**「游离态是更低极小」= 0 个分子。** 因此 `Li(DME)₂ + 游离 M` 在本次筛的起点覆盖下不成立。

## 三条必须带着的限定

1. **局部极小筛**，不是全局/构象搜索（每分子 A 两起点 + B 一起点，质子迁移则换起点重试 ≤3 变体）。
   「DME 不挤掉 M」= 从这些合理起点都没掉且游离态更高，**不等于**任何构象都不可能。
2. 首轮曾有 2 条腿（DOL(B)、AN(B)）出现**质子迁移伪像**，一度被误读成「AN 会被挤掉 +0.56 eV」，**该结论已作废**；
   修法是检出 O–H/N–H 即换更远/反向起点重试，重试后归零。
3. 本筛**不改变任何 C2 口径**：`S_LiR` 无 method 轴，C2 结论仍只能 provisional，不得进可认证翻转计数。

## 与 t33 / t11 的关系（避免重复劳动）

- t11 Step 0 首次完成（commit `b14cc61`，2026-11-26）；
- t33 按要求路径呈现（`e63893c`，后补验收命名 `ff435a1`）；
- **t40 是第三次分派**，交付目录与 t33 相同。本次只新增 `RUN_LOG_t40.md` 与本清单，
  **未重造实验、未改数值**；36 腿产物经 `--check` 逐字节一致，说明同一份确定性结果。
