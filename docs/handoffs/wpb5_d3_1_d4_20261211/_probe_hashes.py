"""Locate the real files behind Member A's two non-matching source_hash values."""
import hashlib
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[3]


def sha(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


WANT = {
    "DEC_M_plus": "9867604ae9927e9001cc11bcbec797bda95762d3eb8f43899c133b6e14d358b1",
    "DEC_LiM_plus": "ba88b466531ff2de6d5b75a4d2dbbeb0959f8681fc24f88baae95333855d6c95",
}

LOG_DECLARED = {
    "DEC_M_plus": "b09cf22cd549f80727b889299436e481a8f95c3895fc8880b4c438dee3edaf33",
    "DEC_LiM_plus": "3c85273a4b1df95baf8b18294783588007bfab65f6f45dd8c4ccb1a8587f5fe5",
}

for leg, want in WANT.items():
    print("=" * 70)
    print(leg, "wanted hess sha:", want)
    print("       row evidence_path is the job.log; its real sha:",
          LOG_DECLARED[leg])
    for p in REPO.rglob(f"*{leg}*"):
        if not p.is_file():
            continue
        if p.suffix.lower() not in (".hess", ".log", ".out", ".json", ".gbw"):
            continue
        s = sha(p)
        tag = []
        if s == want:
            tag.append("== ROW source_hash")
        if s == LOG_DECLARED[leg]:
            tag.append("== row evidence_path sha")
        print(f"  {p.relative_to(REPO).as_posix():70s} {p.stat().st_size:>9} {s} {' '.join(tag)}")

# also check the installed canonical log referenced in audit_note
print("=" * 70)
print("search for 'b09cf22c' / '3c85273a' owners")
targets = set(LOG_DECLARED.values()) | set(WANT.values())
hits = {}
for p in REPO.rglob("*"):
    if not p.is_file() or p.suffix.lower() not in (".log", ".out", ".hess"):
        continue
    try:
        if p.stat().st_size > 40_000_000:
            continue
    except OSError:
        continue
    try:
        s = sha(p)
    except OSError:
        continue
    if s in targets:
        hits.setdefault(s, []).append(p.relative_to(REPO).as_posix())
for k, v in hits.items():
    print(k, "->", v)
