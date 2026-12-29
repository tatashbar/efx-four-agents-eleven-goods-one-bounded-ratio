"""Exact additive packing-two personalized uplift obstruction."""
from itertools import product
V=((124,10,100,22,3,135,1),(102,10,100,22,3,100,24),(1,10,100,22,3,145,60))
w=(1,10,100,22,3,100,1)
seed=((0,1),(2,3,4),(5,))
floor=(134,125,145)
assert tuple(sum(V[i][g] for g in seed[i]) for i in range(3))==floor
assert all(x>=y for row in V for x,y in zip(row,w))
assert all(sum(x>y for x,y in zip(row,w))==2 for row in V)
def check(B):
    s=[[sum(row[g] for g in bundle) for bundle in B] for row in V]
    f=all(s[i][i]>=floor[i] for i in range(3))
    e=all(s[i][i]>=s[i][j]-V[i][g] for i in range(3) for j in range(3) if i!=j for g in B[j])
    return f,e
assert check(seed)==(True,True)
eligible=efx=both=0
for owner in product(range(3),repeat=7):
    B=tuple(tuple(g for g,j in enumerate(owner) if j==i) for i in range(3))
    f,e=check(B)
    eligible+=f; efx+=e; both+=f and e
assert (eligible,efx,both)==(18,16,0)
print("2187 complete allocations; floor-feasible:",eligible,"EFX:",efx,"both:",both)
