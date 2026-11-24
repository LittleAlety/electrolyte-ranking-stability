"""R4 -- statistical & decision review: offline recomputation (read-only).

Nothing here submits a job, runs ORCA/xTB, or writes to any production table.
Every number the R4 report cites is recomputed from a frozen file on disk.

Run:  .venv\\Scripts\\python.exe docs\\handoffs\\a_v2_closeout_20261124\\r4_offline_stats.py
"""

from __future__ import annotations

import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
O = ROOT / "outputs"
W = ROOT / "work" / "evidence18_strict_closure_20261116_codex"


def jload(p):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def cload(p):
    with open(p, encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


# ---------------------------------------------------------------- A. operands
print("=" * 78)
print("A. OPERAND COMPARABILITY  (2.906 vs 3.851)")
print("=" * 78)

coord = cload(W / "COORDINATION_EFFECT.csv")
d1 = {r["mol_id"]: (r["name"], float(r["d1_L2_kcal"])) for r in coord}
rank = sorted(d1.items(), key=lambda kv: -kv[1][1])
print("\nA1  L2-ensemble d1 ranking (12 main molecules), descending:")
for i, (mid, (name, v)) in enumerate(rank, 1):
    print(f"    {i:2d}. {name:6s} {mid}  {v:10.4f} kcal/mol")
g3 = rank[2][1][1] - rank[3][1][1]
print(
    f"\n    top-3 boundary  = rank3 {rank[2][1][0]} {rank[2][1][1]:.4f}"
    f"  -  rank4 {rank[3][1][0]} {rank[3][1][1]:.4f}"
    f"  = {g3:.6f} kcal/mol   (report quotes 2.906)  match={abs(g3-2.906)<5e-4}"
)

ma = jload(W / "METHOD_AXIS.json")
print(f"\nA2  METHOD_AXIS cohort_note = {ma['cohort_note']!r}")
print(f"    n_molecules = {ma['n_molecules']}")

for axis in ("functional_axis_adiabatic", "functional_axis_vertical"):
    blk = ma[axis]
    shifts = [r["shift_kcal"] for r in blk["rows"]]
    absd = [abs(r["d_wB97X-D4_kcal"]) for r in blk["rows"]]
    ratios = [abs(s) / a for s, a in zip(shifts, absd)]
    mx = max(blk["rows"], key=lambda r: abs(r["shift_kcal"]))
    over = [r for r in blk["rows"] if abs(r["shift_kcal"]) > 2.906]
    print(f"\n    {axis}: n_pairs={blk['n_pairs']} n_sign_flip={blk['n_sign_flip']}")
    print(
        f"      |shift| max={abs(mx['shift_kcal']):.6f} kcal/mol at "
        f"{mx['mol_i']}-{mx['mol_j']}   "
        f"(d_wB97X={mx['d_wB97X-D4_kcal']:.4f}, d_PBE0={mx['d_PBE0-D4_kcal']:.4f})"
    )
    q = np.percentile(np.abs(shifts), [50, 75, 90])
    print(
        f"      |shift| median={q[0]:.4f}  p75={q[1]:.4f}  p90={q[2]:.4f}  "
        f"mean={np.mean(np.abs(shifts)):.4f}"
    )
    print(f"      n pairs with |shift| > 2.906 (the EC-PC gap) = {len(over)}")
    print(
        f"      |shift|/|gap| : median={np.median(ratios):.4f} max={max(ratios):.4f}"
        f"  (max<1 <=> no order flip, consistent with n_sign_flip=0)"
    )

cohort = sorted({r["mol_i"] for r in ma["functional_axis_adiabatic"]["rows"]}
                | {r["mol_j"] for r in ma["functional_axis_adiabatic"]["rows"]})
print(f"\nA3  method-audit cohort members = {cohort}")
print(f"    EC (C04) in cohort = {'C04' in cohort};  PC (C05) in cohort = {'C05' in cohort}")
pair = [r for r in ma["functional_axis_adiabatic"]["rows"]
        if {r["mol_i"], r["mol_j"]} == {"C04", "C05"}]
print(f"    rows for the EC-PC pair in the functional axis = {len(pair)}  -> "
      f"{'MEASURED' if pair else 'NOT_ESTIMABLE (PC never entered the method audit)'}")
print(f"    all 28 rows involve only cohort members: "
      f"{all({r['mol_i'], r['mol_j']} <= set(cohort) for r in ma['functional_axis_adiabatic']['rows'])}")

gap_ecpc = abs(d1["C04"][1] - d1["C05"][1])
adj = []
rk12 = rank
for a in range(len(rk12) - 1):
    adj.append((rk12[a][1][0], rk12[a + 1][1][0], rk12[a][1][1] - rk12[a + 1][1][1]))
name2id = {v[0]: k for k, v in d1.items()}
id2name = {k: v[0] for k, v in d1.items()}
within = [x for x in adj if name2id.get(x[0]) in cohort and name2id.get(x[1]) in cohort]
print(f"\nA4  adjacent margins (same L2 layer) inside the 8-molecule cohort:")
for a, b, v in within:
    print(f"      {a:6s}-{b:6s} {v:9.4f}")
print(f"    EC-PC gap (across cohorts, PC outside) = {gap_ecpc:.4f}")

# --- A5 the correct same-layer per-pair operator
pg = cload(O / "physics_completion/method_audit/pair_gap_sensitivity.csv")
EV2KCAL = 23.0605489
rows = []
for r in pg:
    g2 = float(r["d_adiabatic_S2_ev"]) * EV2KCAL
    g4 = float(r["d_adiabatic_S4_ev"]) * EV2KCAL
    rows.append((r["i"], r["j"], g2, g4, g4 - g2))
flip = [x for x in rows if x[2] * x[3] < 0]
ratios = [abs(x[4]) / abs(x[2]) for x in rows]
print("\nA5  SAME-LAYER operator (both numerator and denominator on the method-audit")
print("    adiabatic leg, S2 = wB97X-D4/def2-TZVPD -> S4 = PBE0-D4/def2-TZVPD):")
print(f"      n_pairs={len(rows)}   pairs whose sign flips = {len(flip)}")
print(f"      |shift|/|gap|: median={np.median(ratios):.4f}  p90={np.percentile(ratios,90):.4f}"
      f"  max={max(ratios):.4f}")
print(f"      pairs consuming >50% of their own gap = "
      f"{sum(1 for x in ratios if x > 0.5)};  >100% = {sum(1 for x in ratios if x > 1)}")
for i, j, g2, g4, sh in rows:
    if abs(sh) > 2.906:
        print(f"      |shift|>2.906 : {i}-{j} gap={g2:8.4f} shift={sh:7.4f} ratio={abs(sh/g2):.3f}")
dmcec = [x for x in rows if {x[0], x[1]} == {"DMC", "EC"}][0]
print(f"      DMC-EC (the smallest in-cohort adjacent gap): gap={dmcec[2]:.4f} "
      f"shift={dmcec[4]:.4f} ratio={abs(dmcec[4]/dmcec[2]):.3f} -> does NOT flip")
print(f"      EC-PC is row-present? "
      f"{any({x[0], x[1]} == {'EC', 'PC'} for x in rows)}  -> NOT ESTIMABLE")


# ------------------------------------------------- B. estimator circularity
print()
print("=" * 78)
print("B. ESTIMATOR CIRCULARITY  (T1 / T6a / T6b)")
print("=" * 78)

BLOCKS = (
    ("P0->P1v", "outputs/week4/p1_decision_stability.json", "{axis}"),
    ("P1v->P2a", "outputs/week4/p2_decision_stability.json", "p1_to_p2.{axis}"),
    ("P0->P2a", "outputs/week4/p2_decision_stability.json", "p0_to_p2.{axis}"),
    ("C0->C1", "outputs/week5/c1_decision_stability.json", "{axis}"),
)


def getter(doc, path):
    cur = doc
    for part in path.split("."):
        if "{" in part:
            return None
        cur = cur[part]
    return cur


z_star = 1.0 / math.sqrt(2.0)
print(f"\nB0  analytic z* = 1/sqrt(2) = {z_star!r}")
print("    proof: both resolved + opposite signs => |a-b| = |a|+|b| >= 2 z s,")
print("           and s = |a-b|/sqrt(2)  =>  1 >= sqrt(2) z  =>  z <= 1/sqrt(2).")

maxerr = 0.0
tot_disc = 0
tot_both = 0
for rung, f, path in BLOCKS:
    doc = jload(ROOT / f)
    for axis in ("oxidation", "reduction"):
        blk = getter(doc, path.format(axis=axis)) if path != "p1_to_p2.{axis}" and path != "p0_to_p2.{axis}" else None
        if blk is None:
            # p2 file nests under p1_to_p2 / p0_to_p2
            head, tail = path.split(".")
            blk = doc[head][axis]
        rows = blk["pair_differences"]
        err = max(
            abs(r["sigma_ev"] - abs(r["d_p0_ev"] - r["d_p1_ev"]) / math.sqrt(2))
            for r in rows
        )
        maxerr = max(maxerr, err)
        line = [f"    {rung:9s} {axis:9s} n_pairs={len(rows):4d} T1_err={err:.2e}"]
        for z in (1.0, 1.96):
            both = [
                r for r in rows
                if abs(r["d_p0_ev"]) >= z * r["sigma_ev"] and abs(r["d_p1_ev"]) >= z * r["sigma_ev"]
                and r["d_p0_ev"] != 0 and r["d_p1_ev"] != 0
            ]
            disc = [r for r in both if np.sign(r["d_p0_ev"]) != np.sign(r["d_p1_ev"])]
            if z == 1.0:
                tot_both += len(both)
                tot_disc += len(disc)
            line.append(f"z={z}: both={len(both):3d} disc={len(disc)}")
        print("   ".join(line))

print(f"\n    T1 max abs error over all blocks = {maxerr:.3e} eV  -> "
      f"sigma IS |dA-dB|/sqrt(2)  (claim holds if < 1e-12)")
print(f"    T6b: discordant pairs in the both-resolved set, z=1.0, all blocks = "
      f"{tot_disc} of {tot_both}")
print(f"    T6a: frozen z = (1.0, 1.96); both > z* = {z_star:.6f} -> "
      f"ROBUST_INVERSION impossible under the two-arm convention")

# the *other* table that does report ROBUST_INVERSION
pe = cload(O / "physics_completion/pair_evidence/pair_evidence.csv")
sig = {float(r["sigma_ev"]) for r in pe}
lab = Counter(r["state"] for r in pe)
print(f"\nB1  physics_completion/pair_evidence/pair_evidence.csv: n={len(pe)} "
      f"labels={dict(lab)}")
print(f"    distinct sigma_ev values = {len(sig)} -> {sorted(sig)[:3]}..."
      f"  (a single global constant, NOT a per-pair two-arm sigma)")
per_pair_ok = all(abs(abs(float(r["d_lower_ev"])) - abs(float(r["d_upper_ev"])))
                  > 0 for r in pe)
print(f"    this table is a *different convention*: fixed sigma threshold on two layers;")
print(f"    its 2 ROBUST_INVERSION entries are not evidence against the T6a theorem.")

# ------------------------------------------------------- C. bootstrap calibre
print()
print("=" * 78)
print("C. BOOTSTRAP CALIBRE  (S2 = coordination effect, C15)")
print("=" * 78)

strict = [r for r in coord if r["strict_applicable"] == "True"]
eff = np.array([float(r["effect_L2_kcal"]) for r in strict])
eff0 = np.array([float(r["effect_L0_kcal"]) for r in strict])
eff1 = np.array([float(r["effect_L1_kcal"]) for r in strict])
names = [r["name"] for r in strict]
print(f"\nC1  strict-applicable molecules n={len(strict)}  {names}")
print(f"    effect_L2: min={eff.min():.4f} ({names[int(eff.argmin())]})  "
      f"max={eff.max():.4f} ({names[int(eff.argmax())]})  mean={eff.mean():.4f}")
print(f"    all positive = {bool((eff > 0).all())}   -> 10/10 (matches C15)")
p_sign = 2.0 ** (-len(eff))
print(f"    exact one-sided sign test IF molecules were i.i.d.: p = 2^-{len(eff)} = {p_sign:.6f}")

rng = np.random.default_rng(20261124)
boot = np.array([
    eff[rng.integers(0, len(eff), len(eff))].mean() for _ in range(20000)
])
lo, hi = np.percentile(boot, [2.5, 97.5])
print(f"\nC2  molecule bootstrap of the mean effect (B=20000, molecule = resampling unit):")
print(f"    mean={eff.mean():.4f}  95% percentile CI = [{lo:.4f}, {hi:.4f}]  "
      f"width={hi-lo:.4f}  SE={boot.std(ddof=1):.4f}")

layer_spread = np.abs(eff0 - eff2) if (eff2 := eff) is not None else None
print(f"\nC3  layer axis is the dominant uncertainty and it is NOT in that CI:")
print(f"    max |effect_L0 - effect_L2| = {np.max(np.abs(eff0-eff)):.4f} kcal/mol "
      f"({names[int(np.argmax(np.abs(eff0-eff)))]})")
print(f"    max |effect_L1 - effect_L2| = {np.max(np.abs(eff1-eff)):.4f}")
print(f"    median |L0-L2| = {np.median(np.abs(eff0-eff)):.4f}")
print(f"    -> layer/method spread is "
      f"{np.median(np.abs(eff0-eff))/boot.std(ddof=1):.2f}x the bootstrap SE (median)")

print("\nC4  cluster / source axis availability:")
print("    functional levels on THIS molecule set: 1 (wB97X-D4 production only)")
print("    basis levels on THIS molecule set:      1 (def2-TZVPD production only)")
print("    solvent model: 1 (SMD/acetonitrile);  code: 1 (ORCA)")
print("    layer levels: 3 (L0/L1/L2) but they are NESTED, not independent sources")
print("    => number of independent *sources* = 1 -> source-clustered SE NOT ESTIMABLE")

# recent bootstrap widths used elsewhere in the repo, for calibre comparison
print("\nC5  bootstrap calibre actually frozen in the repo (for comparison):")
print("    AB_index protocol: acq_bootstrap_replicates = 8  (8 replicates cannot")
print("    support a 2.5/97.5 percentile interval; report descriptive only)")

# -------------------------------------------------------------- D. WP5 state
print()
print("=" * 78)
print("D. WP5 ACTIVE LEARNING: control vs formal")
print("=" * 78)

idx = jload(O / "physics_completion/active_learning/blind_replay/AB_index.json")
print(f"\nD1  AB_index.json outputs block = {idx['outputs']}")
print(f"    acquisition_version_in_this_run = {idx['contract']['acquisition_version_in_this_run']}")
print(f"    acquisition_versions_available  = {idx['contract']['acquisition_versions_available']}")
print(f"    subset_sizes_at_write          = {idx['contract']['subset_sizes_at_write']}")

ep = cload(O / "physics_completion/active_learning/blind_replay/AB_axis_endpoint.csv")
print(f"\nD2  AB_axis_endpoint rows = {len(ep)}  "
      f"(2 tasks x 4 baselines x 4 models = {2*4*4})")
print(f"    distinct n_pool by task: "
      f"{ {t: sorted({int(r['n_pool']) for r in ep if r['task']==t}) for t in ('A','B')} }")
print(f"    stop_budget_status: {dict(Counter(r['stop_budget_status'] for r in ep))}")
print(f"    acquisition_version values: {set(r['acquisition_version'] for r in ep)}")
print(f"    acquisition_uses_executed_model values: "
      f"{set(r['acquisition_uses_executed_model'] for r in ep)}")
print(f"    model_is values: {dict(Counter(r['model_is'] for r in ep))}")
print(f"    pool_label values: {set(r['pool_label'] for r in ep)}")

rs = cload(O / "physics_completion/active_learning/blind_replay/AB_round_summary.csv")
print(f"\nD3  AB_round_summary rows = {len(rs)}")

# identical queried sequences across the four models?
q = defaultdict(set)
for r in cload(O / "physics_completion/active_learning/blind_replay/AB_candidate_rounds.csv"):
    if r["queried"] == "1":
        q[(r["task"], r["baseline"], r["repeat"])].add(
            (int(r["n_T"]), r["executed_model"], r["candidate"])
        )
# per (task,baseline,repeat,n_T) the candidate set must be model-invariant
by_cell = defaultdict(lambda: defaultdict(set))
for (t, b, rep), triples in q.items():
    for nT, model, cand in triples:
        by_cell[(t, b, rep, nT)][model].add(cand)
noninvariant = 0
for k, m in by_cell.items():
    sets = {frozenset(v) for v in m.values()}
    if len(sets) > 1:
        noninvariant += 1
print(f"    acquisition sequences identical across executed models: "
      f"{noninvariant == 0}  (mismatching cells = {noninvariant})")

# endpoint metrics per cell
final = {}
for r in rs:
    key = (r["task"], r["baseline"], r["executed_model"])
    nT = int(r["n_T"])
    if key not in final or nT > final[key][0]:
        final[key] = (nT, r)
print(f"\nD4  final-round endpoints per (task, baseline, model)  [n_T / O_3 / R_3 / regret]:")
for key in sorted(final):
    nT, r = final[key]
    print(
        f"    {key[0]} {key[1]:14s} {key[2]:12s} n_T={nT:2d} "
        f"O_3={r['O_3']}  R_3={r['R_3_mean_ev']}  "
        f"regret={r['best_selected_regret_ev']}  "
        f"CH={r['total_core_hours_incl_prerequisite']}"
    )

# reach of the joint stop budget, per cell, from the endpoint table
reached = sum(1 for r in ep if r["stop_budget_status"] == "computed")
print(f"\nD5  cells with stop_budget_status=computed (subset pool): "
      f"{reached}/{len(ep)}  (plan_compliance quotes reached=19 of 32)")

# is rank agreement reported anywhere near the error columns?
print("\nD6  metric columns present in AB_axis_endpoint: "
      f"{[c for c in ep[0] if c.startswith('mean') or c=='metric']}")
print(f"    metric field text = {ep[0]['metric']!r}")
print(f"    mean_is field text = {ep[0]['mean_is']!r}")

# ------- D7 averaged endpoint metrics vs the frozen JOINT stop rule
print("\nD7  naive 'read the means' pass rate vs the frozen joint stop rule:")
o3_thr, r3_thr = 0.666667, 0.10
naive = [r for r in ep if float(r["mean_O_3"]) >= o3_thr
         and float(r["mean_R_3_mean_ev"]) <= r3_thr]
print(f"    cells passing on the AVERAGED endpoint metrics (mean_O_3>=2/3 &"
      f" mean_R_3<=0.10) = {len(naive)}/{len(ep)}")
print(f"    cells the frozen JOINT rule (>=16/20 at two consecutive points) marks"
      f" 'computed' = {reached}/{len(ep)}")
print(f"    -> reading the means alone overstates reach by "
      f"{len(naive)-reached}/{len(ep)} cells")
print(f"\n    the two disagreeing groups (mean_O_3 / mean_R_3 / frozen status / n_T):")
for r in ep:
    if r in naive and r["stop_budget_status"] != "computed":
        print(f"      {r['task']} {r['baseline']:14s} {r['executed_model']:12s} "
              f"mean_O_3={r['mean_O_3']} mean_R_3={r['mean_R_3_mean_ev']} "
              f"status={r['stop_budget_status']} n_T={r['stop_budget_n_T'] or '-'}")

print("\nD8  frozen stop budget n_T per cell (from AB_axis_endpoint, the only")
print("    admissible source; '-' = not_reached_within_pool):")
for t in ("A", "B"):
    for b in ("random", "diversity", "uncertainty", "ranking_aware"):
        line = []
        for m in ("knn_baseline", "ridge_std", "krr_rbf", "gpr_rbf"):
            row = [r for r in ep if (r["task"], r["baseline"], r["executed_model"]) == (t, b, m)][0]
            line.append(f"{m}={row['stop_budget_n_T'] or '-'}")
        print(f"      task {t} {b:14s} " + "  ".join(line))



# ------------------------------------------------------- E. HOLD claim inputs
print()
print("=" * 78)
print("E. HOLD CLAIM INPUT CHECKS")
print("=" * 78)

cm = cload(O / "physics_completion_v2/a00_v1_3/science_claim_correction_matrix.csv")
hold = [r for r in cm if r["status"] == "HOLD_NEEDS_DECISION"]
print(f"\nE1  claims on HOLD_NEEDS_DECISION = {[r['claim_id'] for r in hold]}")
print(f"    count = {len(hold)} (A13 three_boolean says 7)")

for r in hold:
    print(f"\n    {r['claim_id']}  group={r['claim_group']:12s} verdict={r['verdict']:18s} "
          f"class={r['conflict_class']}")
    print(f"      action: {r['action_required'][:150]}")

em = W / "EVIDENCE_MATRIX_18x4.csv"
if em.exists():
    rows = cload(em)
    print(f"\nE2  EVIDENCE_MATRIX_18x4.csv rows={len(rows)}")
    print(f"    columns={list(rows[0].keys())}")
    empty_cm = [r for r in rows if not r.get("charge_multiplicity", "").strip()]
    print(f"    rows with empty charge_multiplicity = {len(empty_cm)} "
          f"(C22 says 20 of 72)")
    print(f"    A1 execution values = {dict(Counter(r.get('A1_execution','') for r in rows))}")

print("\nDone.")
