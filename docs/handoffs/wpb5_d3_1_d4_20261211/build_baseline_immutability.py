"""Audit helper (Member C / t47) -- build + verify the immutability baseline.

Read-only with respect to production artifacts: it only reads historical
outputs and writes docs/handoffs/wpb5_d3_1_d4_20261211/BASELINE_IMMUTABILITY.json

Usage:
    python build_baseline_immutability.py            # write/refresh baseline
    python build_baseline_immutability.py --verify   # compare current tree to baseline
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent / "BASELINE_IMMUTABILITY.json"

TARGET_DIRS = [
    "outputs/physics_completion/active_learning/blind_replay",
    "outputs/physics_completion/active_learning/blind_replay_model_v2",
    "outputs/physics_completion/active_learning/wp5_v3",
]

TARGET_FILES = [
    "outputs/physics_completion/cost/production_cost_ledger.csv",
    "outputs/physics_completion/ensembles/production_ensemble_labels.csv",
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def record(path: Path) -> dict:
    st = path.stat()
    return {
        "sha256": sha256_file(path),
        "size": st.st_size,
        "mtime_ns": st.st_mtime_ns,
        "path": path.relative_to(REPO).as_posix(),
    }


def collect() -> dict:
    entries: dict[str, dict] = {}
    for rel in TARGET_DIRS:
        root = REPO / rel
        if not root.is_dir():
            entries[rel] = {"__missing_dir__": True}
            continue
        for p in sorted(root.rglob("*")):
            if p.is_file():
                entries[p.relative_to(REPO).as_posix()] = record(p)
    for rel in TARGET_FILES:
        p = REPO / rel
        if p.is_file():
            entries[rel] = record(p)
        else:
            entries[rel] = {"__missing_file__": True}
    return entries


def payload(entries: dict) -> dict:
    return {
        "schema": "wpb5_d3_1_d4_baseline_immutability/v1",
        "generated_utc": "2026-12-11T06:22:30Z",
        "generated_note": (
            "Member C (t47) baseline taken BEFORE Member A/B deliverables landed in "
            "docs/handoffs/wpb5_d3_1_d4_20261211/. mtime_ns preserved so a byte-identical "
            "rewrite is still detectable."
        ),
        "target_dirs": TARGET_DIRS,
        "target_files": TARGET_FILES,
        "file_count": sum(1 for v in entries.values() if "sha256" in v),
        "entries": entries,
    }


def build(out_path: Path) -> int:
    entries = collect()
    data = payload(entries)
    text = json.dumps(data, indent=2, sort_keys=True) + "\n"
    out_path.write_text(text, encoding="utf-8")
    print(f"baseline written: {out_path}")
    print(f"files pinned: {data['file_count']}")
    return 0


def verify() -> int:
    if not OUT.exists():
        print(f"MISSING BASELINE: {OUT}")
        return 2
    base = json.loads(OUT.read_text(encoding="utf-8"))
    # directory keys may carry a placeholder entry (they are dirs, not files);
    # only entries with a real sha256 are pinned files.
    expected = {k: v for k, v in base["entries"].items() if "sha256" in v}
    current = collect()
    added = sorted(set(current) - set(expected))
    removed = sorted(set(expected) - set(current))
    changed_sha, changed_mtime, changed_size = [], [], []
    for rel, exp in expected.items():
        cur = current.get(rel)
        if cur is None:
            continue
        if "sha256" not in exp or "sha256" not in cur:
            if exp != cur:
                changed_sha.append(rel)
            continue
        if exp["sha256"] != cur["sha256"]:
            changed_sha.append(rel)
        if exp["size"] != cur["size"]:
            changed_size.append(rel)
        if exp["mtime_ns"] != cur["mtime_ns"]:
            changed_mtime.append(rel)
    ok = not (added or removed or changed_sha or changed_size)
    report = {
        "ok_no_byte_change": ok,
        "pinned_files": len(expected),
        "current_files": len(current),
        "added": added,
        "removed": removed,
        "sha256_changed": changed_sha,
        "size_changed": changed_size,
        "mtime_changed_only": [r for r in changed_mtime if r not in changed_sha],
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if ok else 1


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--out", default=str(OUT))
    args = ap.parse_args(argv)
    return verify() if args.verify else build(Path(args.out))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
