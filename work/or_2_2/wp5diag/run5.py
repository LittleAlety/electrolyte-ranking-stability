import subprocess
from pathlib import Path
ORCA=Path(r'E:/ORCA软件/ORCA/orca_6_1_1/orca.exe')
BASE=Path(r'E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/wp5diag')
for mol in ("DMC","AN","DME"):
    for state,chg,mult in (("neutral",0,1),("anion",-1,2)):
        d=BASE/f"{mol}_{state}_water"; d.mkdir(parents=True,exist_ok=True)
        (d/"geom.xyz").write_text((BASE/f"{mol}_neutral"/"geom.xyz").read_text())
        stab=" STAB" if state=="anion" else ""
        (d/"job.inp").write_text(f"! wB97X-D4 ma-def2-TZVPP TightSCF SMD(water){stab}\n%maxcore 2000\n%pal nprocs 4 end\n* xyzfile {chg} {mult} geom.xyz\n")
        with (d/"job.out").open("w") as fh:
            r=subprocess.run([str(ORCA),"job.inp"],cwd=str(d),stdout=fh,stderr=subprocess.DEVNULL)
        ok="ORCA TERMINATED NORMALLY" in (d/"job.out").read_text(errors="ignore")
        print(mol,state,r.returncode,"ok" if ok else "FAIL",flush=True)
