"""IV-A bounded row-structure checks, no fitting, no identifiers in output.
Uses only provider-listed files and archived hashes. Source scripts never executed.
"""
import io, json, re, hashlib, os, platform
from pathlib import Path
import pandas as pd
from acquire_public import read_public, digest

HERE = Path(__file__).resolve().parent
archive = json.loads((HERE / "results/iv-acquisition.json").read_text())
RANKS = {1,2,5,10,20,50,100}
ITEMS = [f"indcol_{i}" for i in range(1,15)]
SCALES = ["collectivism","individualism","hc_scale","vc_scale","hi_scale","vi_scale","c_scale","i_scale"]
def check_host(host):
    if not (host == "mendeley.com" or host.endswith(".mendeley.com") or host.endswith(".amazonaws.com")):
        raise ValueError("Unexpected final host")
def get(url):
    b,h = read_public(url)
    check_host(h)
    return b
def read_stata(raw):
    with pd.io.stata.StataReader(io.BytesIO(raw), convert_categoricals=False) as reader:
        return reader.read()
def levels(series):
    return sorted(float(x) for x in series.dropna().unique())
def check_tasks(frame, rank, switch):
    groups=frame.groupby("id",dropna=False)
    n=groups.size()
    return {
        "rows":len(frame), "participants":int(len(n)),
        "missing_id":int(frame.id.isna().sum()),
        "duplicate_id_rank_rows":int(frame.duplicated(["id",rank],keep=False).sum()),
        "participants_not_seven_tasks":int((n!=7).sum()),
        "participants_not_exact_rank_set":int(sum(set(g[rank].dropna())!=RANKS for _,g in groups)),
        "rank_levels":levels(frame[rank]),
        "crossover_levels":levels(frame.sd_crossover),
        "crossover_missing":int(frame.sd_crossover.isna().sum()),
        "switch_levels":levels(frame[switch]),
        "switch_missing":int(frame[switch].isna().sum()),
        "task_switch_counts":{str(float(k)):int(v) for k,v in frame[switch].value_counts().items()},
        "participants_with_missing_crossover":int(groups.sd_crossover.apply(lambda s:s.isna().any()).sum()),
        "participants_with_missing_switch":int(groups[switch].apply(lambda s:s.isna().any()).sum()),
    }
def script_audit(raw, allowed):
    # Only emit arithmetic/item references from simple generation or replacement statements.
    # No arbitrary comments, strings, literals referring to IDs, or data rows.
    text=raw.decode("utf-8",errors="replace")
    names=set(ITEMS+SCALES+["h_collectivism","v_collectivism","h_individualism","v_individualism","h_collectivism_short","v_collectivism_short"])
    matches=[]
    for n,line in enumerate(text.splitlines(),1):
        m=re.fullmatch(r"\s*(?:(?:qui(?:etly)?|cap(?:ture)?|noisily)\s+)*(gen(?:erate)?|replace|egen)\s+(?:(?:float|double|byte|int)\s+)?([A-Za-z_][A-Za-z_0-9]*)\s*=\s*([A-Za-z_0-9.()+*/ ,\-]+)\s*",line)
        if not m or m[2] not in names: continue
        tokens=set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*",m[3]))
        if tokens <= names|{"rowmean","rowtotal","mean","sum"}:
            matches.append({"line":n,"target":m[2],"expression":m[3].strip()})
    return {"lines":len(text.splitlines()),"simple_scale_formula_candidates":matches,
            "note":"Partial lexical extraction; absent formula not proof of absent scoring."}
def metadata_audit(raw, wanted):
    # Only Stata value-label dictionaries for selected questionnaire/task codes.
    with pd.io.stata.StataReader(io.BytesIO(raw), convert_categoricals=False) as reader:
        frame=reader.read()
        keys=dict(zip(reader._varlist, reader._lbllist))
        labels=reader.value_labels()
    out={}
    for col in wanted:
        if col not in frame.columns: continue
        label=keys.get(col)
        vals=labels.get(label,{})
        out[col]={"label_name":label,"labels":{str(k):str(v) for k,v in vals.items()},
                  "missing":int(frame[col].isna().sum())}
    return out

def main():
    out={"purpose":"IV-A structural audit only","models_fitted":0,"raw_rows_published":0,
         "source_commit":os.getenv("SNAPSHOT","local"),"python":platform.python_version(),"pandas":pd.__version__,
         "datasets":[]}
    for i,rec in enumerate(archive):
        d,v=rec["dataset"],rec["version_requested"]
        base=f"https://data.mendeley.com/public-api/datasets/{d}"
        metadata=json.loads(get(f"{base}?version={v}"))
        version=metadata.get("version")
        if isinstance(version,dict): version=version.get("version")
        if int(version)!=v or str(metadata.get("id"))!=d: raise ValueError("Version mismatch")
        lic=json.dumps(metadata.get("data_licence") or metadata.get("licence") or metadata.get("license")).lower()
        if not ("creativecommons.org/licenses/by/4.0" in lic or "cc by 4.0" in lic): raise ValueError("License mismatch")
        entries=metadata.get("files") or json.loads(get(f"{base}/files?folder_id=root&version={v}"))
        byname={e.get("filename") or e.get("name"):e for e in entries}
        frames={}; scripts=[]; hashes={}; dictionaries={}
        for expected in rec["files"]:
            name=expected["name"]
            e=byname[name]; url=(e.get("content_details") or {}).get("download_url") or e.get("download_url")
            raw=get(url); h=digest(raw)
            if h!=expected["sha256"]: raise ValueError("Archived source hash mismatch")
            hashes[name]=h
            if name.endswith(".dta"):
                frames[name]=read_stata(raw)
                dictionaries[name]=metadata_audit(raw, ["time","sdt_distance","SD_distance","sd_order","order","sd_crossover","switch","sd_switch","sd_inconsistent","sd_relatedness","sd_relation","sd_comm","sd_distance","sd_physical_distance","sd_psych","sd_duration","sd_know","ses_ses","sd_financial_status","Finsituation"]+ITEMS+SCALES)
            elif name.endswith(".do"): scripts.append(script_audit(raw,None))
            del raw
        task=next(x for x in frames.values() if len(x)>1000)
        rank="SD_distance" if i else "sdt_distance"
        result={"doi":rec["doi"],"hashes":hashes,"tasks":check_tasks(task,rank,"sd_switch" if i else "switch"),"scripts":scripts,"value_label_dictionaries":dictionaries}
        if i==0:
            result["within_file_id_mapping_nonbijective"]=int((task.groupby("id").ID.nunique()!=1).sum()+(task.groupby("ID").id.nunique()!=1).sum())
        else:
            sub=next(x for x in frames.values() if len(x)<1000)
            result["within_study_join"]={"subject_rows":len(sub),"subject_duplicate_id_rows":int(sub.id.duplicated(keep=False).sum()),"subject_missing_ids":int(sub.id.isna().sum()),"task_ids_without_subject":len(set(task.id)-set(sub.id)),"subject_ids_without_task":len(set(sub.id)-set(task.id))}
            if not sub.id.duplicated().any() and not sub.id.isna().any():
                joined=task[["id"]+ITEMS+SCALES].merge(sub[["id"]+ITEMS+SCALES],on="id",suffixes=("_t","_s"),validate="many_to_one")
                result["within_study_join"]["compared_rows"]=len(joined)
                result["within_study_join"]["value_mismatch_rows"]={c:int((~(joined[c+"_t"].eq(joined[c+"_s"]) | (joined[c+"_t"].isna() & joined[c+"_s"].isna()))).sum()) for c in ITEMS+SCALES}
            result["items"]={"missing":{c:int(sub[c].isna().sum()) for c in ITEMS+SCALES},"complete_14":int(sub[ITEMS].notna().all(axis=1).sum()),"item_code_support":{c:levels(sub[c]) for c in ITEMS}}
        out["datasets"].append(result)
    print("IV_A_LABELS "+json.dumps(out,allow_nan=False))
if __name__=="__main__":
    main()
