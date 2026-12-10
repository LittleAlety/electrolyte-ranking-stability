# -*- coding: utf-8 -*-
"""Harvest t43: first-attempt 4 legs (all TIMEOUT FAIL) + 4 restart legs."""
import csv, hashlib, json, math, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
TIER1 = REPO / "outputs/physics_completion/explicit_solvation/tier1_package"
SETS = [
    ("first_attempt", [
        ("DEC_LiMR_plus_OptAnFreq", "DEC_LiMR_plus", 1, 1),
        ("DEC_LiMR_2plus_OptAnFreq", "DEC_LiMR_2plus", 2, 2),
        ("DME_LiMR_2plus_OptAnFreq", "DME_LiMR_2plus", 2, 2),
        ("SL_LiMR_2plus_OptAnFreq", "SL_LiMR_2plus", 2, 2),
    ]),
    ("restart", [
        ("DEC_LiMR_plus_restart", "DEC_LiMR_plus", 1, 1),
        ("DEC_LiMR_2plus_restart", "DEC_LiMR_2plus", 2, 2),
        ("DME_LiMR_2plus_restart", "DME_LiMR_2plus", 2, 2),
        ("SL_LiMR_2plus_restart", "SL_LiMR_2plus", 2, 2),
    ]),
    ("normal", [
        ("DEC_LiMR_plus_normal", "DEC_LiMR_plus", 1, 1),
        ("DEC_LiMR_2plus_normal", "DEC_LiMR_2plus", 2, 2),
        ("SL_LiMR_2plus_normal", "SL_LiMR_2plus", 2, 2),
    ]),
    ("escape", [
        ("DEC_LiMR_plus_escape_r1", "DEC_LiMR_plus", 1, 1),
        ("DEC_LiMR_plus_escape_r2", "DEC_LiMR_plus", 1, 1),
    ]),
]
TIER = {
    "first_attempt": {"DEC_LiMR_plus": "VeryTight", "DEC_LiMR_2plus": "VeryTight",
                      "DME_LiMR_2plus": "VeryTight", "SL_LiMR_2plus": "VeryTight"},
    "restart": {"DEC_LiMR_plus": "VeryTight", "DEC_LiMR_2plus": "VeryTight",
                "DME_LiMR_2plus": "VeryTight", "SL_LiMR_2plus": "VeryTight"},
    "normal": {"DEC_LiMR_plus": "Normal", "DEC_LiMR_2plus": "Normal",
               "SL_LiMR_2plus": "Normal"},
    "escape": {"DEC_LiMR_plus": "Normal"},
}
COV = {"H": .31, "C": .76, "N": .71, "O": .66, "F": .57, "P": 1.07, "S": 1.05}
RE_MODE = re.compile(r"^\s*(\d+):\s+(-?\d+\.\d+)\s+cm\*\*-1")
RE_CRIT = re.compile(r"^\s*(Energy change|RMS gradient|MAX gradient|RMS step|MAX step)\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(YES|NO)\s*$")

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def xyz(path):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    n = int(lines[0].strip())
    return [(l.split()[0], float(l.split()[1]), float(l.split()[2]), float(l.split()[3])) for l in lines[2:2+n]]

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

def parse(dirname):
    p = HERE / dirname / "job.out"
    if not p.is_file(): return None
    t = p.read_text(encoding="utf-8", errors="replace")
    en = re.findall(r"FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)", t)
    cycles = len(re.findall(r"GEOMETRY OPTIMIZATION CYCLE", t))
    scf = re.findall(r"SCF CONVERGED AFTER\s+(\d+) CYCLES", t)
    gibbs = re.findall(r"Final Gibbs free energy\s+[.\.]+\s*(-?\d+\.\d+)", t)
    s2 = re.findall(r"Expectation value of <S\*\*2>\s*:\s*([0-9.]+)", t)
    mult = re.findall(r"Multiplicity\s+Mult\s+[.\.]+\s*(\d+)", t)
    charge = re.findall(r"Total Charge\s+Charge\s+[.\.]+\s*(-?\d+)", t)
    n_atoms = re.findall(r"Number of atoms\s*[.\.]+\s*(\d+)", t)
    lines = t.splitlines()
    starts = [i for i, l in enumerate(lines) if "VIBRATIONAL FREQUENCIES" in l]
    modes, imag = [], []
    if starts:
        for l in lines[starts[-1]:starts[-1]+400]:
            m = RE_MODE.match(l)
            if m: modes.append(float(m.group(2)))
        imag = [v for v in modes[6:] if v < -1e-6]
    crit = {}
    idx = [i for i, l in enumerate(lines) if "|Geometry convergence|" in l]
    if idx:
        for l in lines[idx[-1]:idx[-1]+12]:
            m = RE_CRIT.match(l)
            if m: crit[m.group(1)] = {"value": float(m.group(2)), "tol": float(m.group(3)), "ok": m.group(4) == "YES"}
    return {"energy": float(en[-1]) if en else None, "opt_cycles": cycles,
            "scf_cycles": int(scf[-1]) if scf else None, "gibbs": float(gibbs[-1]) if gibbs else None,
            "s2": float(s2[0]) if s2 else None, "mult": int(mult[0]) if mult else None,
            "charge": int(charge[0]) if charge else None, "n_atoms": int(n_atoms[0]) if n_atoms else None,
            "frequency_present": bool(starts), "mode_count": len(modes) if starts else None,
            "n_imag": len(imag) if starts else None, "imag_cm1": imag,
            "lowest_nonzero": min([v for v in modes[6:] if v > 1e-6], default=None),
            "criteria": crit, "normal": "ORCA TERMINATED NORMALLY" in t,
            "timed_out": "did not converge" in t.lower() or "maximum number of optimization" in t.lower(),
            "crashed_segfault": ("signal 11" in t.lower() or "segmentation fault" in t.lower())}

def main():
    rows = []
    for set_name, legs in SETS:
        for dirname, leg, q, mult in legs:
            rec = parse(dirname)
            row = {"set": set_name, "leg": leg, "dirname": dirname, "charge": q, "multiplicity": mult}
            row["optimization_tier"] = TIER.get(set_name, {}).get(leg, "UNKNOWN")
            if rec is None:
                row["status"] = "MISSING_JOB_OUT"
            else:
                row.update(rec)
                geo = TIER1 / leg / "geom.xyz"
                conn = None
                if geo.is_file() and (HERE/dirname/"job.xyz").is_file():
                    ba, fa = bonds(xyz(geo)); bb, fb = bonds(xyz(HERE/dirname/"job.xyz"))
                    conn = (ba == bb) and (fa == fb)
                row["connectivity_ok"] = conn
                fails = []
                if not rec["normal"]: fails.append("ORCA not normal (TIMEOUT)")
                if rec["n_imag"] not in (0, None): fails.append("imaginary %d" % rec["n_imag"])
                if rec["gibbs"] is None: fails.append("no Gibbs")
                if rec["n_atoms"] and rec["mode_count"] is not None and rec["mode_count"] != 3*rec["n_atoms"]:
                    fails.append("mode count %d != 3N %d" % (rec["mode_count"], 3*rec["n_atoms"]))
                if conn is not True: fails.append("connectivity not verified")
                if rec["charge"] != q or rec["mult"] != mult: fails.append("charge/mult mismatch")
                unmet = [k for k, v in rec["criteria"].items() if not v["ok"]]
                row["strict_table_unmet"] = unmet
                if not fails and unmet:
                    if set(unmet) <= {"Energy change", "MAX step"}:
                        row["status"] = "PASS_HURRAY_STRICT_UNMET"
                    else:
                        fails.append("strict table unmet not absorbable: " + ",".join(unmet))
                        row["status"] = "FAIL"
                else:
                    row["status"] = "PASS" if not fails else "FAIL"
                row["failures"] = fails
                if row["status"] in ("PASS", "PASS_HURRAY_STRICT_UNMET"):
                    row["state"] = "COMPLETED" if row["status"] == "PASS" else "COMPLETED_HURRAY_STRICT_UNMET"
                elif rec.get("crashed_segfault"):
                    row["state"] = "FAILED_ANFREQ_SEGFAULT"
                elif not rec.get("frequency_present"):
                    row["state"] = "TIMEOUT"
                elif rec["n_imag"]:
                    row["state"] = "1_imaginary_mode"
                else:
                    row["state"] = "FAIL"
                row["gibbs_usable"] = bool(rec["normal"] and rec["n_imag"] == 0 and rec["gibbs"] is not None
                                           and row["status"] in ("PASS", "PASS_HURRAY_STRICT_UNMET"))
                row["note"] = ""
                if rec.get("crashed_segfault"):
                    row["note"] = ("r2 endpoint vs r1 endpoint RMS 0.0141 A / MAX 0.0335 A; E diff 0.44 meV; "
                                   "AnFreq crashed (SCF RESPONSE/CISDoLRCPCM segfault); SADDLE_PERSISTS")
            rows.append(row)
    fields = ["set","leg","dirname","charge","multiplicity","optimization_tier","status","energy","opt_cycles","scf_cycles",
              "gibbs","s2","n_atoms","mode_count","n_imag","lowest_nonzero","connectivity_ok","strict_table_unmet","frequency_present","state","gibbs_usable","note","failures"]
    with (HERE/"optanfreq_results_20261202.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: (json.dumps(v) if isinstance(v, list) else v) for k, v in r.items()})
    lines = []
    for p in sorted(HERE.iterdir()):
        if p.is_file() and p.name != "SHA256SUMS.txt" and not p.name.startswith("."):
            lines.append("%s  %s" % (sha(p), p.name))
    (HERE/"SHA256SUMS.txt").write_text("\n".join(lines)+"\n", encoding="utf-8", newline="\n")
    md = ["# t43 / WP6 Opt+AnFreq 收割报告", "",
          "## 0. 主结论（Lead 2026-12-04 口径 v2，原文照写）", "",
          "> 对原先关注的两组配位倒序，DME|DOL 在加入一个显式 DME 后，单构象点估计回到了游离分子的次序；DEC|SL 因缺少有效的 DEC 正一价腿，尚无法比较。两对的系综 Gibbs 判决都应保留为 `UNRESOLVED`。",
          "",
          "补充：三分子间其余成对次序亦未确立；现有证据足以说系综排序尚未确立，不足以说简并。",
          "",
          "### 定稿数值表述（Lead 定稿，原文照写）", "",
          "> 对 DME−DOL，S2 口径下的游离分子差值为 −0.4887 eV，冻结生产几何上的 Li⁺ 配位差值为 +0.3177 eV。C2 单构象 Gibbs 差值为 −0.0781 eV，较配位值移动 −0.396 eV，跨过零点，与游离分子差值同号；其绝对值仅为游离分子差值的 16.0%。该位移反映两个建模层级的总差异。显式 DME 的独立贡献尚未分离，预注册的系综判决仍为 `UNRESOLVED`。", "",
          "表注：复算参考：`D_Li − D_f = +0.8064 eV`；`D_LiR − D_Li = −0.3957 eV`；回移比例 `(D_LiR−D_Li)/(D_f−D_Li) = 49.1%`；令 `|D_LiR|/|D_f| = 16.0%`、`|D_LiR|/|D_Li| = 24.6%`。各比例分母不同，不得互相替代或合并为“抵消比例”。", "",
          "",
          "- **三符号判读**：判定原配位倒序是否保留需要 D_f 与 D_Li 定义原倒序（本例 S2/S4 都翻转、区间排除零），再看 D_LiR 落在哪一侧；两个参照物都必须保留。该框架是看到 C2 结果后才明确写下的（post-hoc framing）。表见 `s_lir_three_sign_table.csv`。",
          "- **时间口径**：WP5 早期总表 0/66；随后 Wave 1 对 DEC|SL 与 DME|DOL 两对补 method+numerical 核验，冻结生产几何、两种设定均保留倒序、区间排除零（n_certified=2）；Wave 1 适用范围为 `certified on the method+numerical basis AT THE PRODUCTION GEOMETRIES; the geometry/motif axis is NOT covered`（item B 因输入错误失败）。几何/构象仍开放——C2 说明该限定有实际意义。",
          "- **两类发现不可合并**：DOL|SL 是同一微溶剂化模型内冻结起点 SP vs 弛豫后单构象 Gibbs，绝对差 0.0231→0.0461（增大，不是压缩）；差值压缩只发生在 DME|DOL(0.166→0.078) 与 DME|SL(0.189→0.032)。",
          "- **禁止**：三分子简并 / 统计上简并 / 设计上不可能分辨 / 把差值压缩用于 DOL|SL。**允许且须写**：三对均未触发 |D|<0.03；DME|DOL 0.0781 超过 0.05 且不含跨 tier SL；真正缺失的量是两种电荷态的构象修正对分子对差值的净影响（未测定）。",
          "- **JobID**：DEC+ r2 = 4861698（在跑，包自洽）；4861692 已取消（provenance 冲突），存档 job.out.cancelled_4861692_184701；不再提交 r2。",
          "",
          "## 0.1 八腿虚频实测（VIBRATIONAL 块）", "",
          "| 腿 | 虚频 | 最低真实模 | Gibbs (Eh) | 标签 |", "|---|---|---|---|---|",
          "| DOL+ | −8.24 | 27.64 | −584.94679167 | `plus_leg_1_small_imaginary_mode`（噪声级） |",
          "| DOL2+ | 0 | 37.36 | −584.66898866 | ✅ |",
          "| DME+ | 0 | 16.92 | −625.47697213 | ✅ |",
          "| DME2+ | 0 | — | −625.20203750 | ✅（VeryTight 设定 / HURRAY_STRICT_UNMET） |",
          "| SL+ | 0 | 22.64 | −1022.53080791 | ✅ |",
          "| SL2+ | 0 | — | −1022.25470034 | ✅（Normal 收尾） |",
          "| DEC+ | −61.36（r1 −51.59） | 40.88 | 无效 | 真实鞍点 |",
          "| DEC2+ | 0 | — | −738.61082397 | ✅（Normal） |",
          "",
          "## 0.2 机器可读表", "",
          "- `s_lir_final_table.csv`（4 分子 × 13 列）与 `s_lir_pair_table.csv`（3 对 × 4 列）。",
          "- 下游直接按文件名取用；两表已入 `SHA256SUMS.txt`。",
          "",
          "## 0.3 逐腿原始收割表", ""]
    md.append("| set | leg | tier | 状态 | E(Eh) | opt 圈 | SCF 圈 | 虚频 | 模式/3N | Gibbs | 连通性 | 失败项 |")
    md.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for r in rows:
        md.append("| %s | %s | %s | **%s** | %s | %s | %s | %s | %s/%s | %s | %s | %s |" % (
            r["set"], r["leg"], r.get("optimization_tier"), r["status"], r.get("energy"), r.get("opt_cycles"), r.get("scf_cycles"),
            r.get("n_imag"), r.get("mode_count"), (3*r["n_atoms"] if r.get("n_atoms") else "?"),
            r.get("gibbs"), r.get("connectivity_ok"), r.get("failures")))
    (HERE/"OPTANFREQ_REPORT.md").write_text("\n".join(md)+"\n", encoding="utf-8", newline="\n")
    for r in rows:
        print(r["set"], r["leg"], r["status"], r.get("energy"), r.get("n_imag"), r.get("failures"))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
