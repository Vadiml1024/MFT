import math, json, sys, itertools
def w(d,r,n): return 1/(1+(d/r)**n)
counts={}; errors=[]
for d,r,n,q in itertools.product([0,.1,.25,.5,1,2,4,10],[.5,1,2],[.5,1,2,3,4],[.25,.5,1,2,4]):
    errors.append(abs(w(d,r,n)-w(d**q,r**q,n/q)))
assert max(errors)<1e-12
counts['power_cases']=len(errors); counts['max_error']=max(errors)
anchors=[.2,.5,.8]; qs=[.25,.5,1,2,4]
checks=[(s,q,abs(s**q-s)<1e-12) for s,q in itertools.product(anchors,qs)]
assert all(ok==(q==1) for s,q,ok in checks)
counts['anchor_cases']=len(checks)
def f(x): return 0.5*x if x<=.25 else (1.5*x-.25 if x<=.5 else x)
assert all(f(x)==x for x in [0,.5,1]); assert f(.25)!=.25
counts['nonlinear_anchor_counterexample']=f(.25)
profiles=list(itertools.product(range(5),repeat=2)); pairs=list(itertools.combinations(profiles,2))
inc=[(a,b) for a,b in pairs if (a[0]-b[0])*(a[1]-b[1])<0]
assert all(sum(a[i]*v for i,v in enumerate([10,1]))>sum(b[i]*v for i,v in enumerate([10,1])) and sum(a[i]*v for i,v in enumerate([1,10]))<sum(b[i]*v for i,v in enumerate([1,10])) or sum(a[i]*v for i,v in enumerate([10,1]))<sum(b[i]*v for i,v in enumerate([10,1])) and sum(a[i]*v for i,v in enumerate([1,10]))>sum(b[i]*v for i,v in enumerate([1,10])) for a,b in inc)
counts.update(profile_pairs=len(pairs),incomparable=len(inc))
g=lambda x,y: x+y+2*x*y
assert g(2,0)>g(0,3/2) and g(2,0)<g(0,3/2+0.0)+1
counts['python']=sys.version.split()[0]; counts['empirical_observations']=0
print(json.dumps(counts,indent=2))
