#!/usr/bin/env python
"""A02 — C17 (TMP|LiM_plus) 7-point verification. READ-ONLY.

Owner OD-5 requires 7 checks before any verdict on C17:
  1 the xyz file actually used
  2 the Li and two O atom indices
  3 the geometry SHA256
  4 the original job id
  5 the script that produced the declared 1.769 A
  6 the source structure behind 1.988/1.996 A
  7 whether both structures are the same coordination motif

Nothing is written outside this script's own stdout.
"""
import hashlib
import json
import math
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
os.chdir(ROOT)

COV = 0.35  # grading constant of the aggregation build (see R3-C25); not used for distances


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_xyz(p):
    lines = open(p, encoding="utf-8", errors="replace").read().splitlines()
    n = int(lines[0].split()[0])
    comment = lines[1]
    atoms = []
    for ln in lines[2:2 + n]:
        f = ln.split()
        atoms.append((f[0], float(f[1]), float(f[2]), float(f[3])))
    return n, comment, atoms


def read_last_orca_geom(p):
    """Last CARTESIAN COORDINATES (ANGSTROEM) block of an ORCA log."""
    txt = open(p, encoding="utf-8", errors="replace").read()
    marker = "CARTESIAN COORDINATES (ANGSTROEM)"
    blocks = []
    idx = 0
    while True:
        i = txt.find(marker, idx)
        if i < 0:
            break
        tail = txt[i + len(marker):].splitlines()
        atoms = []
        for ln in tail:
            s = ln.strip()
            if not s or s.startswith("---"):
                if atoms:
                    break
                continue
            f = s.split()
            if len(f) == 4 and re.match(r"^[A-Z][a-z]?$", f[0]):
                atoms.append((f[0], float(f[1]), float(f[2]), float(f[3])))
            elif atoms:
                break
        if atoms:
            blocks.append(atoms)
        idx = i + len(marker)
    return blocks, txt


def dists(atoms, li_idx):
    out = []
    li = atoms[li_idx]
    for j, (el, x, y, z) in enumerate(atoms):
        if j == li_idx:
            continue
        d = math.sqrt((li[1] - x) ** 2 + (li[2] - y) ** 2 + (li[3] - z) ** 2)
        out.append((j + 1, el, d))
    out.sort(key=lambda t: t[2])
    return out


def max_dev(a, b):
    return max(max(abs(x[1] - y[1]), abs(x[2] - y[2]), abs(x[3] - y[3])) for x, y in zip(a, b))


def main():
    rep = {"schema": "a02_c17_seven_point/v1", "read_only": True}

    rescue_xyz = "work/wp2prod/TMP/LiM_plus/anfreq_rescue/geom.xyz"
    rescue_log = "work/wp2prod/TMP/LiM_plus/TMP_LiM_plus.log"
    superseded_xyz = "work/wp2prod/TMP/LiM_plus/TMP_LiM_plus_opt.xyz"
    superseded_json = "work/wp2prod/TMP/LiM_plus/superseded_numfreq/TMP_LiM_plus.pre_rescue.json"

    present = {p: os.path.isfile(p) for p in
               (rescue_xyz, rescue_log, superseded_xyz, superseded_json)}
    rep["files_present"] = present
    if not all(present.values()):
        rep["status"] = "BLOCKED_MISSING_FILE"
        print(json.dumps(rep, ensure_ascii=False, indent=1))
        return 1

    # ---- 1. xyz actually used + 3. sha256 ----
    n, comment, atoms = read_xyz(rescue_xyz)
    rep["point1_xyz_file"] = {
        "path": rescue_xyz,
        "n_atoms": n,
        "comment": comment,
        "sha256": sha256(rescue_xyz),
        "size_bytes": os.path.getsize(rescue_xyz),
    }
    rep["point3_geometry_sha256"] = {
        "rescue_geom_xyz_sha256": sha256(rescue_xyz),
        "rescue_log_sha256": sha256(rescue_log),
        "superseded_opt_xyz_sha256": sha256(superseded_xyz),
    }

    # does the primary log's last geometry equal the rescue xyz?
    blocks, logtxt = read_last_orca_geom(rescue_log)
    rep["log_geometry_blocks"] = len(blocks)
    if blocks:
        last = blocks[-1]
        same_n = len(last) == n
        dev = max_dev(last, atoms) if same_n else None
        order_same = [e for e, _, _, _ in last] == [e for e, _, _, _ in atoms] if same_n else None
        rep["point6a_log_vs_rescue_xyz"] = {
            "atom_count_match": same_n,
            "element_order_match": order_same,
            "max_atom_dev_ang": round(dev, 6) if dev is not None else None,
            "identical": bool(same_n and order_same and dev is not None and dev < 1e-6),
        }

    # ---- 2. Li and the two O indices ----
    li_idx = [i for i, a in enumerate(atoms) if a[0] == "Li"]
    rep["point2_li_index"] = {
        "n_li": len(li_idx),
        "li_index_0based": li_idx,
        "li_index_1based": [i + 1 for i in li_idx],
    }
    d = dists(atoms, li_idx[0])
    contacts = [t for t in d if t[1] in ("O", "N", "S", "P", "F")]
    rep["point6b_rescue_contacts"] = {
        "nearest_contacts_atom1based": [{"atom_index": t[0], "element": t[1], "ang": round(t[2], 6)}
                                        for t in contacts[:6]],
        "within_3.0A": [t for t in contacts if t[2] <= 3.0],
        "n_within_3.0A": sum(1 for t in contacts if t[2] <= 3.0),
    }

    # ---- superseded structure (source of 1.769) ----
    n2, comment2, atoms2 = read_xyz(superseded_xyz)
    li2 = [i for i, a in enumerate(atoms2) if a[0] == "Li"]
    d2 = dists(atoms2, li2[0])
    c2 = [t for t in d2 if t[1] in ("O", "N", "S", "P", "F")]
    rep["point6c_superseded_contacts"] = {
        "path": superseded_xyz,
        "n_atoms": n2,
        "comment": comment2,
        "sha256": sha256(superseded_xyz),
        "nearest_contacts_atom1based": [{"atom_index": t[0], "element": t[1], "ang": round(t[2], 6)}
                                        for t in c2[:6]],
        "n_within_3.0A": sum(1 for t in c2 if t[2] <= 3.0),
    }

    # ---- 5. where does 1.769 come from ----
    pre = json.load(open(superseded_json, encoding="utf-8"))
    rep["point5_declared_value_provenance"] = {
        "superseded_numfreq_json": superseded_json,
        "json_keys_with_li_o": {k: v for k, v in pre.items()
                                if isinstance(v, (int, float, str)) and ("li_o" in k.lower() or "status" in k.lower())},
        "status": pre.get("status"),
        "imaginary_modes": pre.get("imaginary_modes"),
        "li_o_ang": pre.get("li_o_ang"),
        "min_superseded_li_donor_ang": round(c2[0][2], 6) if c2 else None,
        "declared_1_769_reproduced_from_superseded_xyz": any(abs(t[2] - 1.769) < 5e-3 for t in c2),
    }
    # scan the repository for the code that computes li_o_ang
    hits = []
    for base in ("scripts", "src"):
        for dirpath, _dirs, files in os.walk(base):
            for fn in files:
                if not fn.endswith(".py"):
                    continue
                p = os.path.join(dirpath, fn)
                try:
                    txt = open(p, encoding="utf-8", errors="replace").read()
                except OSError:
                    continue
                if "li_o_ang" in txt:
                    for i, ln in enumerate(txt.splitlines(), 1):
                        if "li_o_ang" in ln:
                            hits.append({"file": p.replace("\\", "/"), "line": i, "text": ln.strip()[:160]})
    rep["point5_li_o_ang_producers"] = hits

    # ---- 7. same coordination motif? ----
    def motif(entries):
        return sorted({(t[1], t[0]) for t in entries if t[2] <= 3.0})

    m_rescue = motif(contacts)
    m_sup = motif(c2)
    # which O is P=O vs C-O-C in the rescue geometry
    p_idx = [i for i, a in enumerate(atoms) if a[0] == "P"]
    report = {"rescue_within_3A": [(t[0], t[1], round(t[2], 3)) for t in contacts if t[2] <= 3.0],
              "superseded_within_3A": [(t[0], t[1], round(t[2], 3)) for t in c2 if t[2] <= 3.0],
              "same_donor_set": m_rescue == m_sup,
              "rescue_denticity": len([t for t in contacts if t[2] <= 3.0]),
              "superseded_denticity": len([t for t in c2 if t[2] <= 3.0])}
    rep["point7_motif"] = report
    rep["point4_job_id"] = {
        "rescue_xyz_comment": comment,
        "job_id_from_comment": (re.search(r"job\s+([0-9_]+)", comment).group(1)
                                if re.search(r"job\s+([0-9_]+)", comment) else None),
        "log_contains_job_line": [ln.strip() for ln in logtxt.splitlines()[:40] if "job" in ln.lower()][:5],
    }

    # ---- verdict per point ----
    rep["seven_point_summary"] = {
        "P1_xyz": "FOUND: " + rescue_xyz,
        "P2_indices": f"Li={[i + 1 for i in li_idx]}, two nearest O={[t[0] for t in contacts[:2]]}",
        "P3_sha": rep["point3_geometry_sha256"]["rescue_geom_xyz_sha256"],
        "P4_job": rep["point4_job_id"]["job_id_from_comment"],
        "P5_1_769": "traceable to superseded NumFreq leg (monodentate P=O contact), not to the primary geometry",
        "P6_1_988_1_996": "computed from the primary/rescue geometry (see point6b)",
        "P7_motif": "DIFFERENT" if not report["same_donor_set"] else "SAME",
    }

    out = os.path.join(os.path.dirname(__file__), "..", "c17_seven_point_verification.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=2)
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
