import json
from acquire_public import audit
out=[audit(k,v) for k,v in [('hyshck7g5d',2),('p43r5wfd9t',1)]]
print('IV_ACQUISITION '+json.dumps(out,ensure_ascii=True,allow_nan=False))
