import empirical_ii as e
import numpy as np
from scipy.special import logsumexp
from scipy.optimize import minimize
from numpy.polynomial.hermite import hermgauss
import json
def calc(t,X,d,y,ids,k,n,grad=False):
    p=X.shape[1];mu,J=e.mean_and_jac(t[:-1],X,d,k)
    z,w=hermgauss(n);z=z*np.sqrt(2);lw=np.log(w/np.sqrt(np.pi))
    m=mu[:,None]+t[-1]*z
    lp,dm,ds=e.loglik(np.repeat(y,n),m.ravel(),t[p])
    lp,dm,ds=[a.reshape(len(y),n) for a in (lp,dm,ds)]
    marginal=logsumexp(lp+lw,axis=1)
    joint=[];g=np.zeros(len(t))
    for i in np.unique(ids):
        ix=ids==i;v=lp[ix].sum(0)+lw;l=logsumexp(v);joint.append(l/ix.sum())
        if grad:
            q=np.exp(v-l);a=dm[ix]@q
            g[:-1]+=J[ix].T@a/ix.sum()
            g[p]+=(ds[ix]@q).mean()
            g[-1]+=(dm[ix]@(q*z)).mean()
    obj=-np.mean(joint)+.005*np.sum(t[1:p]**2)
    g=-g/len(joint);g[1:p]+=.01*t[1:p]
    return (obj,g) if grad else (obj,float(-e.weights(ids)@marginal),float(-np.mean(joint)))
def check():
    X=np.array([[1.,0.,1.],[1.,1.,0.],[1.,0.,0.]])
    d=np.array([.01,.2,1.]);y=np.array([0,5,10]);ids=np.array([1,1,2])
    for k in ['H','L']:
        t=np.array([.8,.1,-.1,np.log(.5),1.,np.log(.2),0.])
        a=calc(t,X,d,y,ids,k,64)[0]
        b=e.objective(t[:-1],X,d,y,e.weights(ids),k)[0]
        assert abs(a-b)<1e-10
        t[-1]=.4;v,g=calc(t,X,d,y,ids,k,64,True)
        for j in range(len(t)):
            h=np.eye(len(t))[j]*1e-5
            fd=(calc(t+h,X,d,y,ids,k,64)[0]-calc(t-h,X,d,y,ids,k,64)[0])/2e-5
            assert abs(fd-g[j])<1e-6
    print('HIERARCHICAL_CHECKS 16 PASS')
def run():
    print(e.self_test());check()
    df,hashes=e.acquire();a=df.loc[df.sub_sample_1.eq(1)].copy()
    assert len(a)==642 and a.sid.nunique()==107 and a.task_zero.sum()==22
    assert a.social_distance.isin(e.RANKS).all() and a.crossover_2.isin(range(0,181,20)).all() and (a.task_switch==0).all()
    ids=a.sid.to_numpy(dtype=int);d=a.social_distance.to_numpy()/100
    y=np.where(a.task_zero.eq(1),0,a.crossover_2.to_numpy()/20+1).astype(int)
    folds=np.array(e.participant_folds(ids.tolist(),k=5,seed=2020))
    out={}
    for k in ['H','L']:
        X,_=e.basis(a,k,'R');p=X.shape[1];rows=[]
        bounds=[(-5,5)]+[(-4,4)]*(p-1)+[(np.log(.02),np.log(4)),(0,6),(np.log(.001),np.log(10)),(0,2)]
        for f in range(5):
            tr=folds!=f;te=~tr;assert not set(ids[tr]) & set(ids[te])
            args=(X[tr],d[tr],y[tr],ids[tr],k,64,True)
            starts=[]
            for r,tau in zip([.05,.2,.8],[.1,.4,.8]):
                t=np.r_[.8,np.zeros(p-1),np.log(.5),1.,np.log(r),tau]
                q=minimize(calc,t,args=args,jac=True,method='L-BFGS-B',bounds=bounds,options={'maxiter':2500,'maxfun':10000,'ftol':1e-12,'gtol':1e-7,'maxls':40})
                pg=q.jac.copy()
                for j,(lo,hi) in enumerate(bounds):
                    if q.x[j]<=lo+1e-7 and pg[j]>0:pg[j]=0
                    if q.x[j]>=hi-1e-7 and pg[j]<0:pg[j]=0
                good=bool(q.success and np.isfinite(q.fun) and np.max(np.abs(pg))<1e-4)
                starts.append((q,good,float(np.max(np.abs(pg)))))
            ok=[s for s in starts if s[1]]
            if not ok:
                rows.append({'fold':f,'failure':'no acceptable start'});continue
            q,_,pg=min(ok,key=lambda s:s[0].fun)
            train=[calc(q.x,X[tr],d[tr],y[tr],ids[tr],k,n)[0] for n in [64,128]]
            test=[calc(q.x,X[te],d[te],y[te],ids[te],k,n) for n in [64,128]]
            rows.append({'fold':f,'participants':len(np.unique(ids[te])),'parameters':q.x.tolist(),'train':train,'test_marginal':[v[1] for v in test],'test_joint':[v[2] for v in test],'quadrature_pass':bool(abs(train[0]-train[1])<1e-4 and abs(test[0][1]-test[1][1])<1e-4),'projected_gradient':pg,'failed_starts':sum(not s[1] for s in starts),'boundary_indices':[j for j,(lo,hi) in enumerate(bounds) if min(q.x[j]-lo,hi-q.x[j])<1e-5]})
        out[k]=rows
    print('HIERARCHICAL_RESULTS '+json.dumps({'hashes':hashes,'models':out},allow_nan=False))
if __name__=='__main__':run()
