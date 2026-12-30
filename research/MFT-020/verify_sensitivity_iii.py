import json
from pathlib import Path
j=json.loads((Path(__file__).parent/'results/sensitivity-iii.json').read_text())
assert len(j['settings'])==10
d=[]
for row in j['settings']:
    assert not row['errors']
    for k in ['H','L']:
        assert len(row['diagnostics'][k])==5
        assert all(not f['boundary_indices'] for f in row['diagnostics'][k])
    delta=row['scores']['L']-row['scores']['H']
    assert abs(delta-row['difference'])<1e-12
    d.append(delta)
assert abs(d[0]-.011278888004834476)<1e-6
assert min(d)>.01
print('100 fits; range',min(d),max(d))
