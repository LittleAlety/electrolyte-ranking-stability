import subprocess
from pathlib import Path
ORCA=Path(r'E:/ORCA软件/ORCA/orca_6_1_1/orca.exe')
BASE=Path(r'E:/Claude Code/电解液溶剂-HB/电解液溶剂HB-Code/work/or_2_2/wp5diag')
for mol in ("DMC","AN","DME"):
    for state,chg,mult in (("neutral",0,1),("cation",1,2),("anion",-1,2)):
        d=BASE/f"{mol}_{state}"
        # remove stale scratch that may confuse parallel start
        for f in ("job.gbw","job.tmp"):
            p=d/f
            if p.exists(): p.unlink()
        with (d/"job.out").open("w") as fh:
            r=subprocess.run([str(ORCA),"job.inp"],cwd=str(d),stdout=fh,stderr=subprocess.DEVNULL)
        ok="ORCA TERMINATED NORMALLY" in (d/"job.out").read_text(errors="ignore")
        print(mol,state,r.returncode,"ok" if ok else "FAIL",flush=True)
