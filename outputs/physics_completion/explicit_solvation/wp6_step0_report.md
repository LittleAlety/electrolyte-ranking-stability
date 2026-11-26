# WP6 Step 0：DME motif 筛（本地 GFN2-xTB，无 HPC）

> 由 `scripts/production/validation/build_wp6_step0_motif_screen.py` 生成。
> 这一步只回答**设计问题**（DME 会不会把 M 挤掉），不产出任何 C2 结论。

## 问题 1：DME 是否把 M 挤掉（`Li(DME)2 + 游离 M`）？

双向括号：A 从**生产 1:1 几何 + DME** 出发（M 已结合），B 从 **Li 已占 DME、
M 放到 3.6 Å 之外**出发（M 未结合）。A 看 M 会不会掉，B 看 M 会不会回来。

| 分子 | 腿数 | A 最优能量 (Eh) | B 能量 (Eh) | ΔE(B−A) eV | ΔE kJ/mol | 判定 |
|---|---|---|---|---|---|---|
| DMC | 3 | -43.474987 | -43.474926 | +0.0017 | +0.2 | **SINGLE_MINIMUM_M_BOUND** |
| EMC | 3 | -46.645299 | -46.645262 | +0.0010 | +0.1 | **SINGLE_MINIMUM_M_BOUND** |
| DEC | 3 | -49.814385 | -49.815557 | -0.0319 | -3.1 | **SINGLE_MINIMUM_M_BOUND** |
| EC | 3 | -42.466047 | -42.465880 | +0.0045 | +0.4 | **SINGLE_MINIMUM_M_BOUND** |
| PC | 3 | -45.639730 | -45.629463 | +0.2794 | +27.0 | **M_REBINDS_BUT_HIGHER** |
| DME | 3 | -43.565949 | -43.566074 | -0.0034 | -0.3 | **SINGLE_MINIMUM_M_BOUND** |
| DOL | 3 | -39.374271 | -39.373670 | +0.0164 | +1.6 | **SINGLE_MINIMUM_M_BOUND** |
| GBL | 3 | -41.552606 | -41.552554 | +0.0014 | +0.1 | **SINGLE_MINIMUM_M_BOUND** |
| SL | 3 | -45.825106 | -45.824542 | +0.0154 | +1.5 | **SINGLE_MINIMUM_M_BOUND** |
| DMSO | 3 | -36.416663 | -36.417272 | -0.0166 | -1.6 | **SINGLE_MINIMUM_M_BOUND** |
| AN | 3 | -30.457707 | -30.458815 | -0.0301 | -2.9 | **SINGLE_MINIMUM_M_BOUND** |
| TMP | 3 | -51.730800 | -51.736298 | -0.1496 | -14.4 | **M_REBINDS_LOWER_CONFORMER** |

**结论**：

- **10/12** 个分子是**单一极小**：B 起点自己走回 M 结合态，能量与 A 一致（|ΔE| ≤ 0.10 eV）。
- **1 个**（PC）M 也回来了，但落点比 A 高 0.1 eV 以上（最高 +0.28 eV）——是 B 起点收敛到的**较差构象**，不是另一个更低位点。
- **1 个**（TMP）M 回来且落点更低（最低 -0.15 eV）——说明 A 的起点不是最优构象，但两者都是 M 结合态。
- **没有任何分子**出现「游离态是更低极小」。

因此按本筛的证据，**DME 不把 M 挤掉**，Tier 1 的「溶质 + 一个 DME」探针设计成立。

### 逐腿细节

B 腿若检测到质子迁移，会换更远/反向的起点重试（最多 3 个变体）；`b_distance_ang` / `b_variant` / `b_attempts` 见 CSV。

| 分子 | 腿 | 判定 | xTB | Li 给体总数 | M 侧 | DME 侧 | 总能量 (Eh) | O–H/N–H | DME 完整 |
|---|---|---|---|---|---|---|---|---|---|
| DMC | A0 | M_BOUND_R_BOUND | ok | 3 | O:1.72 (monodentate) | O:1.84;O:1.87 (bidentate) | -43.474898 | 0 | yes |
| DMC | A1 | M_BOUND_R_BOUND | ok | 3 | O:1.72 (monodentate) | O:1.85;O:1.86 (bidentate) | -43.474987 | 0 | yes |
| DMC | B | M_BOUND_R_BOUND | ok | 3 | O:1.73 (monodentate) | O:1.85;O:1.87 (bidentate) | -43.474926 | 0 | yes |
| EMC | A0 | M_BOUND_R_BOUND | ok | 3 | O:1.73 (monodentate) | O:1.91;O:1.93 (bidentate) | -46.645299 | 0 | yes |
| EMC | A1 | M_BOUND_R_BOUND | ok | 3 | O:1.73 (monodentate) | O:1.91;O:1.93 (bidentate) | -46.645151 | 0 | yes |
| EMC | B | M_BOUND_R_BOUND | ok | 3 | O:1.73 (monodentate) | O:1.91;O:1.93 (bidentate) | -46.645262 | 0 | yes |
| DEC | A0 | M_BOUND_R_BOUND | ok | 3 | O:1.72 (monodentate) | O:1.91;O:1.93 (bidentate) | -49.814346 | 0 | yes |
| DEC | A1 | M_BOUND_R_BOUND | ok | 3 | O:1.72 (monodentate) | O:1.85;O:1.86 (bidentate) | -49.814385 | 0 | yes |
| DEC | B | M_BOUND_R_BOUND | ok | 3 | O:1.72 (monodentate) | O:1.85;O:1.87 (bidentate) | -49.815557 | 0 | yes |
| EC | A0 | M_BOUND_R_BOUND | ok | 3 | O:1.73 (monodentate) | O:1.85;O:1.87 (bidentate) | -42.466047 | 0 | yes |
| EC | A1 | M_BOUND_R_BOUND | ok | 3 | O:1.74 (monodentate) | O:1.91;O:1.93 (bidentate) | -42.465949 | 0 | yes |
| EC | B | M_BOUND_R_BOUND | ok | 3 | O:1.73 (monodentate) | O:1.85;O:1.86 (bidentate) | -42.465880 | 0 | yes |
| PC | A0 | M_BOUND_R_BOUND | ok | 3 | O:1.73 (monodentate) | O:1.85;O:1.86 (bidentate) | -45.639622 | 0 | yes |
| PC | A1 | M_BOUND_R_BOUND | ok | 3 | O:1.73 (monodentate) | O:1.85;O:1.86 (bidentate) | -45.639730 | 0 | yes |
| PC | B | M_BOUND_R_BOUND | ok | 3 | O:1.74 (monodentate) | O:1.84;O:1.94 (bidentate) | -45.629463 | 0 | yes |
| DME | A0 | M_BOUND_R_BOUND | ok | 4 | O:1.86;O:1.87 (bidentate) | O:1.87;O:1.89 (bidentate) | -43.565949 | 0 | yes |
| DME | A1 | M_BOUND_R_BOUND | ok | 4 | O:1.86;O:1.87 (bidentate) | O:1.88;O:1.89 (bidentate) | -43.565895 | 0 | yes |
| DME | B | M_BOUND_R_BOUND | ok | 4 | O:1.86;O:1.86 (bidentate) | O:1.87;O:1.89 (bidentate) | -43.566074 | 0 | yes |
| DOL | A0 | M_BOUND_R_BOUND | ok | 4 | O:2.01;O:2.05 (bidentate) | O:1.84;O:1.85 (bidentate) | -39.373477 | 0 | yes |
| DOL | A1 | M_BOUND_R_BOUND | ok | 4 | O:1.96;O:2.02 (bidentate) | O:1.85;O:1.87 (bidentate) | -39.374271 | 0 | yes |
| DOL | B | M_BOUND_R_BOUND | ok | 4 | O:2.00;O:2.05 (bidentate) | O:1.84;O:1.86 (bidentate) | -39.373670 | 0 | yes |
| GBL | A0 | M_BOUND_R_BOUND | ok | 3 | O:1.76 (monodentate) | O:1.84;O:1.86 (bidentate) | -41.552526 | 0 | yes |
| GBL | A1 | M_BOUND_R_BOUND | ok | 3 | O:1.76 (monodentate) | O:1.84;O:1.86 (bidentate) | -41.552606 | 0 | yes |
| GBL | B | M_BOUND_R_BOUND | ok | 3 | O:1.77 (monodentate) | O:1.84;O:1.86 (bidentate) | -41.552554 | 0 | yes |
| SL | A0 | M_BOUND_R_BOUND | ok | 4 | O:1.87;O:2.08 (bidentate) | O:1.86;O:1.88 (bidentate) | -45.824526 | 0 | yes |
| SL | A1 | M_BOUND_R_BOUND | ok | 4 | O:1.85;O:2.14 (bidentate) | O:1.84;O:1.86 (bidentate) | -45.825106 | 0 | yes |
| SL | B | M_BOUND_R_BOUND | ok | 4 | O:1.87;O:2.09 (bidentate) | O:1.86;O:1.88 (bidentate) | -45.824542 | 0 | yes |
| DMSO | A0 | M_BOUND_R_BOUND | ok | 3 | O:1.70 (monodentate) | O:1.93;O:1.97 (bidentate) | -36.416663 | 0 | yes |
| DMSO | A1 | M_BOUND_R_BOUND | ok | 3 | O:1.70 (monodentate) | O:1.93;O:1.96 (bidentate) | -36.416627 | 0 | yes |
| DMSO | B | M_BOUND_R_BOUND | ok | 3 | O:1.69 (monodentate) | O:1.85;O:1.87 (bidentate) | -36.417272 | 0 | yes |
| AN | A0 | M_BOUND_R_BOUND | ok | 3 | N:1.93 (monodentate) | O:1.84;O:1.85 (bidentate) | -30.457707 | 0 | yes |
| AN | A1 | M_BOUND_R_BOUND | ok | 3 | N:1.92 (monodentate) | O:1.84;O:1.85 (bidentate) | -30.457707 | 0 | yes |
| AN | B | M_BOUND_R_BOUND | ok | 3 | N:1.93 (monodentate) | O:1.82;O:1.82 (bidentate) | -30.458815 | 0 | yes |
| TMP | A0 | M_BOUND_R_BOUND | ok | 4 | O:1.75;O:2.58 (bidentate) | O:1.87;O:1.89 (bidentate) | -51.730800 | 0 | yes |
| TMP | A1 | M_BOUND_R_BOUND | ok | 3 | O:1.68 (monodentate) | O:1.95;O:2.00 (bidentate) | -51.721958 | 0 | yes |
| TMP | B | M_BOUND_R_BOUND | ok | 3 | O:1.76 (monodentate) | O:1.80;O:1.89 (bidentate) | -51.736298 | 0 | yes |

QC 终止：全部 36 条腿 xTB 正常终止。
QC 质子迁移：无（所有腿 O–H/N–H 接触数均为 0）。
QC 配体完整：全部腿 DME 的 O–C 键保持（未解离）。

## 问题 2：12 分子在 1:1 条件下的 motif（零计算，取自生产几何）

来源：`work/wp2prod/<NAME>/LiM_plus/<NAME>_LiM_plus_opt.xyz`，即冻结生产方法
（wB97X-D4/def2-TZVPD/SMD）下 [LiM]⁺ 的收敛几何，不是 xTB 近似。

| 分子 | Li 配位数 | 单/双齿 | 给体（距离 Å） | 给体类别 |
|---|---|---|---|---|
| DMC | 1 | monodentate | O:1.82 | O= |
| EMC | 1 | monodentate | O:1.82 | O= |
| DEC | 1 | monodentate | O:1.81 | O= |
| EC | 1 | monodentate | O:1.83 | O= |
| PC | 1 | monodentate | O:1.83 | O= |
| DME | 2 | bidentate | O:1.91;O:1.91 | O-;O- |
| DOL | 2 | bidentate | O:2.08;O:2.09 | O-;O- |
| GBL | 1 | monodentate | O:1.83 | O= |
| SL | 2 | bidentate | O:2.05;O:2.05 | O=;O= |
| DMSO | 1 | monodentate | O:1.78 | O= |
| AN | 1 | monodentate | N:1.94 | N |
| TMP | 1 | monodentate | O:1.77 | O= |

汇总：单齿 **9** 个（DMC、EMC、DEC、EC、PC、GBL、DMSO、AN、TMP），双齿 **3** 个（DME、DOL、SL）。

## 问题 3：若 DME 会挤掉 M，Tier 1 的替代设计

**不需要改**。没有分子出现「游离态更低」的位移，Tier 1 维持 DEC、DME、DOL、SL。

但保留一条设计注记：AN（乙腈）的 B 起点会停在 Li(DME)₂ 局部极小，虽然能量更高
（见问题 1 表），说明**单齿小分子**的配位竞争比双齿弱；AN 属 Tier 3，不影响 Tier 1。

## 方法与范围

- 引擎：GFN2-xTB `--opt`，单线程（项目确定性约定），电荷 +1、单重态。
- 起点 A：生产 [LiM]⁺ 几何 + DME 按 Stage-9 的 `place_second_ligand` 放在 Li+ 球面，
  取 clearance 最好的 2 个放置。
- 起点 B：Li 置于 DME 两个 O 的上方（Li–O ≈ 2.0 Å），M 平移使其最近给体距 Li 3.6 Å。
- 判据：Li–(O/N) ≤ 2.60 Å 计为一个配位接触；位移判据用**能量**而非只看接触。
- 未做：构象搜索、显式溶剂、频率/热化学、任何 DFT。

**范围限定**：这是局部极小筛（每分子 A 两起点 + B 一起点），不是全局搜索。
「没被挤掉」的强度是「从这几个合理起点出发都没掉，且游离态能量更高」，
不等于「任何构象下都不可能掉」。
