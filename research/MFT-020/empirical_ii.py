"""Frozen bounded retrospective audit. No participant records are output.
Public provider bytes are verified and held only in process memory.
Use --self-test locally; --run requires the committed protocol beside this file.
"""
from __future__ import annotations
import argparse, hashlib, io, json, math, os, platform, warnings
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import pandas as pd
import scipy
from scipy.optimize import minimize
from scipy.special import expit, log_expit
from observation_model import participant_folds, interval_log_probability
from acquire_public import read_public, digest
from inspect_protocol import EXPECTED

RANKS=np.array([1,2,5,10,20,50,100])
KINDS=['flat','H','L','E','G','free','ordinal','monotone']
MODELS=[('R',k) for k in KINDS]+[('RP',k) for k in ['flat','H','L','ordinal','interaction']]
RIDGE=.01
BOOTSTRAPS=199

def basis(frame,kind,lane):
    n=len(frame); blocks=[np.ones((n,1)),(frame[['experiment','payment']].to_numpy()==2).astype(float)]
    negative=[]
    if lane=='RP':
        parts=[np.column_stack([(frame[c].to_numpy()==v).astype(float) for v in range(2,m+1)]) for c,m in [('sd_psych',10),('sd_know',6),('sd_comm',8)]]
        blocks.extend(parts)
        blocks.append(np.column_stack([(frame.sd_distance.to_numpy()==v).astype(float) for v in range(2,7)]))
        if kind=='interaction':
            for i,j in [(0,1),(0,2),(1,2)]:
                blocks.append((parts[i][:,:,None]*parts[j][:,None,:]).reshape(n,-1))
    if kind in ['ordinal','interaction']:
        blocks.append((frame.social_distance.to_numpy()[:,None]==RANKS[1:]).astype(float))
    elif kind=='monotone':
        start=sum(x.shape[1] for x in blocks);negative=list(range(start,start+6))
        blocks.append((frame.social_distance.to_numpy()[:,None]>=RANKS[1:]).astype(float))
    return np.column_stack(blocks),negative

def loglik(y,mu,ls):
    """Eleven intervals, units R100. Return logp and derivatives wrt mu,log(s)."""
    s=np.exp(ls); lo=(y-1)*.2;hi=y*.2
    a=(lo-mu)/s;b=(hi-mu)/s
    p=np.empty(len(y));dm=p.copy();ds=p.copy()
    left=y==0;right=y==10;mid=~(left|right)
    p[left]=log_expit(b[left]);dm[left]=-expit(-b[left])/s;ds[left]=-b[left]*expit(-b[left])
    p[right]=log_expit(-a[right]);dm[right]=expit(a[right])/s;ds[right]=a[right]*expit(a[right])
    w=.2/s
    p[mid]=log_expit(b[mid])+log_expit(-a[mid])+np.log(-np.expm1(-w))
    dm[mid]=(expit(a[mid])+expit(b[mid])-1)/s
    ds[mid]=-b[mid]*expit(-b[mid])+a[mid]*expit(a[mid])-w/np.expm1(w)
    return p,dm,ds

def mean_and_jac(t,X,d,kind):
    p=X.shape[1];mu=X@t[:p];J=np.zeros((len(d),len(t)));J[:,:p]=X
    if kind in ['H','L','E','G','free']:
        A,lr=t[p+1:p+3];z=np.log(d)-lr
        if kind in ['H','L','free']:
            n=np.exp(t[p+3]) if kind=='free' else (1 if kind=='H' else 2)
            f=expit(-n*z);fr=n*f*(1-f)
            if kind=='free':J[:,p+3]=-A*n*z*f*(1-f)
        else:
            n=1 if kind=='E' else 2;power=np.exp(np.clip(n*z,-700,700));v=np.log(2)*power
            f=np.exp(-v);fr=n*v*f
        mu+=A*f;J[:,p+1]=f;J[:,p+2]=A*fr
    return mu,J

def objective(t,X,d,y,w,kind):
    p=X.shape[1];mu,J=mean_and_jac(t,X,d,kind);lp,dm,ds=loglik(y,mu,t[p])
    grad=-(J.T@(w*dm));grad[p]=-w@ds
    grad[1:p]+=RIDGE*t[1:p]
    return float(-w@lp+RIDGE/2*np.sum(t[1:p]**2)),grad

def fit(X,d,y,w,kind,negative=()):
    p=X.shape[1];bounds=[(-5,5)]+[(-4,4)]*(p-1)+[(np.log(.02),np.log(4))]
    for i in negative:bounds[i]=(-4,0)
    t=np.zeros(p+1);t[0]=.8;t[p]=np.log(.5)
    starts=[t]
    if kind in ['H','L','E','G','free']:
        bounds.extend([(0,6),(np.log(.001),np.log(10))])
        starts=[np.r_[t,1.,np.log(r)] for r in [.05,.2,.8]]
        if kind=='free':
            bounds.append((np.log(.25),np.log(8)))
            starts=[np.r_[a,np.log(n)] for a,n in zip(starts,[1.,2.,4.])]
    runs=[]
    for start in starts:
        q=minimize(objective,start,args=(X,d,y,w,kind),jac=True,method='L-BFGS-B',bounds=bounds,
                   options={'maxiter':2500,'maxfun':10000,'ftol':1e-12,'gtol':1e-7,'maxls':40})
        pg=q.jac.copy()
        for j,(low,high) in enumerate(bounds):
            if q.x[j]<=low+1e-7 and pg[j]>0:pg[j]=0
            if q.x[j]>=high-1e-7 and pg[j]<0:pg[j]=0
        good=bool(q.success and np.isfinite(q.fun) and np.max(np.abs(pg))<1e-4)
        runs.append((q,good,float(np.max(np.abs(pg)))))
    good=[r for r in runs if r[1]]
    if not good:raise RuntimeError('No acceptable optimization start: '+str([(bool(q.success),g,float(q.fun)) for q,_,g in runs]))
    q,_,pg=min(good,key=lambda r:r[0].fun)
    info={'parameters':q.x.tolist(),'objective':float(q.fun),'projected_gradient':pg,
          'starts':len(runs),'failed_starts':sum(not r[1] for r in runs),
          'boundary_indices':[j for j,(a,b) in enumerate(bounds) if min(q.x[j]-a,b-q.x[j])<1e-5],
          'start_objectives':[float(r[0].fun) for r in runs]}
    return q.x,info

def probabilities(t,X,d,kind):
    mu,_=mean_and_jac(t,X,d,kind);p=np.column_stack([np.exp(loglik(np.full(len(d),y),mu,t[X.shape[1]])[0]) for y in range(11)])
    if not np.allclose(p.sum(1),1,atol=2e-12):raise AssertionError('Probability normalization failed')
    return p

def weights(ids,mult=None):
    unique,inv,cnt=np.unique(ids,return_inverse=True,return_counts=True)
    m=np.ones(len(unique)) if mult is None else np.array([mult[int(i)] for i in unique],float)
    w=m[inv]/cnt[inv]
    if not w.sum()>0:raise ValueError('Empty training resample')
    return w/w.sum()

def acquire():
    base='https://data.mendeley.com/public-api/datasets/k2pj67kvzf'
    meta=json.loads(read_public(base+'?version=2')[0])
    if meta['version']!=2 or 'creativecommons.org/licenses/by/4.0' not in meta['data_licence']['url']:raise ValueError('Provenance gate')
    entries=json.loads(read_public(base+'/files?folder_id=root&version=2')[0]);df=None;hashes={}
    for e in entries:
        ext=Path(e['filename']).suffix.lower()
        if ext not in EXPECTED:continue
        raw=read_public(e['content_details']['download_url'])[0]
        if digest(raw)!=EXPECTED[ext]:raise ValueError('Frozen bytes changed')
        hashes[ext]=digest(raw)
        if ext=='.dta':df=pd.read_stata(io.BytesIO(raw),convert_categoricals=False)
    if set(hashes)!=set(EXPECTED) or df is None or df.shape!=(791,55):raise ValueError('Schema gate')
    df=df.drop(columns=['id','pid'])
    return df,hashes

def source_regressions(df):
    import statsmodels.api as sm
    contrasts=['family_other','kin_other','partner_other','friend_other','family_friend','kin_friend','kin_partner','partner_friend','kin_close_other','kin_medium_other','kin_far_other','kin_close_medium','kin_close_far','kin_medium_far']
    controls=['experiment','payment','subject_switch','subject_zero','sd_age','sd_gender','socio_age','socio_gender','socio_poverty','socio_experiment']
    out=[]
    for k,c in enumerate(contrasts):
        cc=controls+(['cohesion_ratio','flexibility_ratio','communication_score','satisfaction_score'] if k>=11 else [])
        a=df.loc[df.sub_sample_1.eq(1),[c,'closeness','crossover_2','sid']+cc].dropna()
        vals=sorted(a[c].unique().tolist())
        if len(vals)!=2:raise ValueError('Nonbinary contrast')
        v=(a[c].to_numpy()==vals[1]).astype(float);z=a.closeness.to_numpy()
        X=np.column_stack([np.ones(len(a)),v,z,v*z,a[cc].to_numpy()]);y=a.crossover_2.to_numpy();ids=a.sid.to_numpy()
        res=sm.OLS(y,X).fit(cov_type='cluster',cov_kwds={'groups':ids,'use_correction':True},use_t=True)
        coef=np.linalg.lstsq(X,y,rcond=None)[0];bread=np.linalg.pinv(X.T@X)
        scores=np.array([X[ids==i].T@(y-X@coef)[ids==i] for i in np.unique(ids)])
        G=len(scores);N=len(y);rank=np.linalg.matrix_rank(X)
        cov=bread@(scores.T@scores)@bread*(G/(G-1))*((N-1)/(N-X.shape[1]))
        row={'contrast':c,'coding_low_high':vals,'tasks':N,'participants':G,'rank':int(rank),'columns':X.shape[1],
             'coef':res.params[:4].tolist(),'cluster_se':res.bse[:4].tolist(),'r2':float(res.rsquared),
             'lstsq_max_coefficient_difference':float(np.max(np.abs(coef-res.params))),
             'manual_covariance_max_difference':float(np.max(np.abs(cov-res.cov_params())))}
        if k<4:
            row['quantile_point_estimates']=[]
            for quantile in [.25,.5,.75]:
                with warnings.catch_warnings(record=True) as caught:
                    qr=sm.QuantReg(y,X).fit(q=quantile,max_iter=10000,p_tol=1e-8)
                row['quantile_point_estimates'].append({'q':quantile,'coef':qr.params[:4].tolist(),'iterations':int(qr.iterations),'warnings':[type(q.message).__name__ for q in caught]})
        published={
            'family_other':[44.231,7.434,22.862,9.426,534],
            'kin_other':[42.277,7.611,22.978,9.479,486],
            'partner_other':[45.557,18.652,27.434,35.929,216],
            'friend_other':[14.521,5.883,14.715,8.457,276],
            'family_friend':[20.975,7.110,13.208,13.480,474],
            'kin_friend':[19.001,7.290,14.015,13.334,426],
            'partner_friend':[32.164,19.624,8.582,40.962,156],
            'kin_close_other':[25.531,15.228,72.970,27.068,392],
            'kin_medium_other':[36.743,7.047,6.718,15.548,268],
            'kin_far_other':[31.586,11.591,1.862,9.509,210],
            'kin_close_medium':[-8.483,14.962,61.649,29.104,324],
            'kin_close_far':[-27.840,20.503,113.208,34.640,218],
            'kin_medium_far':[11.508,10.091,-1.671,20.741,142]}
        if c in published:
            target=published[c];actual=[res.params[1],res.bse[1],res.params[3],res.bse[3]]
            row['published_check']={'target':target,'differences':(np.array(actual)-target[:4]).tolist(),
                'rounded_values_match':bool(np.max(np.abs(np.array(actual)-target[:4]))<=.00051 and N==target[4])}
        out.append(row)
    return out

def evaluate(df):
    a=df.loc[df.sub_sample_1.eq(1)].copy();ids=a.sid.to_numpy(dtype=int)
    assert len(a)==642 and len(np.unique(ids))==107 and a.task_zero.sum()==22
    assert np.all(a.task_switch==0) and np.all(a.loc[a.task_zero.eq(1),'crossover_2']==0)
    for c,m in [('sd_psych',10),('sd_know',6),('sd_comm',8),('sd_distance',6)]:
        assert a[c].isin(range(1,m+1)).all()
    assert a.social_distance.isin(RANKS).all() and a.crossover_2.isin(range(0,181,20)).all()
    folds=np.array(participant_folds([int(x) for x in ids],k=5,seed=2020));d=a.social_distance.to_numpy()/100
    y=np.where(a.task_zero.eq(1),0,(a.crossover_2.to_numpy()/20+1)).astype(int)
    w=weights(ids);unique=np.unique(ids);result={'folds':[],'models':{},'primary_full_refit_bootstrap':{}}
    result['split_manifest_sha256']=hashlib.sha256(json.dumps(sorted(set(zip(ids.tolist(),folds.tolist())))).encode()).hexdigest()
    for f in range(5):result['folds'].append({'fold':f,'tasks':int((folds==f).sum()),'participants':int(len(np.unique(ids[folds==f])))})
    cache={};individual_means={}
    for lane,kind in MODELS:
        name=lane+'.'+kind;X,negative=basis(a,kind,lane);cache[name]=(X,negative)
        pred=np.zeros((len(a),11));records=[]
        for f in range(5):
            tr=folds!=f;te=~tr
            assert not set(ids[tr]) & set(ids[te])
            t,info=fit(X[tr],d[tr],y[tr],weights(ids[tr]),kind,negative)
            pred[te]=probabilities(t,X[te],d[te],kind);info['fold']=f;records.append(info)
        ll=-np.log(np.maximum(pred[np.arange(len(y)),y],1e-300));brier=np.sum((pred-np.eye(11)[y])**2,axis=1)
        coarse=pred[np.arange(len(y)),y].copy();zero=y<=1;coarse[zero]=pred[zero,:2].sum(1)
        individual_means[name]=np.array([ll[ids==i].mean() for i in unique])
        result['models'][name]={'parameters_per_fit':len(t),'person_balanced_logloss':float(w@ll),'task_weighted_logloss':float(ll.mean()),
                              'person_balanced_brier':float(w@brier),'coarsened_logloss':float(-w@np.log(coarse)),
                              'predicted_category_mass':(w@pred).tolist(),'observed_category_mass':(w@np.eye(11)[y]).tolist(),'fits':records}
        print('MODEL_COMPLETE',name,round(float(w@ll),8),flush=True)
    rng=np.random.default_rng(20201230);boot=[];fail=[]
    for b in range(BOOTSTRAPS):
        mult={int(i):0 for i in unique}
        for f in range(5):
            u=np.unique(ids[folds==f])
            for i in rng.choice(u,len(u),replace=True):mult[int(i)]+=1
        scores={}
        try:
            for kind in ['H','L']:
                X,negative=cache['R.'+kind];loss=np.zeros(len(y))
                for f in range(5):
                    tr=folds!=f;te=~tr;t,_=fit(X[tr],d[tr],y[tr],weights(ids[tr],mult),kind,negative)
                    mu,_=mean_and_jac(t,X[te],d[te],kind);loss[te]=-loglik(y[te],mu,t[X.shape[1]])[0]
                scores[kind]=float(weights(ids,mult)@loss)
            boot.append(scores['L']-scores['H'])
        except Exception as exc:fail.append({'replicate':b,'error':str(exc)[:300]})
        if (b+1)%25==0:print('BOOTSTRAP_COMPLETE',b+1,flush=True)
    result['primary_full_refit_bootstrap']={'replicates_requested':BOOTSTRAPS,'successful':len(boot),'failures':fail,
        'difference_definition':'rank Lorentzian minus rank hyperbolic, participant-balanced logloss',
        'point_difference':float(np.mean(individual_means['R.L']-individual_means['R.H'])),
        'percentile_95':np.quantile(boot,[.025,.975]).tolist() if not fail else None,
        'differences':boot,'method':'within-original-fold participant bootstrap; all primary models refitted with fixed three starts; no new fold allocation; retrospective approximate interval'}
    return result

def self_test():
    rng=np.random.default_rng(2020);checks=0
    for mu in [-100.,-1.,0.,1.,100.]:
        for s in [.02,.5,4.]:
            vals=[]
            for y in range(11):
                lo=-math.inf if y==0 else (y-1)*.2;hi=math.inf if y==10 else y*.2
                p,dm,ds=loglik(np.array([y]),np.array([mu]),np.log(s))
                assert abs(float(p[0])-interval_log_probability(lo,hi,mu,s))<1e-9;checks+=1;vals.append(np.exp(p[0]))
                for j,der in [(0,dm[0]),(1,ds[0])]:
                    h=1e-5;m1=mu+h if j==0 else mu;m2=mu-h if j==0 else mu
                    l1=np.log(s)+h if j else np.log(s);l2=np.log(s)-h if j else np.log(s)
                    fd=(loglik(np.array([y]),np.array([m1]),l1)[0][0]-loglik(np.array([y]),np.array([m2]),l2)[0][0])/(2*h)
                    assert abs(fd-der)<1e-4*(1+abs(der));checks+=1
            assert abs(sum(vals)-1)<1e-12;checks+=1
    X=np.column_stack([np.ones(100),rng.normal(size=(100,2))]);d=np.exp(rng.uniform(-4,0,100));y=rng.integers(0,11,100);w=np.full(100,.01)
    for kind in KINDS:
        t=np.array([.4,.1,-.2,np.log(.5)])
        if kind in ['H','L','E','G','free']:t=np.r_[t,1.,np.log(.2)]
        if kind=='free':t=np.r_[t,np.log(1.7)]
        val,g=objective(t,X,d,y,w,kind)
        for j in range(len(t)):
            delta=np.eye(len(t))[j]*1e-6
            fd=(objective(t+delta,X,d,y,w,kind)[0]-objective(t-delta,X,d,y,w,kind)[0])/2e-6
            assert abs(fd-g[j])<1e-5;checks+=1
        fitted,info=fit(X,d,y,w,kind);assert np.isfinite(info['objective']);checks+=1
    return {'checks':checks,'result':'PASS','empirical_data_used':False}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--run',action='store_true');args=parser.parse_args()
    tests=self_test();print('SELF_TEST',json.dumps(tests),flush=True)
    if not args.run:return
    protocol=Path(__file__).with_name('protocol-ii-frozen.md')
    if not protocol.exists():raise RuntimeError('Missing frozen protocol')
    out={'utc':datetime.now(timezone.utc).isoformat(),'snapshot':os.environ.get('GITHUB_SHA','local'),'protocol_sha256':digest(protocol.read_bytes()),'source_sha256':digest(Path(__file__).read_bytes()),
         'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__,'scipy':scipy.__version__,
         'self_test':tests,'participant_rows_published':0}
    df,hashes=acquire();out['source_hashes']=hashes
    out['translated_source_regressions']=source_regressions(df)
    out['empirical_validation']=evaluate(df)
    Path('empirical-ii-results.json').write_text(json.dumps(out,indent=2,allow_nan=False))
    print('RESULT_FILE_SHA256',digest(Path('empirical-ii-results.json').read_bytes()))
    summary=json.loads(json.dumps(out))
    for value in summary['empirical_validation']['models'].values():
        value['fold_diagnostics']=[{k:v for k,v in fit.items() if k!='parameters'} for fit in value.pop('fits')]
    summary['empirical_validation']['primary_full_refit_bootstrap'].pop('differences')
    print('BEGIN_EMPIRICAL_II_SUMMARY_JSON');print(json.dumps(summary,indent=2,allow_nan=False));print('END_EMPIRICAL_II_SUMMARY_JSON')
if __name__=='__main__':main()
