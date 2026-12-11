"""Compare every tracked baseline target against its HEAD blob (git-level proof)."""
import hashlib
import json
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
BASE = json.loads((REPO / "docs/handoffs/wpb5_d3_1_d4_20261211/BASELINE_IMMUTABILITY.json")
                  .read_text(encoding="utf-8"))

tracked = subprocess.check_output(
    ["git", "ls-files", "-z"] + BASE["target_dirs"] + BASE["target_files"],
    cwd=REPO, text=False).decode("utf-8").split("\0")
tracked = [t for t in tracked if t]

rows = []
for rel in tracked:
    blob = subprocess.run(["git", "show", "HEAD:" + rel], cwd=REPO, capture_output=True)
    if blob.returncode != 0:
        rows.append((rel, "MISSING_IN_HEAD", "", ""))
        continue
    head_sha = hashlib.sha256(blob.stdout).hexdigest()
    work_sha = hashlib.sha256((REPO / rel).read_bytes()).hexdigest()
    rows.append((rel, "SAME" if head_sha == work_sha else "DIFF", head_sha, work_sha))

diff = [r for r in rows if r[1] != "SAME"]
print("tracked files in baseline scope:", len(rows))
print("differing from HEAD:", len(diff))
for r in diff:
    print("  ", r[0], r[1])
    print("     HEAD:", r[2])
    print("     WORK:", r[3])

# untracked files in scope (must be listed too -- they are not in HEAD by definition)
untracked = subprocess.check_output(
    ["git", "ls-files", "--others", "--exclude-standard", "-z"]
    + BASE["target_dirs"] + BASE["target_files"],
    cwd=REPO, text=False).decode("utf-8").split("\0")
untracked = [t for t in untracked if t]
print("untracked files in baseline scope:", untracked)
