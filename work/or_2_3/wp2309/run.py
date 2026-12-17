import subprocess
from pathlib import Path
ORCA=Path(r'E:/ORCA软件/ORCA/orca_6_1_1/orca.exe')
for d in sorted(Path('.').iterdir()):
    if not d.is_dir(): continue
    out=d/'job.out'
    if out.exists() and 'ORCA TERMINATED NORMALLY' in out.read_text(errors='ignore'):
        print(d.name,'cached'); continue
    with out.open('w') as fh:
        r=subprocess.run([str(ORCA),'job.inp'],cwd=str(d.resolve()),stdout=fh,stderr=subprocess.DEVNULL)
    ok='ORCA TERMINATED NORMALLY' in out.read_text(errors='ignore')
    print(d.name,r.returncode,'ok' if ok else 'FAIL',flush=True)
