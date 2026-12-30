"""Chapter 64: exact enumeration of the nine chores of Feige, Sapir and Tauber for three agents.
Tests only this instance; the theorem for all instances is cited in the text.
"""
from itertools import product
V=((6,15,22,26,10,7,12,19,12),
   (6,15,23,26,10,8,11,18,12),
   (6,16,22,27,10,7,11,18,12))
n=3;m=9
mu=[10**9]*3
best=10**9;best_two=10**9;count=0
for a in product(range(n),repeat=m):
    val=[[sum(V[i][g] for g in range(m) if a[g]==j) for j in range(n)] for i in range(n)]
    for i in range(n):mu[i]=min(mu[i],max(val[i]))
    costs=[val[i][i] for i in range(n)]
    best=min(best,max(costs))
    if sum(c<=43 for c in costs)>=2:
        if max(costs)<best_two:best_two=max(costs);count=1
        elif max(costs)==best_two:count+=1
assert mu==[43]*3 and best==44 and best_two==44 and count==33
print({'assignments':3**9,'minimax_shares':mu,'ordinary_minimum_maximum':best,'two_full_minimum_maximum':best_two,'two_full_optimal_count':count})
