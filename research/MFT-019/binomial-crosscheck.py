# Separate arithmetic check, Python 3.13.5; executed in this session.
import math,sys
print(sys.version)
for n in (8,16,32,64,128):
    def tail(p,k):
        return sum(math.comb(n,j)*p**j*(1-p)**(n-j) for j in range(k,n+1))
    k=next(k for k in range(n+1) if tail(.5,k)<=.05/6)
    print(n,k,tail(.5,k),*[round(tail(p,k)**3,10) for p in [.65,.8,.95]])
