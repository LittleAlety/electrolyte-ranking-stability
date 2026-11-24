#!/usr/bin/env python
"""A02 — stale-number scan. READ-ONLY.

Recomputes the authoritative ensemble counts from the frozen labels table, then
scans the narrative documents for every competing generation of the same
numbers and reports file:line. Nothing is written outside this script's stdout
and its own JSON beside it.
"""
import csv
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
os.chdir(ROOT)

LABELS = "outputs/physics_completion/ensembles/production_ensemble_labels.csv"

TARGETS = [
    "README.md",
    "docs/PROJECT_GUIDE.md",
    "计划.md",
    "docs/physics_completion_final_report.md",
    "FINAL_CONCLUSIONS.md",
    "work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json",
    "work/evidence18_strict_closure_20261116_codex/CLOSURE_REPORT_20261117.md",
    "work/evidence18_strict_closure_20261116_codex/README.md",
    "outputs/physics_completion/pair_evidence/frozen_rung_ladder.csv",
    "outputs/week40/wp3_pair_evidence.json",
    "outputs/week40/wp3_summary.md",
    "deliverables/part1/00_项目总览/统一数据文档.md",
    "outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json",
    "outputs/physics_completion_v2/a00_v1_3/A00_review_report.md",
]

# regex families that have been used for the same three-way ensemble split
PATTERNS = {
    "ensemble_split_markdown": re.compile(r"(?:accepted\s*\**\s*(\d+)\s*\**\s*/\s*(?:limited\s*\**\s*(\d+))?)"),
    "three_way_slash": re.compile(r"(\d{2})\s*/\s*(\d{1,2})\s*/\s*(\d{1,2})"),
    "provisional_limited_words": re.compile(r"provisional\s*\**\s*(\d+)\s*·?\s*limited\s*\**\s*(\d+)"),
    "accepted_word_count": re.compile(r"accepted\s*\**\s*(\d{2})"),
    "t1_incomparable": re.compile(r"2\.906\s*<[^\"\\]{0,40}3\.851|2\.906 kcal/mol <[^\"]{0,40}3\.851"),
    "f_robust_inv": re.compile(r"f_robust_inv\w*[\"']?\s*[:=]\s*[\"']?0(?:\.0+)?|f_robust_inv(?:ersion)?[\"']?\s*[:=]\s*[\"']?0"),
    "t6a_annotation": re.compile(r"T6a|estimator_circularity|definitional|定义性"),
}


def authority():
    rows = list(csv.DictReader(open(LABELS, encoding="utf-8-sig")))
    counts = {}
    for r in rows:
        counts[r["acceptance_status"]] = counts.get(r["acceptance_status"], 0) + 1
    nonacc = sorted(f'{r["mol_id"]}|{r["state"]}' for r in rows
                    if r["acceptance_status"] != "accepted")
    return {"rows": len(rows), "acceptance_status": counts,
            "non_accepted_positions": nonacc,
            "sampling_status": _count(rows, "sampling_status")}


def _count(rows, col):
    out = {}
    for r in rows:
        k = r.get(col, "")
        out[k] = out.get(k, 0) + 1
    return out


def main():
    auth = authority()
    hits = []
    missing_t6a = []
    for rel in TARGETS:
        if not os.path.isfile(rel):
            hits.append({"file": rel, "line": None, "pattern": "FILE_MISSING", "text": ""})
            continue
        txt = open(rel, encoding="utf-8", errors="replace").read()
        has_t6a = bool(PATTERNS["t6a_annotation"].search(txt))
        for name, rx in PATTERNS.items():
            if name == "t6a_annotation":
                continue
            for m in rx.finditer(txt):
                line = txt.count("\n", 0, m.start()) + 1
                lo = txt.rfind("\n", 0, m.start()) + 1
                hi = txt.find("\n", m.end())
                hits.append({
                    "file": rel,
                    "line": line,
                    "pattern": name,
                    "match": m.group(0)[:80],
                    "text": txt[lo:hi if hi > 0 else len(txt)].strip()[:220],
                    "file_has_T6a_annotation": has_t6a,
                })
        if PATTERNS["f_robust_inv"].search(txt) and not has_t6a:
            missing_t6a.append(rel)

    out = {
        "schema": "a02_stale_number_scan/v1",
        "authority_source": LABELS,
        "authority": auth,
        "files_with_f_robust_inv_zero_but_no_T6a_annotation": missing_t6a,
        "hit_count": len(hits),
        "hits": hits,
    }
    p = os.path.join(os.path.dirname(__file__), "..", "stale_number_scan.json")
    json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({"authority": auth,
                      "missing_t6a": missing_t6a,
                      "hit_count": len(hits)}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
