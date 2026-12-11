"""Probe: is the D4 learner/truth separation check a blacklist that a renamed
truth column would slip past?  Also probe the read-only check's blind spots."""
from __future__ import annotations

import csv
import importlib.util
import json
import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
PROD = REPO / "scripts" / "production" / "analysis"
RUN_ROOT = (REPO / "outputs" / "physics_completion" / "active_learning"
            / "wpb5_full12_20261211")

spec = importlib.util.spec_from_file_location("pool_probe", PROD / "build_wp5_target_pool.py")
pool = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(PROD))
spec.loader.exec_module(pool)

tmp = Path(tempfile.mkdtemp()) / "rr"
shutil.copytree(RUN_ROOT, tmp)

print("baseline overall:", pool.validate_run_root(tmp)["overall"])

# --- attack 1: leak truth into learner_view under a NON-blacklisted name ------
learner = tmp / "learner_view" / "A_features.csv"
rows = list(csv.DictReader(learner.open(encoding="utf-8")))
truth = {r["name"]: r["true_label_ev"]
         for r in csv.DictReader((tmp / "evaluator_truth" / "A_truth.csv").open(encoding="utf-8"))}
fields = list(rows[0]) + ["y_ev"]
with learner.open("w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    for r in rows:
        r["y_ev"] = truth[r["name"]]
        w.writerow(r)
res = pool.validate_run_root(tmp)
sep = [c for c in res["checks"] if c["id"] == "learner_truth_separation"][0]
print("attack1 (col named 'y_ev'):")
print("   overall:", res["overall"], "| learner_truth_separation ok:", sep["ok"],
      "| detail:", sep["detail"])
print("   -> the truth value is now physically inside learner_view:", sep["ok"] is True)

# --- attack 2: read-only check uses size+mtime only (no sha256) --------------
probe = tmp / "probe.txt"
probe.write_text("AAAA", encoding="utf-8")
st = probe.stat()
before = pool._snapshot(tmp)
probe.write_text("BBBB", encoding="utf-8")   # same size, different bytes
import os
os.utime(probe, ns=(st.st_atime_ns, st.st_mtime_ns))  # restore mtime
after = pool._snapshot(tmp)
print("attack2 (same-size write + restored mtime):")
print("   snapshot equal:", before == after, "-> blindness:", before == after)

# --- attack 3: does the learner check verify row count / names bound to pool? -
rows_all = list(csv.DictReader((tmp / "target_pool" / "target_pool_AB.csv").open(encoding="utf-8")))
print("attack3: learner row count vs pool:")
for t in ("A", "B"):
    lr = list(csv.DictReader((tmp / "learner_view" / f"{t}_features.csv").open(encoding="utf-8")))
    print(f"   {t}: learner rows={len(lr)} pool rows={len([r for r in rows_all if r['task']==t])}")
