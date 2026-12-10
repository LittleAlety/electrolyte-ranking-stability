#!/usr/bin/env python
"""Harvest t43 WP6 Opt+AnFreq legs.

Reads <leg>/job.out (+ job.xyz if present) downloaded from the cluster and
writes optanfreq_results_20261201.csv, SHA256SUMS.txt and OPTANFREQ_REPORT.md.

QC gate per leg: ORCA TERMINATED NORMALLY, AnFreq present (3N modes), 0
imaginary modes, Gibbs present, geometry connectivity preserved vs input
(1.3x covalent radii, union-find), charge/multiplicity as specified.
"""
import csv, hashlib, json, math, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
TIER1 = REPO / "outputs/physics_completion/explicit_solvation/tier1_package"
LEGS = [
    ("DEC_LiMR_plus_OptAnFreq", "DEC_LiMR_plus", 1, 1),
    ("DEC_LiMR_2plus_OptAnFreq", "DEC_LiMR_2plus", 2, 2),
    ("DME_LiMR_2plus_OptAnFreq", "DME_LiMR_2plus", 2, 2),
    ("SL_LiMR_2plus_OptAnFreq", "SL_LiMR_2plus", 2, 2),
]
COV = {"H": .31, "C": .76, "N": .71, "O": .66, "F": .57, "P": 1.07, "S": 1.05}
RE_MODE = re.compile(r"^\s*(\d+):\s+(-?\d+\.\d+)\s+cm\*\*-1")
RE_CRIT = re.compile(r"^\s*(Energy change|RMS gradient|MAX gradient|RMS step|MAX step)\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(YES|NO)\s*$")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def xyz(path):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    n = int(lines[0].strip())
    out = []
    for l in lines[2:2+n]:
        p = l.split(); out.append((p[0], float(p[1]), float(p[2]), float(p[3])))
    return out

def bonds(atoms):
    pairs = []
    for i in range(len(atoms)):
        for j in range(i+1, len(atoms)):
            ri, rj = COV.get(atoms[i][0]), COV.get(atoms[j][0])
            if ri and rj and 0.4 < math.dist(atoms[i][1:], atoms[j][1:]) < 1.3*(ri+rj):
                pairs.append((i, j))
    parent = list(range(len(atoms)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for i, j in pairs: parent[find(i)] = find(j)
    return set(pairs), len({find(i) for i in range(len(atoms))})

def parse(leg_dir):
    p = leg_dir / "job.out"
    if not p.is_file():
        return None
    t = p.read_text(encoding="utf-8", errors="replace")
    en = re.findall(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", t)
    cycles = re.findall(r"GEOMETRY OPTIMIZATION CYCLE", t)
    scf = re.findall(r"SCF CONVERGED AFTER\s+(\d+) CYCLES", t)
    gibbs = re.findall(r"Final Gibbs free energy\s+[.\.]+\s*(-?\d+\.\d+)", t)
    s2 = re.findall(r"Expectation value of <S\*\*2>\s*:\s*([0-9.]+)", t)
    mult = re.findall(r"Multiplicity\s+Mult\s+[.\.]+\s*(\d+)", t)
    charge = re.findall(r"Total Charge\s+Charge\s+[.\.]+\s*(-?\d+)", t)
    n_atoms = re.findall(r"Number of atoms\s*[.\.]+\s*(\d+)", t)
    # frequency table
    starts = [i for i, l in enumerate(t.splitlines()) if "VIBRATIONAL FREQUENCIES" in l]
    modes, imag = [], []
    if starts:
        lines = t.splitlines(); blk = lines[starts[-1]:starts[-1]+400]
        for l in blk:
            m = RE_MODE.match(l)
            if m: modes.append(float(m.group(2)))
        imag = [v for v in modes[6:] if v < -1e-6]
    crit = {}
    lines = t.splitlines()
    idx = [i for i, l in enumerate(lines) if "|Geometry convergence|" in l]
    if idx:
        for l in lines[idx[-1]:idx[-1]+12]:
            m = RE_CRIT.match(l)
            if m: crit[m.group(1)] = {"value": float(m.group(2)), "tol": float(m.group(3)), "ok": m.group(4) == "YES"}
    return {
        "energy": float(en[-1]) if en else None,
        "opt_cycles": len(cycles), "scf_cycles": int(scf[-1]) if scf else None,
        "gibbs": float(gibbs[-1]) if gibbs else None,
        "s2": float(s2[0]) if s2 else None,
        "mult": int(mult[0]) if mult else None,
        "charge": int(charge[0]) if charge else None,
        "n_atoms": int(n_atoms[0]) if n_atoms else None,
        "mode_count": len(modes), "n_imag": len(imag), "imag_cm1": imag,
        "lowest_nonzero": min([v for v in modes[6:] if v > 1e-6], default=None),
        "criteria": crit,
        "normal": "ORCA TERMINATED NORMALLY" in t,
        "not_converged": bool(re.search(r"did not converge", t, re.I)),
    }

def main():
    rows = []
    for dirname, leg, q, mult in LEGS:
        leg_dir = HERE / dirname
        rec = parse(leg_dir)
        row = {"leg": leg, "dirname": dirname, "charge": q, "multiplicity": mult}
        if rec is None:
            row.update({"status": "MISSING_JOB_OUT"})
        else:
            row.update(rec)
            geo = TIER1 / leg / "geom.xyz"
            conn_ok = None
            if geo.is_file() and (leg_dir/"job.xyz").is_file():
                a, b = xyz(geo), xyz(leg_dir/"job.xyz")
                ba, fa = bonds(a); bb, fb = bonds(b)
                conn_ok = (ba == bb) and (fa == fb)
            row["connectivity_ok"] = conn_ok
            failures = []
            if not rec["normal"]: failures.append("ORCA not normal")
            if rec["n_imag"] != 0: failures.append("imaginary %d" % rec["n_imag"])
            if rec["gibbs"] is None: failures.append("no Gibbs")
            if rec["n_atoms"] and rec["mode_count"] != 3*rec["n_atoms"]: failures.append("mode count %d != 3N %d" % (rec["mode_count"], 3*rec["n_atoms"]))
            if conn_ok is not True: failures.append("connectivity not verified")
            if rec["charge"] != q or rec["mult"] != mult: failures.append("charge/mult mismatch")
            row["status"] = "PASS" if not failures else "FAIL"
            row["failures"] = failures
        rows.append(row)
    # CSV
    fields = ["leg","dirname","charge","multiplicity","status","energy","opt_cycles","scf_cycles",
              "gibbs","s2","n_atoms","mode_count","n_imag","lowest_nonzero","connectivity_ok","failures"]
    with (HERE/"optanfreq_results_20261201.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (json.dumps(v) if isinstance(v, list) else v) for k, v in r.items()})
    # SHA256SUMS for files in this dir (excluding itself)
    lines = []
    for p in sorted(HERE.iterdir()):
        if p.is_file() and p.name != "SHA256SUMS.txt" and not p.name.startswith("."):
            lines.append("%s  %s" % (sha(p), p.name))
    (HERE/"SHA256SUMS.txt").write_text("\n".join(lines)+"\n", encoding="utf-8", newline="\n")
    # report
    md = ["# t43 WP6 Opt+AnFreq 收割报告（optanfreq_20261201）", ""]
    md.append("| leg | 状态 | E(Eh) | opt cycles | scf cycles | 虚频 | 模式/3N | Gibbs | 连通性 |")
    md.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for r in rows:
        md.append("| %s | **%s** | %s | %s | %s | %s | %s/%s | %s | %s |" % (
            r["leg"], r["status"], r.get("energy"), r.get("opt_cycles"), r.get("scf_cycles"),
            r.get("n_imag"), r.get("mode_count"), (3*r["n_atoms"] if r.get("n_atoms") else "?"),
            r.get("gibbs"), r.get("connectivity_ok")))
    (HERE/"OPTANFREQ_REPORT.md").write_text("\n".join(md)+"\n", encoding="utf-8", newline="\n")
    for r in rows:
        print(r["leg"], r["status"], r.get("energy"), r.get("n_imag"), r.get("failures"))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
