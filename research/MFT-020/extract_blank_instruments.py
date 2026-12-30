"""Extract public blank questionnaire images, never participant data."""
from pathlib import Path
import hashlib, io, json, urllib.request, zipfile
out=Path('blank-instruments');out.mkdir(exist_ok=True)
manifest=[]
for suffix in ['s001','s002']:
    url='https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0196175.'+suffix+'&type=supplementary'
    with urllib.request.urlopen(url,timeout=30) as r:raw=r.read(8*1024*1024+1)
    if len(raw)>8*1024*1024:raise ValueError('Source exceeds bound')
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        for name in z.namelist():
            if name.startswith('word/media/'):
                b=z.read(name);target=out/(suffix+'-'+Path(name).name);target.write_bytes(b)
                manifest.append({'source':suffix,'file':target.name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(out/'manifest.json').write_text(json.dumps(manifest,indent=2))
print(json.dumps(manifest,indent=2))
