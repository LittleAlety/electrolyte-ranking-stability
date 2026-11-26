# 冻结后被写文件的逐文件历史版本记录（WP0-A / t2 第 9 项补强）

**生成：** 2026-11-26 · WP0-A 证据审计
**生成脚本：** [`build_a00_v2_historical_ledger.py`](../../../scripts/production/validation/build_a00_v2_historical_ledger.py)
**自检脚本：** [`verify_a00_v2_snapshot.py`](../../../scripts/production/validation/verify_a00_v2_snapshot.py) → `SNAPSHOT_INTEGRITY_VERIFY.json` = **PASS**
**冻结基准：** `outputs/physics_completion_v2/a00_v1_3/A00_validation.json` 的 `generated_at_utc = 2026-11-22T15:44:59Z`；同批 `A00_evidence_manifest.csv` 是各文件在冻结时刻的 sha256 / 字节数。

> 本文件与 `HISTORICAL_BYTES_STATUS.json` **并存**。后者保留原样（append-only，未改写），其结论在本账本里被细化并更正 4 处（见 §2）。

---

## 0. 一句话

冻结后被写过的文件是 **20 个**（不是 18 个）：其中**字节真的变了 7 个**、**字节完全相同的确定性重写 8 个**、**冻结后新建 5 个**。因此失效的 claim 引用是 **16/51 对、15 条主张**（不是「6/26」）。旧字节**不可回滚**；但被点名的 6 条主张的 anchor 全部仍在，字节漂移没有带走语义。

---

## 1. owner 四问的直接回答

| 问 | 实测答案 | 证据 |
|---|---|---|
| **何时** | 两波。**A 波** 2026-11-24 07:41:27–07:42:33 (+08:00)；**B 波** 2026-11-24 21:51:11–21:51:13 (+08:00)。另有 2 个文件是 2026-11-23 02:32–02:33 冻结后新建 | `HISTORICAL_REWRITE_LEDGER.csv` 的 `mtime_local` 列；逐行可复算 |
| **被谁** | 两波都落在**同一个工作会话**：git 作者记录为 `LittleAlety`（`228dda8`，2026-11-24 21:17:53 +08:00）。**逐文件作者不可考**——`work/` 在 `.gitignore:76 work/*` 下，git 里没有这些路径的任何记录，也没有 per-file 作者元数据。波次归属由**同批落盘的写入者脚本**推断：A 波 = `freeze_tegdme_c030_opt.py` + `build_c030_freq_recovery.py`（TEGDME C030 的 Opt 冻结与频率恢复）；B 波 = `run_all_checks.py`（14 个产物与它的 BUILDERS/VERIFIERS 列表逐一对应） | `git log`；`.gitignore:76`；`run_all_checks.py` 的 BUILDERS 列表 |
| **内容差异** | 旧字节不存在，**只能给"字节数差 + 被引 anchor 是否仍在"**（§4）。7 个文件字节变了：`CLAIM_LEDGER.csv` +18,398 B、`FINAL_VERDICT.json` +12,723 B、`README.md` +935 B、`INVENTORY_CHECK.csv` +208 B、`INVENTORY_CHECK_summary.json` ±0、`FINAL_CONCLUSIONS_20261117.md` ±0、`CROSSDOC_CONSISTENCY.csv` ±0。**±0 但有变化 = 同位替换**，不是追加 | `HISTORICAL_REWRITE_LEDGER.csv` 的 `frozen_bytes / current_bytes / size_delta` |
| **能否回滚** | **不能回滚到冻结字节。** 理由三条，均可复核：① `work/` 未被 git 跟踪（`git ls-files work/evidence18_strict_closure_20261116_codex` = 0）；② `git log --all` 对 `FINAL_VERDICT.json` / `README.md` 无任何提交；③ 本机无镜像（`成果输出（part2）/`、`_local/`、`_staging/`、`deliverables/` 均无副本）。**且未用摘要重建任何旧字节。** 能做的只有**向前重建**（`run_all_checks.py` 重建出的是**冻结后**内容，不是冻结内容） | §5 |

---

## 2. 对既有记录的 4 处更正

| # | 既有记录（`HISTORICAL_BYTES_STATUS.json` / A00-v2 / R2） | 实测 | 影响 |
|---|---|---|---|
| 1 | 「18 个文件被重写」 | 18 = **15 个重写 + 3 个新建**；另有 2 个 `SN_*_ENSEMBLE_V2.json` 是 2026-11-23 冻结后新建、**不在 18 内** | 总数应为 **20**；把新建算进"重写"会夸大历史字节丢失的范围 |
| 2 | 「18 个文件在 2026-11-24 07:42 被重写」 | A 波（07:41–07:42）只写 4 个；**14 个在 B 波 21:51** | 21:51 这一波在冻结**提交之后**，说明冻结提交没有锁住 `work/`；风险归因要写两波 |
| 3 | 「6/26 主张 pin 失效」 | 按 A00-v1.3 矩阵的**逐对引用**：**51 对里 32 对完好 / 16 对漂移**（`FINAL_VERDICT.json` 被 14 条主张引用、`README.md` 被 2 条，去重 **15 条主张**） | 「6/26」只数了「以该文件为**声明源**」的那几条；引用层面受影响的主张是 15 条 |
| 4 | A00-v2 报告 §8 称 `historical_reconciliation/` 含 `source_hash_reconciliation.csv` | 该文件实际在 `outputs/physics_completion_v2/a00_v2/` 下；本目录原本只有 `HISTORICAL_BYTES_STATUS.json` | 读者按报告路径找不到文件；本次已在本目录补齐逐文件账本 |

**新发现（R2 未见到）：** `FINAL_VERDICT.json` 发生了**第二次漂移** —— `56e42784`（冻结）→ `14dc460e`（2026-11-24 07:42，R2 记录值）→ **`f82896ff`（2026-11-24 21:51，现值）**。R2 的 `14dc460e…` 现在也不成立了。

---

## 3. 逐文件表（20 行，与 `HISTORICAL_REWRITE_LEDGER.csv` 同源）

分类口径：**只看 sha256**（对比冻结清单），mtime 只用来判波次。

| # | 文件（`work/evidence18_strict_closure_20261116_codex/`） | 分类 | 波次 / 时刻 (+08:00) | 字节 冻结→现在 | Δ | 受影响主张 |
|---|---|---|---|---:|---:|---|
| 1 | `SN_LIM2PLUS_ENSEMBLE_V2.json` | 冻结后新建 | 11-23 02:32:27 | — → 647 | — | — |
| 2 | `SN_D2_ENSEMBLE_IMPACT.json` | 冻结后新建 | 11-23 02:33:09 | — → 816 | — | — |
| 3 | `freeze_tegdme_c030_opt.py` | 冻结后新建 | A 07:41:27 | — → 3,859 | — | — |
| 4 | `TEGDME_C030_OPT_FROZEN.json` | 冻结后新建 | A 07:41:29 | — → 1,347 | — | — |
| 5 | `build_c030_freq_recovery.py` | 冻结后新建 | A 07:42:09 | — → 4,705 | — | — |
| 6 | `README.md` | **重写·字节变** | A 07:42:33 | 31,450 → 32,385 | +935 | C16, C17 |
| 7 | `CLAIM_LEDGER.csv` | **重写·字节变** | B 21:51:11 | 268,830 → 287,228 | +18,398 | — |
| 8 | `FINAL_CONCLUSIONS_20261117.md` | **重写·字节变** | B 21:51:11 | 44,034 → 44,034 | 0 | — |
| 9 | `FINAL_VERDICT.json` | **重写·字节变** | B 21:51:11 | 162,895 → 175,618 | +12,723 | C04,C05,C06,C07,C08,C10,C11,C12,C13,C14,C15,C16,C18,C19 |
| 10 | `CROSSDOC_CONSISTENCY.csv` | **重写·字节变** | B 21:51:12 | 5,386 → 5,386 | 0 | — |
| 11 | `CROSSDOC_CONSISTENCY_summary.json` | 重写·字节同 | B 21:51:12 | 486 → 486 | 0 | — |
| 12 | `INVENTORY_CHECK.csv` | **重写·字节变** | B 21:51:12 | 10,247 → 10,455 | +208 | — |
| 13 | `INVENTORY_CHECK_summary.json` | **重写·字节变** | B 21:51:12 | 338 → 338 | 0 | — |
| 14 | `THRESHOLD_COUNTS_RECONCILIATION.csv` | 重写·字节同 | B 21:51:12 | 623 → 623 | 0 | — |
| 15 | `THRESHOLD_COUNTS_RECONCILIATION_summary.json` | 重写·字节同 | B 21:51:12 | 571 → 571 | 0 | — |
| 16 | `COMPLIANCE_CHECK.csv` | 重写·字节同 | B 21:51:13 | 5,682 → 5,682 | 0 | — |
| 17 | `COMPLIANCE_CHECK_summary.json` | 重写·字节同 | B 21:51:13 | 356 → 356 | 0 | — |
| 18 | `SOURCE_PATH_CHECK.csv` | 重写·字节同 | B 21:51:13 | 5,518 → 5,518 | 0 | — |
| 19 | `SOURCE_REGISTRY_CHECK.csv` | 重写·字节同 | B 21:51:13 | 5,692 → 5,692 | 0 | — |
| 20 | `SOURCE_REGISTRY_CHECK_summary.json` | 重写·字节同 | B 21:51:13 | 319 → 319 | 0 | — |

> 「重写·字节同」= 写入者又跑了一遍，但产物字节与冻结时**完全一致**（确定性重建）。它不丢失证据，但它**证明了写入者当时是活的**——这正是"该目录不得再有写者"这条建议要防的东西。

---

## 4. 内容差异能说到什么程度（不做假）

**不可得：** 冻结前字节。三者都不存在（工作树、git 历史、备份），所以**任何"逐行 diff"都是伪造**，不做。

**可得：** ① 字节数差（上表 Δ）；② 被引 anchor 是否仍在（下表）。anchor 复核只覆盖 R2/A00-v2 点名的 6 条（C10–C16），其余 9 条的语义重判属 A02，不属 WP0。

| 主张 | 被引文件 | 冻结 pin | 现值前缀 | pin 状态 | 被引 anchor | anchor 是否仍在 |
|---|---|---|---|---|---|---|
| C10 | `FINAL_VERDICT.json` | `56e42784681a5378` | `f82896ff8a036d69` | **漂移** | `TOP2_STABLE_THIRD_UNRESOLVED` / `2.906` / `3.851` | **在**（1 / 3 / 3 处） |
| C11 | `FINAL_VERDICT.json` | `56e42784681a5378` | `f82896ff8a036d69` | **漂移** | `13.153` | **在**（4 处） |
| C12 | `FINAL_VERDICT.json` | `56e42784681a5378` | `f82896ff8a036d69` | **漂移** | `0.001083` / `0.921884` / `0.966601` | **在**（4 / 1 / 1 处） |
| C14 | `FINAL_VERDICT.json` | `56e42784681a5378` | `f82896ff8a036d69` | **漂移** | `DMC-EC` / `0.19` | **在**（1 / 2 处） |
| C15 | `FINAL_VERDICT.json` | `56e42784681a5378` | `f82896ff8a036d69` | **漂移** | `9.117` / `26.106` | **在**（5 / 2 处） |
| C16 | `README.md` | `795d9422e11bf332` | `97419bc725751855` | **漂移** | `80 个唯一成员` / `98 个评估候选` / `18 个 QC` | **在**（各 1 处） |
| C10/C14/C15 | `CLOSURE_REPORT_20261117.md` | `9cdbf68fde260403` | `9cdbf68fde260403` | 完好 | — | — |

**结论：** 漂移是**字节层**的，不是**主张层**的——被点名的 6 条主张，其被引语义在现行字节里都能找到。所以「A00-12 每条引用与冻结时逐字节相同」这句**已不成立**（字节锚点失效），但「6 条主张因此不成立」**也不成立**（语义未丢）。这两句话必须分开说。

---

## 5. 为什么不可回滚（可复核）

| 检查 | 命令 | 实测 |
|---|---|---|
| `work/` 是否受版本控制 | `git ls-files work/evidence18_strict_closure_20261116_codex` | **0 个文件** |
| 是否有历史提交 | `git log --all -- work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json` | **空** |
| 忽略规则 | `sed -n '76,79p' .gitignore` | `work/*`（仅 3 个白名单例外，均不涉及本目录） |
| 本机镜像 | 在 `成果输出（part2）/`、`_local/`、`_staging/`、`deliverables/` 搜 `FINAL_VERDICT.json` / `FINAL_CONCLUSIONS_20261117.md` / `CLAIM_LEDGER.csv` | **无副本** |
| 是否用摘要重建 | 脚本内 `not_attempted` | **未重建**（重建出来的不会是原字节） |

**修法建议（给 Lead 决策，不是本任务能自行做的事）：**
1. 把 `work/evidence18_strict_closure_20261116_codex/` 由 `work/*` 豁免出来（或整体迁到 `evidence/`），纳入版本控制——72 源文件已经这么做了，这批权威引用的处置应当一致。
2. 若要重取冻结：**先静止工作树**（`run_all_checks.py` 不得在冻结窗口内被触发），再取清单；本次 B 波就是"冻结提交后又跑了一次全量重建"。
3. 已漂移的 6 条主张：**加"引用已漂移"标记**，不得用新文件冒充旧锚点；`A00-12` 降级。

---

## 6. 复现与自检

```bash
cd 电解液溶剂HB-Code
# 生成 / 刷新账本（默认写入 evidence/source_snapshots/snapshot_20261124/historical_reconciliation/）
./.venv/Scripts/python.exe -B scripts/production/validation/build_a00_v2_historical_ledger.py
# 自检：72 源快照 + 账本稳定性
./.venv/Scripts/python.exe -B scripts/production/validation/verify_a00_v2_snapshot.py
# 期望：snapshot_sums_72 PASS(72) / snapshot_manifest_72 PASS(72)
#       historical_ledger_stability PASS(20) / claim_pin_record_stability PASS(48+3 skipped)
#       VERDICT: PASS
```

自检若报 `historical_ledger_stability` 的 `rewritten_again` 非空 ⇒ **有人又写了 `work/evidence18…`**，账本必须更新并上报，不得当作 PASS 继续。

---

## 7. 状态声明（不得传播）

- `EVIDENCE_RECORD_AUDIT` 仍为 **HOLD**。本条只把不确定性写清，**不把它升级为 PASS**。
- `CHEMICAL_IDENTITY_AUDIT = PASS` 是**另一个审计**，**不得**因为本条通过就传播成记录层 PASS。
- 未提交任何 HPC / ORCA / xTB；未改写任何冻结阈值、正式生产表、历史审计文件；未删除任何失败分子或状态。
