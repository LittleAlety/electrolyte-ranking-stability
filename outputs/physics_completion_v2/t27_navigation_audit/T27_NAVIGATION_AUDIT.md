# t27 审计报告：`docs/资料分类导航/` 导航结构

**审计对象：** `电解液溶剂HB-Code/docs/资料分类导航/`（9 个分类目录 + 151 个 `.lnk` + 10 个 README + 3 个清单 JSON）
**性质：** 只读审计。**未移动、未重命名、未编辑任何原件或快捷方式；未重跑任何构建器；未改授权/冻结标签。**
**复跑：** `.venv/Scripts/python.exe outputs/physics_completion_v2/t27_navigation_audit/audit_navigation.py`
**机器可读结果：** `outputs/physics_completion_v2/t27_navigation_audit/{t27_findings.json,shortcuts.json}`

---

## 0. 结论摘要

| # | 审计重点 | 判定 | 一句话 |
|---|---|---|---|
| 1 | 失效链接 | **通过** | 151/151 快捷方式目标存在；160/160 Markdown 链接可解析；0 悬空 |
| 2 | 重复文档 | **通过** | 同目标 0、同内容哈希 0、同 `source` 0；只有 2 组「同名不同物」需改名 |
| 3 | 分类合理性 | **基本合理，但重心偏斜** | 9 类角色切分站得住；但 57% 条目属于单一线程（A00-v2 / c019-c030 / EA-SN），WP0–WP6 方法链只占 7 条（4.6%） |
| 4 | 关键方法说明 | **不通过（HIGH）** | `docs/*.md` 83 个里只有 **4** 个可达；**核心文件/ 的两份权威方案 0 条**；生产协议、方法冻结、身份 QC、代码使用说明全部未索引 |
| 5 | 新 Agent 可理解性 | **不通过（HIGH）** | **85/151（56.3%）指向 `work/`，其中 84 条在 `.gitignore:76` 下** ⇒ 干净克隆后过半导航悬空；且无「项目一页纸」与方法链阅读顺序 |

**总评：** 作为**「某一轮 A00-v2 交接的索引」**它做得很好（零断链、零重复、逐条有注、角色切分清楚）；作为**「整个项目的入口」**它不成立——它索引的是交接现场，不是项目本身。

---

## 1. 完整性：零断链（实测）

| 检查 | 结果 | 方法 |
|---|---|---|
| 快捷方式 | **151 / 151 目标存在**，0 个空目标 | `WScript.Shell.CreateShortcut().TargetPath` 逐个解析 + `Test-Path` |
| Markdown 链接 | **160 / 160 可解析**，0 断 | 10 个 README 的 `[..](..)` 按各自相对路径+nav 根+仓库根三级回退解析 |
| 分类清单 ↔ 磁盘 | 151 条目对应 151 个 `.lnk`，**0 缺** | `CLASSIFICATION.json` 的 `shortcut_relative` 逐条 `Test-Path` |
| README ↔ 快捷方式 | **9/9 分类的 README 链接数 == 该目录 `.lnk` 数**（差 0） | 逐目录计数 |

> 口径差异（INFO）：`VERIFICATION.json` 自报 `Markdown_links_verified = 161`，本次解析 160。差 1，属计数口径（疑为一个被算入的非 Markdown 引用）。建议把该字段改为脚本产出，避免人工数字。

## 2. 重复文档：没有真重复

| 检查 | 结果 |
|---|---|
| 同一目标路径被多条链接引用 | **0** |
| 不同路径但内容 sha256 相同 | **0** |
| `CLASSIFICATION.json` 里同一 `source` 出现两次 | **0** |
| 同名不同物（仅 `__hash` 后缀区分） | **2 组**：`00_先看这里/README__662a87c4` 与 `README__b3356305`（分别指向仓库根 `README.md` 与 `docs/progress/README.md`）；`04_独立审阅/INDEPENDENT_REVIEW__501f0a98` 与 `__784d592f` |

后者不是"重复文档"，是**人工不可辨**：同一目录里两个 `README.md` 快捷方式，双击前无法知道是哪一个 → 建议在 nav 内改名（不改原件），如 `README（仓库根）` / `README（progress）`。

## 3. 分类合理性：切分对，重心偏

9 类的角色切分（先看 / 原始证据 / 授权执行 / 分析与核收 / 独立审阅 / 正式产物与配置 / 脚本与测试 / 历史与镜像 / 环境缓存）**逻辑自洽**，且每类 README 都写明"本目录仅存导航，原件在位"以及"不构成授权/科学裁定"——这层纪律是对的。

问题在**分布**：

| 线程 | 命中条目 | 占比 |
|---|---|---|
| A00-v2 | 37 | 24.5% |
| EA / SN 扩展 | 26 | 17.2% |
| c019 / c030 超时与回收 | 23 | 15.2% |
| **WP0–WP6 方法链**（protocol/freeze/state_identity…） | **7** | **4.6%** |
| 环境与缓存 | 6 | 4.0% |
| 其他（未命中线程词） | 56 | — |

一个只有 7 条方法链条目的导航，会让新 Agent 以为项目主体是"A00-v2 对账"，而实际主体是 v2.1 的 WP0–WP6 与 C0/C1/C2 三轴。

## 4. 关键方法说明缺失（本次最严重）

| 应有内容 | 实况 |
|---|---|
| `docs/*.md` 方法/周报族 | **83 个里只有 4 个可达**（65_repo_layout、PLAN_INDEX、PROJECT_GUIDE、progress/README） |
| 生产协议 `docs/08_stage2_production_protocol.md`（17.9 KB） | **未索引** |
| 方法冻结 `docs/66_wp1_production_method_freeze.md`、`docs/67_wp1_method_audit_and_production_freeze_v2.md`（36.6 KB） | **均未索引** |
| 身份 QC `docs/state_identity_protocol.md` | **未索引** |
| 代码使用说明 `docs/化学计算代码使用与原理.md`（16.7 KB，正是新人要的） | **未索引** |
| 结果总览 `docs/physics_completion_final_report.md` | **未索引** |
| **权威方案 `核心文件/ranking-electrolyte-materials-v2.1.md`、`核心文件/电解液排序稳定性-综合核心方案-v3.0.md`（60.8 KB）** | **0 条链接**（nav 自述只覆盖"仓库一级角色"，而核心文件在工作区根、仓库之外） |
| 冻结生产表 | `05_正式产物与配置` 只有 6 条：2 个**裸目录**快捷方式（`outputs`、`config`）+ 2 个 ensemble CSV + 1 yaml + 1 md；**`production_ledger.csv` / `production_redox.csv` / `state_identity_qc.csv` / `cost/production_cost_ledger.csv` 均未逐条索引** |

> 关键：`00_先看这里/README.md` 已证明**跨仓库根链接是可行的**（它已经在用 `../../../README.md`），所以补 `../../../核心文件/...` 不需要移动任何文件，成本几乎为零。

## 5. 新 Agent 可理解性：过半导航不可移植

| 检查 | 结果 |
|---|---|
| 指向 `work/` 的快捷方式 | **85 / 151（56.3%）**，只落在两个 scratch 目录：`work/goal_resume_20261124_codex`、`work/a00_v2_recheck_20261128_codex` |
| 其中被 git 忽略的 | **84 条**（`.gitignore:76 work/*`；唯一未命中是带 `!` 例外规则的路径） |
| 后果 | 干净克隆后**过半快捷方式悬空**；导航的"权威链"实际建立在非版本化脚手架上，与 t2 已确立的「`work/`=scratch、`evidence/`=权威」原则相反 |
| 阅读路径 | `00_先看这里` 给了阅读提示，但 7 条文档条目**共用同一句模板**"旧日期数字仅为历史快照…"，信息密度接近零；没有「项目一页纸」，没有 WP 地图，没有"方法→算→分析→决策"的顺序 |

## 6. 已发现的账本漂移（真实存在，1/372）

`CLASSIFICATION.json` 的 `protected_source_SHA256_before` 共 **372** 条，本次全部重算：**371 一致、1 不符**。

| 文件 | 记录值 | 现值 | 原因 |
|---|---|---|---|
| `docs/65_repo_layout.md` | `4b28dd62…` | `abf2ca55…` | 该文件在 **2026-11-30** 被 WP3 提交（`15e3f5c`/`3c60307`/`0a14960`）合法更新（登记新脚本），导航快照建立于 11-29 |

结论：**不是篡改，是缺一个重新校验的机制**。静态哈希账本会随仓库演进必然漂移；需要一个 `--check` 与布局契约挂钩，否则下一位读者拿到的是 1 条误报、再往后是 N 条。

---

## 7. 修复建议（不移动、不改原件；按优先级）

### P0（便宜、直接决定"新 Agent 能否看懂"）
1. **在 `00_先看这里/README.md` 顶部加「项目一页纸 + 方法链阅读顺序」**，8 条链接（顺序即阅读顺序）：
   `../../../核心文件/ranking-electrolyte-materials-v2.1.md`（问题与 WP 划分）→
   `../../../核心文件/电解液排序稳定性-综合核心方案-v3.0.md`（口径与量定义）→
   `../../08_stage2_production_protocol.md`（生产协议）→
   `../../66_wp1_production_method_freeze.md` + `../../67_wp1_method_audit_and_production_freeze_v2.md`（方法冻结与审计）→
   `../../state_identity_protocol.md`（身份 QC）→
   `../../化学计算代码使用与原理.md`（代码怎么跑）→
   `../../physics_completion_final_report.md`（结果总览）。
2. **`05_正式产物与配置` 补 5–6 条冻结表**：`production_ledger.csv`、`production_redox.csv`、`state_identity/state_identity_qc.csv`、`cost/production_cost_ledger.csv`、`ensembles/production_ensemble_labels*.csv`，并把两个裸目录条目降级为"入口（非清单）"。
3. **给 85 条 `work/` 条目加耐久性标注**：README 一句总述 + `CLASSIFICATION.json` 增 `durable: false` 字段（84/85 在 `.gitignore` 下）；同时明确"权威结论须落在 `evidence/` 或 `outputs/`，`work/` 仅现场"。

### P1（防回归）
4. `06_脚本与测试` 增加 `scripts/production/SCRIPT_INDEX.md` 指针（128 脚本总索引），现在只索引了 3 个脚本。
5. 把本审计脚本固化为 `verify_navigation.py --check`（解析 `.lnk`、校验链接、重算 372 哈希），登记进布局契约测试，防"链接烂掉/哈希漂移"静默通过。
6. 重 pin `docs/65_repo_layout.md` 的哈希并在条目注里写明"11-30 WP3 合法更新"。

### P2（可读性）
7. 把 2 组同名 `.lnk` 在 nav 内改名（`README（仓库根）`、`README（progress）`、`INDEPENDENT_REVIEW（A00）`、`INDEPENDENT_REVIEW（独立）`），原件不动。
8. 把 `00` 的 7 条重复模板句换成逐条要素（是什么 / 何时 / 是否权威 / 不能用来做什么）。

**验收（若实施）：** ① `docs/*.md` 可达数 ≥ 11（现 4）；② `05` 条目 ≥ 11（现 6）；③ `work/` 条目全部带 `durable:false`；④ `verify_navigation.py --check` 通过且能被布局测试调用；⑤ 断链仍为 0。

---

## 8. 边界与未做

1. **未修改任何东西**：`git status` 只有本审计的新增文件；nav 下 151 个 `.lnk`、10 个 README、3 个 JSON 一个字节未动。
2. **未裁定分类内容对错**（如某分析该不该进"03"），只判结构、覆盖、可读性；科学裁定不属于导航审计。
3. **未复核 151 个目标的语义内容**（不重跑分析、不判 PASS 真假）；只核"指向存在且指向的就是清单说的那个文件"。
4. **未覆盖缓存内部**（`.venv`/`.toolchain`/`.mba` 等按 08 分类说明处理）。
5. `F5` 的 372 哈希已全量重算；`F0` 的 151 快捷方式用真实 COM 解析（不是文件名猜测）。
