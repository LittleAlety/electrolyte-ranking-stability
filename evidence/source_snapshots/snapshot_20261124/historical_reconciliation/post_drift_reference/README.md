# 漂移后参考快照（post-drift reference）— **不是**冻结时刻的字节

**生成：** 2026-11-26（t12 / WP0-A2）· WP0 证据审计
**性质：** **漂移后参考快照**。它记录的是"2026-11-26 生成时刻 `work/evidence18_strict_closure_20261116_codex/` 里这 20 个文件的现状字节"，**不是**冻结时刻（2026-11-22T15:44:59Z）的字节。

> ## ⚠️ NO_PRE_FREEZE_BYTES
>
> **pre-freeze 字节不可恢复。** 冻结前的原始字节在三处都不存在：① `work/` 未被 git 跟踪（`git ls-files work/evidence18_strict_closure_20261116_codex` = 0 个文件）；② `git log --all` 对这些路径无任何提交；③ 本机无镜像（`成果输出（part2）/`、`_local/`、`_staging/`、`deliverables/` 均无副本）。
>
> 因此**禁止**把本目录当作"还原了冻结前内容"使用，也**禁止**用本目录的字节去覆盖任何冻结 pin、`frozen_sha256`、`A00_evidence_manifest.csv` 或历史结论。本目录**只**用来回答一个问题：**"2026-11-26 之后，`work/` 里这 20 个文件有没有再被人写过？"**

---

## 1. 为什么需要它

`work/` 在 `.gitignore` 的 `work/*` 下，`run_all_checks.py` 每次全量重建都会重写这些产物，于是"冻结后仍被写"这件事**无法被 git 发现**（详见 `../HISTORICAL_REWRITE_LEDGER.md`）。把本快照放进 `evidence/`（受版本控制、`.gitattributes` 的 `evidence/** -text` 不做换行归一化）之后，同一个问题就可以被自动检测：`scripts/production/validation/verify_a00_v2_snapshot.py` 的 `post_drift_reference_drift` 检查项逐文件对比 `work/` 现状与 `files/`，任何差异列入 **`drifted_since_reference`**。

这是**检测**，不是**冻结**：它追不回旧字节，只能让"又写了一次"这件事在自检里显形，而不是静默。

---

## 2. 布局

```
post_drift_reference/
├── README.md      ← 本文件（快照说明，不是被快照的证据）
├── SHA256SUMS     ← 20 行，sha256sum 格式，路径为 files/<文件名>
└── files/         ← 20 个字节副本（与账本 current_sha256 逐一相等）
```

**为什么用 `files/` 子目录：** 被快照的 20 个文件里本身就有一个叫 `README.md`（`work/` 下那份 32,385 字节的工程 README）。若不隔一层，本说明就会与它同名冲突。现在两份 README 各归其位：`README.md` 是本说明，`files/README.md` 是证据副本。

---

## 3. 内容与选取规则

- `SHA256SUMS` — 20 行，在本目录下 `sha256sum -c SHA256SUMS` 应 **20/20 OK**。
- 20 个文件 — 与 `../HISTORICAL_REWRITE_LEDGER.csv` 的 20 行**一一对应**（同一 `current_sha256`）。

**选取规则（刻意的，不是"整目录快照"）：** 只取 `HISTORICAL_REWRITE_LEDGER.csv` 记录的 20 个文件。`work/evidence18_strict_closure_20261116_codex/` 目录里现有 **248 个文件**，其余 228 个不在本快照范围内——它们既不在冻结清单、也没有被账本点名，给它们做快照会制造"整目录都已认证"的错觉。

分类（口径只看 sha256，见账本 §3）：冻结后新建 5 个、重写且字节真的变了 7 个、重写但字节完全相同的确定性重建 8 个。

---

## 4. 生成方式（可复现）

在 `电解液溶剂HB-Code/` 下执行（**只**读账本 + 复制字节，不做任何解释或改写）：

```bash
./.venv/Scripts/python.exe - <<'PY'
import csv, hashlib, os, shutil
DEST   = "evidence/source_snapshots/snapshot_20261124/historical_reconciliation/post_drift_reference"
FILES  = os.path.join(DEST, "files")
LEDGER = "evidence/source_snapshots/snapshot_20261124/historical_reconciliation/HISTORICAL_REWRITE_LEDGER.csv"
os.makedirs(FILES, exist_ok=True)
rows = list(csv.DictReader(open(LEDGER, encoding="utf-8")))
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""): h.update(c)
    return h.hexdigest()
lines = []
for r in rows:
    src = r["rel_path"].replace("/", os.sep)
    dst = os.path.join(FILES, r["basename"])
    shutil.copyfile(src, dst)                      # 字节复制，不做换行转换
    got = sha(dst)
    assert got == r["current_sha256"], (r["basename"], got, r["current_sha256"])
    lines.append("%s  files/%s" % (got, r["basename"]))
open(os.path.join(DEST, "SHA256SUMS"), "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
PY
cd evidence/source_snapshots/snapshot_20261124/historical_reconciliation/post_drift_reference
sha256sum -c SHA256SUMS        # 期望：20 行全部 OK
```

复制时用 `shutil.copyfile`（二进制读、二进制写），**不**经文本模式，所以 CRLF/LF 不会被改写；每一份复制后立即用 sha256 与账本 `current_sha256` 断言相等，不等就中止。

---

## 5. 本快照**不是**什么（防止被误读）

| 容易的误读 | 事实 |
|---|---|
| "冻结前字节被找回来了" | **没有**。这是 2026-11-26 的现状字节，见顶部 `NO_PRE_FREEZE_BYTES`。 |
| "这 20 个文件已经重新认证 PASS" | **没有**。`EVIDENCE_RECORD_AUDIT` 仍为 **HOLD**；本快照只提供"之后有没有再被写"的基线。 |
| "整目录 248 个文件都已快照" | **没有**。只含账本点名的 20 个。 |
| "可以拿它替换冻结 pin / `frozen_sha256`" | **禁止**。那会把"漂移后"洗成"冻结时"，正是本快照要防的错误。 |
| "`drifted_since_reference` 非空 = 本快照过期、应重生成" | **不是**。非空表示**`work/` 又被写了**，必须先上报并更新 `HISTORICAL_REWRITE_LEDGER.md`；**不得**直接覆盖本目录把差异洗掉。 |

---

## 6. 之后有人写 `work/` 时怎么办

1. `verify_a00_v2_snapshot.py` 的 `post_drift_reference_drift.drifted_since_reference` 会列出被改的文件（与 `historical_ledger_stability.rewritten_again` 并列显示）。
2. 按 `HISTORICAL_REWRITE_LEDGER.md` §"证据放置规则"处置：**先上报**，把新的 `current_sha256 / mtime / 波次` 写进账本，再决定是否刷新本快照。
3. 刷新本快照属于**证据变更**，必须同时更新 `SHA256SUMS`、本 README 的日期与选取规则说明，并在账本里留下一次"参考基线更新"记录。**静默覆盖是禁止的。**
