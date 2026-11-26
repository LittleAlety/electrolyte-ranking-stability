# -*- coding: utf-8 -*-
"""WP0-B 回归测试：`opt_converged` 的三态 QC 必须 fail-closed。

这组测试盯的是 2026-11-24 审查里的 R3-C08（"空值转真值"）。要守住的性质只有四条：

1. 读不到收敛声明 ⇒ `UNKNOWN`，**不是** `PASS`、也不是 `FAIL`；
2. 只有 `PASS` 能通过验收谓词；`"true"`/`""`/`None`/`"UNKNOWN"` 一律不通过；
3. 失败声明优先于收敛声明（同时出现判 FAIL，宁可严）；
4. `TightOpt` 只能被标成 `LEGACY_PILOT`，`VeryTightOpt` 才是 `FROZEN_STANDARD`。

另外钉住两条"读端 fail-open"的历史形态：
- `wp2_progress._frozen_accepted` 曾经 `row.get("opt_converged", "true")`（缺键即真）；
- `verify_archive.derive` 曾经把"没有 Opt 段"写成 `"false"`（断言失败而不是未验证）。
"""
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts" / "production" / "validation"))

import opt_converged_qc as qc  # noqa: E402


ORCA_CONVERGED = "****THE OPTIMIZATION HAS CONVERGED****\n"
ORCA_FAILED = "GEOMETRY OPTIMIZATION DID NOT CONVERGE\n"
ANFREQ_ONLY = ("! wB97X-D4 def2-TZVPD AnFreq SMD(acetonitrile)\n"
               "ORCA TERMINATED NORMALLY\n"
               "Vibrational frequencies\n")


def test_converged_log_is_pass():
    verdict = qc.classify(ORCA_CONVERGED)
    assert verdict["status"] == "PASS"
    assert verdict["reason"] == "OPT_CONVERGED_STATEMENT"
    assert verdict["marker"]


def test_failed_log_is_fail():
    assert qc.classify(ORCA_FAILED)["status"] == "FAIL"


def test_anfreq_only_log_is_unknown_not_false():
    """R3-C08 的现场：60 条规范日志是 AnFreq-only，没有 Opt 段。"""
    verdict = qc.classify(ANFREQ_ONLY)
    assert verdict["status"] == "UNKNOWN"
    assert verdict["reason"] == "OPT_SECTION_MISSING"
    assert verdict["opt_section_present"] is False


def test_empty_and_missing_text_are_unknown():
    assert qc.classify("")["status"] == "UNKNOWN"
    assert qc.classify(None)["status"] == "UNKNOWN"
    assert qc.classify("   \n\t ")["reason"] == "EMPTY_LOG"


def test_failure_marker_wins_over_convergence_marker():
    text = ORCA_CONVERGED + ORCA_FAILED
    assert qc.classify(text)["status"] == "FAIL"


def test_opt_section_without_verdict_is_unknown():
    verdict = qc.classify("----------------------  GEOMETRY OPTIMIZATION  ----------------------\n")
    assert verdict["status"] == "UNKNOWN"
    assert verdict["reason"] == "OPT_SECTION_WITHOUT_VERDICT"


def test_unreadable_file_is_unknown_not_pass(tmp_path):
    verdict = qc.classify_file(tmp_path / "does_not_exist.log")
    assert verdict["status"] == "UNKNOWN"
    assert verdict["reason"].startswith("LOG_UNREADABLE")


@pytest.mark.parametrize("value", ["true", True, "", None, "UNKNOWN", "FAIL", "false", "pass"])
def test_only_pass_satisfies_acceptance(value):
    """验收门：只有字符串 "PASS" 通过。这是本模块最容易被"顺手放宽"的地方。"""
    assert qc.is_pass(value) is False


def test_pass_satisfies_acceptance():
    assert qc.is_pass("PASS") is True


@pytest.mark.parametrize("value", ["PASS", "true", True, False, "", None, "UNKNOWN"])
def test_legacy_claim_is_never_authoritative(value):
    """legacy 列的值只是"声称"，不许被当成三态结论。"""
    assert qc.legacy_claim(value) != "PASS"


def test_compatible_predicate_accepts_legacy_marker_evidence():
    """读历史账本的兼容谓词：新三态 PASS 与旧 marker 派生 "true" 都算通过。"""
    assert qc.is_pass_compatible("PASS") is True
    assert qc.is_pass_compatible("true") is True
    assert qc.is_pass_compatible("UNKNOWN") is False
    assert qc.is_pass_compatible("FAIL") is False
    assert qc.is_pass_compatible(None) is False


@pytest.mark.parametrize("level,tier", [
    ("! wB97X-D4 def2-TZVPD Opt VeryTightOpt TightSCF", "FROZEN_STANDARD"),
    ("! wB97X-D4 def2-TZVPD Opt TightOpt TightSCF SlowConv", "LEGACY_PILOT"),
    ("! wB97X-D4 def2-TZVPD Opt LooseOpt", "LEGACY_PILOT"),
    ("", "UNKNOWN"),
])
def test_protocol_tier(level, tier):
    assert qc.protocol_tier(level) == tier


def test_segments_merge_local_opt_with_hpc_continuation():
    """HPC 续算的规范日志是拼接的：收敛证据只在本地段里。"""
    verdict = qc.classify_segments([("local_opt", ORCA_CONVERGED + ANFREQ_ONLY),
                                    ("hpc_continuation", ANFREQ_ONLY)])
    assert verdict["status"] == "PASS"
    assert verdict["segment"] == "local_opt"


def test_segments_with_no_opt_anywhere_are_unknown():
    verdict = qc.classify_segments([("hpc_continuation", ANFREQ_ONLY)])
    assert verdict["status"] == "UNKNOWN"
    assert verdict["reason"] == "OPT_SECTION_MISSING"


def test_wp2_progress_missing_key_is_not_a_pass():
    """旧代码 `row.get("opt_converged", "true")` 缺键即真；现在必须不通过。"""
    from wp2_progress import _frozen_accepted, _strict

    base = {"status": "computed", "terminated": "true", "imaginary_modes": "0"}
    assert _frozen_accepted(dict(base)) is False
    assert _strict(dict(base)) is False
    # 显式三态才能通过
    assert _frozen_accepted(dict(base, opt_converged="PASS")) is True
    # 历史 marker 派生值仍兼容（否则 45 条冻结腿会被翻成未验证）
    assert _strict(dict(base, opt_converged="true")) is True
    # UNKNOWN 不通过
    assert _strict(dict(base, opt_converged="UNKNOWN")) is False


def test_verify_archive_derivation_is_tristate(tmp_path):
    """没有 Opt 段的日志必须重算成 UNKNOWN，而不是断言失败 false。"""
    sys.path.insert(0, str(REPO / "scripts" / "production" / "release"))
    import verify_archive as va

    derived = va.derive({"cohort": "wp2_production"},
                        {"raw_output_path": ANFREQ_ONLY.encode("utf-8")})
    assert derived["opt_converged"] == "UNKNOWN"

    derived = va.derive({"cohort": "wp2_production"},
                        {"raw_output_path": (ORCA_CONVERGED + ANFREQ_ONLY).encode("utf-8")})
    assert derived["opt_converged"] == "PASS"


def test_verify_archive_keeps_legacy_registration_comparable():
    """登记列仍是 legacy 布尔；三态重算值必须能与它比对，否则会误报回归。"""
    sys.path.insert(0, str(REPO / "scripts" / "production" / "release"))
    import verify_archive as va

    assert va.same_value("true", "PASS", "opt_converged") is True
    assert va.same_value("false", "FAIL", "opt_converged") is True
    assert va.same_value("true", "UNKNOWN", "opt_converged") is False
