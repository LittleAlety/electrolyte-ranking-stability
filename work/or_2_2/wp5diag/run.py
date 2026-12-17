import subprocess, sys, json
from pathlib import Path
ORCA = r"E:/ORCA软件/ORCA/orca_6_1_1/orca.exe"
BASE = Path(r"E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/wp5diag")
# use existing ORCA 28-paired geometries where available; fallback to our neutral.xyz
# choose 3 molecules with existing w24_2 ORCA data: DMC, AN, DME
GEOM = {
 "DMC": Path(r"E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/batch1/DMC/neutral.xyz"),
 "AN": Path(r"E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/batch1/AN/neutral.xyz"),
 "DME": Path(r"E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/batch1/DME/neutral.xyz"),
}
def read_xyz(p):
    lines=p.read_text().splitlines(); n=int(lines[0]); return lines[0]+"\n"+"\n".join(lines[1:1+n+1])+"\n"
for mol,geom in GEOM.items():
    text=read_xyz(geom)
    for state,chg,mult in (("neutral",0,1),("cation",1,2),("anion",-1,2)):
        d=BASE/f"{mol}_{state}"; d.mkdir(parents=True,exist_ok=True)
        (d/"geom.xyz").write_text(text)
        stab=" STAB" if state=="anion" else ""
        (d/"job.inp").write_text(f"! wB97X-D4 ma-def2-TZVPP TightSCF{stab}\n%maxcore 2000\n%pal nprocs 4 end\n* xyzfile {chg} {mult} geom.xyz\n")
        with (d/"job.out").open("w") as fh:
            subprocess.run([ORCA,"job.inp"],cwd=d,stdout=fh,stderr=subprocess.DEVNULL)
        print(mol,state,"done",flush=True)
