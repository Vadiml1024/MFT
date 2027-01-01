"""Synthetic conditional midpoint likelihood; not an empirical gate release."""
import math,json
import numpy as np
from scipy.special import expit,log_expit
def interval(c):
    if c==0:return -np.inf,0.
    if c==190:return 1.8,np.inf
    if c not in range(10,180,20):raise ValueError("unsupported category")
    return (c-10)/100,(c+10)/100
def logprob(c,mu,s):
    if not np.isfinite(mu) or not np.isfinite(s) or s<=0:raise ValueError("invalid parameters")
    l,u=interval(c)
    a=(l-mu)/s;b=(u-mu)/s
    if np.isneginf(a):return float(log_expit(b))
    if np.isposinf(b):return float(log_expit(-a))
    return float(log_expit(b)+log_expit(-a)+np.log(-np.expm1(a-b)))
def grad(c,mu,s):
    l,u=interval(c);a=(l-mu)/s;b=(u-mu)/s
    if np.isneginf(a):return -expit(-b)/s,-b*expit(-b)/s
    if np.isposinf(b):return expit(a)/s,a*expit(a)/s
    q=(b-a)/np.expm1(b-a)
    return (expit(a)-expit(-b))/s,(a*expit(a)-b*expit(-b)-q)/s
def main():
    cats=[0,*range(10,180,20),190];n=0;err=0.
    for mu in [-10,-5,-1,0,.8,1.8,5,10]:
        for s in [.02,.1,.5,1,4]:
            ps=[math.exp(logprob(c,mu,s)) for c in cats]
            assert abs(sum(ps)-1)<1e-12;n+=1
            for c in cats:
                p=logprob(c,mu,s);assert math.isfinite(p);n+=1
                g=grad(c,mu,s)
                for j,h in [(0,1e-6),(1,s*1e-5)]:
                    args=[mu,s];args[j]+=h;plus=logprob(c,*args);args[j]-=2*h;minus=logprob(c,*args)
                    fd=(plus-minus)/(2*h);e=abs(fd-g[j])/(1+abs(fd));err=max(err,e)
                    assert e<1e-5,(c,mu,s,j,e);n+=1
    print("IV_B_SYNTHETIC "+json.dumps({"checks":n,"max_scaled_gradient_error":err,"empirical_fits":0}))
if __name__=="__main__":main()
