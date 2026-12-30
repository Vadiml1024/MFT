import empirical_ii as e
import numpy as np
from scipy.special import log_expit,expit
import json
original=e.loglik
def merged(y,mu,ls):
    lp,dm,ds=original(y,mu,ls)
    ix=y<=1
    s=np.exp(ls);b=(.2-mu[ix])/s
    lp[ix]=log_expit(b);dm[ix]=-expit(-b)/s;ds[ix]=-b*expit(-b)
    return lp,dm,ds
def check():
    for mu in [-2.,0.,2.]:
        for ls in [-2.,0.,1.]:
            m=np.array([mu]);y=np.array([0])
            p,dm,ds=merged(y,m,ls)
            a=original(y,m,ls)[0];b=original(y+1,m,ls)[0]
            assert np.allclose(p,np.logaddexp(a,b),atol=1e-12)
            h=1e-5
            assert np.allclose(dm,(merged(y,m+h,ls)[0]-merged(y,m-h,ls)[0])/(2*h),atol=1e-6)
            assert np.allclose(ds,(merged(y,m,ls+h)[0]-merged(y,m,ls-h)[0])/(2*h),atol=1e-6)
    print('MERGED_CHECKS 27 PASS')
def run():
    print(e.self_test());check()
    df,hashes=e.acquire()
    a=df.loc[df.sub_sample_1.eq(1)].copy()
    assert len(a)==642 and a.sid.nunique()==107 and a.task_zero.sum()==22
    assert a.social_distance.isin(e.RANKS).all() and a.crossover_2.isin(range(0,181,20)).all()
    assert (a.task_switch==0).all()
    complete=a.groupby('sid').sid.transform('size').eq(7)
    out=[]
    for name,b,lik in [('merged_zero',a,merged),('complete_people',a.loc[complete],original)]:
        e.loglik=lik
        ids=b.sid.to_numpy(dtype=int);d=b.social_distance.to_numpy()/100
        y=np.where(b.task_zero.eq(1),0,b.crossover_2.to_numpy()/20+1).astype(int)
        folds=np.array(e.participant_folds(ids.tolist(),k=5,seed=2020))
        row={'setting':name,'tasks':len(b),'participants':len(np.unique(ids)),'scores':{},'diagnostics':{},'errors':[]}
        for k in ['H','L']:
            X,_=e.basis(b,k,'R');loss=np.zeros(len(y));diag=[]
            try:
                for f in range(5):
                    tr=folds!=f;te=~tr
                    assert not set(ids[tr]) & set(ids[te])
                    t,info=e.fit(X[tr],d[tr],y[tr],e.weights(ids[tr]),k)
                    mu,_=e.mean_and_jac(t,X[te],d[te],k)
                    loss[te]=-lik(y[te],mu,t[X.shape[1]])[0]
                    diag.append(info)
                row['scores'][k]=float(e.weights(ids)@loss)
            except Exception as exc:
                row['errors'].append({'kind':k,'type':type(exc).__name__})
            row['diagnostics'][k]=diag
        if len(row['scores'])==2:row['difference']=row['scores']['L']-row['scores']['H']
        out.append(row)
    print('III_C2_RESULTS '+json.dumps({'hashes':hashes,'settings':out},allow_nan=False))
if __name__=='__main__':run()
