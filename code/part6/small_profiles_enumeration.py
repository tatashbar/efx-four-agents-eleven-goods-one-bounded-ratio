#!/usr/bin/env python3
"""Part VI, Chapters 74, 76 and 77: small profiles, all allocations enumerated.
A check of examples, not a proof. Integer values from a random generator with a fixed seed.
"""
from itertools import product
from random import Random

def allocations(n,m):
    for owners in product(range(n), repeat=m):
        X=[[] for _ in range(n)]
        for g,i in enumerate(owners): X[i].append(g)
        yield tuple(tuple(S) for S in X)

def utilities(w,X):
    return tuple(sum(w[i][g] for g in X[i]) for i in range(len(w)))

def efx(w,X,chore=False):
    n=len(w); own=utilities(w,X)
    for i in range(n):
        for j in range(n):
            if i==j: continue
            if chore:
                rival=sum(w[i][g] for g in X[j])
                for g in X[i]:
                    if own[i]-w[i][g]>rival: return False
            else:
                rival=sum(w[i][g] for g in X[j])
                for g in X[j]:
                    if own[i]<rival-w[i][g]: return False
    return True

def efx_po_exists(w):
    n,m=len(w),len(w[0])
    allocs=list(allocations(n,m))
    U=set(utilities(w,X) for X in allocs)
    for X in allocs:
        if not efx(w,X): continue
        v=utilities(w,X)
        if not any(all(a>=b for a,b in zip(u,v)) and u!=v for u in U):
            return True
    return False

def exists(w,chore=False):
    return any(efx(w,X,chore) for X in allocations(len(w),len(w[0])))

def main():
    rng=Random(20261231)
    k=0
    # Chapter 74: positive personalized bivalued rows, exact integer scales.
    for n,m in [(2,5),(3,5),(3,6),(4,5)]:
        for _ in range(12):
            low=[rng.randint(1,4) for i in range(n)]
            high=[x+rng.randint(1,8) for x in low]
            w=[[rng.choice((low[i],high[i])) for _ in range(m)] for i in range(n)]
            assert efx_po_exists(w),w; k+=1
    print(f'Chapter 74: {k} bounded personalized bivalued profiles, EFX+global PO existence verified by complete allocation enumeration.')
    k=0
    # Chapter 76: normalized common arbitrary real unit-gap represented exactly by integers.
    for levels in [(2,3,5),(3,7,9),(4,9,13),(5,6,9),(2,4,8),(1,2,4)]:
        # Last two are common {1,2,4}.
        for n,m in [(3,6),(4,6)]:
            for _ in range(8):
                scales=[rng.randint(1,4) for i in range(n)]
                w=[[scales[i]*rng.choice(levels) for _ in range(m)] for i in range(n)]
                assert exists(w),w; k+=1
    print(f'Chapter 76: {k} bounded common-trivalued profiles, EFX verified by complete allocation enumeration.')
    # Chapter 77: arbitrary row-specific low singleton and high band, shared LOW allowed.
    k=0
    for m in [3,5,7,8]:
        for _ in range(12):
            ell=[rng.randint(1,4) for _ in range(3)]
            H=[rng.randint(2*e,10*e) for e in ell]
            w=[[rng.choice([ell[i]]+list(range(H[i]-ell[i],H[i]+1))) for _ in range(m)] for i in range(3)]
            assert exists(w,True),w; k+=1
    print(f'Chapter 77: {k} bounded personalized low/high-band chore profiles, EFX verified by complete allocation enumeration.')
if __name__=='__main__':main()
