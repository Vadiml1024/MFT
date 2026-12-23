import numpy as np, scipy, json
from scipy.optimize import least_squares
rng=np.random.default_rng(1902)
rows=[]
for lo,hi in [(0.05,.3),(.05,5),(2.5,5)]:
 for q in [1,2]:
  for noise in [0,.03]:
   estimates=[]; boundary=0
   for rep in range(30):
    d=np.linspace(lo,hi,80); x=d**q
    y=.1+.8/(1+d**2)+rng.normal(0,noise,len(d))
    def residual(p):
     b,A,lr,n=p; return b+A/(1+np.exp(np.clip(n*(np.log(x)-lr),-700,700)))-y
    fit=least_squares(residual,[.1,.8,0,1.5],bounds=([-1,0,-6,.1],[1,3,6,8]),max_nfev=1000)
    estimates.append([*fit.x, np.sqrt(np.mean(fit.fun**2)),float(fit.success)])
    boundary+=int(np.any(fit.active_mask))
   a=np.array(estimates); rows.append(dict(support=[lo,hi],q=q,noise=noise,replicates=30,median_n=float(np.median(a[:,3])),n_p10_p90=np.quantile(a[:,3],[.1,.9]).tolist(),median_rmse=float(np.median(a[:,4])),converged=int(a[:,5].sum()),boundary=boundary))
print(json.dumps(dict(seed=1902,numpy=np.__version__,scipy=scipy.__version__,fits=360,empirical_observations=0,rows=rows),indent=2))
