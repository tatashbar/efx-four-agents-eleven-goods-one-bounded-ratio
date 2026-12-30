#!/usr/bin/env python3
"""Independent exact finite-fixture replication controls for unrestricted O.

Standard library only; no solver, randomization, floating point or network.
These finite checks replicate explicit examples and the finite lex selector on
small fixed inputs. They do not replace or prove the general analytic theorems.
All goods are distinguishable physical items; masks use bit 0 for the first item.
"""
from fractions import Fraction as Q
from itertools import product, combinations
from math import ceil

def bits(m):
    while m:
        b=m & -m
        yield b.bit_length()-1
        m^=b

def mask(items):
    return sum(1<<j for j in items)

def tables(rows, demand=0, positive_only=False):
    rows=tuple(tuple(Q(x) for x in row) for row in rows)
    m=len(rows[0]); assert rows and all(len(row)==m for row in rows)
    vals=[]; cuts=[]
    for w in rows:
        v=[Q(0)]*(1<<m)
        for s in range(1,1<<m):
            if demand:
                v[s]=sum(sorted((w[j] for j in bits(s)),reverse=True)[:demand],Q(0))
            else:
                b=s & -s
                v[s]=v[s^b]+w[b.bit_length()-1]
        c=[Q(0)]*(1<<m)
        for s in range(1,1<<m):
            c[s]=max((v[s^(1<<j)] for j in bits(s)
                      if not positive_only or w[j]>0),default=Q(0))
        vals.append(v); cuts.append(c)
    return rows,vals,cuts

def own(v,A): return tuple(v[i][s] for i,s in enumerate(A))
def is_efx(v,c,A):
    return all(v[i][A[i]]>=c[i][A[j]] for i in range(len(A)) for j in range(len(A)))
def is_ef(v,A):
    return all(v[i][A[i]]>=v[i][s] for i in range(len(A)) for s in A)
def allocations(rows,v,c,floors=None,efx=True,nonempty=False):
    """Exact complete allocations via disjoint-subset DFS, pruned by floors and mutual cuts."""
    n=len(rows); m=len(rows[0]); full=(1<<m)-1
    floors=tuple(floors) if floors is not None else (Q(0),)*n
    options=[tuple(s for s in range(1 if nonempty else 0,full+1) if v[i][s]>=floors[i])
             for i in range(n)]
    order=sorted(range(n),key=lambda i:len(options[i]))
    A=[None]*n
    def rec(k,remaining):
        if k==n:
            if remaining==0: yield tuple(A)
            return
        i=order[k]
        opts=(remaining,) if k==n-1 else options[i]
        for s in opts:
            if s&~remaining or (nonempty and not s) or v[i][s]<floors[i]: continue
            if efx and any(v[i][s]<c[i][A[j]] or v[j][A[j]]<c[j][s]
                           for j in order[:k]): continue
            A[i]=s
            yield from rec(k+1,remaining^s)
            A[i]=None
    yield from rec(0,full)

def strict_dom(u,w):
    return all(x>=y for x,y in zip(u,w)) and any(x>y for x,y in zip(u,w))

def po_dominators(rows,v,c,seed):
    U=own(v,seed)
    dom=[(A,own(v,A)) for A in allocations(rows,v,c,U,efx=False)]
    return [A for A,u in dom if not any(strict_dom(w,u) for _,w in dom)]

def fairness_factor(v,c,A):
    out=Q(1)
    for i in range(len(A)):
        for j in range(len(A)):
            b=c[i][A[j]]
            if b: out=min(out,v[i][A[i]]/b)
    return out

def valid_loads(rows,ratios,A,P):
    n=len(rows); P=set(P); Qrows=set(range(n))-P
    highs=[sum(rows[i][g]==ratios[i] for g in bits(A[i])) for i in range(n)]
    lows=[A[i].bit_count()-highs[i] for i in range(n)]
    if any(lows[i] for i in Qrows):return None
    low_goods=[g for i in range(n) for g in bits(A[i]) if rows[i][g]==1]
    if any(rows[i][g]!=1 for i in P for g in low_goods):return None
    reach=[[i==j for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            if any(rows[i][g]==ratios[i] and rows[j][g]==ratios[j] for g in bits(A[i])):
                reach[i][j]=True
                if i in Qrows and j in P:return None
    for k in range(n):
        for i in range(n):
            if reach[i][k]:
                for j in range(n):reach[i][j]=reach[i][j] or reach[k][j]
    mu=[min(ratios[j] for j in range(n) if reach[j][i]) for i in range(n)]
    if any(mu[i]<ratios[i] and lows[i]>=ceil(mu[i]) for i in range(n)):return None
    return tuple(sorted(mu[i]*highs[i]+lows[i] if i in P else Q(highs[i]) for i in range(n)))

def check_unrestricted_O():
    # All rows normalized low=1; first four profiles have arbitrary distinct
    # ratios inside a single open integer interval, including very near 1.
    # The fifth mixes four different ratios from multiple overlapping cells.
    examples=[
        ((Q(6,5),Q(3,2),Q(9,5)),((0,2,4),(1,2,5),(0,3,5)),6),
        ((Q(5,2),Q(11,4),Q(14,5)),((0,1,4),(1,2,5),(0,3,4)),6),
        ((Q(1001,1000),Q(1002,1000),Q(1003,1000)),((0,2,4),(0,1,5),(1,3,4)),6),
        ((Q(9,8),Q(11,8),Q(13,8),Q(15,8)),((0,1,3),(1,2,4),(0,4,5),(2,5,6)),7),
        ((Q(7,4),Q(5,2),Q(11,4),Q(13,4)),((0,1,3),(1,2,4),(0,4,5),(2,5,6)),7),
    ]
    for ratios,highsets,m in examples:
        rows,v,c=tables([[r if j in H else 1 for j in range(m)] for r,H in zip(ratios,highsets)])
        n=len(rows); best=None; chosen=None; valid=0; ties=0
        for A in allocations(rows,v,c,efx=False,nonempty=True):
            for Pmask in range(1<<n):
                load=valid_loads(rows,ratios,A,bits(Pmask))
                if load is not None:
                    valid+=1
                    if best is None or load>best:best,chosen,ties=load,A,1
                    elif load==best:
                        ties+=1
        assert chosen is not None
        assert is_efx(v,c,chosen)
        U=own(v,chosen)
        assert not any(strict_dom(own(v,A),U) for A in allocations(rows,v,c,U,efx=False))
        # Independently check every tied maximum; this avoids reliance on tie order.
        for A in allocations(rows,v,c,efx=False,nonempty=True):
            if any(valid_loads(rows,ratios,A,bits(Pmask))==best for Pmask in range(1<<n)):
                assert is_efx(v,c,A)
                U=own(v,A)
                assert not any(strict_dom(own(v,B),U) for B in allocations(rows,v,c,U,efx=False))
        print("ratios",tuple(map(str,ratios)),"valid marked states",valid,"maximizers",ties,
              "winner",chosen,"sorted effective load",tuple(map(str,best)),"EFX+PO PASS")
    print("Unrestricted O: five fixed exact finite controls PASS. General theorem is analytic.")

if __name__=="__main__":
    check_unrestricted_O()

