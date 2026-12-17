from pathlib import Path
base=Path('.')
for d in sorted(base.glob('*_*')):
    out=d/'job.out'
    print(d.name, 'exists', out.exists(), 'ok', 'ORCA TERMINATED NORMALLY' in out.read_text(errors='ignore') if out.exists() else False)
