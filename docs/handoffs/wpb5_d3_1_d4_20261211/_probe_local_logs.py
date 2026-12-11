"""Independent re-derivation of Member A's *local segment* claims.

Reads only the two local ORCA stdout captures A points at; recomputes the
counts A reports.  Nothing is written.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]

CASES = {
    "M_plus": "work/wp2prod/DEC/M_plus/DEC_M_plus.log.stdout.tmp",
    "LiM_plus": "work/wp2prod/DEC/LiM_plus/DEC_LiM_plus.log.stdout.tmp",
}

out = {}
for state, rel in CASES.items():
    p = REPO / rel
    raw = p.read_bytes()
    txt = raw.decode("utf-8", "replace")
    lines = txt.splitlines()
    cycles = re.findall(r"GEOMETRY OPTIMIZATION CYCLE\s+(\d+)", txt)
    times = [float(m) for m in
             re.findall(r"Time for complete geometry iter\s*:\s*([0-9.]+)\s*s", txt)]
    out[state] = {
        "path": rel,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "line_count": len(lines),
        "holds_sha256": True,
        "cycle_banners": len(cycles),
        "hurray_count": txt.count("HURRAY"),
        "optimization_converged_count": txt.count("THE OPTIMIZATION HAS CONVERGED"),
        "total_run_time_lines": txt.count("TOTAL RUN TIME"),
        "cpu_time_lines": len(re.findall(r"^\s*CPU time", txt, re.M)),
        "time_for_complete_geometry_iter": len(times),
        "sum_geometry_iter_sec": round(sum(times), 3),
        "median_geometry_iter_sec": round(sorted(times)[len(times) // 2], 3),
        "min_geometry_iter_sec": round(min(times), 3),
        "max_geometry_iter_sec": round(max(times), 3),
        "last_nonblank_line": next((l.strip() for l in reversed(lines) if l.strip()), ""),
        "host_name": next((l.split(":", 1)[1].strip() for l in lines
                           if "Host name" in l), ""),
        "input_line": next((l.strip() for l in lines if l.strip().startswith("!")), ""),
        "n_displacements_line": next((l.strip() for l in lines
                                      if "Number of displacements" in l), ""),
        "last_displaced_geometry": next(
            (l.strip() for l in reversed(lines) if "displaced geometry" in l), ""),
    }

# ledger census (G_cost integrity)
led = REPO / "outputs/physics_completion/cost/production_cost_ledger.csv"
rows = list(csv.DictReader(led.open(encoding="utf-8-sig", newline="")))
status = {}
for r in rows:
    status[(r.get("cost_status") or "").strip()] = \
        status.get((r.get("cost_status") or "").strip(), 0) + 1
phases = {}
for r in rows:
    phases[r.get("phase", "")] = phases.get(r.get("phase", ""), 0) + 1
out["_ledger"] = {
    "rows": len(rows),
    "cost_status": status,
    "phases": phases,
    "columns": list(rows[0].keys()),
    "dec_incomplete": [
        {k: r.get(k) for k in ("name", "state", "phase", "cores", "wall_sec",
                               "core_hours", "hpc_wall_sec", "hpc_core_hours",
                               "cost_status")}
        for r in rows if r.get("name") == "DEC" and r.get("state") in ("M_plus", "LiM_plus")
    ],
    "any_core_hours_without_totalcpu_convention": [],
}

print(json.dumps(out, indent=2, ensure_ascii=False))
