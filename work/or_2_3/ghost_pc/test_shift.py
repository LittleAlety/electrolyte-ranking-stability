import subprocess,re
from pathlib import Path
ORCA=Path(r'E:/ORCA软件/ORCA/orca_6_1_1/orca.exe')
base='0.0989622079 -0.0710267999 -3.1623990453'
xyz=Path('ghostLi.xyz').read_text()
# direction outward from molecule: Li is at z=-3.16; move charge along -z by delta
for delta in (0.3, 1.0):
    x,y,z=map(float,base.split())
    pc=f"1\n1.0 {x:.10f} {y:.10f} {z:.10f}\n"
    (Path('pc.pc')).write_text(pc)
    # need shift pc coordinates too
    z2=z-delta
    (Path('pc.pc')).write_text(f"1\n1.0 {x:.10f} {y:.10f} {z2:.10f}\n")
    with open('job.out','w') as fh:
        r=subprocess.run([str(ORCA),'job.inp'],stdout=fh,stderr=subprocess.DEVNULL)
    t=Path('job.out').read_text(errors='ignore')
    ok='ORCA TERMINATED NORMALLY' in t
    cav=re.findall(r'Cavity Volume\s+\.\.\.\s+(\S+)',t)
    E=re.findall(r'FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)',t)
    print('delta',delta,'rc',r.returncode,'ok',ok,'cav',cav,'E',E[-1:] if E else None)
