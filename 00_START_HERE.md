# 从这里开始（仓库唯一入口）

> 本文件是**人读的唯一入口**。`README.md` 是脚本生成的（勿手改），站点入口在 `docs/index.html`。

---

## 1. 「我要找 X」速查表

| 我想找… | 去哪里 |
|---|---|
| **查某次计算**（不想背编号） | **`catalog/`——计算通讯录**：`catalog/views/by_molecule/DMC.md`（按分子）／`by_state/`／`by_method/`／`by_status/`／`by_batch/` |
| **要审计**（复杂编号/哈希/job_id） | `catalog/index.csv` 的 `raw_ref` / `ledger_ref` / `job_id` 列 |
| **当前生产结果**（48 态系综、WP2/WP6 等） | `computations/`（新分类）或 `outputs/physics_completion/`（历史位置，内容相同） |
| **某一次具体计算**（哪台机、什么参数、什么时候） | `computations/<类别>/<批次>/`；原始 ORCA 文件在 `work/<包名>/` |
| **正在跑的计算** | `computations/_incoming/`（收到的结果先落这里）＋ HPC 上 `~/project/electrolyte_wp2/` |
| **历史周报**（week1–week35） | `archive/historical_weeks/`（迁移前仍在 `outputs/weekNN/`） |
| **交付件**（给评审的成套材料） | `deliverables/part1`、`deliverables/part2` |
| **冻结协议定义** | `config/scientific_definitions.yaml`、`config/production_method_freeze_v1.json` |
| **论文结论** | `FINAL_CONCLUSIONS.md`、`docs/` 下各期结论报告 |
| **研究计划** | `计划.md`、`docs/65_repo_layout.md`（骨架图） |
| **全部文件怎么分类** | `docs/FILE_CLASSIFICATION_20261216.md`（机读清单 `catalog/file_inventory.csv`） |

---

## 2. 计算分类（`computations/`）

**规则：每一次计算（或每一个正在进行的部分）都必须归入下面某一类，批次用子文件夹。**

| 类别目录 | 放什么 | 对应旧位置 |
|---|---|---|
| `computations/wp0_definition/` | 量名/口径定义、迁移表 | `outputs/physics_completion/definition/` |
| `computations/wp1_method_audit/` | 独立方法审计、泛函/基组复核 | `outputs/physics_completion/method_audit/` |
| `computations/wp2_ensemble/` | **生产级 48 态系综**、候选、去重、采样、自由态、Li 态 | `outputs/physics_completion/{ensembles,candidates,production,free_states,li_states,sampling,li_motif_sampling}/` |
| `computations/wp3_redox/` | redox 三态配对计算 | `outputs/physics_completion/` 相关子目录 |
| `computations/wp4_li_coordination/` | Li⁺ 配位、前沿解析、身份证据、外部锚点 | `outputs/physics_completion/{li_coordination,frontier,state_identity,anchor,pair_evidence}/` |
| `computations/wp5_ml/` | Δ-learning、主动学习 | `outputs/physics_completion/{ml,active_learning}/` |
| `computations/wp6_explicit_solvation/` | 显式溶剂化、显式配体 | `outputs/physics_completion/{explicit_solvation,explicit_ligand}/` |
| `computations/recovery/` | 恢复/重优化/复现批次（含 strict48_v2） | `outputs/physics_completion/recovery/` |
| `computations/accounting/` | 成本、合规、收口账 | `outputs/physics_completion/{cost,compliance,closure,acl_change_ledger}/` |
| `computations/evidence/` | 跨 WP 的来源哈希与证据 | `outputs/physics_completion/provenance/` |
| `computations/_incoming/` | **收到但还没归档的 HPC 结果**（临时） | — |

---

## 3. 新计算怎么放（强制流程）

```
1. 结果从 HPC 取回    → computations/_incoming/<批次名>/
2. 校验（sha256/正常终止/频率）
3. 归档到正确类别      → computations/<wp>/<批次名>/
4. 在该批次目录写 BATCH.md：
     - 用的是什么方法/基组/溶剂
     - 有哪些腿、各自状态
     - 对应的 HPC 包名与 job id
     - 结论（成立/未成立/数据不足）
5. 更新本文件第 2 节的表格（若新增类别）
```

---

## 4. 当前在跑的计算

| 批次 | 类别 | HPC 包 | Job | 状态 |
|---|---|---|---|---|
| WP2-STRICT-48 EC reopt | `wp2_ensemble` | `hpc_strict48_v2_ec_reopt_20261210` | 5061987 | 运行中 |
| WP2-STRICT-48 DMC 复现 | `wp2_ensemble` | `hpc_strict48_v2_dmc_repro_20261210` | 5061989 | 排队 |

结果取回后 → `computations/wp2_ensemble/strict48_v2/`

---

## 5. 历史与归档

| 目录 | 内容 | 状态 |
|---|---|---|
| `archive/historical_weeks/` | week1–week35 历史载荷（7,254 文件） | **待迁移**（现仍在 `outputs/weekNN/`） |
| `archive/deliverables/` | 旧交付副本 | 待定（`deliverables/` 仍有 SHA256SUMS 锁定） |
| `outputs/` | 现有产物总目录 | 迁移期间保持不动，避免打断进行中的作业 |

---

## 6. 不要做的事

- **不要手改** `README.md`（生成器产物）
- **不要移动** `work/`（gitignored 的机器本地层，移动＝丢数据）
- **不要移动** `outputs/**/SHA256SUMS*` 覆盖的文件（哈希锁定）
- 迁移期间**不要**同时改 `outputs/` 与 `computations/` 同名内容（避免两份真相）
