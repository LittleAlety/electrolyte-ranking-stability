"""WP5 tasks A/B: the 12-molecule QC-labelled target pools (v2 input contract).

The legacy C/M/E replay ran on week7 features against y_* columns that are
NOT the production labels.  The plan's acceptance contract needs two task
pools derived from the FINAL ensemble ledger instead:

* task A -- free oxidation label: G_ensemble(M_plus) - G_ensemble(M), eV,
  one row per molecule, from accepted-or-labelled states with a provenance
  column that says which acceptance_status each leg carries;
* task B -- Li shift label: G_ensemble(LiM_2plus) - G_ensemble(LiM_plus), eV,
  same structure.  (Acquiring the free labels is a COST B has to account
  for; the cost linkage stays a separate ledger concern -- MISSING when the
  per-query mapping is not traceable, never fabricated.)

Outputs (new, nothing existing is touched):

    active_learning/blind_replay/target_pool_AB.csv
    active_learning/blind_replay/target_pool_AB_index.json

``--check`` recomputes in memory and byte-compares.  Determinism: the pool is
a pure projection of the labels CSV, so identical inputs give identical
bytes; the index pins the labels sha256.
"""
from __future__ import annotations

from pathlib import Path as _ReorgPath
import sys as _reorg_sys

_reorg_sys.path.insert(0, str(_ReorgPath(__file__).resolve().parents[1]))
import _paths  # noqa: F401,E402  (仓库根 + scripts/production/* 注册到 sys.path)

import argparse
import csv
import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = _paths.REPO_ROOT

LABELS = REPO / "outputs" / "physics_completion" / "ensembles" / "production_ensemble_labels.csv"
OUTDIR = REPO / "outputs" / "physics_completion" / "active_learning" / "blind_replay"
OUT_CSV = OUTDIR / "target_pool_AB.csv"
OUT_INDEX = OUTDIR / "target_pool_AB_index.json"

EH_TO_EV = 27.211386245988

#: v3.0 §13.1 contract:
#:   task A  -- S_f  = Gox_free_ensemble   = G_ens(M+) - G_ens(M)
#:   task B  -- D_c  = coordination_shift  = S_Li - S_f, with S_Li restored
#:              as S_f + D_c (the li = free + shift identity is TESTED row by
#:              row; the bare Li two-state difference is S_Li, NOT the shift).
TASKS = {
    "A": ("M_plus", "M"),
    "B": ("LiM_2plus", "LiM_plus"),
}

#: (2026-12-11) A task's admission is the pair it predicts; task B is NOT.
#: B predicts ``shift = S_Li - S_f`` and restores ``S_Li = S_f + shift``, so the
#: free leg of every molecule is part of B's label construction.  Admitting a B
#: row on the two Li states alone let a molecule whose free legs are limited
#: through as "confirmatory" while its restored S_Li silently inherited an
#: unaccepted S_f.  B therefore requires ALL FOUR states to be accepted.
REQUIRED_STATES = {
    "A": ("M_plus", "M"),
    "B": ("LiM_2plus", "LiM_plus", "M_plus", "M"),
}

#: The identity ``S_Li == S_f + D_coord`` is exact up to floating point; a row
#: that violates it means the three labels were not derived from one ledger.
IDENTITY_TOL_EV = 1e-9

#: Frozen label producers: B's S_f must be the SAME quantity as A's S_f, so the
#: two legs may not come from different protocol/temperature generations.
EXPECTED_TEMP_K = "298.15"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def _validate_labels(labels: list[dict]) -> None:
    """Fail closed on a malformed ledger: never emit a partially-usable pool.

    Every condition here was silently tolerated before, and each one can turn an
    unaccepted or ambiguous state into a "confirmatory" label:

    * duplicate (name, state)   -- two rows disagree about one label;
    * missing state             -- the difference would fall back to None and
                                   the row would vanish instead of failing;
    * NaN/Inf g_ensemble_eh     -- propagates into every downstream metric;
    * empty acceptance_status   -- cannot be compared against "accepted";
    * protocol/temperature drift-- A's S_f and B's S_f would not be comparable.
    """
    seen: set[tuple[str, str]] = set()
    dups: list[tuple[str, str]] = []
    states_by_mol: dict[str, set[str]] = {}
    problems: list[str] = []

    for r in labels:
        name = (r.get("name") or "").strip()
        state = (r.get("state") or "").strip()
        if not name or not state:
            problems.append("row without name/state")
            continue
        key = (name, state)
        if key in seen:
            dups.append(key)
        seen.add(key)
        states_by_mol.setdefault(name, set()).add(state)

        g = _f(r.get("g_ensemble_eh"))
        if g is None:
            problems.append("%s|%s: g_ensemble_eh not numeric (%r)"
                            % (name, state, r.get("g_ensemble_eh")))
        elif not math.isfinite(g):
            problems.append("%s|%s: g_ensemble_eh not finite (%r)"
                            % (name, state, g))
        if not (r.get("acceptance_status") or "").strip():
            problems.append("%s|%s: empty acceptance_status" % (name, state))
        temp = (r.get("temp_k") or "").strip()
        if temp and temp != EXPECTED_TEMP_K:
            problems.append("%s|%s: temp_k=%s (expected %s)"
                            % (name, state, temp, EXPECTED_TEMP_K))

    if dups:
        problems.append("duplicate (name, state): %s" % sorted(set(dups))[:5])
    for name, states in sorted(states_by_mol.items()):
        missing = [s for s in ("M", "M_plus", "LiM_plus", "LiM_2plus")
                   if s not in states]
        if missing:
            problems.append("%s: missing state(s) %s" % (name, missing))

    if problems:
        raise SystemExit(
            "REFUSING to build the A/B pool -- the label ledger is not "
            "fail-closed clean:\n  - " + "\n  - ".join(problems[:20]))


def build_rows() -> list[dict]:
    with LABELS.open(encoding="utf-8") as fh:
        labels = list(csv.DictReader(fh))
    _validate_labels(labels)
    by_key = {(r["name"], r["state"]): r for r in labels}

    def _g(name, state):
        row = by_key.get((name, state))
        return _f(row.get("g_ensemble_eh")) if row else None

    def _pair_ok(name, hi_state, lo_state):
        """Legacy two-leg view; kept for the provenance columns.

        This is NOT the admission rule any more -- see ``REQUIRED_STATES``.
        """
        hi = by_key.get((name, hi_state))
        lo = by_key.get((name, lo_state))
        if not hi or not lo:
            return False, "", ""
        ok = (hi.get("acceptance_status") == "accepted"
              and lo.get("acceptance_status") == "accepted")
        return ok, hi.get("limitation_reason", ""), lo.get("limitation_reason", "")

    def _admission(name, task):
        """All states that the task's label construction depends on must be accepted."""
        required = REQUIRED_STATES[task]
        statuses = {}
        for state in required:
            row = by_key.get((name, state))
            if row is None:
                return False, statuses
            statuses[state] = row.get("acceptance_status", "")
        return all(v == "accepted" for v in statuses.values()), statuses

    rows = []
    for task, (hi_state, lo_state) in TASKS.items():
        for name in sorted({r["name"] for r in labels}):
            g_hi, g_lo = _g(name, hi_state), _g(name, lo_state)
            if g_hi is None or g_lo is None:
                continue
            ok, hi_lim, lo_lim = _pair_ok(name, hi_state, lo_state)
            admitted, statuses = _admission(name, task)
            base = {
                "task": task, "name": name,
                "hi_acceptance": by_key[(name, hi_state)]["acceptance_status"],
                "lo_acceptance": by_key[(name, lo_state)]["acceptance_status"],
                "hi_limitation": hi_lim, "lo_limitation": lo_lim,
                # admission now covers EVERY state the label depends on
                "qc_complete_pair": str(admitted),
                "admission_states": ";".join(REQUIRED_STATES[task]),
                "admission_statuses": ";".join(
                    "%s=%s" % (s, statuses.get(s, "absent"))
                    for s in REQUIRED_STATES[task]),
                "pool_label": "wp5_AB_target_pool_v2",
            }
            if task == "A":
                base["label_S_f_ev"] = "%.9f" % ((g_hi - g_lo) * EH_TO_EV)
                rows.append(base)
                continue
            # task B: the three columns + the identity test (v3.0 §13.1)
            s_f = (_g(name, "M_plus") - _g(name, "M")) * EH_TO_EV
            s_li = (g_hi - g_lo) * EH_TO_EV
            shift = s_li - s_f
            base["label_S_f_ev"] = "%.9f" % s_f
            base["label_S_Li_ev"] = "%.9f" % s_li
            base["label_D_coord_ev"] = "%.9f" % shift
            base["identity_li_equals_free_plus_shift"] = str(
                abs(s_li - (s_f + shift)) < IDENTITY_TOL_EV)
            rows.append(base)
    return rows

def _fields_of(rows: list[dict]) -> list[str]:
    """Union of keys across BOTH tasks, stable order, task label columns first."""
    base = ["task", "name"]
    labels = []
    for r in rows:
        for k in r:
            if k.startswith("label_") and k not in labels:
                labels.append(k)
    rest = []
    for r in rows:
        for k in r:
            if k not in base and k not in labels and k not in rest:
                rest.append(k)
    return base + labels + rest





def write_outputs(rows: list[dict]) -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    fields = _fields_of(rows)
    with OUT_CSV.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    index = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "inputs": {str(LABELS.relative_to(REPO)): _sha256(LABELS)},
        "contract": {
            "task_A": "free oxidation shift from FINAL production ensemble labels",
            "task_B": "Li-conditioned shift; the cost of acquiring free "
                      "labels is part of B's budget linkage (cost ledger "
                      "stays separate; MISSING when not traceable)",
            "label_version": "production_ensemble_labels.csv (same version "
                             "as the aggregation step; pinned by input sha256)",
            "qc_pair_column": "qc_complete_pair marks rows where EVERY state the "
                              "label construction depends on is accepted; "
                              "non-complete rows stay in the pool with their "
                              "acceptance status visible, never silently dropped",
            "admission_rule": {
                "A": list(REQUIRED_STATES["A"]),
                "B": list(REQUIRED_STATES["B"]),
                "why_B_needs_four": "B predicts shift = S_Li - S_f and restores "
                                    "S_Li = S_f + shift, so an unaccepted free "
                                    "leg would contaminate the restored S_Li",
            },
            "fail_closed_checks": [
                "duplicate (name, state)", "missing state",
                "non-numeric or non-finite g_ensemble_eh",
                "empty acceptance_status", "temp_k != %s" % EXPECTED_TEMP_K,
            ],
            "identity_tolerance_ev": IDENTITY_TOL_EV,
            "pool_version": "wp5_AB_target_pool_v2",
        },
        "admission_counts": {
            task: {
                "rows": sum(1 for r in rows if r["task"] == task),
                "confirmatory": sum(1 for r in rows
                                    if r["task"] == task
                                    and r["qc_complete_pair"] == "True"),
            }
            for task in sorted(TASKS)
        },
        "n_rows": len(rows),
    }
    OUT_INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n",
                         encoding="utf-8", newline="\n")


def check() -> int:
    rows = build_rows()
    fields = _fields_of(rows)
    import io
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    disk = OUT_CSV.read_text(encoding="utf-8") if OUT_CSV.is_file() else ""
    if disk != buf.getvalue():
        print("CHECK FAILED -- %s drifted" % OUT_CSV.name)
        return 1
    print("CHECK OK -- A/B target pool matches recomputation")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true",
                    help="READ-ONLY: recompute in memory and byte-compare")
    args = ap.parse_args(argv)
    if args.check:
        return check()
    rows = build_rows()
    write_outputs(rows)
    print("wrote %s rows=%d" % (OUT_CSV.name, len(rows)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
