"""Member C / t47 independent audit probes (read-only).

Sub-commands:
  baseline-verify      compare current tree to BASELINE_IMMUTABILITY.json
  cost                 independently verify Member A's dec_cost_reconciliation.csv
  manifest             independently recompute every hash in the D4 run manifest
  readonly             snapshot wpb5_full12 run root, run --check-run, re-snapshot
  isolation            prove learner_view carries no truth column

Nothing here writes outside docs/handoffs/wpb5_d3_1_d4_20261211/_audit_log.json
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
HANDOFF = Path(__file__).resolve().parent
RUN_ROOT_REL = "outputs/physics_completion/active_learning/wpb5_full12_20261211"
RUN_ROOT = REPO / RUN_ROOT_REL


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as fh:
        for c in iter(lambda: fh.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def norm(s: str) -> str:
    return s.replace("\\", "/")


# --------------------------------------------------------------------------- cost
def cmd_cost() -> int:
    path = HANDOFF / "dec_cost_reconciliation.csv"
    rows = list(csv.DictReader(path.open(encoding="utf-8-sig", newline="")))
    required = [
        "molecule", "state", "calculation_stage", "evidence_path", "job_id",
        "elapsed", "allocated_cpus", "total_cpu", "core_hours", "cost_scope",
        "cost_status", "retry_relation", "duplication_group", "source_hash",
        "audit_note",
    ]
    header = list(rows[0].keys())
    out: dict = {
        "csv": str(path.relative_to(REPO).as_posix()),
        "row_count": len(rows),
        "column_count": len(header),
        "columns_ok": header == required,
        "missing_columns": [c for c in required if c not in header],
        "extra_columns": [c for c in header if c not in required],
        "rows": [],
    }
    for r in rows:
        ev = norm(r["evidence_path"])
        p = REPO / ev
        rec = {
            "molecule": r["molecule"],
            "state": r["state"],
            "stage": r["calculation_stage"],
            "evidence_path": ev,
            "exists": p.is_file(),
            "declared_sha256": r["source_hash"],
            "cost_status": r["cost_status"],
            "core_hours_declared": r["core_hours"],
        }
        if p.is_file():
            rec["actual_sha256"] = sha256_file(p)
            rec["sha_match"] = rec["actual_sha256"] == r["source_hash"]
            rec["size"] = p.stat().st_size
        out["rows"].append(rec)

    # independent arithmetic: core_hours == total_cpu/3600
    arith = []
    for r in rows:
        tc = r["total_cpu"].strip()
        ch = r["core_hours"].strip()
        if tc and ch:
            expect = float(tc) / 3600.0
            arith.append({
                "job_id": r["job_id"],
                "total_cpu_s": float(tc),
                "declared_core_hours": float(ch),
                "recomputed": round(expect, 6),
                "match": abs(expect - float(ch)) < 1e-6,
            })
    out["core_hours_equals_totalcpu_over_3600"] = arith

    # sacct cross-check: parse the capture and recompute independently
    sacct = HANDOFF / "dec_cost_sacct_readonly.txt"
    parsed = {}
    for line in sacct.read_text(encoding="utf-8", errors="replace").splitlines():
        if "|" not in line or line.startswith("#"):
            continue
        f = line.split("|")
        if len(f) < 9:
            continue
        jid = f[0]
        if "." in jid:  # batch/extern rows duplicate the parent totals
            continue
        try:
            parsed[jid] = {
                "state": f[3], "alloccpus": int(f[4]), "elapsed": f[5],
                "elapsed_raw": int(f[6]), "totalcpu": f[7],
                "cputimeraw": int(f[8]),
            }
        except ValueError:
            continue

    def hms_to_s(t: str) -> float:
        parts = t.split(":")
        parts = [float(x) for x in parts]
        if len(parts) == 3:
            return parts[0] * 3600 + parts[1] * 60 + parts[2]
        if len(parts) == 2:
            return parts[0] * 60 + parts[1]
        return parts[0]

    sacct_check = []
    for r in rows:
        jid = r["job_id"]
        if jid not in parsed:
            continue
        s = parsed[jid]
        tc_s = hms_to_s(s["totalcpu"])
        sacct_check.append({
            "job_id": jid,
            "sacct_totalcpu_s": tc_s,
            "csv_total_cpu_s": float(r["total_cpu"]) if r["total_cpu"] else None,
            "totalcpu_matches_capture": (
                abs(tc_s - float(r["total_cpu"])) < 1e-6 if r["total_cpu"] else None
            ),
            "csv_core_hours": float(r["core_hours"]) if r["core_hours"] else None,
            "recomputed_core_hours": round(tc_s / 3600.0, 6),
            "cputimeraw_equals_elapsed_x_cpus": (
                s["cputimeraw"] == s["elapsed_raw"] * s["alloccpus"]
            ),
        })
    out["sacct_cross_check"] = sacct_check

    # the specific numbers the Lead asked me to recompute
    lead_numbers = {
        "2.297500": 8271, "6.831944": 24595, "16.915278": 60895,
        "17.171944": 61819, "1.795278": 6463, "1.456111": 5242,
    }
    out["lead_requested_recompute"] = {
        k: {"total_cpu_s": v, "totalcpu/3600": round(v / 3600.0, 6),
            "declared": float(k), "match": abs(v / 3600.0 - float(k)) < 1e-6}
        for k, v in lead_numbers.items()
    }

    # ledger hpc_core_hours vs TotalCPU convention
    led = REPO / "outputs/physics_completion/cost/production_cost_ledger.csv"
    led_rows = list(csv.DictReader(led.open(encoding="utf-8-sig", newline="")))
    conv = []
    for r in led_rows:
        if r.get("mol_id") == "C03" and r.get("state") in ("M_plus", "LiM_plus"):
            hw = r.get("hpc_wall_sec", "")
            hc = r.get("hpc_core_hours", "")
            cores = r.get("cores", "")
            conv.append({
                "state": r["state"],
                "cores": cores,
                "hpc_wall_sec": hw,
                "hpc_core_hours": hc,
                "wall_x_cores_div_3600": (
                    round(float(hw) * float(cores) / 3600.0, 6) if hw and cores else None
                ),
            })
    out["ledger_hpc_convention_check"] = conv

    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


# ------------------------------------------------------------------------ manifest
def cmd_manifest() -> int:
    mpath = RUN_ROOT / "WPB5_FULL12_RUN_MANIFEST.json"
    m = json.loads(mpath.read_text(encoding="utf-8"))
    out: dict = {"manifest": mpath.relative_to(REPO).as_posix()}
    # A_identity
    out["code_commit_declared"] = m["A_identity"]["code_commit"]
    try:
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
        branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=REPO, text=True
        ).strip()
        out["git_head"] = head
        out["git_branch"] = branch
        out["branch_matches"] = branch == m["A_identity"]["baseline_branch"]
        # is declared commit an ancestor of HEAD? (commit may predate later commits)
        rc = subprocess.run(
            ["git", "merge-base", "--is-ancestor", m["A_identity"]["code_commit"], "HEAD"],
            cwd=REPO,
        ).returncode
        out["code_commit_is_ancestor_of_head"] = rc == 0
        # does the declared commit even exist?
        rc2 = subprocess.run(
            ["git", "cat-file", "-e", m["A_identity"]["code_commit"] + "^{commit}"], cwd=REPO
        ).returncode
        out["code_commit_exists"] = rc2 == 0
        # how many commits after it
        if rc2 == 0:
            cnt = subprocess.check_output(
                ["git", "rev-list", "--count",
                 m["A_identity"]["code_commit"] + "..HEAD"], cwd=REPO, text=True
            ).strip()
            out["commits_after_code_commit"] = int(cnt)
    except Exception as e:  # noqa: BLE001
        out["git_error"] = repr(e)

    # every C_inputs hash
    entries = []
    bad = []
    for rel, declared in m["C_inputs"].items():
        p = REPO / norm(rel)
        rec = {"path": norm(rel), "declared": declared, "exists": p.is_file()}
        if p.is_file():
            actual = sha256_file(p)
            rec["actual"] = actual
            rec["match"] = actual == declared
            rec["size"] = p.stat().st_size
            if not rec["match"]:
                bad.append(rec)
        else:
            rec["match"] = False
            bad.append(rec)
        entries.append(rec)
    out["c_inputs_count"] = len(entries)
    out["c_inputs_all_present"] = all(e["exists"] for e in entries)
    out["c_inputs_all_match"] = len(bad) == 0
    out["c_inputs_mismatches"] = bad
    out["c_inputs"] = entries

    # truth hashes
    th = []
    for task, declared in m["D_learner_evaluator_isolation"]["truth_hashes"].items():
        rel = m["D_learner_evaluator_isolation"]["truth_files"][task]
        p = RUN_ROOT / rel
        rec = {"task": task, "path": rel, "declared": declared, "exists": p.is_file()}
        if p.is_file():
            rec["actual"] = sha256_file(p)
            rec["match"] = rec["actual"] == declared
        th.append(rec)
    out["truth_hashes"] = th
    out["truth_hashes_all_match"] = all(r.get("match") for r in th)

    # total distinct hashes the Lead asked about (19)
    out["requested_hash_count_ci"] = len(entries)
    out["requested_hash_count_truth"] = len(th)
    out["requested_hash_count_total"] = len(entries) + len(th)

    # completeness: does every C_inputs value look like a sha256 (not a bare filename)?
    out["every_input_has_sha256"] = all(
        isinstance(v, str) and len(v) == 64 and all(c in "0123456789abcdef" for c in v)
        for v in m["C_inputs"].values()
    )
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


# ------------------------------------------------------------------------ readonly
def snapshot(root: Path) -> dict:
    snap = {}
    for p in sorted(root.rglob("*")):
        if p.is_file():
            st = p.stat()
            snap[p.relative_to(root).as_posix()] = {
                "size": st.st_size,
                "mtime_ns": st.st_mtime_ns,
                "sha256": sha256_file(p),
            }
    return snap


def cmd_readonly() -> int:
    before = snapshot(RUN_ROOT)
    cmd = [sys.executable, "scripts/production/analysis/run_wp5_AB_replay.py",
           "--check-run", "--acq-version", "knn_v1", "--run-root", RUN_ROOT_REL]
    proc = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    after = snapshot(RUN_ROOT)
    added = sorted(set(after) - set(before))
    removed = sorted(set(before) - set(after))
    changed = sorted(k for k in before if k in after and before[k] != after[k])
    out = {
        "command": " ".join(cmd),
        "cwd": str(REPO),
        "returncode": proc.returncode,
        "stdout_tail": proc.stdout.strip().splitlines()[-6:],
        "stderr_tail": proc.stderr.strip().splitlines()[-6:],
        "files_before": len(before),
        "files_after": len(after),
        "count_unchanged": len(before) == len(after),
        "added": added,
        "removed": removed,
        "changed_bytes_mtime_size": changed,
        "read_only_confirmed": (
            proc.returncode == 0 and not added and not removed and not changed
        ),
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


# ----------------------------------------------------------------------- isolation
def cmd_isolation() -> int:
    out: dict = {}
    for task in ("A", "B"):
        feat = RUN_ROOT / "learner_view" / f"{task}_features.csv"
        truth = RUN_ROOT / "evaluator_truth" / f"{task}_truth.csv"
        with feat.open(encoding="utf-8-sig", newline="") as fh:
            fr = list(csv.DictReader(fh))
        with truth.open(encoding="utf-8-sig", newline="") as fh:
            tr = list(csv.DictReader(fh))
        fcols = list(fr[0].keys())
        tcols = list(tr[0].keys())
        banned = ("true_ev", "true_label", "truth", "label", "target_ev", "y_true", "S_f", "D_coord")
        hits = [c for c in fcols if any(b in c.lower() for b in banned)]
        out[task] = {
            "learner_path": f"learner_view/{task}_features.csv",
            "learner_columns": fcols,
            "learner_rows": len(fr),
            "learner_banned_column_hits": hits,
            "learner_is_label_free": not hits,
            "truth_path": f"evaluator_truth/{task}_truth.csv",
            "truth_columns": tcols,
            "truth_rows": len(tr),
            "truth_has_label_column": any("ev" in c.lower() or "label" in c.lower() for c in tcols),
            "physically_separate_dirs": (
                feat.parent.name != truth.parent.name
                and "learner_view" in feat.as_posix()
                and "evaluator_truth" in truth.as_posix()
            ),
        }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


# ------------------------------------------------------------------------ baseline
def cmd_baseline_verify() -> int:
    base = json.loads((HANDOFF / "BASELINE_IMMUTABILITY.json").read_text(encoding="utf-8"))
    expected = base["entries"]
    current: dict = {}
    for rel in base["target_dirs"]:
        root = REPO / rel
        for p in sorted(root.rglob("*")):
            if p.is_file():
                st = p.stat()
                current[p.relative_to(REPO).as_posix()] = {
                    "sha256": sha256_file(p), "size": st.st_size, "mtime_ns": st.st_mtime_ns,
                }
    for rel in base["target_files"]:
        p = REPO / rel
        if p.is_file():
            st = p.stat()
            current[rel] = {
                "sha256": sha256_file(p), "size": st.st_size, "mtime_ns": st.st_mtime_ns,
            }
    exp_files = {k: v for k, v in expected.items() if "sha256" in v}
    added = sorted(set(current) - set(exp_files))
    removed = sorted(set(exp_files) - set(current))
    sha_changed = sorted(k for k in exp_files if k in current
                         and exp_files[k]["sha256"] != current[k]["sha256"])
    mtime_changed = sorted(k for k in exp_files if k in current
                           and exp_files[k]["mtime_ns"] != current[k]["mtime_ns"])
    size_changed = sorted(k for k in exp_files if k in current
                          and exp_files[k]["size"] != current[k]["size"])
    out = {
        "pinned_files": len(exp_files),
        "current_files": len(current),
        "added": added,
        "removed": removed,
        "sha256_changed": sha_changed,
        "size_changed": size_changed,
        "mtime_changed_only": [k for k in mtime_changed if k not in sha_changed],
        "bytes_unchanged": not (added or removed or sha_changed or size_changed),
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0


DISPATCH = {
    "cost": cmd_cost,
    "manifest": cmd_manifest,
    "readonly": cmd_readonly,
    "isolation": cmd_isolation,
    "baseline-verify": cmd_baseline_verify,
}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in DISPATCH:
        print("usage: audit_probes.py {cost|manifest|readonly|isolation|baseline-verify}")
        sys.exit(2)
    sys.exit(DISPATCH[sys.argv[1]]())
