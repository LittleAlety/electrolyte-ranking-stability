# 遗留主动学习回放的字节漂移：处置记录（t14 第 4 项）

**日期：** 2026-11-26 · WP0 / 证据卫生
**生成脚本：** [`scripts/production/validation/build_legacy_replay_repro_disposition.py`](../../../../scripts/production/validation/build_legacy_replay_repro_disposition.py)

## 0. 一句话

这两批字节的差异**不是数据损坏、也不是逻辑分叉**：重建实现与已提交表在结构上完全一致，差异只在 `%.6f` 浮点列的末位（每格 |Δ| = 1.0e-6）。**权威是仓库里已提交的三张表**；现行脚本的重算结果降级为带日期与 sha256 的历史副本`repro_20261126/`，`blind_replay/` 下的原文件**一个字节都没动**。

## 1. 漂移从哪来（可复核）

| 检查 | 实测 |
|---|---|
| 哪次提交固定了这三张表 | `685f8de`（2026-10-21 08:11:22 +0800） |
| 生成脚本何时进仓库 | `93a09e9`（脚本在该提交里是 **495 行纯新增 / 0 删除**） |
| 推论 | 提交表格时生成它的脚本**不在树里**；现行脚本是对原实现的**重建**，所以"重跑=原字节"在原理上就不成立 |
| `_index.json` 是否 pin 了输出哈希 | **没有**：它只 pin 输入（features/cost）与常量，所以不能用来判定输出哪一版对 |

## 2. 差异矩阵（逐表，本次运行重算）

| 表 | 行数（权威/repro） | 表头 | 数值差异单元格 | 非数值差异 | max abs Δ | 字节相同 |
|---|---|---|---:|---:|---:|---|
| `candidate_rounds.csv` | 48800 / 48800 | 一致 | 256 | 0 | 1.0e-06 | 否 |
| `round_summary.csv` | 2960 / 2960 | 一致 | 16 | 0 | 1.0e-06 | 否 |
| `axis_endpoint.csv` | 12 / 12 | 一致 | 1 | 0 | 1.0e-06 | 否 |

合计：数值差异 **273** 个单元格、非数值差异 **0**、最大 |Δ| = **1.0e-06**；分类 = `STRUCTURAL_MATCH_WITH_FLOAT_LAST_DIGIT_DRIFT`。

差异样例（取自各表前几条）：

- `candidate_rounds.csv` 行 1262 列 `pred_ev`：权威 `14.815170` → repro `14.815171`（|Δ|=1.0e-06）
- `candidate_rounds.csv` 行 1263 列 `pred_ev`：权威 `14.815170` → repro `14.815171`（|Δ|=1.0e-06）
- `candidate_rounds.csv` 行 1264 列 `pred_ev`：权威 `14.815170` → repro `14.815171`（|Δ|=1.0e-06）
- `round_summary.csv` 行 128 列 `remaining_error_max_ev`：权威 `2.381420` → repro `2.381419`（|Δ|=1.0e-06）
- `round_summary.csv` 行 268 列 `remaining_error_max_ev`：权威 `2.381420` → repro `2.381419`（|Δ|=1.0e-06）
- `round_summary.csv` 行 408 列 `remaining_error_max_ev`：权威 `2.381420` → repro `2.381419`（|Δ|=1.0e-06）
- `axis_endpoint.csv` 行 4 列 `mean_R_3_ev`：权威 `0.344717` → repro `0.344718`（|Δ|=1.0e-06）

## 3. 权威判定

| 对象 | 判定 | 理由 |
|---|---|---|
| `blind_replay/{candidate_rounds,round_summary,axis_endpoint}.csv` | **权威** | 被 handoff / 报告引用；由本次提交固定；原生成器已不可得，无法逐字节复出 |
| `blind_replay/repro_20261126/*`（本目录） | **非权威 / 历史副本** | 现行重建脚本的输出，仅用于证明"结构等价、末位漂移 1e-6" |
| `blind_replay/_index.json` | 保留原样 | 只 pin 输入与常量，不 pin 输出；不得据此宣称输出可复现 |

**处置规则（写死，避免下次再纠结）：**

1. `blind_replay/` 下的三张表**不覆盖、不改写**；任何重跑结果一律落到新的`repro_<日期>/`，带自己的 `SHA256SUMS` 与 `_index.json`。
2. `run_wp5_blind_replay.py --check` 的判据**不放宽**：它继续对任何字节差异报 `drifted`（报警器保持灵敏）。本记录只负责把差异**分类**，不冒充 PASS。
3. 若要正式重发该回放（例如换标签后），那是**新版本运行**：新目录 + 新 index + 在报告中写明与 2026-10-21 版本的关系，不得在旧目录上就地更新。

## 4. 复现与自检

```bash
cd 电解液溶剂HB-Code
./.venv/Scripts/python.exe -B scripts/production/validation/build_legacy_replay_repro_disposition.py
./.venv/Scripts/python.exe -B scripts/production/validation/build_legacy_replay_repro_disposition.py --check
cd outputs/physics_completion/active_learning/blind_replay/repro_20261126 && sha256sum -c SHA256SUMS
```

`--check` 只读：重算三张表、逐字节比对 `repro_20261126/` 与本记录，任一不符即非零退出。

## 5. 与 WP5 结论的关系

**没有关系，也不需要回改。** WP5 的分析（`wp5_v3/`）只读 `AB_*` 四表（`run_wp5_AB_replay.py --check` 通过），不读这三张 legacy 表；本条只是把 t10 报告里点出的遗留漂移收口。

