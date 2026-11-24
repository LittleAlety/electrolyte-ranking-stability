#!/usr/bin/env python
"""A02 — emit claim_matrix.csv, unresolved_claims.csv, stale_number_reconciliation.csv.

READ-ONLY with respect to the audited tree: writes only inside
outputs/physics_completion_v2/a02_claim_reconciliation/.

Claim population = the 26 original scientific claims C01..C26 of
outputs/physics_completion_v2/a00_v1_3/science_claim_correction_matrix.csv.

IMPORTANT namespace note baked into every row: A00-v2 reuses three of the same
ids (C04, C17, C26) for different objects.  Column `a00_v2_same_id` records that.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, ".."))

CLAIM_COLS = [
    "claim_id", "claim_group", "a00_v2_same_id", "original_statement", "original_evidence",
    "current_evidence", "old_vs_new_delta", "correction_reason", "affects_paper_conclusion",
    "paper_sections", "recompute_required", "human_adjudication_required", "verdict_type",
    "verdict_basis", "replacement_statement", "owner_ruling_ref", "evidence_anchor_status",
    "cross_ref_reviews", "residual_action",
]

# verdict_type ∈ {CONFIRMED, CORRECTED, WITHDRAWN, HOLD, BLOCKED}
CLAIMS = [
    dict(
        claim_id="C01", claim_group="coverage", a00_v2_same_id="",
        original_statement="48 main states pass main-state acceptance 48/48",
        original_evidence="plan v1.2 §0.1; plan_compliance.md roll-up main_runtime_computed=48/48, scientific acceptance 48/48 (sha 0a34b201b117)",
        current_evidence=("plan_compliance.md:16 re-read today: runtime_legs_computed=60/60, main_runtime_computed=48/48, "
                          "main_states_scientifically_accepted=48/48, frozen_delivery_main_states=48/48. BUT the acceptance gate "
                          "emit_wp2.py:284-289 tests opt_converged=='true', and that field is hard-coded true at "
                          "import_hpc_numfreq.py:232 while 60/62 rows of job_archive_manifest.csv carry an empty opt_converged. "
                          "A00-v2 OD-2 rules all 60 rows -> NOT_VERIFIED / OPT_SECTION_MISSING."),
        old_vs_new_delta="48/48 execution and 48/48 numerical traceability stand; the word 'acceptance' loses its warrant because the gate input was a constant, not a parsed Opt section.",
        correction_reason="The gate that produced 'scientifically accepted' consumed a hard-coded field (R3-C08). OD-2 forbids reading it as converged and forbids reading it as failed.",
        affects_paper_conclusion="yes", paper_sections="methods_a; results_A §1",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Execution/numerical axes PASS (independent re-parse 60/60 by R3). Acceptance axis NOT_ESTABLISHED; replaced by OD-2 status.",
        replacement_statement="60/60 runtime legs and 48/48 main positions executed and numerically traceable; geometry optimisation status = NOT_VERIFIED / OPT_SECTION_MISSING (60 rows), neither converged nor failed.",
        owner_ruling_ref="OD-2", evidence_anchor_status="INTACT",
        cross_ref_reviews="R3-C08, R3-C09, R3-C31; A00-v2 §5 PD-02",
        residual_action="Write the three axes separately in methods_a; never print '48/48 scientifically accepted'.",
    ),
    dict(
        claim_id="C02", claim_group="ensemble", a00_v2_same_id="",
        original_statement="strict ensemble = 44 accepted / 4 limited",
        original_evidence="plan v1.2 §0.1; superseded frozen table generation (sha c454fb7b on 06fca61/3a8f092)",
        current_evidence=("production_ensemble_labels.csv (48 rows, sha c21003f5e18a2faa...) recomputed row by row in this session "
                          "-> accepted 45 / limited 2 / provisional 1; non-accepted = C01|M_plus, C01|LiM_2plus, C04|LiM_2plus. "
                          "Cross-checked against plan_compliance.md:21 (accepted=45/48; provisional=1; limited=2) and "
                          "strict_recovery_v1_report.md (--check OK). A13 verdict.confirmed also records 45/2/1."),
        old_vs_new_delta="44/4 -> 45/2/1 over a 48-position denominator.",
        correction_reason="The 44/4 generation predates the 2026-11-17 promotion; C04|LiM_2plus was re-labelled limited->provisional in HEAD 93a09e9.",
        affects_paper_conclusion="yes", paper_sections="results_A §2; SI_A_limited_certificates",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Corrected value independently recomputed from the frozen table; the label table itself changed at HEAD (R2 S-12) and the change is evidence-backed (R2 S-13).",
        replacement_statement="45 accepted / 2 limited / 1 provisional over 48 main positions (45/72 if the denominator includes the 24 extension positions; the denominator must always be printed).",
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R1-G05, R2 S-11..S-14, R3-C30, R4-17",
        residual_action="Six downstream documents still carry 34/14/0, 44/4 or 45/3 - see stale_number_reconciliation.csv (D1, D3, D5-D12).",
    ),
    dict(
        claim_id="C03", claim_group="coverage", a00_v2_same_id="",
        original_statement="four limited states: DMC|M_plus, DMC|LiM_2plus (numerical), DOL|LiM_2plus, EC|LiM_2plus (conformation)",
        original_evidence="plan v1.2 §0.1",
        current_evidence=("Two limited (C01|M_plus, C01|LiM_2plus) + one provisional (C04|LiM_2plus); C09|LiM_2plus released to accepted by the "
                          "coverage review with the historical n_limited=1 retained and the gap recorded as 'tried, produced no separable member' "
                          "(recovery 4369383 duplicate RMSD 0.1683 A). New limitation: C09|LiM_2plus has Li-O = 2.415 A (next contact 4.566 A), "
                          "inside the 3.0 A li_contact_a rule but outside a 1.20x covalent-radius rule -> its A3 class is threshold-sensitive (R1-P63)."),
        old_vs_new_delta="4 limited -> 2 limited + 1 provisional + 1 released; plus one new threshold-sensitivity limitation on the released position.",
        correction_reason="DOL|LiM_2plus was released on 2026-10-28 (aafec18); EC|LiM_2plus is provisional, not limited.",
        affects_paper_conclusion="yes", paper_sections="results_A §2; SI_A_limited_certificates",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Recomputed from the frozen table; each of the four original states re-adjudicated against its own record.",
        replacement_statement="2 sampling_limited (C01|M_plus, C01|LiM_2plus) + 1 in_progress/provisional (C04|LiM_2plus); C09|LiM_2plus accepted with a long Li-O contact (2.415 A) and its historical limited count retained.",
        owner_ruling_ref="OD-4 (only for the EC position)", evidence_anchor_status="INTACT",
        cross_ref_reviews="R1-G05, R1-P63, R2 S-11, R2 S-25",
        residual_action="State the A3 Li-contact threshold (3.0 A) and denticity next to every 'complete complex' statement for C09/C14.",
    ),
    dict(
        claim_id="C04", claim_group="ensemble", a00_v2_same_id="EC|LiM_2plus HOLD (different object, same id)",
        original_statement="DMC|M_plus and DMC|LiM_2plus are a numerical-acceptance problem",
        original_evidence="plan v1.2 §0.1 and A04; production_ensemble_labels.csv rows C01|M_plus, C01|LiM_2plus",
        current_evidence=("Three mutually exclusive readings still coexist: (a) frozen table = sampling_limited + rescue_budget_exhausted (n_qc_failed=2); "
                          "(b) FINAL_VERDICT = E_single_screened_QC_failed with duplicate-geometry evidence (RMSD 0.035-0.048 A for M_plus, "
                          "0.043-0.077 A for LiM_2plus); (c) the recorded failures are VeryTightOpt convergence criteria "
                          "(energy_change 4.344e-7 > 2e-7; max_cycles_exhausted) plus candidate-conformer QC - R3-C09/C31. "
                          "(a) and (b) answer different questions ('needs more budget' vs 'no new material on this path')."),
        old_vs_new_delta="'numerical-acceptance problem' is replaced by three rival taxonomies, none of which has been adjudicated.",
        correction_reason="The taxonomy decides whether the next action is a budget request or a route abandonment. No owner ruling exists for this claim.",
        affects_paper_conclusion="yes", paper_sections="results_A §2; A04 closeout certificate",
        recompute_required="no", human_adjudication_required="yes",
        verdict_type="HOLD",
        verdict_basis="The original reading is not supported (the recorded failures are convergence/QC, not numerical acceptance) but no replacement is licensed. R4 classifies this as one of only two genuine scientific blockers.",
        replacement_statement="(none licensed - open)",
        owner_ruling_ref="NONE. OD-4 attaches to A00-v2's C04 = EC|LiM_2plus and does NOT adjudicate this row.",
        evidence_anchor_status="INTACT",
        cross_ref_reviews="R3-C09, R3-C19, R3-C31, R4-04 (E-F1); A00-v2 §5 PD-04",
        residual_action="PI must choose the taxonomy; A04 may not open a new numerical rescue arm before that.",
    ),
    dict(
        claim_id="C05", claim_group="qc", a00_v2_same_id="",
        original_statement="A04 must walk the DMC geometry five-threshold checklist",
        original_evidence="plan v1.2 A04",
        current_evidence=("The recorded failures are VeryTightOpt convergence criteria (energy_change 4.344e-7 > 2e-7; max_cycles_exhausted) and "
                          "candidate-conformer QC failures, not geometry five-threshold violations (R3-C09, R3-C31, R4-04). Independently, "
                          "A00-v2 PD-04 registers threshold-execution asymmetry: recovery legs fail at 3.13e-7 while 58/58 production legs run TightOpt "
                          "and are labelled PROTOCOL_CLEAN."),
        old_vs_new_delta="Checklist category corrected from 'geometry five thresholds' to 'convergence QC + candidate QC'; a new asymmetry finding is attached.",
        correction_reason="The three criteria (convergence QC / geometry five-threshold / ensemble absence) are independent and were being merged.",
        affects_paper_conclusion="no", paper_sections="methods_a; A04 closeout certificate",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Category error confirmed by independent re-parse of the failure records; the split is already implemented in the disposition table.",
        replacement_statement="A04 must report convergence QC, geometry five-threshold QC and ensemble absence as three separate criteria; the DMC gap is convergence QC + candidate duplicate, not a geometry threshold breach.",
        owner_ruling_ref="OD-1, OD-2", evidence_anchor_status="INTACT",
        cross_ref_reviews="R3-C09, R3-C31, R4-04; A00-v2 §5 PD-01/PD-04",
        residual_action="PD-04 stays HOLD until one ruler is declared for production and recovery legs.",
    ),
    dict(
        claim_id="C06", claim_group="coverage", a00_v2_same_id="",
        original_statement="DOL|LiM_2plus is a limited state awaiting rescue",
        original_evidence="plan v1.2 §0.1 and A04",
        current_evidence=("C09|LiM_2plus is accepted in the frozen table; the historical record is retained as n_limited=1 and the gap is recorded as "
                          "'tried, produced no separable member' (recovery 4369383 duplicate at 0.1683 A). Independent audit (R1-P63) confirms the label "
                          "and adds a limitation: Li-O = 2.415 A (next contact 4.566 A) is bond-forming under the project's 3.0 A li_contact_a rule but "
                          "a 2-fragment split under a 1.20x covalent-radius rule."),
        old_vs_new_delta="Status confirmed as accepted; one new threshold-sensitivity limitation added.",
        correction_reason="The release decision was already correct; the audit adds the denticity caveat rather than changing the label.",
        affects_paper_conclusion="yes", paper_sections="results_A §2; SI_A_limited_certificates",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CONFIRMED",
        verdict_basis="Accepted label reproduced from the frozen table; the historical limited count is retained rather than deleted; no evidence contradicts it.",
        replacement_statement=None,
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R1-G05, R1-P63, R2 S-25",
        residual_action="Print the 3.0 A contact rule next to the label; do not call 2.415 A a full first-shell contact without the threshold.",
    ),
    dict(
        claim_id="C07", claim_group="extension", a00_v2_same_id="",
        original_statement="none of the 24 extension states has actually been run",
        original_evidence="plan v1.2 §0.1",
        current_evidence=("EVIDENCE_MATRIX_18x4.csv (mtime 2026-11-22T17:10, sha 94760956d9f57c54, unchanged since - R2 S-17) records "
                          "A1_execution = COMPLETED on 72/72 positions, i.e. all 24 extension states. R1 rebuilt charge/multiplicity/NEL/formula/"
                          "connectivity from 24/24 job.out independently and all agree (R1-G12); 24/24 terminated normally; after the "
                          "EA|LiM_2plus pointer fix, 24/24 carry a parseable frequency block."),
        old_vs_new_delta="0 executed -> 24/24 executed (and 24/24 with frequency evidence after the pointer correction).",
        correction_reason="The plan audited a 2026-11-07 public push; local execution had already completed by 2026-11-22.",
        affects_paper_conclusion="yes", paper_sections="methods_a; results_A",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Two independent codes (matrix source_sha256 column and A13 recorded_sha256) agree 72/72; R1 rebuilt all identity fields from raw logs.",
        replacement_statement="All 24 extension states were executed and terminated normally; what is missing is the ensemble axis (conformer search), not the execution.",
        owner_ruling_ref="OD-7 (frequency pointer note)", evidence_anchor_status="INTACT",
        cross_ref_reviews="R1-G12, R2 S-09, R3-C13/C14, A00-v2 §4",
        residual_action="Re-baseline A05/A06 against 24 completed positions; the real gap is the ensemble axis.",
    ),
    dict(
        claim_id="C08", claim_group="extension", a00_v2_same_id="",
        original_statement="extension execution = 20 COMPLETED / 4 NOT_STARTED",
        original_evidence="EVIDENCE_MATRIX_18x4_summary.json (2026-11-17 20:51, sha 23a9865f) and FINAL_VERDICT#matrix_18x4_current",
        current_evidence=("The CSV (2026-11-22 17:10) and FINAL_VERDICT#evidence_matrix_after_tegdme both report 24/24 COMPLETED. The summary JSON "
                          "predates the CSV by five days, was never regenerated, and - although its own schema string says v3_geometry_authoritative - "
                          "still carries the v2 axis_tally (extension6 COMPLETED 20 / NOT_STARTED 4). R4-04 shows A1 execution values = {COMPLETED: 72}."),
        old_vs_new_delta="20/4 -> 24/24; the conflict is attributed to a stale self-declared-v3 summary rather than to a data disagreement.",
        correction_reason="Generation drift inside one package; the CSV and the verdict agree, so the summary is the outlier.",
        affects_paper_conclusion="no", paper_sections="SI_A_state72_qc",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Three-way comparison reproducible offline; A00-04 was designed to fire on exactly this drift.",
        replacement_statement="Extension execution = 24/24 COMPLETED; the 2026-11-17 summary is superseded and must be regenerated from the CSV.",
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R4-04 (E-F2); A00-v2 §6 OD (A00-04)",
        residual_action="Regenerate EVIDENCE_MATRIX_18x4_summary.json from the CSV and record the supersession inside the file (offline, append-only).",
    ),
    dict(
        claim_id="C09", claim_group="robustness", a00_v2_same_id="",
        original_statement="ROBUST_INVERSION = 0 (two-source sigma) means the ranking is stable",
        original_evidence="plan v1.2 §0.1",
        current_evidence=("The only frozen pair table gives ROBUST_INVERSION = 2 (66 pairs, STABLE 55 / UNRESOLVED 9, one single global sigma column "
                          "0.206521142 eV, R4-06). The 0 belongs to a different convention: sigma_ij = |d0-d1|/sqrt(2) is defined by the two models "
                          "being compared, so ROBUST_INVERSION is algebraically impossible whenever z* = 1/sqrt(2) = 0.7071 < z_primary = 1.0 "
                          "(max re-computation error 8.882e-16 eV over 8 blocks; 0 discordant among 504 pairs at z=1.0 - R4-04). "
                          "No two-source-sigma artifact (method source + conformer source) exists anywhere in the working tree."),
        old_vs_new_delta="'0 means the ranking is stable' is false; 0 is a definitional (algebraic) zero, not an observation. '2' is a fixed absolute-threshold sign test, not a significance result either.",
        correction_reason="Estimator circularity (T6a/T6b): the uncertainty of a comparison cannot be supplied by the two things being compared.",
        affects_paper_conclusion="yes", paper_sections="results_A §3; figures F15/F50 captions; SI_A_method_and_sigma",
        recompute_required="no", human_adjudication_required="yes",
        verdict_type="WITHDRAWN",
        verdict_basis="The clause 'means the ranking is stable' cannot be repaired: the number is a definitional zero. The number itself is confirmed as definitional, not overturned.",
        replacement_statement="f_robust_inv = 0 is definitional (T6a/T6b) at z* = 0.7071 < z_primary; it must always be printed with its denominator (504 pairs at z=1.0, 383 at z=1.96). Neither 0 nor 2 may be quoted as a significance statement.",
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R4-04 (E-B1), R4-05 (E-B2), R4-06 (E-B3)",
        residual_action="PI owes one line: which convention the paper cites (recommended: neither - cite mechanism_cases + targeted_recheck instead). Four artifacts still print 0 without the T6a note.",
    ),
    dict(
        claim_id="C10", claim_group="selection", a00_v2_same_id="",
        original_statement="main-set Top-3 = {AN, DMC, EC} is a stable decision",
        original_evidence="closure selection conclusion T1 / earlier drafts; FINAL_VERDICT.json#selection_conclusions[0]",
        current_evidence=("A13 operand_comparability rules 2.906 and 3.851 INCOMPARABLE_OPERANDS (cohort 12 vs 8; pair EC-PC vs EC-DME; L2 ensemble "
                          "free energy vs single-geometry adiabatic single point; single adjacent gap vs maximum over 28 pairs). R4-01 reproduces it and "
                          "adds two hardenings: (i) the pair that owns 3.851 has a gap of 37.916, so the ratio is 0.102, and on the 28 measurable pairs "
                          "0/28 flip with max |shift|/|gap| = 0.487; (ii) PC (C05) never entered the 8-molecule method-audit cohort, so the EC-PC "
                          "method-axis displacement is NOT ESTIMABLE. The A13 consequence was never implemented: FINAL_VERDICT.json:115 and :230 still "
                          "give '2.906 < 3.851' as the sole reason for TOP2_STABLE_THIRD_UNRESOLVED."),
        old_vs_new_delta="'stable decision' -> top-2 stable, third seat NOT ESTIMABLE on the method axis. The three numbers 2.906 / 3.851 / 5.971 themselves are unchanged.",
        correction_reason="The headline verdict rests on an operand the project had already declared invalid, and the third seat's own displacement is unmeasured.",
        affects_paper_conclusion="yes", paper_sections="results_A §3; figure F3",
        recompute_required="no", human_adjudication_required="yes",
        verdict_type="WITHDRAWN",
        verdict_basis="The claim 'Top-3 is a stable decision' is falsified as stated. Its own replacement (third seat not estimable) needs a PI sign-off and/or an unauthorised method-audit extension to PC.",
        replacement_statement="TOP2_STABLE ({AN, DMC}); THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS. On the 28 measurable method-cohort pairs the functional axis consumes at most 48.7% of a pair's own gap with 0/28 sign flips; the EC-PC pair was never measured.",
        owner_ruling_ref="", evidence_anchor_status="FINAL_VERDICT pin LOST (56e42784->14dc460e, HISTORICAL_BYTES_UNRECOVERABLE); CLOSURE_REPORT pin 9cdbf68f INTACT; METHOD_AXIS.json INTACT",
        cross_ref_reviews="R4-01 (E-A1), R4-02 (E-A2), R4-03 (E-A3); A13 operand_comparability",
        residual_action="Rewrite the T1 headline at 11 locations (see t1_headline_correction.md). Do not run a new PC method audit without authorisation.",
    ),
    dict(
        claim_id="C11", claim_group="selection", a00_v2_same_id="",
        original_statement="cross-set Top-3 = {SN, AN, FEC} with margin 13.153 kcal/mol",
        original_evidence="closure selection conclusion T2; FINAL_VERDICT.json#selection_conclusions[1]",
        current_evidence=("13.153 kcal/mol reproduces (R4-16). The robustness sentence is operator-mixed: 1.062 (per-molecule M_plus ensemble shift) and "
                          "2.051 (per-molecule DMSO basis substitution) are per-molecule quantities, while 3.851/5.971 are per-pair shifts; a "
                          "per-molecule bound can understate a pair gap by up to 2x. 'Applicable to those molecules' is unsupported for five extension "
                          "molecules (METHOD_AXIS.cohort_note = 'extension six = NOT_AVAILABLE')."),
        old_vs_new_delta="13.153 and the Top-3 composition stand; the perturbation comparison must be restricted to per-pair operators measured on the 8-molecule method cohort.",
        correction_reason="Mixing per-molecule and per-pair operators in one 'exceeds every perturbation' sentence overstates the robustness of a per-pair margin.",
        affects_paper_conclusion="yes", paper_sections="results_A §3",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CONFIRMED",
        verdict_basis="The numeric claim reproduces from METHOD_AXIS.json; only the accompanying comparison needs rewording, which does not overturn the conclusion direction.",
        replacement_statement="Cross-set Top-3 = {SN, AN, FEC} with a 13.153 kcal/mol k=3 margin on the single-structure layer; comparable per-pair perturbations measured on the 8-molecule method cohort are <= 3.851 (adiabatic) / <= 5.971 (vertical), i.e. at most 29% of the margin.",
        owner_ruling_ref="", evidence_anchor_status="FINAL_VERDICT pin LOST, but R4-16 re-derived every input from METHOD_AXIS.json (INTACT)",
        cross_ref_reviews="R4-16 (E-A4); A13 operand_comparability",
        residual_action="Delete 'applicable to those molecules'; move the per-molecule numbers to a separate sensitivity table with a unit warning.",
    ),
    dict(
        claim_id="C12", claim_group="mechanism", a00_v2_same_id="",
        original_statement="the second oxidation of LiM2+ is a lithium oxidation",
        original_evidence="superseded draft reading",
        current_evidence=("Recomputed in this session from outputs/physics_completion/state_identity/state_identity_qc.csv (60 rows, untouched by the "
                          "2026-11-24 rewrite): LiM_2plus 12/12 redox_localization_class = solvent_centered with max spin_share_li = 0.001083; "
                          "LiM_plus 12/12 = Li_centered with charge_share_li in 0.921884-0.966601. These reproduce the FINAL_VERDICT numbers "
                          "(<=0.001083 and 0.922-0.967) from a surviving first-hand artifact."),
        old_vs_new_delta="Li oxidation -> solvent-centred oxidation for LiM_2plus; Li-centred for LiM_plus.",
        correction_reason="The original reading was a draft error; the correction is now independently anchored outside the rewritten verdict file.",
        affects_paper_conclusion="yes", paper_sections="methods_a; results_A §4",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="12/12 + 12/12 reproduced from state_identity_qc.csv in this session, so the correction survives the loss of its original citation pin.",
        replacement_statement="The second oxidation (LiM_2plus) is solvent-centred 12/12 with |Li spin share| <= 0.001083; the first (LiM_plus) is Li-centred 12/12 with Li charge share 0.922-0.967.",
        owner_ruling_ref="", evidence_anchor_status="FINAL_VERDICT pin LOST; state_identity_qc.csv provides an independent INTACT anchor",
        cross_ref_reviews="R1 (identity layer), R4-04 (localization), A00-v2 §3",
        residual_action="Cite state_identity_qc.csv, not FINAL_VERDICT.json, as the evidence for this claim.",
    ),
    dict(
        claim_id="C13", claim_group="ranking", a00_v2_same_id="",
        original_statement="an 18-molecule strict ranking exists",
        original_evidence="plan v1.2 aspiration and cross-set headline",
        current_evidence=("NOT_CLAIMABLE. The registry shows 27 of 72 positions without an accepted ensemble (24 extension + 3 main); "
                          "MA|LiM_2plus lost its target species at the converged endpoint (Li 3.956 A, R1-P66); TEGDME is single-conformer; "
                          "the extension set is 0/24 confirmed accepted with 4 claimed-but-unverified (OD-7). COVERAGE_CLOSED and "
                          "STRICT_ENSEMBLE_COMPLETE are both false, independently computable."),
        old_vs_new_delta="An 18-molecule ranking does not exist and cannot be assembled from the present evidence.",
        correction_reason="Two separate closed claims (T1 layer, T2 cross-set) exist; a single 18-molecule ranking does not.",
        affects_paper_conclusion="yes", paper_sections="results_A §3; discussion",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="WITHDRAWN",
        verdict_basis="No single layer covers all 18 molecules; the gap count is mechanical and reproducible from the registry.",
        replacement_statement="Report two closed claims with explicit cohorts: the 12-molecule L2 ensemble layer (top-2 only) and the 17-molecule cross-set single-structure layer.",
        owner_ruling_ref="OD-7 (extension 0/24 confirmed)", evidence_anchor_status="INTACT",
        cross_ref_reviews="R1-G01/G04, R3-C28, R4-04; A00-v2 §9",
        residual_action="Delete '18-molecule ranking' from every abstract and figure caption.",
    ),
    dict(
        claim_id="C14", claim_group="statistics", a00_v2_same_id="",
        original_statement="thermal correction does not change any resolvable pairwise direction",
        original_evidence="closure strict conclusion S1",
        current_evidence=("66 main-set pairs; exactly 1 sign flip on L0->L1 (DMC-EC, 0.19 kcal/mol), adjudicated UNRESOLVED rather than a flip; "
                          "strict_recovery_v1_report.md keeps every failed leg with its verytight_convergence reason (no threshold relaxation, "
                          "R3-C31). No audit in this round produced contradicting evidence."),
        old_vs_new_delta="unchanged",
        correction_reason="n/a - audited and not overturned",
        affects_paper_conclusion="yes", paper_sections="results_A §3; SI_A_method_and_sigma",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CONFIRMED",
        verdict_basis="Survives the loss of one citation pin (CLOSURE_REPORT 9cdbf68f intact); the single flip is adjudicated rather than suppressed.",
        replacement_statement=None,
        owner_ruling_ref="", evidence_anchor_status="FINAL_VERDICT pin LOST; CLOSURE_REPORT pin INTACT",
        cross_ref_reviews="R2 S-18, R3-C31, R4-04",
        residual_action="Carry the UNRESOLVED adjudication of DMC-EC with the claim; do not describe it as a flip.",
    ),
    dict(
        claim_id="C15", claim_group="statistics", a00_v2_same_id="",
        original_statement="Li coordination raises the oxidation free-energy gap",
        original_evidence="closure strict conclusion S2",
        current_evidence=("10/10 protocol-clean main molecules positive, effect_L2 in +9.1174..+26.1058 kcal/mol, sign consistent at L0/L1/L2 "
                          "(R4-07 independent recomputation from COORDINATION_EFFECT.csv). MANDATORY LIMITATION newly established: n_source = 1 "
                          "(one functional, one basis, one solvent model, one code, one geometry protocol), so the source-clustered standard error is "
                          "NOT ESTIMABLE; the molecule bootstrap interval [11.7682, 18.8198] (B=2e4, SE=1.8023) describes the molecule axis only; the "
                          "layer axis spread (max |L0-L2| = 6.0062 kcal/mol on DME, median 1.8442) is 3.3x the molecule bootstrap SE."),
        old_vs_new_delta="The effect direction and magnitude are unchanged; the uncertainty statement is corrected: no source-level interval exists, and the molecular interval understates total uncertainty.",
        correction_reason="A 10/10 sign test across molecules with a single source cannot test source independence; reporting the molecular bootstrap as if it did would overstate significance.",
        affects_paper_conclusion="yes", paper_sections="results_A §4; figure F3; SI_A_method_and_sigma",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Numbers reproduced independently; the correction is to the inferential claim attached to them, not to the effect.",
        replacement_statement="Li coordination raises the oxidation gap in 10/10 strict-applicable molecules (+9.117 to +26.106 kcal/mol, sign-consistent across L0/L1/L2) with n_molecule = 10, n_source = 1, source-clustered SE = NOT_ESTIMABLE; the layer-axis spread (up to 6.006 kcal/mol) dominates the molecule-axis bootstrap (SE 1.802).",
        owner_ruling_ref="", evidence_anchor_status="FINAL_VERDICT pin LOST; COORDINATION_EFFECT.csv INTACT",
        cross_ref_reviews="R4-07 (E-C1), R4-08 (E-C2), R4-09 (E-C3)",
        residual_action="Every citation of S2 must print n_molecule, n_source, and 'source-clustered SE = NOT_ESTIMABLE' together.",
    ),
    dict(
        claim_id="C16", claim_group="statistics", a00_v2_same_id="",
        original_statement="conformer search depth is adequate on both sets",
        original_evidence="implied by the 'single-structure to ensemble shift' phrasing of earlier rounds",
        current_evidence=("48 main positions hold 80 unique members over 98 evaluated candidates (18 QC failures): about 2 candidates per position, "
                          "max 3, and 24/48 positions hold exactly one member. The extension set has one start per state and M/M_plus share a geometry "
                          "file, so the measured shifts (M <=0.785, M_plus <=1.062, LiM_plus <=8.063, LiM_2plus <=3.311 kcal/mol) are lower bounds. "
                          "Audit findings that deepen the correction: n_registered excludes the primary member, and three positions with "
                          "n_registered=0 are nevertheless accepted/complete (R3-C26); the extension label table marks 3 sampling_limited rows as "
                          "accepted, violating the frozen acceptance_decision rule (R3-C29); A00-v2 rules the extension set 0/24 confirmed accepted (OD-7)."),
        old_vs_new_delta="'adequate' -> not adequate: shifts are lower bounds and 24/48 positions are single-structure point estimates wearing an ensemble label.",
        correction_reason="Two candidates per position is not a search depth; three accepted positions have zero registered candidates.",
        affects_paper_conclusion="yes", paper_sections="discussion; SI_A_limited_certificates",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Counts recomputed from the frozen tables; the three n_registered=0 accepted positions are a label-semantics defect, not a threshold question.",
        replacement_statement="Search depth is NOT adequate: shifts are lower bounds, 24/48 main positions are single-structure, and 'accepted' at three positions means 'one point estimate'. Never present the four shift numbers as risk estimates.",
        owner_ruling_ref="OD-7", evidence_anchor_status="FINAL_VERDICT pin LOST; README pin LOST (795d9422->97419bc7); production tables INTACT",
        cross_ref_reviews="R3-C26, R3-C28, R3-C29, R4-05; A00-v2 §7",
        residual_action="Rename n_registered -> n_extra_registered and add n_pool_members; re-adjudicate the three n_registered=0 accepted positions as single_structure_point.",
    ),
    dict(
        claim_id="C17", claim_group="provenance", a00_v2_same_id="TMP|LiM_plus li_o_ang HOLD (different object, same id)",
        original_statement="the 60 main legs share one geometry protocol, so the 7 protocol-clean molecule subset is the analysis basis",
        original_evidence="CLOSURE_REPORT_20261117.md / README (matrix generation v2)",
        current_evidence=("The premise is false. 58/58 geometry-producer logs are TightOpt and 58/58 violate at least one frozen VeryTightOpt "
                          "threshold (dE 53/58, RMSg 49/58, MAXg 37/58, RMSd 53/58, MAXd 55/58 - R3-C09). 46/48 main positions come from TightOpt "
                          "and only C08|M / C09|M from VeryTightOpt (via the M_tzvpd rescue), yet all 48 are labelled a4 = PROTOCOL_CLEAN (R3-C10). "
                          "Separately, the '7-clean' margin 4.8367 kcal/mol (PC-TMP) and the 12-molecule 2.906 (EC-PC) are different cohorts AND "
                          "different seats and must never appear in one sentence (R4 table U3)."),
        old_vs_new_delta="'one geometry protocol' -> two protocol tiers with asymmetric threshold execution; '7 molecule subset' -> cohort label must be declared (12 / 7 / 8).",
        correction_reason="The frozen threshold was applied to recovery legs and never to production legs; the subset choice changes both the Top-3 membership and the margin.",
        affects_paper_conclusion="yes", paper_sections="methods_a; results_A §3",
        recompute_required="no", human_adjudication_required="yes",
        verdict_type="HOLD",
        verdict_basis="The premise is disproven, but which cohort (12 / 7 / 8) is the primary analysis layer is a PI decision, and PD-04 (threshold asymmetry) is already HOLD.",
        replacement_statement="(none licensed until the cohort is chosen) - 46/48 main geometries are legacy TightOpt, 2/48 VeryTightOpt; the two tiers must be labelled.",
        owner_ruling_ref="NONE. OD-5 attaches to A00-v2's C17 = TMP|LiM_plus (li_o_ang) and does NOT adjudicate this row.",
        evidence_anchor_status="INTACT",
        cross_ref_reviews="R3-C09, R3-C10, R3-C11, R3-C12, R4-04 (E-F4); A00-v2 §5 PD-01/PD-04",
        residual_action="PI must name the primary cohort; until then the 4.84 kcal/mol figure and the '7 protocol-clean molecules' sentence stay quarantined.",
    ),
    dict(
        claim_id="C18", claim_group="provenance", a00_v2_same_id="",
        original_statement="the 18x4 closure evidence set is not part of the auditable repository",
        original_evidence="plan v1.2 §0.1 caveat ('not a live audit of local work/')",
        current_evidence=("Still true and now quantified. `.gitignore:76 work/*` covers the 59 in-tree paths; the 13 parent-root paths are not inside "
                          "any git repository. `git ls-files` matches 0 of the 72 source files. NEW MEASUREMENT (this session): A00-v2 OD-9 produced "
                          "evidence/source_snapshots/snapshot_20261124/ (72 raw files, 47 MB, SHA256SUMS_source.txt, source_manifest.csv), but "
                          "`git ls-files evidence/` returns 0 and `git status` still reports `?? evidence/` - so OD-9 currently delivers a DISK "
                          "snapshot, not a version-control ingestion."),
        old_vs_new_delta="unchanged in substance; the OD-9 remedy is prepared but uncommitted, so the claim remains true today.",
        correction_reason="n/a - audited and not overturned; one refinement added about what OD-9 actually delivered.",
        affects_paper_conclusion="yes", paper_sections="methods_a; SI_reproduction_manifest",
        recompute_required="no", human_adjudication_required="yes",
        verdict_type="CONFIRMED",
        verdict_basis="Independently re-verified with git plumbing: 0/72 tracked, 13 parent paths outside version control, evidence/ untracked.",
        replacement_statement=None,
        owner_ruling_ref="OD-9 (decision issued; the commit itself is not executed)", evidence_anchor_status="INTACT",
        cross_ref_reviews="R2 S-05, R2 S-06, R2 S-07, R2 §7 R-A/R-B; A00-v2 §8",
        residual_action="The commit of evidence/source_snapshots/ is a release action, not an audit action; A02 cannot perform it. Until committed, 'evidence frozen' means 'one copy on this disk'.",
    ),
    dict(
        claim_id="C19", claim_group="cost", a00_v2_same_id="",
        original_statement="557.185 core-hours is the project compute total",
        original_evidence="production ledger subtotal (sha 1fa06256a6e760b7)",
        current_evidence=("557.185 CH is a documented 60-leg main-table subtotal only. Three legs (EA|M, EA|M_plus, MA|M_plus) carry unknown hours and "
                          "must never be read as zero. R3-C19: the two 'incomplete' rows are by construction - cost_scope says 'do not substitute zero "
                          "or HPC runtime', so the HPC segment is exact (17.211738 / 17.452770) while the total is deliberately blank. R3-C22: 6.03 is a "
                          "ratio of means; the per-leg multipliers are 4.75x-7.61x, so only the per-leg range may be used. R3-C21: TEGDME = 431.08111 CH "
                          "exact, and its four legs are AnFreq-only (no Opt), so it is a lower bound on a production leg."),
        old_vs_new_delta="'project total' -> '60-leg main-table subtotal'; and the incomplete rows are re-explained as 'HPC segment known, total deliberately unknown'.",
        correction_reason="Three different denominators coexist (HPC-only, local-only, single-HPC total); calling any of them a project total is unsupported.",
        affects_paper_conclusion="no", paper_sections="SI_A_attempts_and_cost",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Arithmetic reproduced exactly; the defect is nomenclature and the erasure of cost_scope by the AnFreq fold.",
        replacement_statement="557.185 core-hours is the 60-leg main-table subtotal; 2 legs are incomplete by design (HPC segment known, total unknown) and 3 legs have unknown hours (never zero). Budget the extension ensemble with per-leg multipliers 4.75x-7.61x, never with the 6.03 mean ratio or the p90.",
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R3-C19, R3-C20, R3-C21, R3-C22, R3-C23, R3-C24",
        residual_action="A03 must add a cost_basis column (hpc_segment_only / local_only / single_hpc_total) before any budget statement.",
    ),
    dict(
        claim_id="C20", claim_group="extension", a00_v2_same_id="",
        original_statement="the six extension molecules and the five broad-pool candidates form the extension cohort",
        original_evidence="physics_completion_extension_pool.csv as read",
        current_evidence=("The pool file holds 11 rows: 6 core_remaining (FEC, VC, TEGDME, EA, MA, SN) plus 5 broad_pool candidates (DEE, THTO, ES, PS, "
                          "HMDSO); only the 6 core_remaining rows belong to the 18-molecule core set. Additional limitation (R1-G11): the two cohorts are "
                          "'separately registered', not 'independently sourced' - the extension-pool SMILES are byte-identical to core_set.csv."),
        old_vs_new_delta="the cohort filter is confirmed; 'independent source' is downgraded to 'separate registration'.",
        correction_reason="Filtering on source_pool == core_remaining is required in every registry build.",
        affects_paper_conclusion="no", paper_sections="methods_a",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Row count and cohort membership reproduce; provenance wording tightened.",
        replacement_statement="The extension cohort is the 6 core_remaining molecules; the 5 broad_pool candidates are excluded from the 18-molecule core set. The two cohorts share metadata provenance (core_set.csv SMILES) and differ only in registration and evidence root.",
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R1-G11, R2 S-01/S-02",
        residual_action="Keep 'separate registration' wording; never describe the two cohorts as independent sources.",
    ),
    dict(
        claim_id="C21", claim_group="identity", a00_v2_same_id="",
        original_statement="a neutral InChIKey is available for the 18 parent molecules",
        original_evidence="plan v1.2 A01 required field neutral_inchikey",
        current_evidence=("Re-verified this session: `grep -rli inchikey data/` returns 0 files; data/metadata/core_set.csv has no InChIKey column; the "
                          "registry records neutral_inchikey = not_available_in_source and falls back to the canonical SMILES."),
        old_vs_new_delta="unchanged - the field still does not exist.",
        correction_reason="n/a - blocker persists",
        affects_paper_conclusion="no", paper_sections="H1-01 neutral_parent_identity",
        recompute_required="no", human_adjudication_required="yes",
        verdict_type="HOLD",
        verdict_basis="The H1 handoff cannot be built until InChIKeys are generated and reviewed, or the handoff is formally downscoped to SMILES identity.",
        replacement_statement="(none) - open",
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R4-05 (E-F5)",
        residual_action="Generate InChIKeys offline (RDKit/OpenBabel suffice) or formally downgrade H1-01 to SMILES identity.",
    ),
    dict(
        claim_id="C22", claim_group="identity", a00_v2_same_id="",
        original_statement="charge/multiplicity is recorded for all 72 positions",
        original_evidence="plan v1.2 A01 automatic check",
        current_evidence=("20 of 72 positions (FEC, VC, EA, MA, SN x 4 states) carry an empty charge_multiplicity cell in EVIDENCE_MATRIX_18x4.csv; the "
                          "other 52 carry a value, formatted inconsistently ('1/2' vs '+1/2'), and all 52 match the canonical mapping. R1's independent "
                          "rebuild from 20/20 job.out matched expectation on every field (IC-5); R3-C18 shows the registry's basis and q/m for those 20 "
                          "rows are inferred, not source-recorded."),
        old_vs_new_delta="'recorded for all 72' -> 'recorded for 52/72; the other 20 are reconstructable from the job inputs and all reconstruct correctly'.",
        correction_reason="The fact was never missing, only the archive entry; conflating the two mis-describes the evidence state.",
        affects_paper_conclusion="no", paper_sections="SI_A_state72_qc",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Count reproduced (20/72 empty); the 20 reconstructions all agree, so this is an archival gap, not a chemistry gap.",
        replacement_statement="Charge/multiplicity is source-recorded for 52/72 positions and independently reconstructed from the job inputs for the remaining 20 (all consistent); the frozen matrix must not be edited, so the reconstruction is registered as a separate recheck list.",
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R1-G10, R1-IC-5, R3-C18, R4-05 (E-F6)",
        residual_action="A07 must register the 20-row reconstruction list (from job.inp '* xyzfile <q> <m>') as first-hand evidence; do not backfill the frozen matrix.",
    ),
    dict(
        claim_id="C23", claim_group="external validity", a00_v2_same_id="",
        original_statement="the computational redox ordering is experimentally validated",
        original_evidence="Gate 1 aspiration",
        current_evidence=("Gate 1 remains NOT_CLOSABLE (OD-8): the anchor audit holds 87 rows with tier_1 = 0, tier_2 = 14, tier_3 = 73 and a permanent "
                          "transcription-validation limitation; the requirement needs >= 7 same-source comparable experimental series."),
        old_vs_new_delta="'validated' -> not validated and not closable; the deliverable is 'decision quality within the computed conditions'.",
        correction_reason="No qualifying external series exists; internal computation cannot substitute for it.",
        affects_paper_conclusion="yes", paper_sections="results_A §5; discussion",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="WITHDRAWN",
        verdict_basis="OD-8 keeps NOT_CLOSABLE; the withdrawal is a standing owner decision, not a new finding.",
        replacement_statement="The computed redox ordering is internally consistent and reproducible but NOT experimentally validated; Gate 1 is NOT_CLOSABLE and the 7-molecule same-source requirement is not relaxed.",
        owner_ruling_ref="OD-8", evidence_anchor_status="INTACT",
        cross_ref_reviews="R4-11 (Gate 1), A00-v2 §10",
        residual_action="Every abstract sentence must say 'decision quality within the computed conditions'.",
    ),
    dict(
        claim_id="C24", claim_group="registry", a00_v2_same_id="",
        original_statement="the 60 runtime legs map onto 48 canonical positions",
        original_evidence="production ledger accounting (sha 1fa06256a6e760b7)",
        current_evidence=("Confirmed: 12 molecules x 5 leg labels (M, M_tzvpd, M_plus, LiM_plus, LiM_2plus) = 60 legs; M and M_tzvpd collapse onto one "
                          "canonical neutral position -> 48. A00-02 PASS; R3-C02 and R3-C27 re-verify the fold. Limitation: the 12 def2-TZVP 'M' rows "
                          "violate the frozen basis_by_state and are indistinguishable from production rows in the ledger, and position keys differ across "
                          "products (A5_EVIDENCE uses C0x|M_tzvpd, the label table uses mol_id + state)."),
        old_vs_new_delta="unchanged in substance; two supporting defects registered (basis_by_state violation, non-unified position key).",
        correction_reason="n/a - audited and not overturned",
        affects_paper_conclusion="no", paper_sections="methods_a; SI_A_state72_qc",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CONFIRMED",
        verdict_basis="Leg arithmetic reproduced (48 + 12 = 60) and the canonical collapse re-verified.",
        replacement_statement=None,
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="R3-C02, R3-C27, R1-G18, A00-v2 §7",
        residual_action="Add a role column (production / legacy_pilot) and a global position_id; state the M -> M_tzvpd mapping in the text.",
    ),
    dict(
        claim_id="C25", claim_group="registry", a00_v2_same_id="",
        original_statement="a 72-key registry can be built mechanically from the ledger",
        original_evidence="implementation assumption",
        current_evidence=("False: the ledger holds 5 state labels per main molecule and the extension pool holds 11 rows for 6 core roles, so a mechanical "
                          "build yields 84 or 60 keys, never 72. The registry must consume EVIDENCE_MATRIX as the position authority and treat the ledger "
                          "as leg provenance. Implemented: A00-01 reports 72 unique keys."),
        old_vs_new_delta="mechanical build from the ledger -> build from the matrix with the ledger as leg provenance.",
        correction_reason="The ledger enumerates legs, not positions.",
        affects_paper_conclusion="no", paper_sections="methods_a",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="A00-01 PASS on 72 unique keys confirms the corrected construction.",
        replacement_statement="The 72-key registry is built from EVIDENCE_MATRIX_18x4.csv as the position authority; the ledger supplies leg provenance only. Keep the assert_72_unique test permanently.",
        owner_ruling_ref="", evidence_anchor_status="INTACT",
        cross_ref_reviews="A00-01; R3-C27",
        residual_action="Keep the uniqueness assertion as a permanent contract test.",
    ),
    dict(
        claim_id="C26", claim_group="provenance", a00_v2_same_id="phantom deletions (SAME object)",
        original_statement="the reviewed coverage-v4 candidate and bounded replay evidence archived in commit 06fca61 is present in the working tree",
        original_evidence="commit 06fca61; git status showed 54 tracked deletions with no bytes on disk",
        current_evidence=("`git status --porcelain` deletion count = 0. The 53 files under work/coverage_fix_20261106/ (50) and work/coverage_review_20261106/ "
                          "(3) are all present with the H flag - they were phantom deletions caused by .gitattributes, already cleared in HEAD. The 54th, "
                          "scripts/wp_production/wp1_audit_src.txt, is recorded in 93a09e9 as R100 (100% similarity) renamed to "
                          "scripts/production/ingest/wp1_audit_src.txt, which exists on disk: zero bytes lost."),
        old_vs_new_delta="'54 deleted, no bytes on disk' -> '53 phantom + 1 R100 rename, zero bytes lost'.",
        correction_reason="The deletion report was an artefact of the index state plus one committed rename.",
        affects_paper_conclusion="no", paper_sections="SI_reproduction_manifest; methods_a",
        recompute_required="no", human_adjudication_required="no",
        verdict_type="CORRECTED",
        verdict_basis="Git plumbing reproduces both halves; OD-6 closes it append-only with pre/post evidence retained.",
        replacement_statement="Closed append-only: 53 phantom deletions cleared, 1 R100 rename verified, zero byte loss. Closure does not imply all sources are in version control - see C18.",
        owner_ruling_ref="OD-6", evidence_anchor_status="INTACT",
        cross_ref_reviews="R2 S-27, R4-05 (E-F7)",
        residual_action="Record the pre/post status and the R100 evidence in the A12 reproduction manifest; delete nothing.",
    ),
]

UNRESOLVED = [
    dict(claim_id="C04", blocker_class="SCIENCE_ADJUDICATION",
         what_is_missing="Owner choice between three rival taxonomies for the two DMC positions (sampling_limited/budget-exhausted vs E_single_screened_QC_failed/duplicate-geometry vs VeryTightOpt convergence QC).",
         what_would_close_it="A one-line PI ruling naming the taxonomy and whether the next step is a budget request or route abandonment.",
         owner_or_stage="PI -> A04", needs_new_compute="no", severity="high",
         note="R4 calls this one of only two genuine scientific blockers among the seven original HOLDs."),
    dict(claim_id="C09", blocker_class="NAMING_ADJUDICATION",
         what_is_missing="Which sigma convention the paper cites (two-arm definitional sigma giving 0, or the single global 0.2065 eV threshold giving 2). Both are now fully attributed; neither is a significance statement.",
         what_would_close_it="One sentence freezing the convention, plus the T6a/T6b annotation in the four artifacts that still print 0 without it.",
         owner_or_stage="PI -> A09/A10", needs_new_compute="no", severity="medium",
         note="No longer requires computation, only a ruling."),
    dict(claim_id="C10", blocker_class="NOT_ESTIMABLE_AND_UNAUTHORISED_COMPUTE",
         what_is_missing="The functional-axis displacement for the EC-PC pair: PC (C05) never entered the 8-molecule method-audit cohort, so the third seat's own method-axis sensitivity does not exist.",
         what_would_close_it="Either accept THIRD_SEAT_NOT_ESTIMABLE_ON_METHOD_AXIS as the final wording, or authorise a new method-audit leg for PC (new quantitative computation - not authorised).",
         owner_or_stage="PI", needs_new_compute="yes (only for the second option)", severity="high",
         note="The 11 stale '2.906 < 3.851' statements are rewritten by A02 as a superseding correction, not by editing the frozen verdict file."),
    dict(claim_id="C15", blocker_class="NOT_ESTIMABLE_BY_CONSTRUCTION",
         what_is_missing="A source-clustered standard error for the coordination effect: n_source = 1 (one functional, one basis, one solvent model, one code, one geometry protocol).",
         what_would_close_it="A second independent source (different functional/basis/solvent model/code) would be required; nothing available in the current tree can close it.",
         owner_or_stage="permanent limitation", needs_new_compute="yes (a genuinely independent source)", severity="medium",
         note="Permanent: must be printed as NOT_ESTIMABLE, never filled by the molecule bootstrap."),
    dict(claim_id="C16", blocker_class="LABEL_SEMANTICS_REPAIR",
         what_is_missing="n_registered excludes the primary member; three positions with n_registered=0 are labelled accepted/complete; the extension label table marks 3 sampling_limited rows as accepted.",
         what_would_close_it="Rename/add columns, re-adjudicate the three positions as single_structure_point, and re-issue the extension label table through the coverage-review channel.",
         owner_or_stage="A05", needs_new_compute="no", severity="high",
         note="This is a labelling defect, not a threshold question."),
    dict(claim_id="C17", blocker_class="SCIENCE_ADJUDICATION",
         what_is_missing="A PI decision on which cohort (12 / 7 / 8) is the primary analysis layer, given that the 7-molecule clean subset and the 12-molecule table disagree on both the Top-3 membership and the margin.",
         what_would_close_it="One cohort label frozen into methods_a; the 4.84 kcal/mol figure either re-derived on that cohort or marked superseded.",
         owner_or_stage="PI -> A09", needs_new_compute="no", severity="high",
         note="Premise already disproven (two protocol tiers, 58/58 producer legs TightOpt); only the cohort choice is open."),
    dict(claim_id="C18", blocker_class="RELEASE_ACTION",
         what_is_missing="The committed ingestion of the 72 source files (OD-9): evidence/source_snapshots/snapshot_20261124/ exists on disk (72 files, 47 MB) but git tracks 0 files under evidence/.",
         what_would_close_it="An authorised commit of evidence/source_snapshots/ (48 MB class) plus the parent-root SHA256SUMS.",
         owner_or_stage="owner/A12", needs_new_compute="no", severity="high",
         note="A02 cannot commit; reported so the parent can route it."),
    dict(claim_id="C21", blocker_class="MISSING_FIELD",
         what_is_missing="Neutral InChIKeys for the 18 parent molecules (0 occurrences of 'inchikey' anywhere under data/).",
         what_would_close_it="Offline generation + review (RDKit/OpenBabel), or a formal downscope of H1-01 to SMILES identity.",
         owner_or_stage="author", needs_new_compute="no", severity="medium",
         note="Offline; no electronic-structure computation needed."),
    dict(claim_id="C08", blocker_class="ACCOUNTING_REGENERATION",
         what_is_missing="EVIDENCE_MATRIX_18x4_summary.json still carries the 2026-11-17 axis_tally (20 COMPLETED / 4 NOT_STARTED) while self-declaring schema v3.",
         what_would_close_it="Regenerate the summary from the CSV and record the supersession inside the file (offline, append-only).",
         owner_or_stage="author -> A05", needs_new_compute="no", severity="low",
         note="Pure bookkeeping; no decision needed."),
    dict(claim_id="C22", blocker_class="ARCHIVE_REPAIR",
         what_is_missing="The 20 positions with empty charge_multiplicity in the frozen matrix (all 20 reconstruct correctly from job.inp).",
         what_would_close_it="A07 registers the reconstruction list as first-hand evidence; the frozen matrix must not be edited.",
         owner_or_stage="A07", needs_new_compute="no", severity="medium",
         note="Fact not missing; archive missing."),
    dict(claim_id="C10/C11/C12/C14/C15/C16 (anchor)", blocker_class="EVIDENCE_ANCHOR_LOST",
         what_is_missing="Original bytes of FINAL_VERDICT.json (56e42784), CLAIM_LEDGER.csv and work/README.md (795d9422), rewritten 2026-11-24 07:42; work/ is gitignored with no backup.",
         what_would_close_it="Cannot be closed. C12 is re-anchored to state_identity_qc.csv, C11/C15 to METHOD_AXIS.json + COORDINATION_EFFECT.csv, C14 to CLOSURE_REPORT_20261117.md; C16's README anchor is gone.",
         owner_or_stage="permanent (HISTORICAL_BYTES_UNRECOVERABLE)", needs_new_compute="no", severity="high",
         note="Treated as 'citation anchor invalid', never as 'claim overturned'."),
]

STALE = [
    # id, file, line, stale_text, authoritative_value, delta_class, verdict, authority_source, proposed_text, action_owner, applies_now
    ("D1", "README.md", "16", "生产系综 | **accepted 45/48** · provisional 0 · limited 3", "accepted 45 / limited 2 / provisional 1 (48)", "MEMBER_SWAP", "FAIL",
     "production_ensemble_labels.csv sha c21003f5", "生产系综 | **accepted 45/48** · provisional 1 · limited 2",
     "regenerate README via build_github_readme.py (do not hand-edit)", "no - generator rerun required"),
    ("D2a", "README.md", "19", "scripts/wp_production/strict_readiness_wiring.py", "scripts/production/validation/strict_readiness_wiring.py", "DEAD_PATH", "FAIL",
     "scripts/production/** migration", "scripts/production/validation/strict_readiness_wiring.py", "same generator rerun", "no"),
    ("D2b", "README.md", "33", "scripts/wp_production/... (compat shim path)", "scripts/production/validation/...", "DEAD_PATH", "FAIL",
     "R2 S-20", "scripts/production/validation/...", "same generator rerun", "no"),
    ("D2c", "README.md", "34", "scripts/wp_production/finalize_wp2.ps1", "scripts/production/release/finalize_wp2.ps1", "DEAD_PATH", "FAIL",
     "R2 S-20", "scripts/production/release/finalize_wp2.ps1", "same generator rerun", "no"),
    ("D2d", "README.md", "97", "scripts/wp_production/finalize_wp2.ps1", "scripts/production/release/finalize_wp2.ps1", "DEAD_PATH", "FAIL",
     "R2 S-20", "scripts/production/release/finalize_wp2.ps1", "same generator rerun", "no"),
    ("D3", "docs/PROJECT_GUIDE.md", "33", "系综 **44 accepted / 0 provisional / 4 limited**", "45 accepted / 1 provisional / 2 limited", "GENERATION_DRIFT (two generations old)", "FAIL",
     "production_ensemble_labels.csv", "系综 **45 accepted / 1 provisional / 2 limited**（分母 48）；或删除数字只留账本指针",
     "hand-written nav page: owner edit", "yes"),
    ("D4", "docs/PROJECT_GUIDE.md", "34-36", "余下 DMC/M_plus、DMC/LiM_2plus …、DOL/LiM_2plus、EC/LiM_2plus", "DMC/M_plus, DMC/LiM_2plus (limited) + EC/LiM_2plus (provisional); DOL|LiM_2plus has been accepted since 2026-10-28 (aafec18)", "WRONG_SET", "FAIL",
     "production_ensemble_labels.csv", "余下 DMC/M_plus、DMC/LiM_2plus（limited）、EC/LiM_2plus（provisional）；删除 DOL|LiM_2plus 一行",
     "hand-written nav page: owner edit", "yes"),
    ("D5", "计划.md", "5", "已核验快照为45 accepted／3 limited", "45 accepted / 2 limited / 1 provisional", "MEMBER_SPLIT (written BY HEAD 93a09e9)", "FAIL",
     "production_ensemble_labels.csv", "已核验快照为 45 accepted／2 limited／1 provisional", "plan owner (HEAD wrote this line)", "yes"),
    ("D6", "计划.md", "60", "accepted 44/48 · provisional 0 · limited 4", "45 / 2 / 1", "GENERATION_DRIFT", "FAIL",
     "production_ensemble_labels.csv", "accepted 45/48 · provisional 1 · limited 2", "plan owner", "yes"),
    ("D7", "计划.md", "68", "ensemble_not_48_accepted（44/48，由合规台账计）", "45/48", "GENERATION_DRIFT", "FAIL",
     "plan_compliance.md:21", "ensemble_not_48_accepted（45/48，由合规台账计）", "plan owner", "yes"),
    ("D8", "计划.md", "235", "44 accepted / 4 limited", "45 / 2 / 1", "GENERATION_DRIFT", "FAIL",
     "production_ensemble_labels.csv", "45 accepted / 2 limited / 1 provisional", "plan owner", "yes"),
    ("D9", "计划.md", "92,342", "把生产系综从 44/48 推向 48/48 / 争取将生产系综 44/48 accepted 的四个…", "45/48 (3 positions outstanding, not 4)", "GENERATION_DRIFT (target statement)", "PASS_WITH_LIMITATION",
     "production_ensemble_labels.csv", "45/48 -> 48/48；三个未接受位置", "plan owner", "yes"),
    ("D10", "docs/physics_completion_final_report.md", "27", "生产系综：accepted **34** / limited **14** / provisional **0**", "45 / 2 / 1", "GENERATION_DRIFT (oldest, v1.3 mid-cycle)", "FAIL",
     "production_ensemble_labels.csv", "accepted 45 / limited 2 / provisional 1（48 态分母不缩小）", "doc owner or generated rebuild", "yes"),
    ("D11", "docs/physics_completion_final_report.md", "31", "前者 34/48", "45/48", "GENERATION_DRIFT", "FAIL",
     "production_ensemble_labels.csv", "前者 45/48", "doc owner", "yes"),
    ("D12", "docs/physics_completion_final_report.md", "51", "accepted 34 / limited 14 / provisional 0", "45 / 2 / 1", "GENERATION_DRIFT", "FAIL",
     "production_ensemble_labels.csv", "accepted 45 / limited 2 / provisional 1", "doc owner", "yes"),
    ("D13", "work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json", "115", "reason: k=3 margin 2.906 kcal/mol < measured functional pairwise shift 3.851 (adiabatic) / 5.971 (vertical)", "INCOMPARABLE_OPERANDS; EC-PC not estimable (PC absent from the 8-molecule method cohort)", "INVALID_OPERAND", "FAIL",
     "A13 operand_comparability + R4-01/02/03", "superseded by a02_claim_reconciliation/t1_headline_correction.md (see there for the full replacement text)", "append-only supersession, not an in-place edit", "no - frozen verdict file must not gain a third generation"),
    ("D14", "work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json", "230", "not_claimable: main-set top-3 is a stable decision - reason 'k=3 margin 2.906 < functional pairwise shift 3.851'", "the claim is indeed not claimable, but for the correct reason (incomparable operands + unmeasured EC-PC), not for 2.906<3.851", "INVALID_OPERAND", "FAIL",
     "A13 + R4", "main-set top-3 is a stable decision - reason 'EC-PC method-axis displacement is not estimable; 2.906 and 3.851 are incomparable operands'", "append-only supersession", "no"),
    ("D15", "work/evidence18_strict_closure_20261116_codex/FINAL_VERDICT.json", "132", "T2 robustness: (ensemble <=1.062, functional <=5.971/3.851, basis <=2.051)", "mixed operators: 1.062/2.051 are per-molecule, 3.851/5.971 are per-pair", "OPERATOR_MIX", "PASS_WITH_LIMITATION",
     "R4-16", "perturbations measured on the same 8-molecule cohort: per-pair <=3.851 (adiabatic) / <=5.971 (vertical); per-molecule numbers belong in a separate table", "append-only supersession", "no"),
    ("D16", "work/evidence18_strict_closure_20261116_codex/CLOSURE_REPORT_20261117.md", "727", "第 3 席在方法轴上 UNRESOLVED：已测官能团成对位移最大 3.851（绝热）/ 5.971（垂直）> 2.906", "third seat NOT ESTIMABLE; the comparison is invalid", "INVALID_OPERAND", "FAIL",
     "A13 + R4-03", "第 3 席在方法轴上不可估计：PC 未进入方法审计 cohort；2.906 与 3.851 为不可比操作数", "append-only erratum", "no"),
    ("D17", "work/evidence18_strict_closure_20261116_codex/CLOSURE_REPORT_20261117.md", "1503,1505,1510", "现存的唯一理由（方法轴）…——**大于** 2.906 …第三席（EC vs PC，差 2.906）在方法轴上 UNRESOLVED", "same as D16", "INVALID_OPERAND", "FAIL",
     "A13 + R4-03", "same as D16 (three lines)", "append-only erratum", "no"),
    ("D18", "work/evidence18_strict_closure_20261116_codex/CLOSURE_REPORT_20261117.md", "1756-1757", "在方法轴上 UNRESOLVED（已测官能团成对位移 3.851/5.971 > 2.906）", "same as D16", "INVALID_OPERAND", "FAIL",
     "A13 + R4-03", "same as D16", "append-only erratum", "no"),
    ("D19", "work/evidence18_strict_closure_20261116_codex/README.md", "17", "（k 边界间隔 2.906 < 官能团轴成对位移 3.851 kcal/mol；且 DMC 的腿几何异质）", "2.906 and 3.851 are incomparable; the EC-PC displacement is not estimable", "INVALID_OPERAND", "FAIL",
     "A13 + R4", "（k 边界间隔 2.906 与官能团轴成对位移 3.851 不可比；EC–PC 的泛函轴位移未测；且 DMC 的腿几何异质）", "append-only erratum", "no"),
    ("D20", "work/evidence18_strict_closure_20261116_codex/FINAL_CONCLUSIONS_20261117.md", "293", "⚠ 第 3 席未解决：已测官能团轴成对位移最大 3.851（绝热）/ 5.971（垂直）> 2.906", "third seat not estimable", "INVALID_OPERAND", "FAIL",
     "A13 + R4-03", "⚠ 第 3 席不可估计：PC 未进入方法审计 cohort（2.906 与 3.851 不可比）", "append-only erratum", "no"),
    ("D21", "work/evidence18_strict_closure_20261116_codex/FINAL_CONCLUSIONS_20261117.md", "499", "第 3 席 k 边界 2.906 < 方法轴成对位移 3.851", "same as D20", "INVALID_OPERAND", "FAIL",
     "A13 + R4-03", "第 3 席 k 边界 2.906：其自身的泛函轴位移未测（不可估计）", "append-only erratum", "no"),
    ("D22", "work/evidence18_strict_closure_20261116_codex/CLAIM_LEDGER.csv", "9", "C8: 第 3 席(EC vs PC 差 2.906)在方法轴上 UNRESOLVED", "third seat not estimable", "INVALID_OPERAND", "FAIL",
     "A13 + R4-03", "C8 reason rewritten to 'not estimable'", "append-only erratum", "no"),
    ("D23", "outputs/physics_completion/pair_evidence/frozen_rung_ladder.csv", "2-11", "f_robust_inversion column = 0.000000000 on all 10 rows, no annotation", "definitional zero (T6a/T6b) at z*=0.7071<z_primary=1.0", "MISSING_T6A_ANNOTATION", "FAIL",
     "estimator_circularity.json / week27 audit", "add a column f_robust_inversion_is_definitional=true and a header note citing T6a/T6b", "append-only column add", "yes"),
    ("D24", "outputs/week40/wp3_pair_evidence.json", "367,395,423,451,479,507,535,563,591,619", "10 x f_robust_inversion: 0.000000000 with no T6a/definitional key anywhere in the file", "definitional zero; the file's robust_inversion_certification certifies the method axis only, so it does not cover this column", "MISSING_T6A_ANNOTATION", "FAIL",
     "estimator_circularity.json", "add a top-level 'f_robust_inversion_is_definitional': true plus a T6a/T6b reference; do not change any number", "append-only field add", "yes"),
    ("D25", "outputs/week40/wp3_summary.md", "18-28", "table column f_robust_inversion = 0.000000000 on 10 rows with no annotation", "definitional zero", "MISSING_T6A_ANNOTATION", "FAIL",
     "estimator_circularity.json", "add a footnote: 'f_robust_inversion = 0 is definitional (T6a/T6b), not an observation'", "doc owner", "yes"),
    ("D26", "deliverables/part1/00_项目总览/统一数据文档.md", "408", "f_robust_inv（全部台阶） | 40 个数全为 0", "40 values, all definitional zeros", "MISSING_T6A_ANNOTATION", "FAIL",
     "estimator_circularity.json", "40 个数全为 0（定义性零，非观测值：T6a/T6b，z*=0.7071<z_primary）", "doc owner", "yes"),
    ("D27", "FINAL_CONCLUSIONS.md", "9,49,53", "f_robust_inv = 0 不等于排序稳定 / max f_robust_inv = 0.00 / 含义是「不可判定主导」，不是「稳定」", "qualitatively correct but never says it is an algebraic necessity", "PARTIAL_ANNOTATION", "PASS_WITH_LIMITATION",
     "estimator_circularity.json", "add: 'this 0 is an algebraic necessity under sigma_ij=|d0-d1|/sqrt(2) with z*=0.7071 < z_primary, not an observation'", "doc owner", "yes"),
    ("D28", "README.md", "54", "**0 robust inversions ≠ 0 ranking instability.** … 正确的读法是「不可判定主导」", "qualitatively correct; missing 'definitional'", "PARTIAL_ANNOTATION", "PASS_WITH_LIMITATION",
     "estimator_circularity.json", "append '（该 0 是代数必然，非观测值：T6a/T6b）'", "same generator rerun as D1", "no"),
    ("D29", "outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json", "three_boolean.STRICT_ENSEMBLE_COMPLETE.detail", "45/72 actual accepted", "45/48 (main set denominator); the extension 24 are counted separately", "DENOMINATOR", "PASS_WITH_LIMITATION",
     "production_ensemble_labels.csv (48 rows)", "\"45/48 main positions accepted; the 24 extension positions are counted on a separate axis\"", "A13 is a frozen artifact: new A-series file, do not overwrite", "no"),
    ("D30", "outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json", "verdict.confirmed[3]", "24/24 extension ensemble missing", "0/24 confirmed accepted; 4 claimed-but-unverified; label conflict HOLD (OD-7)", "OVERCLAIM", "PASS_WITH_LIMITATION",
     "A00-v2 extension_label_reconciliation.csv", "\"24/24 extension positions executed; 0/24 confirmed accepted ensembles; 4 claimed-but-unverified\"", "new A-series file", "no"),
    ("D31", "outputs/physics_completion_v2/a00_v1_3/A00_review_report.md", "33", "9,749 文件级 SHA256", "A00_evidence_manifest.csv has 10,099 rows; A00-09 says 9,751", "SELF_INCONSISTENT", "FAIL",
     "A00_evidence_manifest.csv", "state the three counts explicitly: manifest rows / file-level rows / directory-level rows", "author", "yes"),
    ("V1", "outputs/physics_completion_v2/a00_v1_3/A13_refinement_verification.json", "verdict.confirmed[0]", "45 accepted / 2 limited / 1 provisional", "45 / 2 / 1 (recomputed row by row in this session)", "NONE", "PASS",
     "production_ensemble_labels.csv", "(no change)", "-", "-"),
    ("V2", "outputs/physics_completion/compliance/plan_compliance.md", "21", "production_ensemble accepted=45/48; provisional=1; limited=2", "45 / 2 / 1", "NONE", "PASS",
     "production_ensemble_labels.csv", "(no change)", "-", "-"),
    ("V3", "outputs/physics_completion_v2/a00_v2/A00_v2_review_report.md", "130-136", "7 claims: C04 HOLD, C17 HOLD(7-point), C26 CLOSED, DEC|M WITHDRAWN, ext 0/24, ext freq 24/24, Gate 1 NOT CLOSABLE", "each item re-checked in this session and confirmed; see claim_review.md §5", "NONE", "PASS",
     "owner_decision_register.csv OD-3..OD-9", "(no change)", "-", "-"),
]


def main():
    with open(os.path.join(OUT, "claim_matrix.csv"), "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CLAIM_COLS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        for c in CLAIMS:
            row = dict(c)
            row["replacement_statement"] = row["replacement_statement"] or ""
            w.writerow(row)

    with open(os.path.join(OUT, "unresolved_claims.csv"), "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(UNRESOLVED[0].keys()), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(UNRESOLVED)

    with open(os.path.join(OUT, "stale_number_reconciliation.csv"), "w", encoding="utf-8-sig", newline="") as fh:
        cols = ["id", "file", "line", "stale_text", "authoritative_value", "delta_class", "verdict",
                "authority_source", "proposed_text", "action_owner", "applies_now"]
        w = csv.writer(fh, quoting=csv.QUOTE_ALL)
        w.writerow(cols)
        w.writerows(STALE)

    from collections import Counter
    dist = Counter(c["verdict_type"] for c in CLAIMS)
    print("claims:", len(CLAIMS), "rows")
    print("verdict distribution:", dict(dist))
    assert len(CLAIMS) == 26, len(CLAIMS)
    assert set(dist) <= {"CONFIRMED", "CORRECTED", "WITHDRAWN", "HOLD", "BLOCKED"}
    print("unresolved:", len(UNRESOLVED), "| stale rows:", len(STALE), "| FAIL rows:", sum(1 for r in STALE if r[6] == "FAIL"))


if __name__ == "__main__":
    main()
