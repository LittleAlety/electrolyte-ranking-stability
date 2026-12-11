# WPB5-D5：knn_v1 FULL12 回放报告

- 执行日期：2026-12-12
- 分支：`codex/wpb5-d3-1-d4-20261211`
- 运行根目录：`outputs/physics_completion/active_learning/wpb5_full12_20261211/knn_v1/`
- 授权：用户明确授权执行 D5
- **零新增 ORCA / Slurm 作业；纯本地 CPU 重放，wall time 6.7 s**

---

## 一、执行结果

```
python scripts/production/analysis/run_wp5_AB_replay.py \
    --acq-version knn_v1 \
    --run-root outputs/physics_completion/active_learning/wpb5_full12_20261211/

→ wrote A/B replay: candidates=69120 summary=5760 endpoints=32
```

### 行数与计划 §4.4 的预测**逐项吻合**

| 产物 | 实际 | 计划预期 | 一致 |
|---|---|---|---|
| `AB_axis_endpoint.csv` | **32** | 32 | ✅ |
| `AB_round_summary.csv` | **5,760** | 5,760 | ✅ |
| `AB_candidate_rounds.csv` | **69,120** | 69,120 | ✅ |

（5,760 = 32 轴 × 20 repeats × 9 预算点；69,120 = 32 轴 × 20 repeats × 12 分子 × 9 预算点）

---

## 二、结构验证（不是叙述，是实测）

| 不变量 | 实测结果 |
|---|---|
| 轴数唯一性 | **32 轴、32 unique、0 重复** |
| 轴构成 | 2 tasks × 4 baselines × 4 models × `knn_v1` |
| 每轴网格 | 每轴恰好 **180 行** = 20 repeats × 9 预算点（n_T 4–12） |
| **learner-blind 隔离** | 已查询 46,080 行**全部**有 `true_ev`；**未查询 23,040 行 `true_ev` 泄漏 = 0** |
| acquisition 身份 | `knn_v1` 全部基线的 `acquisition_uses_executed_model=false` |
| **采集与模型无关**（`knn_v1` 的定义性特征） | 160/160 组（task×baseline×repeat）在 4 个模型间**查询序列完全相同**，0 变化 |
| `--check` 字节复算 | `CHECK OK -- knn_v1 A/B replay tables match recomputation` |
| `--check-run` | `RUN MANIFEST OK -- knn_v1 is self-consistent and current` |
| 历史产物 | `blind_replay/` 11 文件 + `blind_replay_model_v2/` 4 文件 **字节完全未变** |

> **采集与模型无关这一条很重要**：这正是 `knn_v1` 作为"历史控制机制"的定义——它用内部 kNN 打分，
> 不读执行模型的预测。这个"缺陷"是**有意的对照**，`model_v2`（D6）应当把它变成 40/40 随模型变化。

---

## 三、性能结果：**14/32 轴达到联合停止预算**

### 按策略（每策略 8 轴 = 2 task × 4 model）

| 策略 | 达标 | 说明 |
|---|---|---|
| `uncertainty` | **6/8** | 主动策略 |
| `ranking_aware` | **5/8** | 主动策略 |
| `diversity` | 3/8 | 半随机 |
| `random` | **0/8** | 纯随机对照 |

**主动策略（6/8、5/8）远高于随机（0/8）** —— 在"能否在池内达到判据"这个层面上，
主动选择确实有效。但必须同时读下面的限制，否则会过度解读。

### 按任务

| task | 达标 | 其中「剩余 ≥3 个未查询候选」 |
|---|---|---|
| A | 8/16 | **6** |
| B | 6/16 | **0** |

---

## 四、⚠ 核心限制：必须和达标数一起报

计划 §5 与历史 WP5 都预警过这个陷阱：**达标时如果只剩 1–2 个未查询候选，
就与「池已耗尽」不可区分**，此时的 O₃/R₃ 近乎平凡，不能当作主动学习的成绩。

实测：

| 剩余未查询候选 | 达标轴数 |
|---|---|
| 1 个 | 4 |
| 2 个 | 4 |
| 3 个 | 2 |
| 4 个 | 2 |
| 5 个 | 1 |
| 6 个 | 1 |

- **8/14 达标轴只剩 ≤2 个未查询候选** → 与池耗尽不可区分
- **6/14 保留 ≥3 个未查询候选** → 这 6 个才是关于采集效率的有效证据

### 6 个「剩余 ≥3」的有效轴（全部在 task A）

| 轴 | n_T | 剩余 | O₃ | R₃ (eV) |
|---|---|---|---|---|
| A / ranking_aware / krr_rbf | 6 | 6 | 0.950 | 0.0063 |
| A / ranking_aware / gpr_rbf | 7 | 5 | 0.950 | 0.0063 |
| A / ranking_aware / knn_baseline | 8 | 4 | 0.950 | 0.0063 |
| A / uncertainty / gpr_rbf | 8 | 4 | 0.967 | 0.0117 |
| A / uncertainty / knn_baseline | 9 | 3 | 0.983 | 0.0021 |
| A / uncertainty / krr_rbf | 9 | 3 | 0.967 | 0.0117 |

**task B 的 6 个达标轴全部只剩 1–2 个候选 ⇒ task B 的达标完全无法与池耗尽区分。**
这是本轮最需要如实报告的负面结论：**B 任务在 12 分子池上不具备区分采集效率的能力**。

---

## 五、成本效益门：**不可判定（结构性的，不是没跑）**

这是本轮最重要的发现。

| 检查 | 结果 |
|---|---|
| 14 个达标轴的累积成本 | **14/14 全部 `MISSING`** |
| task A 在 n_T=12（全池）的成本 | **320/320 `MISSING`** |
| task B 在 n_T=12（全池）的成本 | **320/320 `MISSING`** |

原因链条：

```
DEC|M_plus 与 DEC|LiM_plus 成本不完整（D3.1 = PARTIAL）
  → 任何包含 DEC 的累积成本都是 MISSING
  → 全池 12 分子必然包含 DEC
  → 「全池成本」作分母在结构上永远不可得
  → 节省量 = 成本@n_T − 成本@全池 无法计算
```

即使在 n_T=4（初始 4 标签），也已有 **160/320 轴为 MISSING**（初始抽样常命中 DEC）。

**⇒ 成本效益门不是"还没跑"，而是"在 DEC 成本闭合之前不可判定"。**
这与 D3.1 的 PARTIAL 判定直接挂钩——那条判定不是形式主义，它挡住了整个成本比较。
**不得**用 HPC 局部段（17.21/17.45 core-h）冒充全池成本，也**不得**用 244.440 这类旧口径留痕。

---

## 六、D5 结论

| 门 | 判定 | 依据 |
|---|---|---|
| **性能门（能否区分主动 vs 随机）** | **PARTIAL** | 主动策略 6/8、5/8 vs 随机 0/8，方向上成立；但 task B 的 6 个达标轴全部处于近耗尽，无法与池耗尽区分，**B 任务应报 `not_established`** |
| **成本效益门** | **NOT_ASSESSABLE** | 全池成本结构性 MISSING（D3.1 PARTIAL 的直接后果） |

### 可以说的（有证据）
1. 基础设施与协议按冻结定义正确执行：32 轴、5,760 行、69,120 行，逐项吻合计划。
2. learner-blind 隔离是**结构性成立**的（未查询真值 0 泄漏，实测）。
3. `knn_v1` 的采集确实与执行模型无关（160/160），这是它作为对照的定义。
4. 在 task A 上，主动策略能在保留 ≥3 个未查询候选的情况下达到判据（6 个轴），
   而随机策略 8 轴一个也没达到。

### 不能说的（没有证据，或证据不支持）
1. ❌ **不能说"主动学习节省了 X core-h"** —— 分母 MISSING。
2. ❌ **不能把 task B 的达标当作采集效率证据** —— 全部近耗尽。
3. ❌ **不能把 14/32 当作"性能门通过"** —— 其中 8 个与池耗尽不可区分。
4. ❌ **不能用本轮结果判断 `model_v2` 是否更好** —— D6 未运行。

---

## 七、下一步（D6）

D6 = `model_v2` FULL12，同一冻结协议、同一 run root 的 `model_v2/` 目录。
预期与 D5 的**关键差异**：

- `uncertainty` / `ranking_aware` 的 `acquisition_uses_executed_model` 必须为 **true**
  （D5 是 false），否则说明模型驱动接线没生效——该检查已固化进
  `replay_outputs_sound`（`model_v2` 的 acquisition identity 必须恰为
  `{uncertainty, ranking_aware}`）。
- 行数应与 D5 相同（32 / 5,760 / 69,120）。
- 成本仍会是 MISSING，除非 DEC 成本另行闭合。

**D6 需另行授权。**

---

## 八、本轮未做

- 未运行 `model_v2`（D6）
- 未做 D7 独立统计与成本审计
- 未修改任何停止预算、阈值、分子集、特征、超参
- 未修改历史 `blind_replay/` 或 `blind_replay_model_v2/`
- 未提交任何 ORCA/HPC 作业