"""Exact seven-good partial EFX floor obstruction underlying the analytic lift."""
from itertools import product
V=((89,10,65,22,3,100,1),(102,10,100,22,3,100,24),(1,10,55,22,3,100,60))
floor=(99,125,100)
feasible=[]
for owner in product(range(4), repeat=7):
    B=tuple(tuple(g for g,j in enumerate(owner) if j==i) for i in range(4))
    s=[[sum(row[g] for g in bundle) for bundle in B] for row in V]
    if any(s[i][i]<floor[i] for i in range(3)):
        continue
    if any(s[i][i]<s[i][j]-V[i][g] for i in range(3) for j in range(3) if i!=j for g in B[j]):
        continue
    feasible.append((sum(j*4**g for g,j in enumerate(owner)),B))
assert feasible==[(14672,((0,1),(2,3,4),(5,),(6,)))]
assert not any(not B[3] for _,B in feasible)
print("16384 labels; unique floor-feasible seed:",feasible)
