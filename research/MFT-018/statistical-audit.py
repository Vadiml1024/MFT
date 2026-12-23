import json, platform
import numpy as np
import scipy
from scipy.optimize import minimize
from scipy.special import expit, log_expit
SEED=18023
MODELS=['flat','hyperbolic','lorentzian','exponential','gaussian','generalized','monotone','profile']
def curve(m,d,r,p=2):
    if m=='flat': return np.ones_like(d)
    if m=='hyperbolic': return 1/(1+d/r)
    if m=='lorentzian': return 1/(1+(d/r)**2)
    if m=='exponential': return np.exp(-np.log(2)*d/r)
    if m=='gaussian': return np.exp(-np.log(2)*(d/r)**2)
    return 1/(1+(d/r)**p)
def predict(m,t,d,c,z):
    if m=='monotone':
        a=np.r_[t[0],t[0]-np.cumsum(np.exp(t[1:5]))]; v=np.interp(d,np.linspace(0,1,5),a)
    elif m=='profile': v=t[0]+t[1]*d+t[2]*z
    else: v=np.exp(t[0])*curve(m,d,np.exp(t[1]) if m!='flat' else 1,np.exp(t[2]) if m=='generalized' else 2)
    return v-c
def loss(q,y): return -np.mean(y*log_expit(q)+(1-y)*log_expit(-q))
def fit(m,d,c,z,y):
    bounds={'flat':[(-3,3)],'generalized':[(-3,3),(-4,2),(-2,2)],'monotone':[(-5,12)]+[(-7,3)]*4,'profile':[(-12,12)]*3}.get(m,[(-3,3),(-4,2)])
    res=[minimize(lambda t:loss(predict(m,t,d,c,z),y),np.full(len(bounds),s),bounds=bounds,method='L-BFGS-B') for s in [0,-.5]]
    valid=[r for r in res if r.success and np.isfinite(r.fun)]
    if not valid: raise RuntimeError(m)
    return min(valid,key=lambda r:r.fun).x
def run():
    rng=np.random.default_rng(SEED); rows=[]
    for gen in MODELS[:5]:
      for scenario in ['clean','measurement_error','restricted','heterogeneity','distorted','missing']:
       for rep in range(2):
        n=100; k=8; ids=np.repeat(np.arange(n),k); d=rng.uniform(0,.15 if scenario=='restricted' else 1,n*k); z=(d<.35).astype(float); c=rng.uniform(0,4,n*k)
        amp=3*np.exp(rng.normal(0,.55,n)[ids]-.55**2/2) if scenario=='heterogeneity' else 3
        y=rng.binomial(1,expit(amp*curve(gen,d,.35)-c)); obs=d.copy()
        if scenario=='measurement_error': obs=np.clip(d+rng.normal(0,.15,len(d)),0,1)
        if scenario=='distorted': obs=d**2
        keep=rng.random(len(d))> (.1+.5*d) if scenario=='missing' else np.ones(len(d),bool)
        train=(ids<70)&keep; test=(ids>=70)&keep
        assert not set(ids[train])&set(ids[test])
        # Profile uses observed distance only, no privileged latent distance.
        z=(obs<.35).astype(float)
        fits={m:fit(m,obs[train],c[train],z[train],y[train]) for m in MODELS}
        losses={m:float(loss(predict(m,t,obs[test],c[test],z[test]),y[test])) for m,t in fits.items()}
        assert all(np.isfinite(list(losses.values())))
        t=fits['generalized']; rows.append(dict(generator=gen,scenario=scenario,rep=rep,losses=losses,winner=min(losses,key=losses.get),A=float(np.exp(t[0])),r=float(np.exp(t[1])),p=float(np.exp(t[2])),n_test=int(test.sum())))
    summary=[]
    for gen in MODELS[:5]:
     for sc in ['clean','measurement_error','restricted','heterogeneity','distorted','missing']:
      rr=[r for r in rows if r['generator']==gen and r['scenario']==sc]; means={m:float(np.mean([r['losses'][m] for r in rr])) for m in MODELS}; summary.append(dict(generator=gen,scenario=sc,winner=min(means,key=means.get),mean_losses=means,median_A=float(np.median([r['A'] for r in rr])),median_r=float(np.median([r['r'] for r in rr])),median_p=float(np.median([r['p'] for r in rr]))))
    assert np.allclose(curve('lorentzian',np.linspace(0,1),.35),curve('hyperbolic',np.linspace(0,1)**2,.35**2))
    return dict(seed=SEED,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,runs=len(rows),fits=len(rows)*len(MODELS),rows=rows,summary=summary)
if __name__=='__main__': print(json.dumps(run(),indent=2))
