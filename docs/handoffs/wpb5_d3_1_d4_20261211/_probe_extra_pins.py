"""Does validate_run_root verify the hashes declared inside B_scientific_contract?

The D4-04 block (`wp2_strict48_baseline`) declares acceptance_report_sha256 /
acceptance_gates_sha256 but does not list those two paths in C_inputs.  If the
validator only walks C_inputs, those pins are decorative.
"""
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

spec = importlib.util.spec_from_file_location("pool_probe2", PROD / "build_wp5_target_pool.py")
pool = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(PROD))
spec.loader.exec_module(pool)

tmp = Path(tempfile.mkdtemp()) / "rr"
shutil.copytree(RUN_ROOT, tmp)
mf = tmp / "WPB5_FULL12_RUN_MANIFEST.json"

doc = json.loads(mf.read_text(encoding="utf-8"))
print("baseline overall:", pool.validate_run_root(tmp)["overall"])

doc["B_scientific_contract"]["wp2_strict48_baseline"]["acceptance_gates_sha256"] = "0" * 64
doc["B_scientific_contract"]["wp2_strict48_baseline"]["acceptance_report_sha256"] = "0" * 64
mf.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

res = pool.validate_run_root(tmp)
print("after zeroing BOTH strict48 hashes:")
print("   overall:", res["overall"])
print("   problems:", res["problems"])
print("   -> validator is blind to them:", res["overall"] == "PASS")
