#!/usr/bin/env python3
"""Prepare geometries for OPEN RESEARCH 2.2 WP2 first batch."""
from __future__ import annotations
import json
import subprocess
from pathlib import Path

import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

ROOT = Path(r"E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/batch1")
XTB = Path(r"E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/.toolchain/xtb/xtb-6.7.1/bin/xtb.exe")

MOLS = {
    "DMC": {"smiles": "COC(=O)OC", "donor": 3},   # carbonyl O index in heavy SMILES order
    "DME": {"smiles": "COCCOC", "donor": 1},      # ether O
    "AN": {"smiles": "CC#N", "donor": 2},         # nitrile N
    "DMF": {"smiles": "CN(C)C=O", "donor": 4},    # carbonyl O
    "TMP": {"smiles": "COP(=O)(OC)OC", "donor": 3},  # P=O O
    "HEX": {"smiles": "CCCCCC", "donor": None},   # no donor control
}


def write_xyz(path: Path, symbols, coords, comment=""):
    lines = [str(len(symbols)), comment]
    for s, (x, y, z) in zip(symbols, coords):
        lines.append(f"{s:2s} {x: .10f} {y: .10f} {z: .10f}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_xyz(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    n = int(lines[0])
    symbols = []
    coords = []
    for line in lines[2:2 + n]:
        p = line.split()
        symbols.append(p[0])
        coords.append([float(p[1]), float(p[2]), float(p[3])])
    return symbols, np.array(coords)


def run_xtb_opt(workdir: Path, xyz_name: str, charge: int):
    subprocess.run([str(XTB), xyz_name, "--opt", "--chrg", str(charge), "--uhf", "0"],
                   cwd=workdir, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def main():
    info = {}
    for name, spec in MOLS.items():
        d = ROOT / name
        d.mkdir(parents=True, exist_ok=True)
        mol = Chem.AddHs(Chem.MolFromSmiles(spec["smiles"]))
        AllChem.EmbedMolecule(mol, randomSeed=42)
        AllChem.MMFFOptimizeMolecule(mol)
        xyz = Chem.MolToXYZBlock(mol)
        (d / "input.xyz").write_text(xyz, encoding="utf-8")
        run_xtb_opt(d, "input.xyz", 0)
        opt = d / "xtbopt.xyz"
        if not opt.exists():
            raise SystemExit(f"xtb opt failed for {name}")
        symbols, coords = read_xyz(opt)
        # heavy atom count (non-H)
        heavy_idx = [i for i, s in enumerate(symbols) if s != "H"]
        donor = spec["donor"]
        if donor is not None:
            di = heavy_idx[donor]
            # bonded heavy neighbors from geometry distances < 1.9 A
            nbrs = [j for j in heavy_idx if j != di and np.linalg.norm(coords[j] - coords[di]) < 1.9]
            if len(nbrs) >= 1:
                # direction from mean neighbor to donor
                mid = np.mean([coords[j] for j in nbrs], axis=0)
                vec = coords[di] - mid
            else:
                vec = coords[di] - coords.mean(axis=0)
            vec = vec / np.linalg.norm(vec)
            pos = coords[di] + 1.9 * vec
        else:
            # no donor: place 2.5 A from middle C outward from centroid
            di = heavy_idx[len(heavy_idx) // 2]
            vec = coords[di] - coords[heavy_idx].mean(axis=0)
            vec = vec / np.linalg.norm(vec)
            pos = coords[di] + 2.5 * vec
        # write neutral and Li/Na frozen geometries
        write_xyz(d / "neutral.xyz", symbols, coords, f"{name} neutral xtbopt")
        for metal in ("Li", "Na"):
            write_xyz(d / f"{metal}_frozen.xyz", symbols + [metal],
                      np.vstack([coords, pos]), f"{name} + {metal} frozen")
        (d / "li_pos.json").write_text(json.dumps({"donor_index": donor, "pos": pos.tolist()}), encoding="utf-8")
        # point charge file (1 charge +1)
        (d / "pc.pc").write_text("1\n1.0 %.10f %.10f %.10f\n" % tuple(pos), encoding="utf-8")
        # relaxed Li+ via xtb opt (charge +1)
        write_xyz(d / "li_input.xyz", symbols + ["Li"], np.vstack([coords, pos]), f"{name} + Li relaxed input")
        run_xtb_opt(d, "li_input.xyz", 1)
        if (d / "xtbopt.xyz").exists():
            # copy different name
            (d / "Li_relaxed.xyz").write_text((d / "xtbopt.xyz").read_text(encoding="utf-8"), encoding="utf-8")
        info[name] = {"symbols": symbols, "donor": donor, "pos": pos.tolist()}
    print(json.dumps(info, indent=2))


if __name__ == "__main__":
    main()
