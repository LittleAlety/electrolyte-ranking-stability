"""R3: 物种/几何身份核查（只读）。

用法（仓库根）：
    .venv/Scripts/python.exe docs/handoffs/a_v2_closeout_20261124/_r3_species_chk.py

核查点：
  * MA|LiM_2plus 的"目标物种在端点丢失"是否成立（Li–O 距离 vs 起始几何）；
  * EA|LiM_2plus 是否真的没有频率（登记源 vs 实际 AnFreq 子作业）；
  * TEGDME 四腿的 3N / 负频 / 成本。

不写任何仓库文件，不启动任何计算。
"""
import math
import pathlib
import re
import sys
import os

REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
PARENT = REPO.parent
RE_FREQ = re.compile(r"^\s*\d+:\s+(-?\d+\.\d+) cm\*\*-1", re.M)


def read_xyz(p):
    lines = pathlib.Path(p).read_text(encoding="utf-8", errors="replace").splitlines()
    n = int(lines[0].split()[0])
    out = []
    for line in lines[2:2 + n]:
        f = line.split()
        out.append((f[0], (float(f[1]), float(f[2]), float(f[3]))))
    return out


def freq_block(text):
    s = text.find("VIBRATIONAL FREQUENCIES")
    if s < 0:
        return None
    e = text.find("NORMAL MODES", s)
    return [float(v) for v in RE_FREQ.findall(text[s:e if e > 0 else len(text)])]


def li_report(tag, path):
    atoms = read_xyz(path)
    li = [c for s, c in atoms if s == "Li"][0]
    d = sorted((math.dist(li, c), s) for s, c in atoms if s in ("O", "N"))
    print("%-34s atoms=%2d  Li-O_min=%.4f  O distances=%s"
          % (tag, len(atoms), d[0][0], [round(x, 3) for x, _ in d]))
    return d[0][0]


def log_report(tag, path):
    t = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
    kw = re.search(r"^\s*[>|]\s*!\s*(.+)$", t, re.M)
    f = freq_block(t)
    n = re.search(r"Number of atoms\s+\.\.\.\s+(\d+)", t)
    nat = int(n.group(1)) if n else None
    cut = re.search(r"Cut-Off Frequency\s+\.\.\.\s+(-?\d+\.\d+)", t)
    print("\n[%s] %s" % (tag, path))
    print("   keyword      : %s" % (kw.group(1).strip() if kw else "?"))
    print("   atoms        : %s   3N=%s" % (nat, 3 * nat if nat else "?"))
    print("   Opt stage    : %s" % ("THE OPTIMIZATION HAS CONVERGED" in t))
    print("   terminated   : %s" % ("ORCA TERMINATED NORMALLY" in t))
    print("   cutoff cm-1  : %s" % (cut.group(1) if cut else "?"))
    if f is None:
        print("   FREQUENCIES  : <none>  <-- 该登记源没有任何频率块")
        return
    print("   n_freq       : %d  (== 3N ? %s)" % (len(f), len(f) == (3 * nat if nat else -1)))
    print("   n(<0)        : %d   n(<-1.0) : %d   exact zeros : %d"
          % (sum(1 for v in f if v < 0), sum(1 for v in f if v < -1.0),
             sum(1 for v in f if v == 0.0)))
    pos = [v for v in f if v > 1.0]
    print("   lowest real  : %.2f" % min(pos) if pos else "   lowest real  : <none>")
    g = re.search(r"Final Gibbs free energy\s+\.\.\.\s+(-?\d+\.\d+)", t)
    print("   G            : %s" % (g.group(1) if g else "?"))


def main():
    base = PARENT / "docs/handoffs/evidence18_20261107/batch3_ext_20261110"
    print("=" * 78)
    print("A) MA|LiM_2plus 物种失败：起始 vs 终点 Li–O")
    print("=" * 78)
    li_report("MA|LiM_plus final (4272013)", base / "recovery_4272013/job.xyz")
    li_report("MA|LiM_2plus input (4279762)", base / "recovery_4279762/geom.xyz")
    li_report("MA|LiM_2plus final (4279762)", base / "recovery_4279762/job.xyz")
    same = read_xyz(base / "recovery_4279762/geom.xyz") == read_xyz(base / "recovery_4272013/job.xyz")
    print("   start == LiM_plus final coordinates ? %s" % same)
    log_report("MA|LiM_2plus", base / "recovery_4279762/job.out")

    print("\n" + "=" * 78)
    print("B) EA|LiM_2plus 频率缺口：登记源 vs 真实 AnFreq 子作业")
    print("=" * 78)
    log_report("EA 登记源(父 Opt 作业 4359476)",
               PARENT / "work/acceptance_4new_20261117/EA_parent_opt_4359476/job.out")
    log_report("EA 实际 AnFreq (4363501)",
               PARENT / "work/acceptance_4new_20261117/EA_LiM_2plus/job.out")

    print("\n" + "=" * 78)
    print("C) TEGDME 四腿")
    print("=" * 78)
    for d, tag in [("work/tegdme_m_anfreq_result_20261118/TEGDME_M_ANFREQ", "TEGDME|M"),
                   ("work/tegdme_m_plus_anfreq_result_20261120/M_plus", "TEGDME|M_plus"),
                   ("work/tegdme_lim_plus_anfreq_result_20261121/LiM_plus", "TEGDME|LiM_plus"),
                   ("work/tegdme_lim_2plus_anfreq_result_20261122/LiM_2plus", "TEGDME|LiM_2plus")]:
        log_report(tag, PARENT / d / "job.out")

    print("\n" + "=" * 78)
    print("D) DEC|M 的几何来源（xTB 极小？）")
    print("=" * 78)
    p = REPO / "work/pilot12/C03/xtb_M/xtbopt.xyz"
    print(p, "exists:", p.is_file())
    if p.is_file():
        print("   header:", p.read_text(encoding="utf-8").splitlines()[1][:90])
    print("   DFT Opt log in work/pilot12/C03/xtb_M/ :",
          [f.name for f in (REPO / "work/pilot12/C03/xtb_M").glob("*.log")])


main()
