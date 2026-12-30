#!/usr/bin/env python3
"""Exact finite controls for families A,B,D,H,I,J,L.
These are finite witnesses/identities, not a proof of universal statements.
All arithmetic uses integers or Fraction and no solver.
"""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import ceil
def subsets(n):
    return [frozenset(i for i in range(n) if (s>>i)&1) for s in range(1<<n)]
def allocs(n,m):
    for a in product(range(n),repeat=m):
        yield tuple(frozenset(g for g in range(m) if a[g]==i) for i in range(n))
def val(v,i,S):return sum((v[i][g] for g in S),Q(0))
def efx(v,A):
    return all(val(v,i,A[i])>=val(v,i,B-{g}) for i in range(len(v)) for B in A for g in B)
def fpo(v,A):
    # Positive-weight support feasibility by multiplicative directed cycles.
    # For nonempty EFX bundles with positive values, weights must all be positive.
    n=len(v)
    edge=[[max((v[j][g]/v[i][g] for g in A[i]),default=Q(0)) for j in range(n)] for i in range(n)]
    for k in range(2,n+1):
        for cyc in permutations(range(n),k):
            if cyc[0]!=min(cyc):continue
            p=Q(1)
            for i,j in zip(cyc,cyc[1:]+cyc[:1]):p*=edge[i][j]
            if p>1:return False
    return True
def A_check():
    V=[[100,1,80,40,5,40],[1,100,80,15,25,15]]
    count=0
    for A in allocs(3,6):
        cutoff=[max((val(V,i,B-{g}) for B in A for g in B),default=0) for i in range(2)]
        robust=all(any(all(val(V,i,A[j])>=cutoff[i] for i,j in enumerate(p)) for p in permutations([j for j in range(3) if j!=omit])) for omit in range(3))
        count+=robust
    assert count==0
    print("A: 729 static partitions, none robust PASS")
def B_check():
    m=5;k=2;S=subsets(m);eps=Q(1,1000);d=eps/4
    h={X:Q(sum((g+1)**2 for g in X),100) for X in S if len(X)==k}
    f=lambda X: len(X)-eps*len(X)*(len(X)-1)+(d*h[X] if X in h else 0)
    assert all(f(X)<f(Y) for X in S for Y in S if len(X)<len(Y))
    assert all(f(X|{g})-f(X)>f(Y|{g})-f(Y) for X in S for Y in S if X<Y for g in set(range(m))-Y)
    for X in S:
        Y=frozenset(range(m))-X
        priority=len(Y)>=len(X) and all(f(X)>=f(Y-{g}) for g in Y)
        local=(len(X)==k and all(h[X]>=h[Z] for Z in h if not X&Z))
        assert priority==local
    print("B: exact Kneser reduction and submodularity control PASS")
def D_check():
    for q in (2,3):
        H1,H2=(Q(5,2),Q(9,4)) if q==2 else (Q(7,4),Q(8,5))
        V=[[Q(1)]*q+[H1]*q,[Q(1)]*q+[H2]*q]
        assert not any(efx(V,A) and fpo(V,A) for A in allocs(2,2*q))
        U=[[Q(1)]*q+[Q(q,q-1)]*q for i in range(2)]
        assert any(efx(U,A) and fpo(U,A) for A in allocs(2,2*q))
    q=2;d=Q(1,10);e=Q(1,1000)
    V=[[Q(1)+2*(g+1)*e+(e if g//q==i else 0) for g in range(4)]+[1+d] for i in range(2)]
    assert not any(efx(V,A) and fpo(V,A) for A in allocs(2,5))
    print("D: divisible threshold and nondivisible explicit fPO obstructions PASS")
def H_check():
    # Exact finite mechanism control, complete search over two-agent profiles with m=4.
    rows=list(product((1,2),repeat=4));A=list(allocs(2,4))
    def dictator(V,d):
        return max((X for X in A if efx(V,X)),key=lambda X:(val(V,d,X[d]),val(V,1-d,X[1-d]),tuple(sorted(X[d]))))
    count=0
    for u in rows:
        for w in rows:
            V=[u,w]
            truth=sum(val(V,0,dictator(V,d)[0]) for d in (0,1))
            for lie in rows:
                D=[lie,w]
                dev=sum(val(V,0,dictator(D,d)[0]) for d in (0,1))
                assert 3*dev<=4*truth
                count+=1
    print("H:",count,"exact finite randomized mechanism manipulation checks PASS")
def I_check():
    letters="pqrst"; U=frozenset(letters)
    first=["","q","r","s","qr","qs","p","pq","rs","t","qrs","rp","ps","qt","pqr","rt"]
    order=[frozenset(s) for s in first];order+= [U-s for s in reversed(order)]
    assert len(set(order))==32
    idx={S:i for i,S in enumerate(order)}
    for X in order:
        for Y in order:
            if X<Y: assert idx[X]<idx[Y]
            if X<Y or Y<X or X==Y: pass
            for Z in order:
                if Z&(X|Y):continue
                assert (idx[X]<idx[Y])==(idx[X|Z]<idx[Y|Z])
    lt=[("qs","p"),("pq","rs"),("ps","qt"),("rt","pqs")]
    assert all(idx[frozenset(x)]<idx[frozenset(y)] for x,y in lt)
    assert all(sum(g in x for x,y in lt)==sum(g in y for x,y in lt) for g in letters)
    print("I: 32-subset strict cancelable non-additively representable KPS control PASS")
def J_check():
    m=6;k=3;U=subsets(m);H=frozenset((0,1,2))
    c={T:2-(-1)**(k-len(T)) if T<=H else 2 for T in U}
    def f(S):return sum(c.values())-sum(c[T] for T in U if S<=T)
    assert all(f(S)==2*(2**m-2**(m-len(S)))+(S==H) for S in U)
    assert all(f(X)<f(Y) for X in U for Y in U if len(X)<len(Y))
    assert all(f(X)+f(Y)>=f(X|Y)+f(X&Y) for X in U for Y in U)
    assert max((S for S in U if len(S)==k),key=f)==H
    print("J: exact hidden-set coverage Möbius identity, cardinal priority, submodularity PASS")
def L_check():
    for eps in (Q(1,9),Q(1,20),Q(1,41)):
        target=ceil(1/(4*eps))
        feasible=[]
        for L in range(1,target+1):
            for x in range(1,2*L):
                y=2*L-x
                # a stock 2L, b stock 2L. B owns all b, A only a.
                if x>=y+eps*(2*L-1) and y+4*eps*L>=x-1:feasible.append(L)
        assert min(feasible)==target
    print("L: exact two-type minimum dilation controls PASS")
if __name__=="__main__":
    for fn in (A_check,B_check,D_check,H_check,I_check,J_check,L_check):fn()
    print("Finite controls only; general assertions are proved in manuscript.")
