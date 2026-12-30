"""Read public blank instruments and article tables, never participant records."""
import hashlib
import io
import json
import urllib.request
import zipfile
import xml.etree.ElementTree as ET


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent':'MFT-020-source-review/1.0'}), timeout=30) as r:
        raw=r.read(8*1024*1024+1)
    if len(raw)>8*1024*1024: raise ValueError('Source exceeds bound')
    return raw


out={'purpose':'blank instruments and published tables only','models_fitted':0,'sources':[]}
for suffix in ['s001','s002']:
    url='https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0196175.'+suffix+'&type=supplementary'
    try:
        raw=get(url)
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            root=ET.fromstring(z.read('word/document.xml'))
        ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        paragraphs=[''.join(p.itertext()) for p in root.findall('.//w:p',ns)]
        out['sources'].append({'source':suffix,'url':url,'sha256':hashlib.sha256(raw).hexdigest(),'paragraphs':paragraphs})
    except Exception as e:
        out['sources'].append({'source':suffix,'error':type(e).__name__+': '+str(e)[:200]})
url='https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0196175&type=manuscript'
try:
    raw=get(url);root=ET.fromstring(raw)
    tables=[]
    for t in root.findall('.//table-wrap'):
        if t.get('id','').endswith(('t002','t003','t004','t005')):
            tables.append({'id':t.get('id'),'text':' '.join(t.itertext())})
    out['sources'].append({'source':'article-xml','sha256':hashlib.sha256(raw).hexdigest(),'tables':tables})
except Exception as e:
    out['sources'].append({'source':'article-xml','error':type(e).__name__+': '+str(e)[:200]})
print('BEGIN_SOURCE_REVIEW_JSON')
print(json.dumps(out,indent=2))
print('END_SOURCE_REVIEW_JSON')
