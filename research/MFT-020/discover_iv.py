import json
from acquire_public import read_public,digest
out=[]
for key,v in [('hyshck7g5d',2),('p43r5wfd9t',1),('mmtmsmv4wy',3)]:
    row={'dataset':key,'version':v}
    base='https://data.mendeley.com/public-api/datasets/'+key
    try:
        raw,_=read_public(base+'?version='+str(v));m=json.loads(raw)
        assert m['version']==v
        row.update(metadata_sha256=digest(raw),title=m.get('name') or m.get('title'),licence=m.get('data_licence'),description=m.get('description'))
        raw,_=read_public(base+'/files?folder_id=root&version='+str(v));files=json.loads(raw)
        row.update(listing_sha256=digest(raw),files=[{'name':f.get('filename'),'type':f.get('type')} for f in files],status='metadata_only')
    except Exception as exc:
        row.update(status='blocked',error_type=type(exc).__name__)
    out.append(row)
print('IV_METADATA '+json.dumps(out,ensure_ascii=True))
