#!/usr/bin/env python3
"""Part IX, Chapter 156: small examples in which the allocations that keep the utilities of a
given EFX division cannot also be EFX and Pareto optimal, or EFX at all.

All allocations of every example are enumerated.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from itertools import product
from fractions import Fraction as F
import sys
def additive(rows):
    return [lambda mask, row=row:sum(v for i,v in enumerate(row) if mask>>i&1) for row in rows]
def masks(labels,goods):
    return tuple(sum(1<<goods.index(g) for g in s) for s in labels)
def verify(name,goods,vs,seed,witness,kind):
    seed=masks(seed,goods); witness=masks(witness,goods); n=len(vs); m=len(goods)
    def utility(x): return tuple(vs[i](x[i]) for i in range(n))
    def efx(x):
        return all(vs[i](x[i])>=vs[i](x[j]^(1<<k)) for i in range(n) for j in range(n) if i!=j for k in range(m) if x[j]>>k&1)
    def dom(a,b): return all(x>=y for x,y in zip(a,b)) and a!=b
    allocations=[tuple(sum(1<<k for k,j in enumerate(owners) if j==i) for i in range(n)) for owners in product(range(n),repeat=m)]
    vals={x:utility(x) for x in allocations}
    floor=utility(seed)
    feasible=[x for x in allocations if all(xi>=fi for xi,fi in zip(vals[x],floor))]
    fair=[x for x in feasible if efx(x)]
    po=[x for x in feasible if not any(dom(vals[y],vals[x]) for y in feasible)]
    assert efx(seed)
    assert efx(witness)
    if kind=="PO": 
        assert len(feasible)==2 and len(fair)==1 and not set(fair)&set(po)
        assert not any(dom(vals[y],vals[witness]) for y in allocations)
    else: assert not fair
    print(name, "allocations",len(allocations),"floors",len(feasible),"EFX+floors",len(fair),"EFX+PO+floors",len(set(fair)&set(po)),"ordinary witness",witness,"PASS")
def powers(order,goods):
    return [2**(len(order)-1-order.index(g)) for g in goods]
g="abzxycd"
verify("weak_lex_7",g,additive([powers("ayxcdzb",g),powers("bzxycda",g),[5 if x in "cxz" else 1 for x in g]]),["ax","bzy","cd"],["ay","bz","cxd"],"PO")
verify("strict_arbitrary_width3",g,additive([powers("ayxczdb",g),powers("bzxcyda",g),[dict(c=3000,x=2100,z=2000,d=8,a=4,b=2,y=1)[x] for x in g]]),["ax","bzy","cd"],["ay","bz","cxd"],"PO")
g="abcxyz"
verify("weak_common_width3",g,additive([[100000,10000,1000,50,20,25],[10000,100000,1000,50,30,35],[1000,10000,10000,10,20,40]]),["ayz","bx","c"],["ax","bz","cy"],"PO")
g="abcxyzd"
verify("weak_arbitrary_width2",g,additive([[64,8,4,16,32,2,1],[1,64,32,8,4,16,2],[2,64,64,32,4,8,16]]),["ax","bzy","cd"],["ay","bz","cdx"],"PO")
g="abcde"
verify("strict_common_width5",g,additive([[5001,10002,1004,3008,3116],[10501,10802,1004,5008,5116]]),["ab","cde"],["bd","ace"],"PO")
g="abcdg"
def mono(mask,p,q):
    return 10000*max((0,10 if mask&p==p else 0,11 if mask&q==q else 0))+100*mask.bit_count()+mask
verify("raw_monotone_width5",g,[lambda s:mono(s,3,20),lambda s:mono(s,12,17)],["ab","cd"],["cg","abd"],"raw")
g="1234567"
rows=[[8,2,12,2,0,17,1],[5,0,9,4,10,0,3],[0,0,0,0,9,10,2]]
rows=[[10000*x+2**j for j,x in enumerate(row)] for row in rows]
vs=additive(rows)
# Find lexicographically smallest EFX witness with exact arithmetic.
for owners in product(range(3),repeat=7):
    alloc=tuple("".join(g[k] for k,j in enumerate(owners) if j==i) for i in range(3))
    x=masks(alloc,g)
    if all(vs[i](x[i])>=vs[i](x[j]^(1<<k)) for i in range(3) for j in range(3) if i!=j for k in range(7) if x[j]>>k&1): break
verify("additive_width7",g,vs,["234","15","6"],alloc,"raw")
print("Python",sys.version.split()[0])
