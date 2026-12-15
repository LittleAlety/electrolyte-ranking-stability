# WPB5 最终结题报告（G1/G2/G3 + 扩池 P0–P3 + 价格感知采集）

- 日期：2026-12-16
- 分支：`codex/wpb5-d6-d8-20261212`
- 关联报告：`G3_ANFREQ_COST_BASIS_20261214.md`、`P0_EXTENSION_RESULT_20261214.md`、
  `P1_LI_RESULT_20261215.md`、`P2_EXTENSION_RESULT_20261216.md`、
  `P3_EXTENSION_RESULT_20261216.md`、`PRICE_AWARE_RESULT_20261215.md`

---

## 1. 一句话结论

> **主集 48/48 实验完整（G1 PASS），但 active learning 未在排名质量上胜过随机（G2 无优势）；
>  成本分母已补全并给出（G3 ASSESSABLE，102.384 core-h），但无收益可认证；三次扩池
>  （P0–P3，共 19 个新分子/三维轴）**没有一条轴变成"支持扩池"**；价格感知采集也打不过
>  ranking_aware。全部结论为负面/未确立，且每一条都有预注册与成本账。**

---

## 2. 三层验收（主集）

| 层 | 判定 | 依据 |
|---|---|---|
| **G1 实验完整性** | **PASS** | 64 轴 / 138,240 候选行 / 11,520 查询 / 64 组配置；行为学证明 model_v2 驱动力；0 泄漏；69120 预测有限；字节可复现 |
| **G2 科学性能** | `NO_DEMONSTRATED_ADVANTAGE`（3 BETTER / 20 MIXED / 9 WORSE） | D7.2 配对比较，聚焦带 ΔO₃ 逐点为负 |
| **G3 成本效益** | `ASSESSABLE`（成本分母），`NOT_CERTIFIED`（认证） | 48/48 实测 AnFreq 成本，102.384 core-h；无优势可"购买" |

---

## 3. 扩池结论（全部已跑完）

| 阶段 | 新分子 | 轴 | 判定 |
|---|---|---|---|
| P0 | ES/PS/HMDSO（free 对） | `S_f` | `DOES_NOT_SUPPORT`（三向一致，非 FRAGILE） |
| P1 | ES/PS/HMDSO（Li 对） | `S_Li` / `D_coord` | 名义 `DOES_NOT_SUPPORT`，**FRAGILE** |
| P2 | FEC/VC/EA/TEGDME | `S_f`/`S_Li` `DOES_NOT_SUPPORT` (FRAGILE)，`D_coord` **MIXED** | — |
| P3 | SN/MA/THTO/DEE | `S_f` `DOES_NOT_SUPPORT` (FRAGILE)，`S_Li` **MIXED**（三向一致），`D_coord` `MIXED` (FRAGILE) | — |

- **没有任何一次扩池在任意轴上给出 `SUPPORTS_EXPANSION`。**
- 最接近正面的是 P3 的 `S_Li`：三向一致的 `MIXED`（低于阈值成对比例从 7.02% 降到 5.93%），
  但也没有达到"每个新分子都离现有分子 ≥ h_hi"的支持门槛。
- 每个新分子轴都是"落在既有分子旁边"（距离 0.0004–0.04 eV，远低于 h_hi=0.0422），
  少数例外：TEGDME 的 `D_coord=1.791`（真实新点）、PS 的 `D_coord=−0.0987`（负值）、
  P3 的 SN（`D_coord=0.0597`，全新低端）。

## 4. 价格感知采集

| 对照 | 格数 | `LOWER_COST` | `NOT_DEMONSTRATED` |
|---|---|---|---|
| `ranking_aware` | 8 | 0 | 8 |
| `uncertainty` | 8 | 2（A 轴 krr/gpr，成本约 0.48×） | 6 |

价格感知能砍掉 `uncertainty` 买贵分子的浪费，但打不过更强的 `ranking_aware`。

---

## 5. 成本总账（全部 `sacct TotalCPU / 3600`）

| 项 | core-h |
|---|---|
| 主集 48 态成本基（证据 pass 49.024 + 重复频率 53.360） | **102.384** |
| P0（ES/PS/HMDSO free 对，含 2 次作废提交 + HMDSO 两次 Opt） | 75.584 |
| P1（ES/PS/HMDSO Li 对） | 49.055 |
| P2（FEC/VC/EA/TEGDME 四态，含 4 条鞍点修复 + TEGDME 两条 wall） | 208.516 |
| P3（SN/MA/THTO/DEE 四态，含 2 条鞍点修复 + SN 续跑） | 51.845 |
| **合计** | **487.384** |

> 备注：主集的重复频率（53.360）是实际花掉的重复计算；上游 Opt 那一步未保留日志，
> 未计量。P0–P3 的估算是按"分子×态"的实测成本；P2 因 TEGDME（38 原子）远超估计。

---

## 6. 不主张

- 不主张 active learning 击败 random（D7.2 结论为负）。
- 不主张成本效益已认证（`NOT_CERTIFIED`）。
- 不主张扩池有效（三次扩池、六条轴全部为否定或混合，无一 `SUPPORTS`）。
- **不需要再扩池**：要提升 free 轴 / `D_coord` 可辨识性，需要"更宽的分离"（有系统性
  差异的候选分子），而不是更多同族分子——后者全部落在了既有分子的间隔里。
- 不宣称 Li 态"必然落鞍点"：只是观测到 TZVPD 下 Li 阳离子态需要位移修复的次数较多
  （P1 修 0、P2 修 4、P3 修 2，共 6 个态经虚频修复）。

---

## 7. 最终状态

- 所有授权项（P1/P2/P3 + 价格感知采集）已执行完毕，产物已落盘并写入 `SHA256SUMS.txt`。
- 冻结产物（`blind_replay*`、`wp5_v3/`、`production_cost_ledger.csv`）未被修改。
- 队列已清空。
- 新增脚本/文档均已登记进 `scripts/production/registry.json` 与 `docs/65_repo_layout.md`。
