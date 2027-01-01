"""Synthetic adaptive integration investigation, not a protocol amendment."""
import math,json
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from iv_b_midpoint import logprob,interval
from iv_b_reference import C,integrate
def adaptive(c,mu,s,tau,tol):
    def logf(z):return logprob(c,mu+tau*z,s)-z*z/2-math.log(2*math.pi)/2
    mode=minimize_scalar(lambda z:-logf(z),bounds=(-40,40),method="bounded",options={"xatol":1e-10})
    assert mode.success
    m=mode.x; peak=logf(m)
    l,u=interval(c)
    points=sorted(set([-40.,40.,m]+[x for x in [(l-mu)/tau,(u-mu)/tau,m-1,m+1,m-.1,m+.1] if -40<x<40]))
    vals=[quad(lambda z:math.exp(logf(z)-peak),a,b,epsabs=tol,epsrel=tol,limit=200) for a,b in zip(points,points[1:])]
    total=sum(x[0] for x in vals)
    return peak+math.log(total),sum(x[1] for x in vals)/total
def main():
    rows=[]
    for mu in [0,.8,1.8]:
        for s in [.02,.1,.5,1.]:
            for tau in [.1,.5,1.,2.]:
                for c in C:
                    a,e=adaptive(c,mu,s,tau,1e-10);b,f=adaptive(c,mu,s,tau,1e-12)
                    rows.append({"mu":mu,"s":s,"tau":tau,"category":c,"adaptive_logp":b,"adaptive_difference":abs(a-b),"estimated_relative_error":f,"fixed64_difference":abs(integrate(c,mu,s,tau,64)-b),"fixed128_difference":abs(integrate(c,mu,s,tau,128)-b)})
    print("IV_B_ADAPTIVE "+json.dumps({"cases":len(rows),"max_adaptive_difference":max(x["adaptive_difference"] for x in rows),"max_estimated_relative_error":max(x["estimated_relative_error"] for x in rows),"adaptive_over_tolerance":sum(x["adaptive_difference"]>=1e-4 for x in rows),"fixed64_over_tolerance":sum(x["fixed64_difference"]>=1e-4 for x in rows),"fixed128_over_tolerance":sum(x["fixed128_difference"]>=1e-4 for x in rows),"rows":rows,"empirical_fits":0},allow_nan=False,default=lambda x: x.item() if isinstance(x,np.generic) else (_ for _ in ()).throw(TypeError(type(x).__name__))))
if __name__=="__main__":main()
