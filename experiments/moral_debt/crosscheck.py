import itertools,sys
n=a=b=0
for q,p,g,o in itertools.product(range(7),range(9),range(5),range(3)):
    if p+g+o==0: continue
    n+=1
    if p>q: b+=1; continue
    a+=1; assert q-p>=0 and q-p+g>=0
# Independently encoded aggregate event rows: forward creation, settlement,
# forgiveness, archive, reverse creation; not a copy of the primary JS updater.
rows=[(100,0,0,0,0),(0,40,0,0,0),(0,0,0,0,0),(0,20,0,0,0),(0,0,10,0,0),(0,30,0,0,10),(4,0,0,0,0),(0,0,0,4,0)]
x=y=0; trajectory=[]
for new,repay,forgive,archive,reverse in rows:
    x+=new-repay-forgive-archive; y+=reverse; assert x>=0 and y>=0; trajectory.append((x,y))
assert trajectory==[(100,0),(60,0),(60,0),(40,0),(30,0),(0,10),(4,10),(0,10)]
print(sys.version.split()[0],n,a,b); print(trajectory); print('stocks',sum(t[0]+t[4] for t in rows),sum(t[1] for t in rows),sum(t[2] for t in rows),sum(t[3] for t in rows),x+y)
for q in (0,5,20,40,100,200): print(q,round(2*q/(20+q),9),round(2*(1-2**(-q/20)),9),q/20,min(2,q/20))
