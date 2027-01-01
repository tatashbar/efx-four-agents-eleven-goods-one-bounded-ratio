#!/usr/bin/env python3
"""Part VII, Chapter 88: the procedure for k-demand agents, with exact fractions.

solve(weights, classes, floors) returns a complete EFX allocation that keeps the
floors, or a transversal that fails for two agents, which shows that the condition
of the theorem does not hold. The second answer does not say that no EFX allocation
exists. examples() runs it on the cyclic examples for 4 to 8 agents and on the
example in which two agents need the same good.
"""
from fractions import Fraction
from itertools import product

def solve(weights, classes, floors):
    W = [[Fraction(x) for x in row] for row in weights]
    F = [Fraction(x) for x in floors]
    C = [list(group) for group in classes]
    n, k = len(W), len(C)
    if n < 1 or k < 1 or len(F) != n:
        raise ValueError("need positive n,k")
    m = len(W[0])
    if any(len(row) != m or any(x < 0 for x in row) for row in W):
        raise ValueError("invalid weights")
    flat = [g for cls in C for g in cls]
    if sorted(flat) != list(range(m)) or any(len(cls) < n for cls in C):
        raise ValueError("partition and class-size premise")
    def value(i, goods):
        return sum(sorted((W[i][g] for g in goods), reverse=True)[:k], Fraction())
    def favorite(i, cls):
        return [max(group, key=lambda g:(W[i][g], -g)) for group in cls]
    def remove(cls, t):
        return [[g for g in group if g != a] for group,a in zip(cls,t)]
    def stranded(rows, i, t, cls):
        rest=remove(cls,t)
        return next((j for j in rows if j != i and value(j,favorite(j,rest)) < F[j]),None)
    for i in range(n):
        if F[i] < sum(sorted(W[i],reverse=True)[:k-1],Fraction()):
            raise ValueError("floor below top-(k-1)")
        if value(i,favorite(i,C)) < F[i]:
            return {"status":"individual_premise_fails","row":i}
    A=[None]*n
    rows=list(range(n))
    while len(rows)>1:
        i=rows[0]
        P=favorite(i,C)
        j=stranded(rows,i,P,C)
        if j is not None:
            Q=favorite(j,C)
            l=stranded(rows,j,Q,C)
            if l is not None:
                # For >=3 rows, a transversal avoiding both choices fails j,l.
                if len(rows)>=3:
                    T=[next(g for g in group if g not in (a,b)) for group,a,b in zip(C,P,Q)]
                else:
                    # Both favorites strand each other. Shared class choice
                    # must avoid that atom; differing choices may use either.
                    T=[next(g for g in group if g!=a) if a==b else a
                       for group,a,b in zip(C,P,Q)]
                assert j!=l and value(j,T)<F[j] and value(l,T)<F[l]
                return {"status":"universal_premise_fails","rows":[j,l],"transversal":T}
            i,P=j,Q
        assert value(i,P)>=F[i]
        A[i]=set(P)
        rows.remove(i)
        C=remove(C,P)
        assert all(value(j,favorite(j,C))>=F[j] for j in rows)
    d=rows[0]
    fixed=set(favorite(d,C))
    A[d]=set(g for group in C for g in group)
    assert value(d,fixed)>=F[d]
    # Guard selection was classwise favorite on all later items.
    # Thus sorted guard weight vectors dominate fixed witness prefixes.
    def prefixes(i, goods):
        vals=sorted((W[i][g] for g in goods),reverse=True)
        return [sum(vals[:s],Fraction()) for s in range(1,k+1)]
    for i in range(n):
        if i!=d:
            assert all(x>=y for x,y in zip(prefixes(i,A[i]),prefixes(i,fixed)))
    steps=0
    while len(A[d])>k:
        veto=None
        for i in range(n):
            if i==d:
                continue
            T=set(sorted(A[d],key=lambda x:(W[i][x],-x),reverse=True)[:k])
            if value(i,T)>value(i,A[i]):
                veto=(i,T)
                break
        if veto is None:
            break
        i,T=veto
        s=len(T&fixed)
        slots=sorted(A[i],key=lambda x:(W[i][x],-x),reverse=True)
        pairs=[(z,g) for z in T-fixed for g in slots[s:] if W[i][z]>W[i][g]]
        assert pairs
        z,g=pairs[0]
        A[i].remove(g); A[i].add(z)
        A[d].remove(z); A[d].add(g)
        steps+=1
        assert fixed<=A[d] and steps<=(n-1)*k*max(0,m-1)
    assert sorted(g for bundle in A for g in bundle)==list(range(m))
    assert all(value(i,A[i])>=F[i] for i in range(n))
    assert all(value(i,A[i])>=value(i,A[j]-{g})
               for i in range(n) for j in range(n) for g in A[j])
    return {"status":"EFX","allocation":[sorted(x) for x in A],"swaps":steps}

def examples():
    # k2 heterogeneous cyclic low rectangles, near-universal, all n=4..8.
    for n in range(4,9):
        classes=[list(range(n)),list(range(n,2*n))]
        W=[]
        for i in range(n):
            row=[10]*(2*n)
            for g in (i,(i+1)%n,n+i,n+(i+2)%n):
                row[g]=1
            W.append(row)
        F=[10]*n
        assert all(sum(W[i][a]+W[i][b]>=F[i] for i in range(n))>=n-1
                   for a,b in product(*classes))
        out=solve(W,classes,F)
        assert out["status"]=="EFX"
        print("cyclic",n,out)
    # Sharp eligibility failure: two agents need same unique a atom.
    n,k=4,3
    classes=[list(range(j*n,(j+1)*n)) for j in range(k)]
    W=[[1]*(n*k) for _ in range(n)]
    W[0][0]=W[1][0]=k+1
    F=[2*k,2*k,k,k]
    out=solve(W,classes,F)
    assert out["status"]=="universal_premise_fails"
    print("two-special premise witness",out)

if __name__=="__main__":
    examples()
