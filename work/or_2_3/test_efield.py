import subprocess, re
from pathlib import Path
ORCA=Path(r'E:/ORCA软件/ORCA/orca_6_1_1/orca.exe')
base=Path('work/or_2_2/batch1/DMC/neutral.xyz').read_text()
d=Path('work/or_2_3/efield'); d.mkdir(parents=True,exist_ok=True)
(d/'geom.xyz').write_text(base)
for tag,inp_extra in [('base',''),('f+', '%efield 0.01, 0, 0 end\n'),('f-', '%efield -0.01, 0, 0 end\n')]:
    (d/f'{tag}.inp').write_text(f"! r2SCAN-3c TightSCF\n%maxcore 2000\n%pal nprocs 4 end\n{inp_extra}* xyzfile 0 1 geom.xyz\n")
    with open(d/f'{tag}.out','w') as fh:
        r=subprocess.run([str(ORCA), f'{tag}.inp'], cwd=str(d), stdout=fh, stderr=subprocess.DEVNULL)
    t=(d/f'{tag}.out').read_text(errors='ignore')
    E=re.findall(r'FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)',t)
    print(tag, r.returncode, 'ok' if 'ORCA TERMINATED NORMALLY' in t else 'FAIL', E[-1:] if E else None)
