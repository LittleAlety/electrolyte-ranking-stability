# Step 0 — GFN2-xTB motif 筛（t33 交付目录索引）

**结论一句话：DME 不会把 M 从 Li⁺ 上挤掉**（36 条腿中「游离态是更低极小」= 0）。

| 文件 | 内容 |
|---|---|
| [`step0_report.md`](step0_report.md) | **正式报告**：方法、三个问题的答案、成本、可复现、范围限定 |
| [`T40_ACCEPTANCE.md`](T40_ACCEPTANCE.md) | **验收清单**：t40 的 11 条要求逐条对照 + 可复核证据位置 + 12 分子结论 + 三条限定 |
| [`RUN_LOG_t40.md`](RUN_LOG_t40.md) | t40 的实际执行记录（命令、时间戳、62.6 s / ≈0.0174 core-h、复跑输出） |
| [`motif_screen_summary.csv`](motif_screen_summary.csv) | **12 分子 motif 结果**（1:1 配位数/齿型/给体/给体类别 + DME 筛判定 + 是否位移） |
| [`motif_list_12molecules.csv`](motif_list_12molecules.csv) | 12 分子 1:1 motif 明细（来自冻结生产几何） |
| [`dme_displacement_screen.csv`](dme_displacement_screen.csv) | 36 条腿的逐腿明细（判定、给体距离、能量、质子迁移、B 起点变体） |
| [`structures_sha256.csv`](structures_sha256.csv) | 36 个收敛几何的 **sha256 + 字节数**（满足「每分子 xTB 输出含哈希」） |
| [`step0_summary.json`](step0_summary.json) | 机器可读摘要（结论、逐分子判定、成本、复现命令） |

**证据本体**（不在此目录重复存放）：
[`../wp6_step0_1to1_motifs.csv`](../wp6_step0_1to1_motifs.csv)、
[`../wp6_step0_dme_screen.csv`](../wp6_step0_dme_screen.csv)、
[`../wp6_step0_report.md`](../wp6_step0_report.md)、
[`../wp6_step0_status.json`](../wp6_step0_status.json)、
[`../wp6_step0_structures/`](../wp6_step0_structures/)（36 个 xyz）。

**生成器**：`scripts/production/validation/build_wp6_step0_motif_screen.py`（已登记 registry + docs/65 §3.1）。

**复现**（实测通过，2026-12-01，58.6 s，4/4 `[ OK ]`）：
```bash
python scripts/production/validation/build_wp6_step0_motif_screen.py --check
```

**成本**：≈0.016 core-h（限额 0.5，用掉 3%）；HPC 作业 0；引擎 GFN2-xTB 6.7.1pre 本地。

**范围限定**：局部极小筛（每分子 A 两起点 + B 一起点，质子迁移则换起点重试），不是全局/构象搜索；
`S_LiR` 无 method 轴，C2 结论仍只能 provisional。

**来源说明**：本筛在 t11 已交付（commit `b14cc61`），t33 按要求路径重新呈现，未重复造实验、未复制 36 个几何。
