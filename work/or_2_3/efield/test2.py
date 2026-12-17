import subprocess, re
from pathlib import Path
ORCA=Path(r'E:/ORCA软件/ORCA/orca_6_1_1/orca.exe')
d=Path('.')
variants={
 'elprop': "%elprop\n  EField 0.01, 0, 0\nend\n",
 'efield2': "%scf\n  EField 0.01, 0, 0\nend\n",
}
for tag,extra in variants.items():
    (d/f'{tag}.inp').write_text(f"! r2SCAN-3c TightSCF\n%maxcore 2000\n%pal nprocs 4 end\n{extra}* xyzfile 0 1 geom.xyz\n")
    with open(d/f'{tag}.out','w') as fh:
        r=subprocess.run([str(ORCA), f'{tag}.inp'], cwd=str(d), stdout=fh, stderr=subprocess.DEVNULL)
    t=(d/f'{tag}.out').read_text(errors='ignore')
    E=re.findall(r'FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)',t)
    print(tag,r.returncode,'ok' if 'ORCA TERMINATED NORMALLY' in t else 'FAIL', E[-1:] if E else None, 'err' if 'ERROR' in t else '')
