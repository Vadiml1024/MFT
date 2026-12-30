"""Bounded III-C sensitivity: aggregate output only."""
import empirical_ii as e
import numpy as np
from scipy.optimize import minimize
import json
def fit_variant(X,d,y,w,kind,negative=(), radius=(.001,10), amplitude=6):
    p=X.shape[1];bounds=[(-5,5)]+[(-4,4)]*(p-1)+[(np.log(.02),np.log(4))]
    for i in negative:bounds[i]=(-4,0)
    t=np.zeros(p+1);t[0]=.8;t[p]=np.log(.5)
    starts=[t]
    if kind in ['H','L','E','G','free']:
        bounds.extend([(0,amplitude),(np.log(radius[0]),np.log(radius[1]))])
        starts=[np.r_[t,1.,np.log(r)] for r in [.05,.2,.8]]
        if kind=='free':
            bounds.append((np.log(.25),np.log(8)))
            starts=[np.r_[a,np.log(n)] for a,n in zip(starts,[1.,2.,4.])]
    runs=[]
    for start in starts:
        q=minimize(e.objective,start,args=(X,d,y,w,kind),jac=True,method='L-BFGS-B',bounds=bounds,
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


def run():
    df, hashes=e.acquire()
    a=df.loc[df.sub_sample_1.eq(1)].copy()
    assert len(a)==642 and a.sid.nunique()==107 and a.task_zero.sum()==22
    assert a.social_distance.isin(e.RANKS).all() and a.crossover_2.isin(range(0,181,20)).all()
    assert (a.task_switch==0).all()
    ids=a.sid.to_numpy(dtype=int)
    d=a.social_distance.to_numpy()/100
    y=np.where(a.task_zero.eq(1),0,a.crossover_2.to_numpy()/20+1).astype(int)
    configs=[('baseline',.01,2020,(.001,10),6)]
    configs += [('ridge_'+str(r),r,2020,(.001,10),6) for r in [0,.001,.1]]
    configs += [('seed_'+str(s),.01,s,(.001,10),6) for s in [2021,2022,2023,2024]]
    configs += [('radius',.01,2020,(.0001,100),6),('amplitude',.01,2020,(.001,10),12)]
    results=[]
    for name,ridge,seed,radius,amp in configs:
        e.RIDGE=ridge
        folds=np.array(e.participant_folds(ids.tolist(),k=5,seed=seed))
        row={'setting':name,'scores':{},'diagnostics':{},'errors':[]}
        for kind in ['H','L']:
            X,_=e.basis(a,kind,'R');loss=np.zeros(len(y));diag=[]
            try:
                for f in range(5):
                    tr=folds!=f;te=~tr
                    assert not set(ids[tr]) & set(ids[te])
                    t,info=fit_variant(X[tr],d[tr],y[tr],e.weights(ids[tr]),kind,radius=radius,amplitude=amp)
                    mu,_=e.mean_and_jac(t,X[te],d[te],kind)
                    loss[te]=-e.loglik(y[te],mu,t[X.shape[1]])[0]
                    diag.append(info)
                row['scores'][kind]=float(e.weights(ids)@loss)
            except Exception as exc:
                row['errors'].append({'kind':kind,'error_type':type(exc).__name__})
            row['diagnostics'][kind]=diag
        if len(row['scores'])==2:row['difference']=row['scores']['L']-row['scores']['H']
        results.append(row)
    print('III_RESULTS '+json.dumps({'hashes':hashes,'settings':results},allow_nan=False))
if __name__=='__main__':
    print(e.self_test())
    run()
