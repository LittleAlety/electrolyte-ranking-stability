"""Verify Member A's own pin file (dec_cost_sha256sums.txt) against the real files."""
from pathlib import Path
import hashlib

REPO = Path(__file__).resolve().parents[3]
PIN = REPO / "docs/handoffs/wpb5_d3_1_d4_20261211/dec_cost_sha256sums.txt"

miss = []
for line in PIN.read_text(encoding="utf-8", errors="replace").splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    parts = line.split(None, 1)
    if len(parts) != 2:
        continue
    want, rel = parts[0], parts[1].strip()
    p = REPO / rel
    if not p.is_file():
        miss.append((rel, "MISSING", want))
        continue
    got = hashlib.sha256(p.read_bytes()).hexdigest()
    if got != want:
        miss.append((rel, got, want))

print("pins checked:", sum(1 for l in PIN.read_text(encoding='utf-8', errors='replace').splitlines()
                           if l.strip() and not l.startswith('#') and len(l.split(None, 1)) == 2))
print("mismatches/missing:", len(miss))
for m in miss:
    print("  ", m[0])
    print("     actual :", m[1])
    print("     pinned :", m[2])
