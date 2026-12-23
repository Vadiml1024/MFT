import numpy as np, scipy, json, platform
from scipy.special import expit
from scipy.optimize import minimize
from scipy.stats import t
SEED=18024
REPS=100

def fit(x,c,y,p):
 def objective(b):
  a,r=np.exp(b); q=(x/r)**p; v=a/(1+q); z=v-c; e=expit(z)-y
  return np.mean(np.logaddexp(0,z)-y*z),np.array([np.mean(e*v),np.mean(e*v*p*q/(1+q))])
 out=minimize(objective,[1,-1],jac=True,bounds=[(-3,3),(-5,2)],method='L-BFGS-B')
 if not out.success: raise RuntimeError(out.message)
 return np.exp(out.x)
def loss(x,c,y,p,b):
 z=b[0]/(1+(x/b[1])**p)-c
 return np.logaddexp(0,z)-y*z

def run():
 rng=np.random.default_rng(SEED); rows=[]
 for n in (100,400,1600):
  for scenario in ('clean','error','distorted','heterogeneity'):
   for gen in (1,2):
    vals=[]
    for rep in range(REPS):
     d=rng.uniform(0,1,(n,8)); c=rng.uniform(0,4,d.shape); a=3
     if scenario=='heterogeneity': a=3*np.exp(rng.normal(-.55**2/2,.55,(n,1)))
     y=rng.binomial(1,expit(a/(1+(d/.35)**gen)-c)); x=d.copy()
     if scenario=='error': x=np.clip(d+rng.normal(0,.15,d.shape),0,1)
     if scenario=='distorted': x=d**2
     k=n//2; b=[fit(x[:k],c[:k],y[:k],p) for p in (1,2)]
     diff=(loss(x[k:],c[k:],y[k:],1,b[0])-loss(x[k:],c[k:],y[k:],2,b[1])).mean(axis=1)
     mean=diff.mean(); se=diff.std(ddof=1)/np.sqrt(len(diff)); crit=t.ppf(.975,len(diff)-1)*se
     vals.append([float(mean),float(mean-crit),float(mean+crit)])
    v=np.array(vals); rows.append(dict(n=n,scenario=scenario,generator=gen,mean_gap=float(v[:,0].mean()),mft_win=int((v[:,1]>0).sum()),hyper_win=int((v[:,2]<0).sum()),mft_practical=int((v[:,1]>.01).sum()),hyper_practical=int((v[:,2]<-.01).sum()),replicates=vals))
 assert np.allclose(1/(1+(np.linspace(0,1)/.35)**2),1/(1+np.linspace(0,1)**2/.35**2))
 return dict(seed=SEED,reps=REPS,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,rows=rows)
if __name__=='__main__': print(json.dumps(run(),indent=2))
