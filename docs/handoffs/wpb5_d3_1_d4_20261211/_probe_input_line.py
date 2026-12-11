"""Check the INPUT FILE block / keyword line inside the two local stdout captures."""
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
for state, rel in {
    "M_plus": "work/wp2prod/DEC/M_plus/DEC_M_plus.log.stdout.tmp",
    "LiM_plus": "work/wp2prod/DEC/LiM_plus/DEC_LiM_plus.log.stdout.tmp",
}.items():
    txt = (REPO / rel).read_text(encoding="utf-8", errors="replace")
    lines = txt.splitlines()
    print("=" * 70)
    print(state, rel)
    # ORCA prints the input file contents after 'INPUT FILE'
    idx = [i for i, l in enumerate(lines) if "INPUT FILE" in l]
    print("INPUT FILE markers:", idx[:5])
    for i in idx[:1]:
        for l in lines[i:i + 12]:
            print("   |", l.rstrip())
    # any line containing wB97X
    hits = [l.strip() for l in lines if "wB97X" in l]
    print("wB97X lines:", len(hits))
    for h in hits[:4]:
        print("   *", h)
    # pal/task lines
    for pat in ("%pal", "%maxcore", "nprocs", "SMD", "NumFreq", "Opt"):
        n = sum(1 for l in lines if pat in l)
        print(f"  count({pat!r}) = {n}")
