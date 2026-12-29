"""Exact seven-good upper certificate for three-agent seeded EFX approximation."""
from itertools import product
from fractions import Fraction

V = (
    (325573,2730,334445,1807,1064,471739,946),
    (199695,1,310681,199693,310682,209322,199694),
    (16293,2971,47326,14545,298280,440182,374622),
)
seed = ((1,2,3),(0,4),(5,))
floor = tuple(sum(V[i][g] for g in seed[i]) for i in range(3))
assert floor == (338982,510377,440182)

def sums(B):
    return [[sum(row[g] for g in bundle) for bundle in B] for row in V]

def factor(B):
    s = sums(B)
    result = Fraction(1)
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            for g in B[j]:
                cut = s[i][j] - V[i][g]
                if cut:
                    result = min(result, Fraction(s[i][i],cut))
    return result

assert factor(seed) == 1
results = []
for owners in product(range(3), repeat=7):
    B = tuple(tuple(g for g,j in enumerate(owners) if j == i) for i in range(3))
    s = sums(B)
    if any(s[i][i] < floor[i] for i in range(3)):
        continue
    masks = tuple(sum(1<<g for g in b) for b in B)
    results.append((factor(B),masks))
assert len(results) == 13
best = max(a for a,_ in results)
assert best == Fraction(474469,660018)
assert [m for a,m in results if a == best] == [(34,13,80)]
for a,m in sorted(results, reverse=True):
    print(m, a)
print("floor-feasible allocations:",len(results),"maximum factor:",best)
