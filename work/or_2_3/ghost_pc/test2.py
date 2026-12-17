import subprocess,re
from pathlib import Path
ORCA=Path(r'E:/ORCA软件/ORCA/orca_6_1_1/orca.exe')
li=[0.0989622079,-0.0710267999,-3.1623990453]
# variant A: ghost Li at exact Li pos, point charge shifted outward 0.1 A along direction from molecule center to Li
# compute direction: Li - centroid heavy atoms? use vector from O donor... simpler: outward = Li normalized direction from molecule centroid
lines=Path('ghostLi.xyz').read_text().splitlines()
n=int(lines[0]); coords=[]
for l in lines[2:2+n]:
    p=l.split(); coords.append([float(x) for x in p[1:4]])
import numpy as np
c=np.array(coords[:-1]); cen=c.mean(axis=0); v=np.array(li)-cen; v=v/np.linalg.norm(v)
for tag, gshift, pcshift in (("A_ghost0_pc0.1",0.0,0.1),("B_ghost0.1_pc0",0.1,0.0),("C_ghost0_pc0.2",0.0,0.2)):
    g=np.array(li)+gshift*v; p=np.array(li)+pcshift*v
    xyz="\n".join(lines[1:1+n])+"\n"  # keep original comment line
    body="\n".join(lines[1:2+n])  # comment + atoms
    body=body.replace(lines[-1], f"Li : {g[0]:.10f} {g[1]:.10f} {g[2]:.10f}")
    Path('ghostLi.xyz').write_text(f"{n}\n{lines[1]}\n"+"\n".join(body.splitlines()[1:])+"\n")
    Path('pc.pc').write_text(f"1\n1.0 {p[0]:.10f} {p[1]:.10f} {p[2]:.10f}\n")
    with open('job.out','w') as fh:
        r=subprocess.run([str(ORCA),'job.inp'],stdout=fh,stderr=subprocess.DEVNULL)
    t=Path('job.out').read_text(errors='ignore')
    ok='ORCA TERMINATED NORMALLY' in t
    cav=re.findall(r'Cavity Volume\s+\.\.\.\s+(\S+)',t)
    surf=re.findall(r'Cavity Surface-area\s+\.\.\.\s+(\S+)',t)
    E=re.findall(r'FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)',t)
    homo=re.findall(r'^\s*\d+\s+2\.0000\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)',t,re.M)
    print(tag,'rc',r.returncode,'ok',ok,'cav',cav,'surf',surf,'E',E[-1:] if E else None,'homo',homo[-1:] if homo else None)
