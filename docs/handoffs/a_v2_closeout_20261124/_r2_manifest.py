# -*- coding: utf-8 -*-
"""R2: manifest coverage, post-audit mtimes, raw-vs-derived classification."""
import csv, hashlib, json, os, datetime

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
PARENT = os.path.abspath(os.path.join(REPO, ".."))
A00 = os.path.join(REPO, "outputs", "physics_completion_v2", "a00_v1_3")
POS = os.path.join(A00, "A13_evidence_roots.csv")
MAN = os.path.join(A00, "A00_evidence_manifest.csv")
AUDIT_TS = datetime.datetime(2026, 11, 22, 15, 38, 25,
                             tzinfo=datetime.timezone.utc)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


pos = list(csv.DictReader(open(POS, encoding="utf-8-sig")))
man = {r["rel_path"]: r for r in csv.DictReader(open(MAN, encoding="utf-8-sig"))}

print("=== 1. are the 72 positions in the A00 manifest? ===")
inman = missing = 0
for r in pos:
    rel = r["resolved_rel_path"]
    key = ("../" + rel) if r["evidence_root"] == "parent_root" else rel
    if key in man:
        inman += 1
        if man[key]["sha256"].lower() != r["recorded_sha256"].lower():
            print("  MANIFEST_HASH_DIFFERS", rel)
    else:
        missing += 1
print("  in_manifest=%d not_in_manifest=%d" % (inman, missing))
print("  manifest parent-relative keys sample:",
      [k for k in man if k.startswith("../")][:5])

print("\n=== 2. post-audit modification of the 72 sources? ===")
newer = []
for r in pos:
    base = REPO if r["evidence_root"] == "repo_root" else PARENT
    p = os.path.join(base, r["resolved_rel_path"].replace("/", os.sep))
    m = datetime.datetime.fromtimestamp(os.path.getmtime(p),
                                        tz=datetime.timezone.utc)
    if m > AUDIT_TS:
        newer.append((r["position_id"], m.isoformat()))
print("  mtime later than audit build:", len(newer), newer[:10])
mt = [(r["position_id"],
       datetime.datetime.fromtimestamp(os.path.getmtime(os.path.join(
           REPO if r["evidence_root"] == "repo_root" else PARENT,
           r["resolved_rel_path"].replace("/", os.sep))),
           tz=datetime.timezone.utc)) for r in pos]
mt.sort(key=lambda x: x[1])
print("  oldest:", mt[0][0], mt[0][1].isoformat())
print("  newest:", mt[-1][0], mt[-1][1].isoformat())

print("\n=== 3. raw-vs-derived signature of each source ===")


def sniff(p):
    with open(p, "r", errors="replace") as f:
        head = f.read(4000)
    prog = "ORCA" if ("O   R   C   A" in head or "ORCA" in head) else \
           ("xtb" if "xtb" in head.lower() else "unknown")
    term = ""
    with open(p, "rb") as f:
        f.seek(max(0, os.path.getsize(p) - 400000))
        tail = f.read().decode("utf-8", "replace")
    if "ORCA TERMINATED NORMALLY" in tail:
        term = "ORCA_TERMINATED_NORMALLY"
    elif "normal termination" in tail.lower():
        term = "terminated_lowercase"
    freq = "VIBRATIONAL FREQUENCIES" in tail or "FREQUENCY" in tail.upper()
    return prog, term, freq


kinds = {}
for r in pos:
    base = REPO if r["evidence_root"] == "repo_root" else PARENT
    p = os.path.join(base, r["resolved_rel_path"].replace("/", os.sep))
    k = sniff(p)
    kinds.setdefault(k, []).append(r["position_id"])
for k, v in kinds.items():
    print("  %s -> %d positions e.g. %s" % (k, len(v), v[:3]))
