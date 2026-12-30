#!/usr/bin/env python3
"""Independent exact finite-fixture replication controls for EFX families C,F,G,K,M,O.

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

def check_C():
    for original,yes in [((1,1,1,1),True),((2,2,2,4),False)]:
        a=tuple(4*x for x in original); B=sum(a)//2; k=len(a); C=100*(4*B+3)
        for one_exception in (False,True):
            if one_exception:
                d1=a+(B+1,B-1,2)+(0,)*(k-3)
                d2=a+(B,B-1,2)+(0,)*(k-3)
            else:
                d1=a+(B+1,B-2,1)+(0,)*(k-3)
                d2=a+(B,B-1,1)+(0,)*(k-3)
            rows,v,c=tables([[C+x for x in d1],[C+x for x in d2]])
            seed=((1<<k)-1,((1<<(2*k))-1)^((1<<k)-1))
            assert is_efx(v,c,seed)
            assert is_ef(v,seed)==(not one_exception)
            assert sum(x!=y for x,y in zip(*rows))==(1 if one_exception else 2)
            U=own(v,seed)
            imp=[A for A in allocations(rows,v,c,U,efx=False) if strict_dom(own(v,A),U)]
            assert bool(imp)==yes
    print("C: exact YES/NO partition controls, one-exception EFX and two-exception EF PASS")

def check_F():
    for K in (1,2,1000):
        rows,v,c=tables([[1000*K+1002,1000*K+1000,1000*K+1001,1000*K],
                         [1000*K+1002,1000*K+1000,1000*K,1000*K+1001],
                         [1000*K+2,1000*K+3,1000*K+1,1000*K]])
        expected={(1,8,6),(4,1,10),(12,1,2),(1,12,2)}
        seen=set(allocations(rows,v,c))
        assert seen==expected
        for A in seen:
            d=lambda i,j:v[i][A[i]]-v[i][A[j]]
            F=d(0,2)+d(1,2)+d(2,0)+d(2,1)
            G=d(2,0)+d(2,1)
            assert 3*K*F+G<0 and 100*K*F+G<0
    print("F: all 81 assignments per K; exactly four supports and strict dual PASS")

def check_G():
    # CGM-adapted three-agent simultaneous-loss lower bound, C=2/5.
    eta=Q(1,20); C=Q(2,5)
    rows,v,c=tables([(8,2,12,2,0,17,1),(5,0,Q(19,2)+eta,Q(9,2)+eta,10,0,1),(0,0,0,0,9+eta,10,1)])
    seed=(mask([1,2,3]),mask([0,4]),mask([5])); assert is_efx(v,c,seed)
    U=own(v,seed); assert U==(16,15,10)
    assert not list(allocations(rows,v,c,[u-C for u in U]))
    # Historical R6 baseline: exact two-protected EFX maps.
    base=[(2251,1695,1699,1,1127,1,3,2830,1),
          (363,24,864,1158,483,460,1,2415,821),
          (2520,302,2467,195,5,1,17,723,251)]
    rows,v,c=tables(base); seed=(192,60,3)
    assert own(v,seed)==(2833,2965,2822) and is_efx(v,c,seed)
    maps=set(allocations(rows,v,c,(0,2965,2822)))
    assert maps=={(124,384,3),(372,136,3),(384,124,3)}
    assert all(v[0][A[0]]==2831 for A in maps)
    # Parametric epsilon replacement and reserve pair at C=100.
    C=100; eps=Q(1,101)
    base=[base[0][:-1]+(eps,),base[1],base[2]]
    rows,v,c=tables(base)
    assert all(v[0][A[0]]<=2831 for A in allocations(rows,v,c,(0,2965,2822)))
    u=(2833,2965,2822)
    assert sum(max(Q(base[i][j])/u[i] for i in range(3)) for j in range(9))<Q(4597,1000)
    ext=[base[0]+(0,0),base[1]+(2965,2965),base[2]+(2822,2822),(0,)*9+(1,1)]
    rows,v,c=tables(ext); seed=(192,60,3,1536)
    assert is_efx(v,c,seed)
    U=own(v,seed)
    floors=[U[i]-C*rows[i][8] for i in range(4)]
    assert not list(allocations(rows,v,c,floors))
    print("G: three-agent lower fixture, exact R6 support, selective epsilon and four-agent C=100 reserve PASS")

def check_K():
    # Sharp n=4 pair-demand seeded approximation counterexample, strictly positive.
    for alpha in (Q(3,5),Q(3,4),Q(1)):
        ep=(alpha-Q(1,2))/2; eta=alpha-Q(1,2); dp=(alpha-Q(1,2))/100
        old=[(1,1,0,0,2+ep,0,eta),(0,0,1,1,0,2+ep,eta),(0,0,Q(1,2)+ep,0,1,0,Q(1,2)+ep),
             (Q(1,2)+ep,0,0,0,0,1,Q(1,2)+ep)]
        rows,v,c=tables([[Q(x)+dp for x in w] for w in old],demand=2)
        seed=(3,12,16,32); assert is_efx(v,c,seed)
        U=own(v,seed); floors=[alpha*u for u in U]
        assert not list(allocations(rows,v,c,floors))
        witness=(mask([0,6]),mask([1,2,3]),16,32)
        assert is_efx(v,c,witness)
    print("K: strict positive pair-demand seeded 1/2 upper controls at 3 alpha values; ordinary EFX witness PASS")

def check_M():
    for r in (1,2,3):
        ep=Q(1,100)
        rows,v,c=tables([(ep/r,)*r+(1-ep,1,1),(Q(3,5)/r,)*r+(Q(3,5),1,1)])
        seed=((1<<(r+1))-1,mask([r+1,r+2])); assert is_efx(v,c,seed)
        dom=po_dominators(rows,v,c,seed); assert dom
        assert all(Q(1,2)<=fairness_factor(v,c,A)<=(1+ep)/(2-ep) for A in dom)
    for n,r in ((3,1),(3,2),(4,1)):
        K=100; g=n-2
        rows,v,c=tables([(1,)*g+(1,1)+(Q(1,10*r),)*r,
                          (K,)*g+(Q(2,5),Q(2,5))+(Q(1,r),)*r,
                          (Q(11,10),)*g+(1,1)+(Q(1,10*r),)*r]+
                          [(10,)*g+(Q(1,10),Q(1,10))+(Q(1,10*r),)*r for _ in range(n-3)])
        seed=(1,mask(range(g+2,g+2+r)),mask([g,g+1]))+tuple(1<<j for j in range(1,g))
        want=(1<<g,seed[1],1|(1<<(g+1)))+seed[3:]
        assert is_efx(v,c,seed)
        dom=po_dominators(rows,v,c,seed)
        # Two a goods are physically identical; both equivalent assignments allowed.
        assert dom and all(own(v,A)==own(v,want) for A in dom)  # physical marker permutations allowed
        assert all(fairness_factor(v,c,A)<=Q(1,K) for A in dom)
    for k in (2,3,4,5):
        delta=Q(1,2*k*(k-1))
        rows,v,c=tables([(Q(1,k),)*k+(1,1),(Q(1,k)+delta,)*k+(1,1)])
        seed=((1<<k)-1,mask([k,k+1])); assert is_efx(v,c,seed)
        dom=po_dominators(rows,v,c,seed)
        assert len(dom)==2 and all(fairness_factor(v,c,A)==Q(k,2*k-1) for A in dom)
    # Nonnegative positive-deletion boundary at three agents, three goods.
    rows,v,c=tables([(Q(11,10),Q(9,10),Q(3,2)),(0,2,1),(1,0,1)],positive_only=True)
    seed=(3,4,0); assert is_efx(v,c,seed)
    assert po_dominators(rows,v,c,seed)==[(5,2,0)]
    assert fairness_factor(v,c,(5,2,0))==0
    print("M: exact weak PO-dominator controls, positive half/zero, two-type sharp n2, nonnegative standard PASS")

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

def check_O():
    # Deterministic fixed nontrivial ratio-separated profiles; enumerate the actual
    # marked-state lex objective, and independently check EFX and integral PO.
    examples=[
        ((Q(2),Q(4),Q(7)),((0,2,4),(1,2,5),(0,3,5)),6),
        ((Q(3,2),Q(5,2),Q(15,4)),((0,1,4),(1,2,5),(0,3,4)),6),
        ((Q(2),Q(5,2),Q(5)),((0,2,4),(0,1,5),(1,3,4)),6),
    ]
    for ratios,highsets,m in examples:
        assert all(ceil(a)<=b for a in ratios for b in ratios if a<b)
        rows,v,c=tables([[r if j in H else 1 for j in range(m)] for r,H in zip(ratios,highsets)])
        n=len(rows); best=None; chosen=None
        for A in allocations(rows,v,c,efx=False,nonempty=True):
            for Pmask in range(1<<n):
                load=valid_loads(rows,ratios,A,bits(Pmask))
                if load is not None and (best is None or load>best):best,chosen=load,A
        assert chosen is not None
        assert is_efx(v,c,chosen)
        U=own(v,chosen)
        assert not any(strict_dom(own(v,A),U) for A in allocations(rows,v,c,U,efx=False))
    # Fixed common-integer MNW method can fail outside the one-gap regime.
    K=2; S=Q(5); m=2*K+4
    rows,v,c=tables([(K,)+(1,)*(m-1),(S,)+(1,)*(m-1),(S,)+(1,)*(m-1)])
    common,h,_=tables([(K,)+(1,)*(m-1)]*3)
    best=-1; best_alloc=[]
    for A in allocations(common,h,h,efx=False,nonempty=True):
        u=own(h,A); prod=u[0]*u[1]*u[2]
        if prod>best:best=prod;best_alloc=[A]
        elif prod==best:best_alloc.append(A)
    assert best_alloc and all(not is_efx(v,c,A) for A in best_alloc)
    print("O: exact finite lex marked-state selection for three separated-ratio profiles; EFX+PO PASS; fixed-common-MNW method limitation PASS")

if __name__=="__main__":
    check_C();check_F();check_G();check_K();check_M();check_O()
    print("All fixed exact replication controls PASS. General statements rest on analytic proofs.")
