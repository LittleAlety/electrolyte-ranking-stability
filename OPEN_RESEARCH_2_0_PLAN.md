# OPEN RESEARCH 2.0 PLAN — 孤立分子电子结构与化学环境响应

- 日期：2026-12-17
- 第一仓库：`LittleAlety/electrolyte-ranking-stability`
  - 工作分支：`codex/wpb5-d6-d8-20261212`
  - 启动锚点：`bfcd3ef`（2026-12-17 复核 `git rev-parse HEAD` 一致）
- 第二仓库：`LittleAlety/electrolyte-solvent-dielectric-ml`
  - 只读基线锚点：`617be6c`（`design03` 分支；工作区另有未提交的
    `docs/design03/` 等改动，**不作为本轮证据**，见 WP1 审计）
- 阶段性质：**利用已有资源深化第一仓库的 Q1/Q2**，不是新独立方向；
  不覆盖、不弱化历史负结果。
- 资源：零新计算优先；WHU-HPC 仅在通过预注册与计算价值论证后使用；~20% 新增计算上限。

## 0. 分工（不得改变）

| 仓库 | 科学问题 |
|---|---|
| 第一仓库（本仓库） | Q1 孤立分子电子结构；Q2 化学环境如何改变电子结构 |
| 第二仓库 | Q3 分子间相互作用 → 液相宏观性质；Q4 ML 利用 |
| 共同 | Q5 可信、带实验依据的材料筛选决策 |

## 1. 历史结论（继承，不改写）

- STRICT-48：48 个状态全部通过；WPB5/WPB6/WPB7 结果保留。
- 排序稳定性存在适用边界；外部实验 Gate 1 **未通过**；主动学习尚无稳定优势。
- **H701–H703 全部 FAIL**；T6 不启动。
- **OR-P6 总判定 FAIL**（闭合成立；量级假说不成立）。
- OR-P5 为探索性结果（轨道能口径 vs 自由能口径），**尚未独立确认**。
- 还原轴状态合法性问题尚未充分解决。
- 详细记录见 `HYPOTHESIS_REGISTER.md`、`OPEN_RESEARCH_PLAN.md`、`NOVELTY_MAP.md`。

## 2. 工作包、问题归属与优先级

| WP | 科学问题 | 内容 | 优先级 | 状态 |
|---|---|---|---|---|
| **WP1** | 跨仓库接口（P0） | 已有分子空间与电子结构资源审计；分子身份注册表；代表性分析 | P0 | **已完成**（32,612 InChIKey；A23 在 W21 19/23、CORE 7/23） |
| **WP2A** | Q1 | 计算层级对 HOMO/LUMO/垂直/绝热 IP/EA/偶极/极化率/态合法性的影响；绝对量级 vs 相对排序 | P1 | **已完成**（H2A-1/2/4 PASS；H2A-3 FAIL） |
| **WP2B** | Q1 | 排序稳定性的适用边界（家族、能隙、方法、态、构象、响应差异；分子对非独立） | P1 | **已完成**（H2B-1/3 PASS；分子级 bootstrap） |
| **WP2C** | Q1 | 还原轴物理合法性（束缚态、电荷/自旋、波函数/几何稳定、弥散基组、EA 定义、连续介质） | P1 | **已完成**（H2C-1 PASS；H2C-2/3 FAIL；**不可判定**） |
| **WP3A** | Q2 | 连续介电环境响应（242 分子多介电数据；Born/Onsager 等；先核对原始量定义） | P1 | **已完成**（H3A-1/4/5 PASS；H3A-2/3 FAIL） |
| **WP3B** | Q2 | Li⁺ 配位响应；热力学循环/自由能分解；OR-P5 独立确认 | P2 | **已完成**（H3B-1/2/3 PASS；H3B-4 NOT_TESTED） |
| **WP3C** | Q2 | 构象系综与排序边界；主集 12 的 66 个无序分子对；TMP/SL 统计物理机制；保持 OR-P6 FAIL | P1 | **已完成**（H3C-1/2/3 PASS；OR-P6 FAIL 保留） |
| **WP3D** | Q2 | 显式局域化学环境（连续介质 vs 显式、第一配位壳层、配位竞争、局域重排）；只在可证伪问题时新增计算 | P2 | **已完成**（H3D-1..5 PASS；PROVISIONAL） |
| **WP4** | Q1/Q2 迁移 | 独立验证分子；优先零新计算大规模验证；确认性样本先冻结再算；探索性异常分开 | P2 | **已完成**（H4-1/2/3 PASS；H4-4 NOT_TESTED；未冻结 12–24 样本） |
| **WP5** | Q1/Q2 | 统一物理描述（静电/极化/几何重排/配位/构象；不假定线性独立） | P3 | **已完成**（分层框架；不宣称统一理论；P1–P5 预测） |
| **WP6** | 跨仓库接口 | 向第二仓库交付微观物理描述符（定义/单位/协议/适用域/成本/失效/泄漏/验证状态） | P4 | **已完成**（22 描述符目录；246/23 分子表；不含 ε） |
| **WP7** | 接口准备 | 联合 Pareto 分析（WP-A4 支线）；严格区分计算自由能/实验起始电位/真实窗口/纯组分/混合物 | P4 | **已完成**（H7-1..4 PASS；分层 Pareto；无加权分数） |

## 3. 纪律

1. **先读原始定义再算**：不把中性分子溶剂化响应等同于氧化还原自由能响应。
2. **确认性 vs 探索性分开**：未经预注册不得称确认；冻结样本后再生成高保真标签；
   探索性异常分子不进入确认性样本。
3. **恒等式不是预测**：代数分解/热力学循环不得包装成独立预测理论。
4. **保留负结果**：不改判据、不追加事后样本把 FAIL 改成 PASS。
5. **每个工作包**：明确科学问题、可证伪假设、数据/协议来源、预注册、可复现代码、
   结构化结果、不确定性、独立审核、测试、Git 提交、结论与限制。
6. **标签归属**：每项新增任务标注 Q1 / Q2 / 跨仓库接口；Q3/Q4 任务移交第二仓库，
   不在第一仓库扩张。
7. **历史锚点**：不得修改 H701–H703、OR-P6 的 FAIL 判定，不启动 T6。

## 4. 本阶段输出约定

- 新结果目录：`outputs/physics_completion/open_research_2_0/<wp>_20261217/`
- 新文档：`docs/OPEN_RESEARCH_2_0_<WP>_20261217.md`
- 脚本：`scripts/production/analysis/`（按仓库布局/registry/SCRIPT_INDEX 登记）
- 测试：`tests/test_open_research_2_0_*.py`
- 新假设登记：`HYPOTHESIS_REGISTER_2_0.md`（不覆盖旧 `HYPOTHESIS_REGISTER.md`）

## 5. 当前轮（2026-12-17）

**P0：WP1 跨仓库资源审计。** 交付：
`outputs/physics_completion/open_research_2_0/wp1_20261217/`
下的 `molecule_universe.csv`、`electronic_structure_coverage.csv`、
`protocol_compatibility.csv`、`chemical_space_representativeness.md`、
`CROSS_REPO_RESOURCE_AUDIT.md`，以及 `docs/OPEN_RESEARCH_2_0_WP1_20261217.md`。

## 6. 已知关键风险（开局登记）

- 第二仓库工作区有未提交改动（含 `docs/design03/`）；本阶段只引用已在 `617be6c`
  中追踪的文件，未提交内容不作为证据。
- Repo A 的 23 分子在 Repo B 的 `CORE239`/ORCA-239 中仅 7 个；在不同资源中覆盖率不同，
  代表性必须逐资源评估，不能用单一“总分子数”概括。
- 第二仓库的 246 分子 xTB/ORCA 态层与第一仓库的 23 分子在协议、态定义和物理量
  （垂直轨道能 vs 绝热自由能）上不同，不能直接数值合并。

## 7. 最终状态（2026-12-17）

**WP1–WP7 已全部执行**（零新计算；Repo B 只读锚点 `617be6c`；全部历史负结果保留）。

- 最终报告：`docs/OPEN_RESEARCH_2_0_FINAL_REPORT_20261217.md`
- 关键结论：排序链在外部独立数据成立（A）；方法/能隙/介电/Li/系综/显式壳层有局部规律（B/C）；
  OR-P5 仍 EXPLORATORY、还原轴不可判定、显式 C2 为 PROVISIONAL；
  不宣称单一统一定量理论。
- 各 WP 输出：`outputs/physics_completion/open_research_2_0/<wp>_20261217/`
- 提交（本轮）：WP1 `e4487ae`、WP2A `5cd584d`、WP2B `87fe910`、WP2C `de08abc`、
  WP3A `0340455`、WP3C `a6014c1`、WP3B `0139620`、WP3D `74824c1`、WP4 `0088450`、
  WP5 `d1ba5d9`、WP6 `cb13e23`、WP7 `1698168`，以及最终报告提交。
- 测试：`tests/test_open_research_2_0_wp1.py` … `wp7.py` 均通过；布局/registry/SCRIPT_INDEX 一致。
- 待后续（需新计算/新授权）：OR-P5 独立 Li 态 Gibbs 确认（≥52 分子或更大效应目标）；
  还原轴的弥散基组/波函数稳定性/绝热 EA 证据；显式 C2 的 method audit；统一框架的独立检验。
