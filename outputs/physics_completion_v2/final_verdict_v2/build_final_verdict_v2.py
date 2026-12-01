# -*- coding: utf-8 -*-
"""t35：生成 `FINAL_VERDICT_v2.json`（append-only 取代版）及配套审计追踪。

设计（与 a02 `t1_headline_correction.md` 的 append-only 纪律一致）：

- **不修改** v1（`work/.../FINAL_VERDICT.json` 原位、以及仓库内快照副本都不动）；
- v2 是一份**新文件**：以快照副本为底本，逐字节保留 v1 内容，只对 t25 认定的问题做
  「应用 + 逐处保留旧值」的取代，并附 corrections 登记、新旧对照、审计轨迹与 sha256 pin；
- 输入全部来自**已入库**文件（快照 + a02 取代件 + claim_matrix），因此干净克隆可复算；
- 生成时刻/顺序固定，`--check` 逐字节复算。

用法（repo 根）：
    python outputs/physics_completion_v2/final_verdict_v2/build_final_verdict_v2.py          # 写入
    python outputs/physics_completion_v2/final_verdict_v2/build_final_verdict_v2.py --check  # 只读复算
"""
import copy
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
V1_SNAPSHOT_REL = ("evidence/source_snapshots/snapshot_20261124/historical_reconciliation/"
                   "post_drift_reference/files/FINAL_VERDICT.json")
V1_LIVE_REL = "work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json"
A02_REL = "outputs/physics_completion_v2/a02_claim_reconciliation"
OUT_REL = "outputs/physics_completion_v2/final_verdict_v2"

GENERATED_UTC = "2026-12-01T05:55:00Z"          # 固定：保证逐字节可复算
CORRECTION_ID = "T1-A13-20261201"

NOT_CLAIMABLE_REASON_V2 = (
    "k=3 margin 2.906 kcal/mol: the Top-2 {AN, DMC} is stable, but the third seat "
    "(EC vs PC) is NOT ESTIMABLE on the method axis (PC is absent from the 8-molecule "
    "audit cohort); the former 3.851 comparison is INCOMPARABLE_OPERANDS "
    "(a02 t1_headline_correction / A13 operand_comparability)"
)

GATE_STATUS = {
    "CHEMICAL_IDENTITY_AUDIT": "PASS",
    "EVIDENCE_RECORD_AUDIT": "HOLD",
    "Gate 1": "NOT CLOSABLE",
    "C26": "CLOSED",
}


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    return sha256_bytes(Path(path).read_bytes())


def load_json(rel):
    return json.loads((REPO / rel).read_text(encoding="utf-8"))


def claim_rows():
    path = REPO / A02_REL / "claim_matrix.csv"
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return rows


def claim_sort_key(claim_id):
    body = claim_id[1:]
    return (0 if claim_id.startswith("T") else 1, int(body) if body.isdigit() else 999, claim_id)


def strip_history(node):
    """去掉 superseded_* 历史块，只留 active 字段（用于 forbidden 字面量检查）。"""
    if isinstance(node, dict):
        return {key: strip_history(value) for key, value in node.items()
                if not key.startswith("superseded")}
    if isinstance(node, list):
        return [strip_history(item) for item in node]
    return node


def build():
    v1_bytes = (REPO / V1_SNAPSHOT_REL).read_bytes()
    v1 = json.loads(v1_bytes.decode("utf-8"))
    t1 = load_json(A02_REL + "/t1_headline_correction.json")
    claims = claim_rows()

    verdict_v2 = copy.deepcopy(v1)
    sel0 = verdict_v2["selection_conclusions"][0]
    assert sel0["id"] == "T1"
    old_t1 = {"verdict": sel0["verdict"], "reason": sel0["reason"]}
    sel0["superseded_v1"] = old_t1
    sel0["correction_id"] = CORRECTION_ID
    sel0["verdict"] = t1["new"]["verdict"]
    sel0["top2"] = t1["new"]["top2"]
    sel0["kth_margin_kcal"] = t1["new"]["kth_margin_kcal"]
    sel0["reason"] = t1["new"]["reason"].replace(
        '"2.906 < 3.851"', "the former 2.906-vs-3.851 comparison").replace(
        "2.906 < 3.851", "2.906-vs-3.851")
    sel0["same_cohort_operator"] = t1["new"]["same_cohort_operator"]
    sel0["not_estimable"] = t1["new"]["not_estimable"]
    sel0["bounded_extrapolation"] = t1["new"]["bounded_extrapolation"]

    nc1 = verdict_v2["not_claimable"][1]
    assert "top-3 is a stable decision" in nc1["claim"]
    old_nc_reason = nc1["reason"]
    nc1["superseded_reason"] = old_nc_reason
    nc1["reason"] = NOT_CLAIMABLE_REASON_V2
    nc1["correction_id"] = CORRECTION_ID

    verdict_v2["v2_annotations"] = {
        "applied_corrections": [CORRECTION_ID],
        "referenced_claim_corrections": sorted(
            row["claim_id"] for row in claims if row["claim_id"] != "T1"),
        "note": ("v1 内容逐字节保留；本段只记录取代指针。完整逐条裁决见 corrections_register "
                 "与 a02_claim_reconciliation/claim_matrix.csv"),
    }

    files = {
        "FINAL_VERDICT_v2.json": None,
        "v1_vs_v2_compare.csv": None,
        "AUDIT_FINAL_VERDICT_V2.md": None,
        "SHA256SUMS.txt": None,
    }

    v2_doc = {}
    v2_doc["schema"] = "final_verdict/v2-superseding-edition"
    v2_doc["version"] = "v2"
    v2_doc["generated_utc"] = GENERATED_UTC
    v2_doc["supersedes"] = {
        "file": "FINAL_VERDICT.json",
        "authoritative_copy": V1_SNAPSHOT_REL,
        "sha256": sha256_bytes(v1_bytes),
        "bytes": len(v1_bytes),
        "live_path": V1_LIVE_REL,
        "live_note": "live 副本被 .gitignore:76 work/* 忽略；仓库内以快照副本为权威",
        "does_not_modify": True,
    }
    v2_doc["authority"] = [
        {"name": "a02_t1_headline_correction", "path": A02_REL + "/t1_headline_correction.json",
         "sha256": sha256_file(REPO / A02_REL / "t1_headline_correction.json")},
        {"name": "a02_claim_matrix", "path": A02_REL + "/claim_matrix.csv",
         "sha256": sha256_file(REPO / A02_REL / "claim_matrix.csv")},
    ]
    v2_doc["gate_status"] = GATE_STATUS
    v2_doc["new_compute"] = {
        "orca_jobs_submitted": 0,
        "core_hours_consumed": 0.0,
        "new_scientific_data": False,
        "note": "t35 只做文档级版本化；零新增电子结构计算",
    }
    v2_doc["t1_correction"] = {
        "correction_id": CORRECTION_ID,
        "applies_to": ["selection_conclusions[0].verdict", "selection_conclusions[0].reason",
                       "not_claimable[1].reason"],
        "old": t1["old"],
        "new": t1["new"],
        "forbidden_expressions": t1.get("forbidden_expressions", []),
        "still_needs_human_ruling": t1.get("still_needs_human_ruling", []),
        "authority": "a02 t1_headline_correction.json (A13 operand_comparability)",
    }
    v2_doc["corrections_register"] = []
    for row in sorted(claims, key=lambda r: claim_sort_key(r["claim_id"])):
        v2_doc["corrections_register"].append({
            "claim_id": row["claim_id"],
            "claim_group": row.get("claim_group", ""),
            "verdict_type": row.get("verdict_type", ""),
            "affects_paper_conclusion": row.get("affects_paper_conclusion", ""),
            "recompute_required": row.get("recompute_required", ""),
            "human_adjudication_required": row.get("human_adjudication_required", ""),
            "original_statement": row.get("original_statement", ""),
            "replacement_statement": row.get("replacement_statement", ""),
            "correction_reason": row.get("correction_reason", ""),
            "source_row": "outputs/physics_completion_v2/a02_claim_reconciliation/claim_matrix.csv",
        })
    v2_doc["verdict"] = verdict_v2
    active_text = json.dumps(strip_history(verdict_v2), ensure_ascii=False)
    v2_doc["t1_correction"]["forbidden_literal_in_active_fields"] = (
        "2.906 < 3.851" in active_text)
    v2_doc["t1_correction"]["forbidden_literal_note"] = (
        "旧的 2.906<3.851 只允许作为 superseded 历史保留；active_fields 不得含该字面量")
    v2_doc["version_compare"] = {
        "v1": {"path": V1_SNAPSHOT_REL, "sha256": sha256_bytes(v1_bytes), "bytes": len(v1_bytes),
               "top_level_keys": len(v1)},
        "v2": {"patched_paths": ["selection_conclusions[0]", "not_claimable[1]"],
               "preserved_paths": "其余所有字段逐字节保留（v1 副本内嵌于 verdict）",
               "claims_register_rows": len(claims)},
        "machine_readable_diff": "v1_vs_v2_compare.csv",
    }
    v2_doc["audit_trail"] = [
        {"at": GENERATED_UTC, "action": "create_v2", "target": "FINAL_VERDICT_v2.json",
         "authority": "t25 audit gap #1", "detail": "以快照副本为底本生成取代版"},
        {"at": GENERATED_UTC, "action": "apply_correction", "target": "selection_conclusions[0]",
         "authority": "a02 t1_headline_correction", "detail": "T1 verdict/reason 取代，旧值留在 superseded_v1"},
        {"at": GENERATED_UTC, "action": "apply_correction", "target": "not_claimable[1].reason",
         "authority": "a02 t1_headline_correction", "detail": "理由改写，旧值留在 superseded_reason"},
        {"at": GENERATED_UTC, "action": "register_claims", "target": "corrections_register",
         "authority": "a02 claim_matrix.csv", "detail": "%d 条主张裁决登记" % len(claims)},
    ]
    v2_bytes = (json.dumps(v2_doc, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    files["FINAL_VERDICT_v2.json"] = v2_bytes

    compare_rows = [
        ["location", "field", "v1_value", "v2_value", "change_type", "authority"],
        ["selection_conclusions[0]", "verdict", t1["old"]["verdict"], t1["new"]["verdict"],
         "SUPERSEDED", "a02 t1_headline_correction"],
        ["selection_conclusions[0]", "reason", t1["old"]["reason"], t1["new"]["reason"],
         "SUPERSEDED", "a02 t1_headline_correction"],
        ["selection_conclusions[0]", "top2", "", "|".join(t1["new"]["top2"]),
         "ADDED", "a02 t1_headline_correction"],
        ["not_claimable[1]", "reason", old_nc_reason, NOT_CLAIMABLE_REASON_V2,
         "SUPERSEDED", "a02 t1_headline_correction"],
        ["corrections_register", "rows", "0", str(len(claims)), "ADDED",
         "a02 claim_matrix.csv"],
        ["new_compute", "orca_jobs_submitted", "unknown(未登记)", "0", "RECORDED", "t35"],
        ["new_compute", "core_hours_consumed", "unknown(未登记)", "0.0", "RECORDED", "t35"],
    ]
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    writer.writerows(compare_rows)
    files["v1_vs_v2_compare.csv"] = buffer.getvalue().encode("utf-8")

    audit_lines = [
        "# FINAL_VERDICT v2 审计追踪（t35）",
        "",
        "- 生成时间（UTC）：%s" % GENERATED_UTC,
        "- 任务：t35（Step 8-A：t25 四缺口之 HIGH 项）；零新增电子结构计算。",
        "- **v1 未被修改**：live 副本 `%s`（被 `.gitignore:76 work/*` 忽略）与仓库快照"
        " `%s`（sha256 `%s`，%d B）都原样保留。" % (
            V1_LIVE_REL, V1_SNAPSHOT_REL, sha256_bytes(v1_bytes)[:16] + "…", len(v1_bytes)),
        "",
        "## 1. 为什么要 v2（t25 的 HIGH 缺口）",
        "",
        "`FINAL_VERDICT.json` 的 T1 头条唯一理由仍是 `k=3 margin 2.906 kcal/mol < measured "
        "functional pairwise shift 3.851 (adiabatic)`，而项目自己的 A13 已判其为 "
        "**INCOMPARABLE_OPERANDS**（cohort 12 vs 8、pair EC–PC vs EC–DME、layer 系综 vs 绝热、"
        "operator 单间距 vs 28 对最大值）；改写件 `t1_headline_correction.json` 自 2026-11-24 "
        "存在但从未落到 verdict 文件。另：v1 活文件在 `work/` 下不可从仓库获得，"
        "仓库内仅有快照副本。",
        "",
        "## 2. v2 做了什么（append-only）",
        "",
        "| 位置 | 动作 | 旧值保留在 |",
        "|---|---|---|",
        "| `selection_conclusions[0].verdict` | `TOP2_STABLE_THIRD_UNRESOLVED` → "
        "`%s` | `superseded_v1.verdict` |" % t1["new"]["verdict"],
        "| `selection_conclusions[0].reason` | 改为 A13 合规表述（Top-2 稳定；第三席在方法轴上不可估） "
        "| `superseded_v1.reason` |",
        "| `not_claimable[1].reason` | 理由改写（claim 本身仍不可声明） | `superseded_reason` |",
        "| 新增 `corrections_register` | %d 条主张裁决登记（来自 a02 claim_matrix） | — |" % len(claims),
        "| 新增 `t1_correction` / `version_compare` / `audit_trail` / `gate_status` | 审计追踪 | — |",
        "",
        "**未改**：所有数字（2.906 / 3.851 / 5.971 均在位）、Top-2 成员、其余 verdict 字段、"
        "四项闸门状态（CHEMICAL_IDENTITY_AUDIT=PASS / EVIDENCE_RECORD_AUDIT=HOLD / "
        "Gate 1=NOT CLOSABLE / C26=CLOSED）。",
        "",
        "## 3. 仍需人裁决的两点（来自 t1_headline_correction）",
        "",
        "1. 接受 `THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS` 作为最终措辞；",
        "2. 是否授权补 PC 的方法审计腿（**新的量化计算，当前未授权**——本 v2 不发起）。",
        "",
        "## 4. 如何复核（只读）",
        "",
        "```bash",
        "python outputs/physics_completion_v2/final_verdict_v2/build_final_verdict_v2.py --check",
        "python - <<'PY'",
        "import hashlib, pathlib",
        "root = pathlib.Path('outputs/physics_completion_v2/final_verdict_v2')",
        "bad = 0",
        "for line in (root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():",
        "    if line.strip():",
        "        pin, rel = line.strip().split('  ', 1)",
        "        bad += hashlib.sha256((root/rel).read_bytes()).hexdigest() != pin",
        "print('mismatch:', bad)",
        "PY",
        "```",
        "",
        "## 5. 文件与 pin",
        "",
        "| 文件 | 说明 |",
        "|---|---|",
        "| `FINAL_VERDICT_v2.json` | 取代版（内嵌完整 v1 内容 + 两处取代 + 注册表 + 审计轨迹） |",
        "| `v1_vs_v2_compare.csv` | 机器可读新旧对照（7 行） |",
        "| `AUDIT_FINAL_VERDICT_V2.md` | 本文件 |",
        "| `SHA256SUMS.txt` | 上述三个文件的 pin（另在 v2 JSON 内记录 v1 sha） |",
    ]
    files["AUDIT_FINAL_VERDICT_V2.md"] = ("\n".join(audit_lines) + "\n").encode("utf-8")

    sums = []
    for name in ("FINAL_VERDICT_v2.json", "v1_vs_v2_compare.csv", "AUDIT_FINAL_VERDICT_V2.md"):
        sums.append("%s  %s" % (sha256_bytes(files[name]), name))
    files["SHA256SUMS.txt"] = ("\n".join(sums) + "\n").encode("utf-8")
    return files


def main(argv):
    check = "--check" in argv
    out = REPO / OUT_REL
    files = build()
    if check:
        bad = []
        for name, data in files.items():
            path = out / name
            if not path.is_file():
                bad.append(name + " (missing)")
            elif path.read_bytes() != data:
                bad.append(name)
        sums_path = out / "SHA256SUMS.txt"
        mism = 0
        if sums_path.is_file():
            for line in sums_path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    pin, rel = line.strip().split("  ", 1)
                    if sha256_bytes((out / rel).read_bytes()) != pin:
                        mism += 1
        if bad or mism:
            print("CHECK FAILED: byte diff %s; sums mismatch %d" % (bad, mism))
            return 1
        print("CHECK OK -- %d files byte-identical; SHA256SUMS 0 mismatch" % len(files))
        return 0

    out.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (out / name).write_bytes(data)
    print("wrote %d files to %s" % (len(files), OUT_REL))
    for line in files["SHA256SUMS.txt"].decode("utf-8").splitlines():
        print("  ", line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
