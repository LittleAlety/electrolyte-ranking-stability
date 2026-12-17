import re, json
from pathlib import Path
out={}
for m in ['DMC','AN','DME']:
    E={}
    for s in ['neutral','cation','anion']:
        t=Path(f'{m}_{s}/job.out').read_text(errors='ignore')
        es=re.findall(r'FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)',t); E[s]=float(es[-1])
    ip=(E['cation']-E['neutral'])*27.211386; ea=(E['neutral']-E['anion'])*27.211386
    out[m]={'IP_ev':ip,'EA_ev':ea,'EA_sign':'positive' if ea>0 else 'negative'}
print(json.dumps(out,indent=2))
