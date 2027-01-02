#!/usr/bin/env python3
"""Part VIII, Chapter 108: agents who agree on all goods outside a few most-valued ones.
The matching step and the greedy step are carried out on small examples and the EFX
conditions are checked.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import Counter

def opt(a,n,k):
    best=None; covering=None
    for h in product(range(-1,n),repeat=k):
        used=[i for i in h if i>=0]
        if len(set(used))!=len(used): continue
        s=sum(a[i][j] for j,i in enumerate(h) if i>=0)
        if best is None or s>best: best=s
        if len(used)==k and (covering is None or s>covering[0]):
            covering=(s,h)
    return best,covering

def solve(b,w):
    n=len(b); k=len(b[0]); omega=max(w,default=F(0))
    a=[[x-omega for x in row] for row in b]
    best,c=opt(a,n,k)
    if c is None or c[0]!=best: return None
    _,h=c
    # Difference constraints u_i >= u_hj+a_ij-a_hj,j.
    u=[F(0)]*n
    for _ in range(n):
        old=u[:]
        u=[max([old[i]]+[old[r]+a[i][j]-a[r][j] for j,r in enumerate(h)]) for i in range(n)]
    pi=[a[r][j]-u[r] for j,r in enumerate(h)]
    assert all(x>=0 for x in u+pi)
    assert all(u[i]==0 for i in range(n) if i not in h)
    assert all(u[i]+pi[j]>=a[i][j] for i in range(n) for j in range(k))
    assert sum(u)+sum(pi)==best
    V=[b[i]+w for i in range(n)]
    X=[[] for _ in range(n)]
    U=[F(0)]*n
    for j,r in enumerate(h):
        X[r].append(j); U[r]+=b[r][j]
    def check(X,prefix):
        flat=[x for B in X for x in B]
        assert sorted(flat)==sorted(prefix)
        for i in range(n):
            own=sum(V[i][x] for x in X[i])
            assert own==U[i]
            for B in X:
                for g in B:
                    assert own>=sum(V[i][x] for x in B if x!=g)
    prefix=list(range(k))
    check(X,prefix)
    for j in sorted(range(len(w)),key=lambda j:(-w[j],j)):
        r=min(range(n),key=lambda i:(U[i]-u[i],i))
        X[r].append(k+j); U[r]+=w[j];prefix.append(k+j)
        check(X,prefix)
    return X

def main():
    cnt=Counter()
    # Exhaust all small arbitrary shifted-weight cases including uncovered and negative edges.
    for n,k in [(1,0),(1,1),(2,0),(2,1),(2,2),(3,1),(3,2),(2,3)]:
        for z in product(range(3),repeat=n*k):
            b=[[F(z[i*k+j]) for j in range(k)] for i in range(n)]
            for w in ([],[F(0)],[F(1)],[F(2),F(1),F(0)]):
                X=solve(b,w);cnt['exhaustive']+=1;cnt['covered' if X is not None else 'uncovered']+=1
    # deterministic arbitrary favorite-union and globally-small-extras cases
    rng=Random(82716)
    for case in range(400):
        n=1+case%5; m=case%12
        k=min(1+(case//5)%n,m)
        w=[F(rng.randrange(7),1+rng.randrange(4)) for _ in range(m-k)]
        omega=max(w,default=F(0))
        b=[[F(rng.randrange(11),1+rng.randrange(4)) for _ in range(k)] for _ in range(n)]
        if case%2:
            # Every exceptional marker represented by a distinct actual favorite row.
            for i in range(n):
                if k: b[i][i%k]=max([omega]+b[i])+1
        else:
            # Universal smallness; arbitrary winner collisions.
            b=[[omega+x for x in row] for row in b]
        assert solve(b,w) is not None
        cnt['guaranteed']+=1
    assert solve([[F(11),F(1)],[F(1),F(0)]],[F(1)]) is None
    print(dict(sorted(cnt.items())))

if __name__=='__main__': main()
