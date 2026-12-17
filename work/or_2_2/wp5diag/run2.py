import subprocess
from pathlib import Path
ORCA = r"E:/ORCA软件/ORCA/orca_6_1_1/orca.exe"
BASE = Path(r"E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/wp5diag")
GEOM = {m: Path(rf"E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/batch1/{m}/neutral.xyz") for m in ("DMC","AN","DME")}
def read_xyz(p):
    lines=p.read_text().splitlines(); n=int(lines[0]); return "\n".join(lines[:1+n+1])+"\n"
for mol,geom in GEOM.items():
    text=read_xyz(geom)
    for state,chg,mult in (("neutral",0,1),("cation",1,2),("anion",-1,2)):
        d=BASE/f"{mol}_{state}"; d.mkdir(parents=True,exist_ok=True)
        (d/"geom.xyz").write_text(text)
        stab=" STAB" if state=="anion" else ""
        (d/"job.inp").write_text(f"! wB97X-D4 ma-def2-TZVPP TightSCF{stab}\n%maxcore 2000\n%pal nprocs 4 end\n* xyzfile {chg} {mult} geom.xyz\n")
        out=d/"job.out"
        if out.exists() and "ORCA TERMINATED NORMALLY" in out.read_text(errors="ignore"):
            print(mol,state,"cached",flush=True); continue
        with out.open("w") as fh:
            subprocess.run([ORCA,str(d/"job.inp")],cwd=str(d),stdout=fh,stderr=subprocess.DEVNULL)
        print(mol,state,"done", "ok" if "ORCA TERMINATED NORMALLY" in out.read_text(errors="ignore") else "FAIL",flush=True)
