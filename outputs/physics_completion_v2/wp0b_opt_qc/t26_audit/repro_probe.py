"""t26 审计复现脚本（只读）：把 T26_QC_AUDIT.md 里的每条 finding 跑一遍。

用法（repo 根）：
    ..\.venv-review-20261103\Scripts\python.exe outputs/physics_completion_v2/wp0b_opt_qc/t26_audit/repro_probe.py

只读：不写任何冻结表、不改任何产物。输出全部 finding 的最小证据。
"""
import csv
import json
import os
import sys
from collections import Counter

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "scripts", "production", "validation"))
sys.path.insert(0, os.path.join(REPO, "scripts", "production", "analysis"))
import opt_converged_qc as qc  # noqa: E402


def f1_legacy_pass_upgrades_to_pass():
    print("[F1] coerce_status 对 legacy 声称词的折算")
    for value in ("true", "false", "pass", "PASS", "PASS ", "fail", "unknown"):
        coerced = qc.coerce_status(value)
        print("     legacy=%-7r coerce=%-34s is_pass=%-5s legacy_claim=%s"
              % (value, coerced, qc.is_pass(coerced), qc.legacy_claim(value)))
    print("     qc_fields({'opt_converged': 'pass'}) ->", qc.qc_fields({"opt_converged": "pass"}))
    print("     qc_row({'opt_converged': 'pass'})    ->", qc.qc_row({"opt_converged": "pass"}))


def f2_closure_empty_imaginary_is_accepted():
    print("\n[F2] build_wp2_closure 的 qc_ok 片段：imaginary_modes in ('', '0')")
    row = {"opt_converged_status": "PASS", "terminated": "true", "imaginary_modes": ""}
    ok = (row.get("opt_converged_status", "") == "PASS"
          and row["terminated"] == "true" and row["imaginary_modes"] in ("", "0"))
    print("     row=%s -> qc_ok=%s  (空虚频=未知，却通过)" % (row, ok))


def f3_frozen_accepted_terminated_default():
    print("\n[F3] wp2_progress._frozen_accepted：terminated 缺键默认 true")
    from wp2_progress import _frozen_accepted
    print("     no terminated, opt=PASS  ->", _frozen_accepted(
        {"status": "computed", "imaginary_modes": "0", "opt_converged_status": "PASS"}))
    ledger = os.path.join(REPO, "outputs/physics_completion/free_states/production_ledger.csv")
    rows = list(csv.DictReader(open(ledger, encoding="utf-8-sig", newline="")))
    have = sum(1 for r in rows if "terminated" in r)
    print("     production_ledger.csv rows=%d, rows carrying 'terminated'=%d" % (len(rows), have))


def f4_vacuous_all():
    print("\n[F4] all() 对空集合恒真：produced=0 时验收门为 true")
    print("     all([]) =", all([]))
    print("     emit_wp2/closure 的 ok = all(... for r in produced_rows) -> 空集合即 true")


def f5_tier1_state_ignores_termination_and_scf():
    print("\n[F5] evaluate_hurray_strict_table 不读 orca_terminated_normally / scf_converged")
    pilot = os.path.join(REPO, "outputs/physics_completion/production/wp3_pilot_qc_v1.json")
    if not os.path.isfile(pilot):
        print("     pilot artifact absent")
        return
    base = dict(json.load(open(pilot, encoding="utf-8"))["legs"][0])
    print("     baseline:", qc.evaluate_hurray_strict_table(base)["status"])
    for key in ("orca_terminated_normally", "scf_converged"):
        leg = dict(base)
        leg[key] = False
        verdict = qc.evaluate_hurray_strict_table(leg)
        print("     %s=False -> %s (%s)" % (key, verdict["status"], verdict["reason"]))


def f6_gate_scope():
    print("\n[F6] 验收门组成：terminated + opt_status=PASS + imaginary=0，缺 tier/SCF/identity")
    print("     protocol_tier 的调用点只在审计脚本里（见 T26_QC_AUDIT.md 的 grep 证据）")
    print("     build_wp2_closure 的 identity 检查只要求 identity_label 非空（存在性，不是正确性）")


def f8_segments_order():
    print("\n[F8] classify_segments：前段 PASS 掩盖后段 FAIL")
    verdict = qc.classify_segments([("local_opt", "THE OPTIMIZATION HAS CONVERGED"),
                                    ("hpc_retry", "GEOMETRY OPTIMIZATION DID NOT CONVERGE")])
    print("     local PASS + later FAIL -> %s (%s)" % (verdict["status"], verdict["reason"]))


def main():
    f1_legacy_pass_upgrades_to_pass()
    f2_closure_empty_imaginary_is_accepted()
    f3_frozen_accepted_terminated_default()
    f4_vacuous_all()
    f5_tier1_state_ignores_termination_and_scf()
    f6_gate_scope()
    f8_segments_order()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
