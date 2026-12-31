import json
from pathlib import Path
j=json.loads((Path(__file__).parent/'results/hierarchical-iii.json').read_text())
scores={}
for k,rows in j['models'].items():
    assert len(rows)==5 and sum(r['participants'] for r in rows)==107
    assert all(r['quadrature_pass'] and not r['failed_starts'] and not r['boundary_indices'] for r in rows)
    assert all(abs(r['train'][0]-r['train'][1])<1e-4 and abs(r['test_marginal'][0]-r['test_marginal'][1])<1e-4 for r in rows)
    scores[k]=sum(r['participants']*r['test_marginal'][0] for r in rows)/107
assert 0<scores['L']-scores['H']<.01
print(scores,scores['L']-scores['H'])
