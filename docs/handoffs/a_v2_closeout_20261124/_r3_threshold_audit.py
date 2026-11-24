import os, re, sys, pathlib, csv

os.chdir(sys.argv[1])
FROZEN = {"Energy change": 2e-7, "RMS gradient": 8e-6, "MAX gradient": 3e-5,
          "RMS step": 1e-4, "MAX step": 2e-4}

pat = re.compile(
    r"Energy change\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(YES|NO).*?"
    r"RMS gradient\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(YES|NO).*?"
    r"MAX gradient\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(YES|NO).*?"
    r"RMS step\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(YES|NO).*?"
    r"MAX step\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(YES|NO)", re.S)

rows = []
for leg in sorted(pathlib.Path("work/wp2prod").glob("*/*/superseded_numfreq/*.log")):
    inp = leg.with_suffix(".inp")
    kw = inp.read_text(encoding="utf-8", errors="replace").splitlines()[0] if inp.is_file() else "?"
    t = leg.read_text(encoding="utf-8", errors="replace")
    ms = list(pat.finditer(t))
    if not ms:
        continue
    m = ms[-1]
    vals = [m.group(1), m.group(4), m.group(7), m.group(10), m.group(13)]
    keys = ["Energy change", "RMS gradient", "MAX gradient", "RMS step", "MAX step"]
    verdict = []
    for k, v in zip(keys, vals):
        f = float(v)
        thr = FROZEN[k]
        ok = abs(f) <= thr
        verdict.append("%s %s(%.2fx)" % (k.split()[0], "PASS" if ok else "FAIL",
                                         abs(f) / thr))
    tier = "VeryTightOpt" if "VeryTightOpt" in kw else ("TightOpt" if "TightOpt" in kw else "?")
    rows.append((leg.parent.parent.parent.name + "/" + leg.parent.parent.name,
                 tier, sum(1 for s in verdict if "FAIL" in s), "; ".join(verdict)))

print("%-22s %-13s %-4s %s" % ("leg", "tier", "nFail", "verdict vs FROZEN VeryTightOpt thresholds"))
nf = 0
for leg, tier, n, v in rows:
    print("%-22s %-13s %-4d %s" % (leg, tier, n, v))
    if n:
        nf += 1
print()
print("legs examined: %d | legs failing >=1 frozen threshold: %d" % (len(rows), nf))
print("tiers:", {t: sum(1 for r in rows if r[1] == t) for t in set(r[1] for r in rows)})
