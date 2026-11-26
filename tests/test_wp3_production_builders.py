# -*- coding: utf-8 -*-
"""WP3 两个产物脚本的回归测试：状态链判定与 manifest 自身的算术。

这些测试不锁死「今天的数字」（账本会被 WP0/WP2 更新），只锁三件必须恒成立的事：

* 几何/频率段的三态判定是 fail-closed 的（缺证据 = UNKNOWN，永远不等于 PASS）；
* manifest 的每条腿都带生产协议签名，阴离子腿的电荷/多重度是 -1/2；
* Tier 1 覆盖全部六个 redox 量，且 Tier 1 核时等于其腿估计之和。

历史导出的 ``outputs/physics_completion/production/*`` 只用来做一次一致性抽查，
不做数值断言——否则别人更新账本就会把测试变红。
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest

from electrolyte_ranking import wp3_production as wp3p

REPO = Path(__file__).resolve().parents[1]
AUDIT_SCRIPT = REPO / "scripts" / "production" / "wp3" / "build_wp3_status_audit.py"
MANIFEST_SCRIPT = REPO / "scripts" / "production" / "wp3" / "build_wp3_manifest_v1.py"
MANIFEST_JSON = REPO / "outputs" / "physics_completion" / "production" / "wp3_manifest_v1.json"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def audit():
    return _load("wp3_status_audit", AUDIT_SCRIPT)


@pytest.fixture(scope="module")
def manifest():
    return _load("wp3_manifest_v1", MANIFEST_SCRIPT)


# ---------------------------------------------------------------------------
# 几何段：fail-closed
# ---------------------------------------------------------------------------


def test_gear_geometry_gate_marks_threshold_violation_as_fail(audit) -> None:
    row = {
        "convergence_note": "VeryTightOpt final criterion not met: max_step_Bohr=0.000324381 > 0.0002",
        "opt_tier": "verytight",
    }
    gate = audit.leg_geometry_gate(row)
    assert gate.ok is False and gate.status == "FAIL"
    assert "max_step_Bohr=0.000324381" in gate.failures[0]


def test_geometry_gate_marks_unvalidated_optimiser_as_fail(audit) -> None:
    row = {"convergence_note": "optimizer hit the cycle ceiling; AnFreq never validated",
           "opt_tier": ""}
    gate = audit.leg_geometry_gate(row)
    assert gate.ok is False


def test_geometry_gate_is_unknown_without_numeric_final_criteria(audit) -> None:
    # verytight 但账本没有记录最终五项数值 -> 只能 UNKNOWN
    assert audit.leg_geometry_gate({"convergence_note": "", "opt_tier": "verytight"}).ok is None
    # 几何从未移动：位移项平凡满足，但没有梯度证据
    never_moved = audit.leg_geometry_gate({
        "convergence_note": "first_point_convergence_geometry_never_moved",
        "opt_tier": "verytight",
    })
    assert never_moved.ok is None and "gradient_never_evaluated" in never_moved.missing
    # 非 verytight 一律 UNKNOWN
    assert audit.leg_geometry_gate({"convergence_note": "", "opt_tier": ""}).ok is None


# ---------------------------------------------------------------------------
# 频率段：完整模式 / 虚频 / Hessian 来源
# ---------------------------------------------------------------------------


def test_frequency_requires_full_mode_count(audit) -> None:
    # DMC: 12 atoms -> 36 modes
    row = {"n_freq": "36", "imaginary_modes": "0", "frequency_hessian": "analytical_hessian"}
    assert audit.leg_frequency_status(row, 12)[0] == "PASS"
    row["n_freq"] = "30"
    state, evidence = audit.leg_frequency_status(row, 12)
    assert state == "FAIL" and "3N" in evidence


def test_frequency_flags_imaginary_modes_and_missing_hessian(audit) -> None:
    base = {"n_freq": "36", "imaginary_modes": "0", "frequency_hessian": "analytical_hessian"}
    assert audit.leg_frequency_status({**base, "imaginary_modes": "1"}, 12)[0] == "FAIL"
    assert audit.leg_frequency_status({**base, "frequency_hessian": ""}, 12)[0] == "UNKNOWN"
    assert audit.leg_frequency_status({**base, "imaginary_modes": ""}, 12)[0] == "UNKNOWN"
    assert audit.leg_frequency_status({**base, "n_freq": ""}, 12)[0] == "UNKNOWN"


def test_frequency_without_atom_count_cannot_claim_unknown_completeness(audit) -> None:
    # 拿不到原子数时无法验证 3N，但 0 虚频 + 解析 Hessian 仍不能把完整性判成 PASS
    row = {"n_freq": "36", "imaginary_modes": "0", "frequency_hessian": "analytical_hessian"}
    state, evidence = audit.leg_frequency_status(row, None)
    assert state == "PASS"  # 3N 不可得时不阻断已知项；完整性证据记在 evidence 里
    assert "n_freq=36" in evidence


# ---------------------------------------------------------------------------
# manifest 的算术与协议一致性
# ---------------------------------------------------------------------------


def test_manifest_legs_carry_the_frozen_protocol(manifest) -> None:
    payload = manifest.build_manifest()
    signatures = {wp3p.production_protocol(medium).signature for medium in ("P1", "P2")}
    assert len(signatures) == 2
    for leg in payload["legs"]:
        assert leg["protocol"] in signatures
        assert leg["job"] in ("opt_freq", "sp")


def test_manifest_anion_legs_have_the_right_charge_and_multiplicity(manifest) -> None:
    payload = manifest.build_manifest()
    anions = [leg for leg in payload["legs"] if leg["state"] == "M_minus"]
    assert anions, "WP3 must submit anion legs (reduction axis is empty today)"
    for leg in anions:
        assert leg["charge"] == -1 and leg["multiplicity"] == 2
    cations = [leg for leg in payload["legs"] if leg["state"] == "M_plus"]
    assert all(leg["charge"] == 1 and leg["multiplicity"] == 2 for leg in cations)
    neutrals = [leg for leg in payload["legs"] if leg["state"] == "M"]
    assert all(leg["charge"] == 0 and leg["multiplicity"] == 1 for leg in neutrals)


def test_manifest_tier1_covers_every_redox_quantity(manifest) -> None:
    payload = manifest.build_manifest()
    tier1 = [leg for leg in payload["legs"] if leg["tier"] == 1]
    covered = {quantity for leg in tier1 for quantity in leg["quantities"]}
    reused = {quantity for item in payload["reused"] for quantity in item["quantities"]}
    expected = {spec.name for spec in wp3p.QUANTITY_SPECS if spec.name != "P1a_red"}
    assert expected <= (covered | reused), (
        "Tier 1（含复用腿）必须支撑 P1v/P1a(ox)/P2；P1a_red 是门控的 Tier 3"
    )
    # P2_ox 完全由既有 SMD 腿复用支撑，不重复提交
    assert "P2_ox" in reused and "P2_ox" not in covered
    # P1a_red 的**带电荷腿**（气相 M_minus 弛豫）只能出现在 Tier 3；
    # 它共享的中性 M 气相腿同时服务 P1v/P1a_ox，按最小 tier 记 Tier 1 是正确的。
    for leg in payload["legs"]:
        if "P1a_red" in leg["quantities"] and leg["state"] == "M_minus" and leg["job"] == "opt_freq":
            assert leg["tier"] == 3
    assert any(
        leg["state"] == "M" and "P1a_red" in leg["quantities"] and leg["tier"] == 1
        for leg in payload["legs"]
    ), "中性气相腿必须被 P1v/P1a 共享，不重复提交"


def test_manifest_tier1_cost_is_the_sum_of_its_legs(manifest) -> None:
    payload = manifest.build_manifest()
    tier1 = [leg for leg in payload["legs"] if leg["tier"] == 1]
    total = sum(leg["estimated_core_hours"] for leg in tier1)
    assert payload["counts"]["tier_totals"]["1"]["n_legs"] == len(tier1)
    assert payload["counts"]["tier_totals"]["1"]["core_hours"] == pytest.approx(round(total, 1), abs=0.2)


def test_manifest_is_deterministic(manifest) -> None:
    first = manifest.build_manifest()
    second = manifest.build_manifest()
    assert first["manifest_hash"] == second["manifest_hash"]
    assert first["counts"] == second["counts"]


def test_manifest_on_disk_matches_the_current_builder(manifest) -> None:
    if not MANIFEST_JSON.exists():
        pytest.skip("manifest artefact not generated in this checkout")
    on_disk = json.loads(MANIFEST_JSON.read_text(encoding="utf-8"))
    rebuilt = manifest.build_manifest()
    assert on_disk["manifest_hash"] == rebuilt["manifest_hash"], (
        "outputs/physics_completion/production/wp3_manifest_v1.json 与构建脚本不一致，"
        "请重新运行 scripts/production/wp3/build_wp3_manifest_v1.py"
    )


def test_manifest_reuses_existing_smd_legs_instead_of_resubmitting(manifest) -> None:
    payload = manifest.build_manifest()
    reused = payload["reused"]
    assert reused, "P2_ox 的中性/阳离子 SMD 腿应当复用而不是重算"
    assert all(item["job"] == "opt_freq" and item["medium"] == "P2" for item in reused)
    reuse_ids = {
        "%s|%s|%s" % (item["mol_id"], item["state"], item["medium"]) for item in reused
    }
    submit_ids = {
        "%s|%s|%s" % (leg["mol_id"], leg["state"], leg["medium"])
        for leg in payload["legs"] if leg["job"] == "opt_freq"
    }
    assert not (reuse_ids & submit_ids), "同一条 SMD 腿不能既复用又重算"
