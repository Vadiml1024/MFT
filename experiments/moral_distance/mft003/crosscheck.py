import math,sys
r=.35;n=2
D=[.05,.10,.20,.35,.50,.70,.90]
W=lambda d:1/(1+(d/r)**n)
for d in D:
 assert abs(W(d)-1/(1+(d*d/(r*r))))<1e-14
x1,x2=map(math.log,[.1,.7]);y1,y2=[math.log(1/W(d)-1) for d in [.1,.7]]
s=(y2-y1)/(x2-x1);rr=math.exp(x1-y1/s)
print('Python',sys.version.split()[0]);print('two-point recovered n,r:',round(s,12),round(rr,12))
for z in [(.05,.1,.9),(.7,.5,.1),(0,1,0),(.5,.5,.5)]:
 print('profile',z,'L1,L2,weighted L2',*[round(v,8) for v in [sum(z)/3,math.sqrt(sum(v*v for v in z)/3),math.sqrt(sum(a*v*v for a,v in zip([.6,.3,.1],z)))]])
for ds in [[.35],[.30,.35,.40],D]:
 # Fisher expected information for log(r), n; known amplitude 1, logistic scale .2, B=1 and cost=.5
 terms=[]
 for d in ds:
  w=W(d);p=1/(1+math.exp(-(w-.5)/.2));g=[n*w*(1-w)/.2,-math.log(d/r)*w*(1-w)/.2]
  terms.append([p*(1-p)*g[0]*g[0],p*(1-p)*g[0]*g[1],p*(1-p)*g[1]*g[1]])
 A,B,C=[sum(t[i] for t in terms) for i in range(3)];det=A*C-B*B
 print('design',ds,'info',*[round(x,9) for x in [A,B,C,det]])
 assert det>=-1e-12
print('PASS: reparameterization, two-point identification, profile geometries, information determinants')
