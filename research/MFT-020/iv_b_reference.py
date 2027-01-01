"""Independent arithmetic reference and synthetic random-intercept checks."""
from decimal import Decimal,localcontext
import json,math
import numpy as np
from scipy.special import logsumexp
from scipy.special import roots_hermitenorm
from iv_b_midpoint import logprob
C=[0,*range(10,180,20),190]
def ref(c,mu,s):
    with localcontext() as ctx:
        ctx.prec=600
        m=Decimal(str(mu)); z=Decimal(str(s))
        def f(x):return 1/(1+((m-Decimal(x)/100)/z).exp())
        p=f(0) if c==0 else 1-f(180) if c==190 else f(c+10)-f(c-10)
        return float(p.ln())
def integrate(c,mu,s,tau,n):
    x,w=roots_hermitenorm(n)
    return float(logsumexp([logprob(c,mu+tau*t,s)+math.log(p) for t,p in zip(x,w) if p>0])-0.5*math.log(2*math.pi))
def main():
    n=0; err=0.; nested=0.; quad=0.; failures=[]
    for mu in [-5,-1,0,.8,1.8,5]:
        for s in [.02,.1,.5,4]:
            for c in C:
                e=abs(ref(c,mu,s)-logprob(c,mu,s));err=max(err,e)
                assert e<1e-9;n+=1
                e=abs(integrate(c,mu,s,0,64)-logprob(c,mu,s));nested=max(nested,e)
                assert e<1e-10;n+=1
    for mu in [0,.8,1.8]:
        for s in [.02,.1,.5,1.]:
            for tau in [.1,.5,1.,2.]:
                for c in C:
                    e=abs(integrate(c,mu,s,tau,64)-integrate(c,mu,s,tau,128));quad=max(quad,e);n+=1
                    if e>=1e-4:failures.append({"mu":mu,"s":s,"tau":tau,"category":c,"abs_logprob_difference":e})
    print("IV_B_REFERENCE "+json.dumps({"checks_executed":n,"max_reference_error":err,"max_nested_error":nested,"max_quadrature_difference":quad,"quadrature_cases_over_tolerance":len(failures),"quadrature_failures":failures,"empirical_fits":0},allow_nan=False))
if __name__=="__main__":main()
