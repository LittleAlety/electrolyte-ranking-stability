import subprocess, re, numpy as np
from pathlib import Path
ORCA=Path(r'E:/ORCA软件/ORCA/orca_6_1_1/orca.exe')
BASE=Path('ghost_pc'); BASE.mkdir(exist_ok=True)
# load Li_frozen geometry and Li position
lines=Path('../or_2_2/batch1/DMC/Li_frozen.xyz').read_text().splitlines()
n=int(lines[0]); syms=[]; coords=[]
for l in lines[2:2+n]:
    p=l.split(); syms.append(p[0]); coords.append([float(x) for x in p[1:4]])
li=np.array(coords[-1]); med=np.array(coords[:-1])
cen=med.mean(axis=0); v=li-cen; v=v/np.linalg.norm(v)
# write neutral-only xyz + ghost Li at li
def write_ghost(path, gpos):
    body=[f"{s:2s} {c[0]: .10f} {c[1]: .10f} {c[2]: .10f}" for s,c in zip(syms[:-1], coords[:-1])]
    path.write_text(f"{len(coords)}\nDMC ghost Li test\n"+"\n".join(body)+f"\nLi : {gpos[0]: .10f} {gpos[1]: .10f} {gpos[2]: .10f}\n")
# conditions: ghost only; ghost + pc offset 0.05,0.15,0.3; pc only (no ghost)
conds={
 'ghost_only': (True, 0.0),
 'ghost_pc_0.05': (True, 0.05),
 'ghost_pc_0.15': (True, 0.15),
}
for name,(has_ghost,off) in conds.items():
    d=BASE/name; d.mkdir(exist_ok=True)
    if has_ghost:
        write_ghost(d/'ghostLi.xyz', li)
    else:
        # neutral only
        body=[f"{s:2s} {c[0]: .10f} {c[1]: .10f} {c[2]: .10f}" for s,c in zip(syms[:-1], coords[:-1])]
        (d/'ghostLi.xyz').write_text(f"{len(coords)-1}\nDMC\n"+"\n".join(body)+"\n")
    inp="! r2SCAN-3c TightSCF SMD(water)\n%maxcore 2000\n%pal nprocs 4 end\n"
    if off>0:
        p=li+off*v
        (d/'pc.pc').write_text(f"1\n1.0 {p[0]: .10f} {p[1]: .10f} {p[2]: .10f}\n")
        inp+= '%pointcharges "pc.pc"\n'
    inp+="* xyzfile 0 1 ghostLi.xyz\n"
    (d/'job.inp').write_text(inp)
    with (d/'job.out').open('w') as fh:
        r=subprocess.run([str(ORCA),'job.inp'],cwd=str(d),stdout=fh,stderr=subprocess.DEVNULL)
    t=(d/'job.out').read_text(errors='ignore')
    ok='ORCA TERMINATED NORMALLY' in t
    cav=re.findall(r'Cavity Volume\s+\.\.\.\s+(\S+)',t)
    surf=re.findall(r'Cavity Surface-area\s+\.\.\.\s+(\S+)',t)
    E=re.findall(r'FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)',t)
    print(name,'rc',r.returncode,'ok',ok,'cav',cav,'surf',surf,'E',E[-1:] if E else None)
