import csv, os, re, pathlib, sys

RE = re.compile(r"^\s*\d+:\s+(-?\d+\.\d+) cm\*\*-1", re.M)


def freqs(t):
    s = t.find("VIBRATIONAL FREQUENCIES")
    if s < 0:
        return None
    e = t.find("NORMAL MODES", s)
    return [float(v) for v in RE.findall(t[s:e if e > 0 else len(t)])]


def natoms_log(t):
    for pat in (r"Number of atoms\s+\.\.\.\s+(\d+)",
                r"Total number of atoms\s+\.\.\.\s+(\d+)"):
        m = re.search(pat, t)
        if m:
            return int(m.group(1))
    return None


def main():
    repo = pathlib.Path(sys.argv[1])
    os.chdir(repo)
    arch = list(csv.DictReader(open(
        "outputs/physics_completion/provenance/job_archive_manifest.csv",
        encoding="utf-8-sig")))
    byd = {}
    for a in arch:
        g = a["g_single_eh"].strip()
        if g:
            byd.setdefault(g, []).append(a)
    led = list(csv.DictReader(open(
        "outputs/physics_completion/free_states/production_ledger.csv",
        encoding="utf-8")))
    hdr = ("record", "nfr_L", "nfr_A", "3N", "imagL", "imagA", "neg0", "lowL", "lowA", "verdict")
    print("%-15s %5s %5s %4s %5s %5s %4s %8s %8s  %s" % hdr)
    nfound = 0
    bad = []
    rows = []
    for r in led:
        g = r["g_single_eh"].strip()
        cands = byd.get(g, [])
        if not cands:
            print("%-15s  NO ARCHIVE ENTRY for G=%s" % (r["record_id"], g))
            continue
        a = cands[0]
        nfound += 1
        p = a["raw_output_path"]
        if not os.path.isfile(p):
            print("%-15s  log missing %s" % (r["record_id"], p))
            continue
        t = pathlib.Path(p).read_text(encoding="utf-8", errors="replace")
        f = freqs(t)
        N = natoms_log(t)
        n3 = 3 * N if N else None
        neg = sum(1 for v in f if v < -1.0) if f is not None else None
        neg0 = sum(1 for v in f if v < 0.0) if f is not None else None
        lo = min([v for v in f if v > 1.0]) if f else None
        flag = []
        if f is None:
            flag.append("NOFREQ")
        else:
            if n3 and len(f) != n3:
                flag.append("n!=3N(3N=%d)" % n3)
            if r["n_freq"] != str(len(f)):
                flag.append("nfreq_mismatch")
            if r["imaginary_modes"] != str(neg):
                flag.append("imag_mismatch")
            if abs(float(r["lowest_freq_cm1"]) - (lo or 0)) > 0.02:
                flag.append("low_mismatch")
        print("%-15s %5s %5s %4s %5s %5s %4s %8.2f %8.2f  %s" % (
            r["record_id"], r["n_freq"], len(f) if f else "NA", n3 if n3 else "?",
            r["imaginary_modes"], neg if neg is not None else "NA",
            neg0 if neg0 is not None else "NA",
            float(r["lowest_freq_cm1"]), lo or 0.0, ",".join(flag) or "OK"))
        rows.append((r["record_id"], r["n_freq"], len(f) if f else None, n3, neg,
                     r["imaginary_modes"], lo, p, a["job_id"]))
        if flag:
            bad.append((r["record_id"], ",".join(flag), a["job_id"], p))
    print()
    print("joined %d of %d | flagged: %d" % (nfound, len(led), len(bad)))
    for b in bad:
        print("  FLAG", b)


main()
