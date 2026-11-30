# Step 8 — Next Phase Execution Plan（t32 附带）

- 依据：`plan.txt` Step 8 — “完成首轮后，不要仅仅返回一份计划。立即开始执行已经通过验收且无需额外授权的下一项工作，持续运行，直到遇到明确的外部阻碍或必须由用户决定的事项。”
- 生成：2026-12-01；基线 HEAD `618c904`；任务板 29 done / 3 in_progress / 0 pending。
- 原则：**零新增算力、零冻结证据修改**；凡涉及新计算或口径变更，一律进 §3 等用户裁决。

---

## 1. 可立即启动（无需额外授权，全部为只读/代码/文档级）

| # | 工作项 | 建议 owner | 具体动作 | 验收标准（可判定） | 来源 |
|---|---|---|---|---|---|
| A1 | t25 缺口 1：`a00_v2` SHA 不自洽 | wp0-evidence | 重算 `outputs/physics_completion_v2/a00_v2*/` 下 SHA 清单，定位不自洽文件，修生成器后重算，不碰冻结数值 | 每条 SHA 校验 100% 通过，或差异逐条登记为 known 并有 sha 证据 | t25 报告（`46fb677`） |
| A2 | t25 缺口 2：recheck 生成器未入库 | wp2-dataset | 把 `work/` 下的 recheck 生成器迁入 `scripts/production/` 并登记 registry/docs/SCRIPT_INDEX | `build_script_index.py --check` 绿；`--check` 字节复算绿 | t25 报告 |
| A3 | t25 缺口 3：`FINAL_VERDICT` 用不可比算子且被 gitignore | wp5-stats | 只读复算该算子语义，给出“可比/不可比”的判定与替代字段建议；如需改口径先报 Lead | 产出审计记录（含复算数字）；不修改 FINAL_VERDICT 数值 | t25 报告 |
| A4 | t25 缺口 4：v2 无顶层登记 | wp2-dataset | 补 v2 顶层 README/registry（子包、文件数、SHA、状态） | 顶层文件存在且与子包实际文件数一致（脚本校验） | t25 报告 |
| B1 | t27：56% 快捷方式指向 git-ignored `work/` | wp4-coordination | 把指向 `work/` 的快捷方式改为 committed 证据（`evidence/`、`outputs/`）或标注 work-only | 重跑 t27 导航审计：指向 `work/` 的链接 0（或全部带 work-only 标记） | t27 报告（`40c8249`） |
| B2 | t27：方法主线未索引 | wp4-coordination | 在导航中补“方法主线”索引（协议/冻结/审计入口） | 导航审计确认方法主线入口存在且可达 | t27 报告 |
| C1 | t24 剩余 F2–F8（F1 已修） | wp1-method | F2/F3/F4：锚点表加 `definition`/`anchor_uncertainty` 列、r2SCAN 改称“package 级偏差”、EA 表加 `sign_convention`；F5/F7：拆 `not_run`/`aborted`/`spurious`、补 `n_not_completed`；F6/F8：PC/FEC 覆盖注记 | t24 每条 finding 有对应修改或“显式 defer + 理由”；`--check` 仍绿 | t24 报告（任务板 report） |
| D1 | t29 收口协助（只读） | wp0-evidence / wp7 | 对账 wp7 交付件与交叉核验件（`research_plan_reconciliation_report*.md`）的差异清单，供 wp7 收口 | 差异清单逐条列出（文件/行/数字），无未解释冲突 | HEAD `f72a26d`、`9a34263` |
| E1 | 仓库卫生：3 项未提交内容 | 各属主 | t29 报告（wp7）、`docs/68`（t24）、t27 `_resolve.ps1`（wp4）：提交或明确丢弃 | `git status` 仅剩有意保留项 | `git status --short` |
| F1 | 闸门维护 | Lead | 保持 `EVIDENCE_RECORD_AUDIT=HOLD`、`Gate 1=NOT CLOSABLE`、`C26=CLOSED`；不改冻结表 | 本阶段无任何冻结表 diff | 既有裁决 |

> 建议排期：A1–A4、B1–B2、C1 可并行（不同 owner/目录）；D1 与 E1 收尾同步；每项完成后 path-scoped 提交。

## 2. 需要授权才能启动（已批准但未执行 / 未批准）

| # | 工作项 | 成本 | 状态 | 前置条件 |
|---|---|---|---|---|
| G1 | **WP6 Step 0：GFN2-xTB motif 筛**（DME 是否把 M 挤掉；12 分子单/双齿清单） | **≈0.2 core-h，本地无 HPC** | Lead 2026-11-26 已批准，未见执行记录 | 无（建议**立即**执行） |
| G2 | WP6 Tier 1（8 腿，165.16 core-h） | 165.16（144.51–227.09） | **未授权** | 先看 G1 结果；HPC 需队列释放（当前 16/16 占满） |
| G3 | WP4 几何轴 Wave 2（MaxIter 800 重试，单 motif） | **≈3 core-h** | 未授权（Wave 1 已用 13.81/194.8） | 用户裁决；否则接受 `GEOMETRY_AXIS_UNRESOLVED` |
| G4 | WP3 生产剩余批（t8 在跑/排队；既有授权 1177.8 core-h） | 已授权范围内 | 进行中 | 等 4 个在跑作业退出后再放量 |
| G5 | 安装 PowerShell 7 以恢复受保护 bridge | 0 core-h | 环境决策 | 用户/管理员操作 |
| G6 | 安装 CREST（构象采样） | 0 core-h（仅软件） | 可选 | 用户决定是否需要 CREST 路线 |

## 3. 需要用户决策的事项（与主报告 §7 一致）

1. **t29 是否等待 wp7 正式完成**：建议等；若急需，可由 Lead 以其交叉核验件为准。
2. **G1（Step 0）是否现在启动**：建议**立即**（0.2 core-h，先于任何 165 core-h 的 HPC 决策）。
3. **WP4 “16 S4 单点”已不存在待批项**（t17 已完成，13.81 core-h）；真正待决的是 **Wave 2（≈3 core-h）** 还是接受 `GEOMETRY_AXIS_UNRESOLVED`。
4. **WP6 Tier 1（165.16 core-h）**是否授权；若授权，何时（需队列释放）。
5. **bridge 修复**（PowerShell 7）——生产提交的治理前提。
6. **CREST 安装**是否需要。
7. **3 项未提交内容的归属**（t29/docs68/t27 脚本）。

## 4. 风险与对策

| 风险 | 影响 | 对策 |
|---|---|---|
| HPC 16-CPU 在飞上限 + 4 个生产作业在跑 | 新作业排队，Step 6/8 计算类工作无法演示 | 先做零算力项；等 b761/wp6 作业释放；不取消生产作业 |
| bridge 不可用（缺 PowerShell 7） | 提交绕过策略层，治理风险 | 用户授权安装 PS7；恢复 bridge 后再提交生产 |
| `t25`/`t27` 修复触及文档/索引 | 可能与他线未提交修改冲突 | 逐项 path-scoped 提交；先 `git status` 确认无同路径 WIP |
| t29 双版本交付件不一致 | 引用口径分叉 | 以 wp7 最终 complete 的版本为准；D1 只列差异不改文件 |
| 无 CREST | 构象采样覆盖受限 | 保持 xTB/备选构象路线并在报告里注明 |
| 失败尝试账（35.715 core-h）混入成本 headline | 成本失真 | 继续单列“失败账”，不并入认证成本（沿用 t31 口径） |

## 5. Step 8 完成判据（本阶段）

- A1–A4、B1–B2、C1 各有**结论性产物**（修复 diff 或“显式 defer + 证据”），且 `--check`/相关测试绿；
- D1 差异清单产出，t29 由 wp7 收口；
- E1 后 `git status` 无未解释项；
- 未新增任何未授权计算；未修改任何冻结证据；
- 用户对 §3 的 7 项给出裁决后，再进入 G2/G3/G4 等算力类工作。
