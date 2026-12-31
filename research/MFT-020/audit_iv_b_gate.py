"""Bounded IV-B gate audit; no fitting or participant output."""
import io,json,os,re
import pandas as pd
from audit_iv_a_labels import archive,get,read_stata,metadata_audit
from acquire_public import digest
out={"snapshot":os.getenv("SNAPSHOT"),"models_fitted":0,"datasets":[]}
for i,rec in enumerate(archive):
    base=f"https://data.mendeley.com/public-api/datasets/{rec['dataset']}"
    v=rec["version_requested"]
    m=None
    for url in [f"{base}?version={v}",f"https://api.data.mendeley.com/datasets/{rec['dataset']}?version={v}"]:
        try:
            candidate=json.loads(get(url))
            ver=candidate.get("version")
            if isinstance(ver,dict): ver=ver.get("version")
            if int(ver)==v and candidate.get("id")==rec["dataset"]:
                m=candidate; break
        except (ValueError,TypeError,KeyError,OSError):
            continue
    if m is None: raise ValueError("No verified version metadata")
    assert "creativecommons.org/licenses/by/4.0" in json.dumps(m.get("data_licence") or m.get("licence") or m.get("license")).lower()
    entries=m.get("files") or json.loads(get(f"{base}/files?folder_id=root&version={v}"))
    byname={e.get("filename") or e.get("name"):e for e in entries}
    result={"doi":rec["doi"],"hashes":{},"script_command_evidence":[]}
    for expected in rec["files"]:
        name=expected["name"]; e=byname[name]
        raw=get((e.get("content_details") or {}).get("download_url") or e.get("download_url"))
        assert digest(raw)==expected["sha256"]
        result["hashes"][name]=digest(raw)
        if name.endswith(".do"):
            # Emit only line numbers, command verbs and relevant variable names, never arbitrary source strings.
            for n,line in enumerate(raw.decode("utf-8-sig",errors="replace").splitlines(),1):
                tokens=set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*",line.lower()))
                hits=tokens & {"sd_crossover","sd_switch","switch","sd_inconsistent","staff_student","sdt_distance","sd_distance"}
                if hits:
                    result["script_command_evidence"].append({"line":n,"variables":sorted(hits),"verbs":sorted(tokens & {"gen","generate","replace","recode","drop","keep","reg","regress","if","tab","tabulate","label","rename","mixed","xtreg"})})
        elif name.endswith(".dta"):
            f=read_stata(raw)
            if len(f)>1000:
                staff="Staff_Student" if i else "staff_student"
                sw="sd_switch" if i else "switch"
                result["staff_dictionary"]=metadata_audit(raw,[staff])
                result["staff_support"]=sorted(float(x) for x in f[staff].dropna().unique())
                result["staff_missing"]=int(f[staff].isna().sum())
                c=f.sd_crossover.isna(); s=f[sw].isna()
                result["joint_missing"]={"both":int((c&s).sum()),"crossover_only":int((c&~s).sum()),"switch_only":int((~c&s).sum())}
                eligible=f[sw].eq(0)&~c&f[staff].notna()
                result["candidate_tasks"]=int(eligible.sum())
                result["candidate_participants"]=int(f.loc[eligible,"id"].nunique())
                result["complete_seven_participants"]=int((f.loc[eligible].groupby("id").size()==7).sum())
                if i:
                    z=f.sd_inconsistent
                    result["inconsistent_support"]=sorted(float(x) for x in z.dropna().unique())
                    result["inconsistent_missing"]=int(z.isna().sum())
                    result["switch_inconsistent_disagree_nonmissing"]=int((z.notna()&f[sw].notna()&z.ne(f[sw])).sum())
        del raw
    out["datasets"].append(result)
print("IV_B_GATE "+json.dumps(out,allow_nan=False))
