"""Verify whether the manifest's code_commit pin is consistent with the pinned script blobs."""
import hashlib
import json
import pathlib
import subprocess

REPO = pathlib.Path(__file__).resolve().parents[3]
M = json.loads(
    (REPO / "outputs/physics_completion/active_learning/wpb5_full12_20261211"
     / "WPB5_FULL12_RUN_MANIFEST.json").read_text(encoding="utf-8")
)
COMMIT = M["A_identity"]["code_commit"]


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def blob_at(commit: str, rel: str) -> bytes | None:
    r = subprocess.run(["git", "show", f"{commit}:{rel.replace(chr(92), '/')}"],
                       cwd=REPO, capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout


print(f"code_commit = {COMMIT}")
rows = []
for rel, declared in M["C_inputs"].items():
    norm = rel.replace("\\", "/")
    if not norm.startswith("scripts/"):
        continue
    blob = blob_at(COMMIT, norm)
    work = (REPO / norm).read_bytes()
    rows.append({
        "script": norm,
        "declared_sha256": declared,
        "sha_at_code_commit": sha_bytes(blob) if blob is not None else "MISSING",
        "sha_at_head_worktree": sha_bytes(work),
        "declared_matches_code_commit": blob is not None and sha_bytes(blob) == declared,
        "code_commit_matches_head": blob is not None and blob == work,
    })

for r in rows:
    flag = "OK " if r["declared_matches_code_commit"] else "MISMATCH"
    same = "same-as-HEAD" if r["code_commit_matches_head"] else "DIFFERS-FROM-HEAD"
    print(f"  {flag} {same}  {r['script']}")

print()
print("scripts pinned:", len(rows))
print("all declared hashes reproduce at code_commit:",
      all(r["declared_matches_code_commit"] for r in rows))
print("code_commit blobs identical to HEAD worktree:",
      all(r["code_commit_matches_head"] for r in rows))
