from itertools import product
import sys
V=list(product(product((0,1),repeat=2),repeat=2))
def strict(x,y):
    # Compare sets of unfulfilled claims at the earliest unequal tier.
    for p,q in zip(x,y):
        if p!=q:
            return set(i for i,v in enumerate(p) if v) < set(i for i,v in enumerate(q) if v)
    return False
edges={(x,y) for x in V for y in V if strict(x,y)}
trans=0
for x,y,z in product(V,repeat=3):
    if (x,y) in edges and (y,z) in edges:
        assert (x,z) in edges
        trans+=1
assert all(x!=y and (y,x) not in edges for x,y in edges)
counts={1:0,2:0,3:0}
for triple in product(V,repeat=3):
    undominated=[i for i,x in enumerate(triple) if not any((y,x) in edges for y in triple)]
    assert undominated
    counts[len(undominated)]+=1
print("Python cross-check: vectors",len(V),"strict ordered pairs",len(edges),"transitive chains",trans,"triple frontier size counts",counts)
print(sys.version.split()[0])
