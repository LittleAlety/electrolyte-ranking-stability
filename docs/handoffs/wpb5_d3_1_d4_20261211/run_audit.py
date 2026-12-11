"""Run every audit probe and persist the raw output to AUDIT_EVIDENCE.json.

Read-only except for AUDIT_EVIDENCE.json itself.  Every number in
AUDIT_REPORT.md is reproduced by re-running this script:

    python docs/handoffs/wpb5_d3_1_d4_20261211/run_audit.py
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
PY = sys.executable

PROBES = {
    "cost_reconciliation": ["audit_probes.py", "cost"],
    "run_manifest": ["audit_probes.py", "manifest"],
    "read_only_check_run": ["audit_probes.py", "readonly"],
    "data_isolation": ["audit_probes.py", "isolation"],
    "baseline_immutability": ["audit_probes.py", "baseline-verify"],
    "code_commit_pin": ["_probe_code_commit.py"],
    "local_logs": ["_probe_local_logs.py"],
    "input_provenance": ["_probe_input_line.py"],
    "evidence_pins": ["_probe_pins.py"],
    "separation_gap": ["_probe_separation_gap.py"],
    "extra_pins": ["_probe_extra_pins.py"],
    "git_immutability": ["_probe_git_immutability.py"],
}

out = {"schema": "wpb5_d4_audit_evidence/v1", "repo": str(REPO), "probes": {}}
for name, argv in PROBES.items():
    cmd = [PY] + [str(HERE / argv[0])] + argv[1:]
    proc = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    text = proc.stdout.strip()
    parsed = None
    try:
        parsed = json.loads(text)
    except ValueError:
        parsed = None
    out["probes"][name] = {
        "command": " ".join(cmd),
        "returncode": proc.returncode,
        "json": parsed,
        "text": None if parsed is not None else text,
        "stderr_tail": proc.stderr.strip().splitlines()[-3:],
    }
    status = "ok" if proc.returncode == 0 else "rc=%d" % proc.returncode
    print(f"{name:26s} {status}")

(HERE / "AUDIT_EVIDENCE.json").write_text(
    json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", HERE / "AUDIT_EVIDENCE.json")
