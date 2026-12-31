"""Candidate C within-study structural gate. No cross-study linkage or fitting."""
import json,os,io
import pandas as pd
from pathlib import Path
from audit_iv_a_labels import get,read_stata,metadata_audit,check_tasks
from acquire_public import digest
a=json.loads((Path(__file__).parent/"results/iv-b-c-acquisition.json").read_text())
base="https://data.mendeley.com/public-api/datasets/j9z7hhvxsy"
m=json.loads(get(base+"?version=1"))
assert m.get("version")==1 and m.get("id")=="j9z7hhvxsy"
assert "creativecommons.org/licenses/by/4.0" in json.dumps(m.get("data_licence") or m.get("licence") or m.get("license")).lower()
entries=m.get("files") or json.loads(get(base+"/files?folder_id=root&version=1"))
byname={e.get("filename") or e.get("name"):e for e in entries}
frames={}; hashes={}; labels={}
for expected in a["files"]:
    name=expected["name"]; e=byname[name]
    raw=get((e.get("content_details") or {}).get("download_url") or e.get("download_url"))
    assert digest(raw)==expected["sha256"]
    hashes[name]=digest(raw)
    if name.endswith(".dta"):
        frames[name]=read_stata(raw)
        labels[name]=metadata_audit(raw,["SD_distance","sd_switch","sd_inconsistent","order","no_switch","Switch"])
    del raw
t=next(f for f in frames.values() if len(f)==931)
s=next(f for f in frames.values() if len(f)==133)
assert s.id.is_unique and s.id.notna().all()
assert set(t.id)==set(s.id)
joined=t.merge(s[["id","order"]],on="id",validate="many_to_one")
c=t.sd_crossover.isna(); sw=t.sd_switch.isna()
eligible=t.sd_switch.eq(0)&~c
out={"snapshot":os.getenv("SNAPSHOT"),"hashes":hashes,"models_fitted":0,"raw_rows_published":0,"tasks":check_tasks(t,"SD_distance","sd_switch"),"labels":labels,"within_study_join_rows":len(joined),"order_missing":int(joined.order.isna().sum()),"joint_missing":{"both":int((c&sw).sum()),"crossover_only":int((c&~sw).sum()),"switch_only":int((~c&sw).sum())},"candidate_tasks":int(eligible.sum()),"candidate_participants":int(t.loc[eligible,"id"].nunique()),"complete_seven":int((t.loc[eligible].groupby("id").size()==7).sum()),"switch_inconsistent_disagree_nonmissing":int((t.sd_switch.notna()&t.sd_inconsistent.notna()&t.sd_switch.ne(t.sd_inconsistent)).sum())}
print("IV_C_GATE "+json.dumps(out,allow_nan=False))
