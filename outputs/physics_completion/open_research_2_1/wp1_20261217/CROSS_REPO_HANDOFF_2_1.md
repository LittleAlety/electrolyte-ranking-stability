# CROSS_REPO_HANDOFF_2_1 — 分子身份、描述符与泄漏审计

- 日期：2026-12-17；Repo B 只读锚点：`617be6c`；零新计算
- 文件：`core239_microphysics.csv`（239）、`w21_246_microphysics.csv`（246）、`cross_repo_identity_union.csv`（360）、`descriptor_provenance.csv`、`descriptor_applicability_domain.csv`、`identity_conflicts.csv`、`feature_leakage_audit.md`。

## 身份核验

- CORE239 ∩ W21-246 = **125**，并集 360（与历史 360 一致）。
- 125 个重合分子的 InChIKey 与 RDKit 标准 InChIKey 全部一致；形式电荷全部一致；4 个名称同义词、1 个 tautomer/SMILES 表示冲突、27 个 W21 salt/ion pair + 1 个 neutral metal complex（CORE 无多组分）。
- `identity_conflicts.csv` 逐条列出冲突类型、严重度与处理建议。

## 使用规则

1. 以 InChIKey 为 join key；`name` 不能当唯一键。
2. `target_*` 列（实验 ε 等）绝不作特征；只作标签。
3. 不要混用不同几何/方法/环境列：SP 是 GFN2 几何，Opt 是 ORCA 几何；GFN2/ALPB 的介电介质是固定模型参数，不是目标分子的实验 ε。
4. `gfn2_state_legal_gas`、`gfn2_EA_*` 为 D/不可靠标签；不得直接用于还原稳定性预测。
5. salt/ion pair（`identity_class=salt_or_ion_pair`）与 neutral metal complex（`neutral_complex_disconnected`）均与中性单分子分开；`eligible_neutral_single` 仅 W21 表提供。
6. `OHLUUHNLEMFGTQ-UHFFFAOYSA-N` 的 tautomer 冲突未解决前，不合并其几何/电子态。

## 适用域

- ORCA/GFN2/B3LYP 描述符、W21 GFN2 轨道/氧化还原/Li 位移的适用域与失效条件见 `descriptor_applicability_domain.csv`；证据等级沿用 2.0（B/C/D），外部独立验证仅排序链（A）。
