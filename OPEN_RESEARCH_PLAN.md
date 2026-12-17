# OPEN RESEARCH PLAN — Repo A（电解液溶剂排序稳定性 / 微观电子结构响应）

- 日期：2026-12-17
- 分支：`codex/wpb5-d6-d8-20261212`（当前 HEAD `b51605e`）
- 状态：**OPEN RESEARCH 阶段启动**（原 WPB 主线已按预注册结题：T6 不启动、H701–H703 保持 FAIL）
- 关联仓库：Repo B `LittleAlety/electrolyte-solvent-dielectric-ml`（液相物性）

## 0. 独立复核（2026-12-17，从仓库文件而非 Prompt 摘要）

| 声明 | 仓库证据 | 复核 |
|---|---|---|
| STRICT-48 全部严格标签通过 | `outputs/physics_completion/ensembles/production_ensemble_labels.csv` 48 行 accepted | 见该表（48 状态行，acceptance_status=accepted） |
| 四种方法绝对能量平均差 ~0.345 eV，Top-k 一致 | `outputs/physics_completion/method_audit/wp1_audit_2026/method_effects.csv`（ipv_functional_mean_ev 均值约 0.345）；`ip_by_setting.csv` 四设定 Top-2/Top-3 一致 | 复核一致 |
| 132 对中 22 认证、104 缺证据、认证翻转 0 | `outputs/physics_completion/active_learning/wp5_v3/independent_uncertainty_pairs.csv` | 复核一致（见 `docs/V2_FINAL_ACCEPTANCE_20261216.md`） |
| Gate 1 未通过（tier1=0、τ_b=0.4286） | `outputs/week41/wp4_anchor_comparability.json`、`outputs/physics_completion/anchor/anchor_tier_summary.csv` | 复核一致 |
| 主动学习/扩池/成本感知无优势 | `wpb5_full12_20261211/*/AB_round_summary.csv`、P0–P3 报告 | 复核一致 |
| WPB7 T2 恒等式闭合；H701–H703 FAIL | `outputs/physics_completion/wpb7_20261216/*.json` | 复核一致（闭合误差 0.0；三假设 FAIL） |
| 不启动 T6 | `docs/V2_FINAL_ACCEPTANCE_20261216.md`、`docs/WPB7_H701_H703_RESULTS_20261216.md` | 复核一致 |

> 本轮唯一仓库状态变化：`scripts/production/analysis/build_wpb7_replay_validation.py` 的
> task-B 列修正此前未提交（committed JSON 已用新列），已补交 `b51605e` 使脚本与产物一致。

## 1. 新的总体科学问题

不同化学环境如何改变分子的电子结构响应？什么物理信息足以支持可靠的材料筛选决策？

1. 环境诱导的电子结构变化是否具有可迁移的物理规律？
2. 配位诱导的氧化响应能否用独立物理量定量预测？
3. 计算量、物理信息充分性与筛选决策风险之间是否存在可验证的关系？
4. 如何把本仓库的微观计算结果用于 Repo B 的液相物性研究？

不预设存在简单统一答案。

## 2. 工作包与优先级（资源：~20% 新增计算，优先零新算）

| 工作包 | 内容 | 新增计算 | 状态 |
|---|---|---|---|
| **WP-A1** | 历史结果物理信息再利用：统一物理响应数据库、物理量关系与依赖图、误差传播、响应分类 | 零 | **第一轮已完成（2026-12-17）** |
| WP-A2 | 探索新物理机制（复盘 H701–H703 失效原因；匹配分子对、局部结构干预；热力学循环/低维有效模型/符号回归） | 零优先 | **第一轮完成**（匹配对分析 + OR-P2 预注册与内部检验 → FAIL） |
| WP-A3 | 修复计算与实验的物理接口（氧化电位实验文献分类） | 零 | **第一轮完成**（101 行分类表 + 报告；Gate 1 维持 NOT_PASSED） |
| WP-A4 | 向 Repo B 交付可用物理信息（CROSS_REPO_EXPORT） | 零 | **第一版已交付**（23 行 × 23 列 + SHA256SUMS + 报告） |
| WP-A5 | 文献对标（Angew 2025 e202505212、e202416506；电子结构响应/溶剂化热力学/电化学稳定性/局域环境/不确定性筛选） | 零 | 待做 |

## 3. 纪律（继承）

- 不改冻结的验证标准；不把 FAIL 改写为 PASS。
- 只有提出**明确区别于原假设**的新科学问题、完成文献查新、预注册验证方案并建立计算价值论证后，
  才允许在独立研究分支开展少量新计算；不得借新任务名变相启动 T6。
- 严格区分：直接计算量 / 恒等式导出量 / 独立预测量 / 事后解释量。
- 每个新理论给出：已有研究做了什么、新命题、现有方法为何不能直接回答、需要什么独立证据、什么结果会推翻它。

## 4. 第一轮（2026-12-17）实际产出

- `outputs/physics_completion/open_research/wp_a1_20261217/`
  - `unified_physical_response.csv`（23 分子 × 62 列）
  - `response_catalog.json`（每列 kind/definition + 协议 + 来源）
  - `error_propagation.json`
  - `build_manifest.json`
- `docs/OPEN_RESEARCH_WP_A1_20261217.md`（WP-A1 报告）
- `HYPOTHESIS_REGISTER.md`、`NOVELTY_MAP.md`、`CROSS_REPO_EXPORT/`（见各自文件）


## 5. 2026-12-17 第一轮结束状态

- 本地提交：`b51605e`（T4 列修正）→ `d2a35b1`（WP-A1/A2/A4）→ `6a724b0`（WP-A3）
  → `53dc6ab`（OR-P2 预注册+检验）。**推送被网络阻断（ahead 3，代理掉线/直连被重置）**，
  待网络恢复后 `git push`。
- 关键结果：修复 WPB7 T2 的 `D_ens` bug（原全 0）；`|D_ens|` 与可旋转键 r=0.846，
  但 OR-P2 内部 LOO 检验未达预注册门槛（bootstrap CI 跨 0）→ **FAIL**。
- 无任何新 DFT/构象计算；T6 不启动的纪律延续。
