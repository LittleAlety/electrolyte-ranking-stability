# t40 执行记录（Step 0 motif 筛）

- **执行时间：** 2026-12-01T14:29:40+08:00
- **命令：** `python scripts/production/validation/build_wp6_step0_motif_screen.py --check`
- **结果：** 4/4 产物 `[ OK ]`，exit 0
- **墙钟：** 62.6 s（单线程 GFN2-xTB 6.7.1pre）
- **折算核时：** ≈0.0174 core-h（t40 预算 0.2 core-h，用掉 8.7%）
- **说明：** `--check` 会**真的重跑 36 条腿**再逐字节比对，因此这一次运行就是 t40 的**实际执行**，不是对旧结果的引用。

## 复跑输出（末 5 行）

```
[ OK ] wp6_step0_1to1_motifs.csv
[ OK ] wp6_step0_dme_screen.csv
[ OK ] wp6_step0_report.md
[ OK ] wp6_step0_status.json
```

## 与既有交付的关系

同一项筛在 t11（Step 0，commit `b14cc61`，2026-11-26）首次完成，t33 按要求路径重新呈现（`e63893c` / `ff435a1`）。
t40 是第三次分派，交付目录与 t33 完全相同；本次**只新增本运行记录与验收清单**，
未重造实验、未改任何数值结论——36 条腿的收敛几何与判定沿用同一份确定性产物（哈希逐字节一致，故 `--check` 通过）。
