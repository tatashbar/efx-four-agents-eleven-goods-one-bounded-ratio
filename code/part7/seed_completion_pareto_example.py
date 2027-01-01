#!/usr/bin/env python3
"""Part VII, Chapter 81: two agents and five goods with a common order of the bundles.

All 32 complete allocations of the example are listed, with the values times 100.
Six of them keep the values of the seed, and exactly one of these is EFX. Another
allocation is better for one agent and not worse for the other, so that EFX
allocation is not Pareto optimal. This checks one example; it is not a proof.
"""
from itertools import product
# a,d,b,c,g, scale to hundredths, row A is common primary.
V=[[150,150,300,300,100],[151,151,300,300,100]]
F=[300,600]
base=[[0,1],[2,3]]
def vals(b):return [sum(V[i][g] for g in b[i]) for i in range(2)]
def efx(b):
    return all(sum(V[i][g] for g in b[i]) >= sum(V[i][g] for g in b[j] if g!=h)
               for i in range(2) for j in range(2) for h in b[j])
assert efx(base)
feasible=[]; both=[]; allb=[]
for o in product(range(2),repeat=5):
    b=[[g for g,x in enumerate(o) if x==i] for i in range(2)]
    allb.append(b)
    if all(v>=f for v,f in zip(vals(b),F)):
        feasible.append(b)
        if efx(b):both.append(b)
assert len(feasible)==6 and len(both)==1
s=both[0]
assert any(all(x>=y for x,y in zip(vals(b),vals(s))) and vals(b)!=vals(s) for b in allb)
print('32 allocations; floors:',len(feasible),'also EFX:',len(both),'values:',vals(s))
print('A better allocation:',next((b,vals(b)) for b in allb if all(x>=y for x,y in zip(vals(b),vals(s))) and vals(b)!=vals(s)))
