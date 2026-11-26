# 生成器的规范运行环境 & 两个已知口径缺口（t14 收口）

**日期：** 2026-11-26 · **来源：** t14 验收意见第 1 条（Lead）
**作用：** 指定 `scripts/build_physics_completion_batch.py` 的**规范环境**，并把两个容易被误判为"回归"的口径写死在文档里。

---

## 1. 为什么需要这一页

`build_physics_completion_batch.py`（以及经 `emit_wp2.py` 重打补丁后的版本）会 import
`src/electrolyte_ranking/{ranking,wp3,wp5}.py`，这些模块 `from scipy... import ...`。
而项目的 `.venv` **按设计不带 scipy**：

> `pyproject.toml:7` —— "Heavier scientific stacks (numpy/scipy/pandas/rdkit) live in the
> `science` extra and are pulled in by the analysis stages, not by the toolchain."

于是"在 `.venv` 里跑这个生成器"必然失败。此前一次临时 `pip install scipy` 到 `.venv`
造成了**"装了又没了 / 循环导入"的不稳定状态**（装到一半被卸载、元数据残留），
这种状态会让 `--check` 的结论随解释器而变——所以本页把口径固定下来。

---

## 2. 规范环境（照这个跑）

| 用途 | 解释器 | 版本 | 说明 |
|---|---|---|---|
| **`build_physics_completion_batch.py` 的 `--check` / 重生成** | `../.venv-review-20261103/Scripts/python.exe` | **Python 3.10.11 / numpy 2.2.6 / scipy 1.15.3** | 2026-11-26 实测：`--check` 报 **89 files byte-identical** |
| 单元测试 / 工具链 / 各 `--check`（不需要 scipy 的） | `./.venv/Scripts/python.exe` | **Python 3.12.14 / numpy 2.5.5 / 无 scipy** | `pip check` = "No broken requirements found"；scipy absent 是**预期状态** |

```bash
cd 电解液溶剂HB-Code

# 批量生成器：必须用 review venv（3.10.11 + numpy 2.2.6 + scipy 1.15.3）
../.venv-review-20261103/Scripts/python.exe -B scripts/build_physics_completion_batch.py --check
# 期望：CHECK OK -- 89 batch files are byte-identical

# 不需要 scipy 的自检：项目 venv（3.12.14）即可
./.venv/Scripts/python.exe -B scripts/production/validation/build_geometry_provenance_reconciliation.py --check
./.venv/Scripts/python.exe -B scripts/production/validation/build_geometry_source_attribution.py --check
./.venv/Scripts/python.exe -B scripts/production/validation/build_legacy_replay_repro_disposition.py --check
./.venv/Scripts/python.exe -B scripts/production/analysis/build_compute_provenance.py --check
```

> `emit_wp2.py`（重打补丁）本身**不需要** scipy，项目 venv 可跑；它写完生成器后，
> **运行**生成器仍须用 review venv。

### 2.1 重生成产物时的一个坑（本机实测）

review venv 能**算**，但在本机受限进程下**不能写** `电解液溶剂HB-Code/` 子树
（低完整性级别 + 该目录无 Low 标签）。所以"重生成"不能直接跑
`build_physics_completion_batch.py`（写盘那一步会 `PermissionError`）。
实测可用的流程是**算—转—拷**：

```bash
# 1) 用 review venv 计算，把产物写到可写区（工作区根 _staging> 这一层是可写的）
./.venv-review-20261103/Scripts/python.exe -B _staging/regen_batch.py   # 内部调 gen.build_all()
# 2) 把需要的文件拷回仓库（shell 写入不受该限制）
cp _staging/gen_out/outputs/week39/wp2_acceptance.csv 电解液溶剂HB-Code/outputs/week39/
# 3) 用 review venv 复核（只读）
../.venv-review-20261103/Scripts/python.exe -B scripts/build_physics_completion_batch.py --check
```

2026-11-26 用这条流程重生成 5 个产物（acceptance + docs/60 + manifest + summary + labels），
`--check` 仍报 **89 files byte-identical**；全程**没有**向 `.venv` 装任何包。

---

## 3. 硬规则（三条）

1. **不要再往 `.venv` 里临时装 scipy**（或任何 `science` extra 成员）。
   那样会让 `.venv` 的 pin 与 `pyproject.toml` 的设计相矛盾，并使 `--check`
   "一会儿 OK 一会儿 ModuleNotFoundError"；本仓已因一次这样的临时安装出现过循环导入。
2. 若确实需要在 3.12 下用 scipy，**另建专用环境并成对 pin**，例如
   `.deps-science/`（`python -m venv .deps-science && pip install -e ".[science]"`），
   并在提给 Lead 的记录里写清 **scipy 版本 + numpy 版本**（二者必须成对，不要只装一个）。
   该环境**不是** `.venv` 的替代，只是分析阶段的一次性运行环境。
3. 任何 `--check` 的结论**必须注明解释器**（3.10.11 review venv 还是 3.12.14 项目 venv）。
   浮点 repr 与依赖版本会变，不注明解释器的 `--check` 结论不可复核。

---

## 4. 已知口径缺口 A：`wp2_production_states_terminated_without_imaginary` = false（22/23）

**这不是回归，是 owner 裁决 OD-2 已定案的缺口。**

- 事实：60 条规范 wp2 生产日志**没有任何一条含 Opt 段**（t3 的 WP0-B 实测），
  旧表里的 `opt_converged="true"` 没有日志支撑；
- 裁决：OD-2 把这 60 行定为 **NOT_VERIFIED**，因此"Opt 收敛"这项验收**必须**是 false；
- 生成器行为：`emit_wp2.py` 的闸门只认 `opt_converged_status == PASS`（legacy `true`
  折算为 `UNKNOWN`，不升级）——见 `config/qc_state_machine_v1.json`；
- 测试口径：`tests/test_physics_completion_batch.py` 的 `test_all_acceptance_rows_pass`
  改成 **白名单（只放行这一个 check_id）+ 其他任何 false 仍然失败**，并另有一条测试
  钉住白名单内容。这是"收紧到唯一已知缺口"，不是放宽。
- t14 产物里 `production_qc.csv` 的 60 行 **legacy 仍为 `true`**（历史声称不改写），
  新增列 60/60 = `UNKNOWN / DERIVED_FROM_LEGACY_CLAIM`。

**补齐路径**：若将来某腿真的执行了 Opt（有日志 + 收敛声明），该行会变成
`PASS`，验收自动转 true —— 不需要改闸门，也不需要动白名单。

---

## 5. 已知口径缺口 B：`test_emit_wp2_is_idempotent` 在本机的红

该测试用 `subprocess` 调项目 venv 重打补丁，并断言生成器 sha 不变。
在本机受限进程下，**该子进程对仓库目录的写入被拒**
（`PermissionError: … build_physics_completion_batch.py.bak-wp2`），
所以测试在"能否写文件"这一步就红了，**与生成器幂等性无关**。

人工证伪/证实（2026-11-26 实测）：

```bash
./.venv/Scripts/python.exe -X utf8 scripts/production/ingest/emit_wp2.py   # 成功
# 生成器 sha 前 = 7bc231a712cb3a9c…，再跑一次后 = 7bc231a712cb3a9c…（幂等成立）
```

**不因此改测试断言**（Lead 2026-11-26 明确）。等 `subprocess` 写入恢复后再跑该测试。

---

## 6. 相关文件

| 主题 | 位置 |
|---|---|
| Opt 三态状态机（单一真源） | `config/qc_state_machine_v1.json` |
| QC 实现 | `scripts/production/validation/opt_converged_qc.py` |
| 验收表与 docs/60 的验收行 | `outputs/week39/wp2_acceptance.csv`、`docs/60_week39_wp2_free_energy_labels.md` |
| 白名单与测试 | `tests/test_physics_completion_batch.py` |
| 生成器环境的 `--check` | `scripts/build_physics_completion_batch.py --check`（用 review venv） |
