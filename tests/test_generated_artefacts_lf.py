# -*- coding: utf-8 -*-
"""仓库级文本产物回归：**生成物一律 LF，且必须能逐字节复算**。

背景（Lead 2026-11-26 第三次发现同类问题）：CRLF 已经踩过三次——
t2 的 72 个源文件（blob 被归一化成 LF）、WP3 pilot 的 `start.xyz`、wp3f 的 CSV/JSON。
`.gitattributes` 是 `* text=auto eol=lf`，所以工作树里的 CRLF 与 git blob 的 LF
会让下游对文件做 sha256 永远对不上；而 `git status` 又因为归一化而看不到差异。

规则（同时写进 docs/65_repo_layout.md）：
1. **生成的文本产物一律 LF**；
2. `--check`/`--verify` 必须**逐字节**比较，不允许"人工忽略"某些字段；
3. 易变字段（时间戳）用 `SOURCE_DATE_EPOCH` 固定，或在比对时替换成占位符，
   且这个排除必须写在代码里（可复算），不能靠人看；
4. 复算要用**生成时同一个解释器**（仓库 `.venv`）：Python 3.10 与 3.12 的 float repr
   不同，跨解释器逐字节比对会假红（实测 wp3f `--check`：3.12 PASS / 3.10 MISMATCH at line 7）。

本测试只做只读断言，不修改任何被检产物。
"""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
PRODUCTION = REPO / "outputs" / "physics_completion" / "production"
VENV_PY = REPO / ".venv" / "Scripts" / "python.exe"

WP3_ARTEFACTS = (
    PRODUCTION / "wp3_manifest_v1.json",
    PRODUCTION / "wp3_manifest_v1.md",
    PRODUCTION / "wp3_status_audit_v1.json",
    PRODUCTION / "wp3_status_audit_v1.md",
    PRODUCTION / "wp3_authorization_v1.json",
    PRODUCTION / "wp3_authorization_v1.md",
)

MANIFEST_BUILDER = REPO / "scripts" / "production" / "wp3" / "build_wp3_manifest_v1.py"
WP3F_BUILDER = REPO / "scripts" / "production" / "validation" / "build_wp3f_geometry_backfill.py"


def _load_manifest_builder():
    spec = importlib.util.spec_from_file_location("wp3_manifest_builder", MANIFEST_BUILDER)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def _canonical_python() -> str:
    """复算用生成时的解释器（仓库 .venv）；缺失时退回当前解释器并说明。"""

    return str(VENV_PY) if VENV_PY.is_file() else "python"


# ---------------------------------------------------------------------------
# 规则 1：生成的文本产物没有 CRLF
# ---------------------------------------------------------------------------


def test_wp3_generated_artefacts_contain_no_crlf() -> None:
    existing = [path for path in WP3_ARTEFACTS if path.is_file()]
    if not existing:
        pytest.skip("WP3 artefacts not generated in this checkout")
    offenders = [str(path.relative_to(REPO)) for path in existing if b"\r\n" in path.read_bytes()]
    assert not offenders, "生成的文本产物必须是 LF，以下文件含 CRLF：%s" % offenders


# ---------------------------------------------------------------------------
# 规则 2/3：逐字节复算 + 篡改必红 + 易变字段用占位符排除
# ---------------------------------------------------------------------------


def test_verify_bytes_flags_tamper_and_crlf() -> None:
    """纯函数语义：改 1 行要报行号，注入 CRLF 要单独报。"""

    builder = _load_manifest_builder()
    expected = b'{\n  "schema": "x",\n  "value": 1\n}\n'

    assert builder.verify_bytes(expected, expected) == []

    tampered = expected.replace(b'"value": 1', b'"value": 2')
    problems = builder.verify_bytes(expected, tampered)
    assert problems and "differ" in problems[0] and "line 3" in problems[0]

    crlf = expected.replace(b"\n", b"\r\n")
    problems = builder.verify_bytes(expected, crlf)
    assert any("CRLF" in problem for problem in problems)


def test_manifest_verify_is_green_with_the_canonical_interpreter() -> None:
    if not MANIFEST_BUILDER.is_file():
        pytest.skip("manifest builder missing")
    completed = subprocess.run(
        [_canonical_python(), "-B", str(MANIFEST_BUILDER), "--verify"],
        cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert "byte_identical           PASS" in completed.stdout
    assert "file_lines_crlf=0" in completed.stdout


# ---------------------------------------------------------------------------
# wp3f 的 --check 是同一规则的另一个实例：只读跑一次，必须绿
# （owner = wp0-evidence；这里只当消费者，不写它的产物）
# ---------------------------------------------------------------------------


def test_wp3f_check_is_green_read_only() -> None:
    if not WP3F_BUILDER.is_file() or not VENV_PY.is_file():
        pytest.skip("wp3f builder or canonical interpreter missing")
    completed = subprocess.run(
        [str(VENV_PY), "-B", str(WP3F_BUILDER), "--check"],
        cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    assert completed.returncode == 0, completed.stdout + completed.stderr
    assert "CHECK OK" in completed.stdout


def test_manifest_verify_is_green_under_both_interpreters() -> None:
    """规则 4（不得写裸 float repr）的回归：产物必须跨解释器逐字节复算一致。

    2026-11-26 的实例是 `opt_evidence_calibration.csv` 在 3.12/3.10 上差 1 ULP；这里用
    WP3 manifest 做正向断言——它已用固定精度/整型字段，所以两个解释器都应 byte_identical。
    """

    if not MANIFEST_BUILDER.is_file():
        pytest.skip("manifest builder missing")
    interpreters = ([str(VENV_PY)] if VENV_PY.is_file() else []) + [sys.executable]
    for interpreter in dict.fromkeys(interpreters):
        completed = subprocess.run(
            [interpreter, "-B", str(MANIFEST_BUILDER), "--verify"],
            cwd=REPO, capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        assert completed.returncode == 0, (
            "%s failed:\n%s%s" % (interpreter, completed.stdout, completed.stderr))
        assert "byte_identical           PASS" in completed.stdout
