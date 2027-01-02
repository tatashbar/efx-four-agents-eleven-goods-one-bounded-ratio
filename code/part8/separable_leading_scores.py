#!/usr/bin/env python3
"""Part VIII, Chapter 108: the version with a leading value and a separate remainder, which
includes values that are not additive, on small examples.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import Counter

def opt(a,ok,n,k):
    best=None; cover=None
    for h in product(range(-1,n),repeat=k):
        used=[r for j,r in enumerate(h) if r>=0]
        if len(set(used))!=len(used): continue
        if any(r>=0 and not ok[r][j] for j,r in enumerate(h)): continue
        s=sum(a[r][j] for j,r in enumerate(h) if r>=0)
        if best is None or s>best: best=s
        if len(used)==k and (cover is None or s>cover[0]): cover=(s,h)
    return best,cover

def solve(b,w,phi,psi):
    n=len(b); k=len(b[0]); m=k+len(w)
    omega=max(w,default=F(0)); phio=phi(omega)
    a=[[phi(x)-phio for x in row] for row in b]
    ok=[[x>=omega for x in row] for row in b]
    best,c=opt(a,ok,n,k)
    if c is None or c[0]!=best: return None
    _,h=c
    u=[F(0)]*n
    for _ in range(n):
        old=u[:]
        u=[max([old[i]]+[old[r]+a[i][j]-a[r][j] for j,r in enumerate(h) if ok[i][j]]) for i in range(n)]
    pi=[a[r][j]-u[r] for j,r in enumerate(h)]
    assert all(x>=0 for x in u+pi)
    assert all(u[i]==0 for i in range(n) if i not in h)
    # Check both permitted and excluded edges: excluded automatically covered by phio.
    assert all(phi(b[i][j])<=u[i]+pi[j]+phio for i in range(n) for j in range(k))
    assert sum(u)+sum(pi)==best
    assert all(ok[r][j] for j,r in enumerate(h))
    V=[row+w for row in b]
    X=[[] for _ in range(n)]
    def val(i,B):
        if not m: return F(0)
        x=sorted([V[i][j] for j in B],reverse=True)+[F(0)]*(m-len(B))
        return phi(x[0])+psi(x[1:])
    def check(prefix):
        assert sorted(j for B in X for j in B)==sorted(prefix)
        for i in range(n):
            own=val(i,X[i])
            for B in X:
                for g in B: assert own>=val(i,[j for j in B if j!=g])
    for j,r in enumerate(h): X[r].append(j)
    prefix=list(range(k));check(prefix)
    for p in sorted(range(len(w)),key=lambda p:(-w[p],p)):
        r=min(range(n),key=lambda i:(val(i,X[i])-u[i],i))
        X[r].append(k+p);prefix.append(k+p);check(prefix)
    return X

def funcs(mode,m):
    # φ choices include flat zero and saturated, and nonlinear leading.
    phis=[lambda t:t,lambda t:F(0),lambda t:min(t,F(1)),lambda t:t*t]
    if mode<4:
        # top-k demand for k=1,2,3 or all coordinates, using common linear φ
        q=[1,2,3,m][mode]
        return phis[0],lambda y:sum(y[:max(0,q-1)])
    phi=phis[(mode-4)%4]
    if mode<8:
        # Common OWA tail with varying nonnegative weights, including zero.
        return phi,lambda y:sum(F((j+1)%4,2)*x for j,x in enumerate(y))
    # Nonlinear monotone separable tail with interactions.
    return phi,lambda y:sum(x*x for x in y)+sum(x*z for x,z in zip(y,y[1:]))

def main():
    cnt=Counter()
    # Exhaustive small unrestricted raw marker matrices; coverage can genuinely fail.
    for n,k in [(1,0),(1,1),(2,0),(2,1),(2,2),(2,3),(3,1),(3,2)]:
        for z in product(range(3),repeat=n*k):
            b=[[F(z[i*k+j]) for j in range(k)] for i in range(n)]
            for w in ([],[F(0)],[F(2),F(1),F(0)]):
                for mode in (0,2,5,6,11):
                    phi,psi=funcs(mode,k+len(w))
                    X=solve(b,w,phi,psi)
                    cnt['exhaustive']+=1;cnt['covered' if X is not None else 'uncovered']+=1
    # Rational actual raw favorites; designated distinct representative for every marker.
    rng=Random(55681)
    for case in range(240):
        n=1+case%5; m=case%12
        k=min(1+(case//5)%n,m)
        w=[F(rng.randrange(7),1+rng.randrange(4)) for _ in range(m-k)]
        omega=max(w,default=F(0))
        b=[[F(rng.randrange(11),1+rng.randrange(4)) for _ in range(k)] for _ in range(n)]
        for i in range(n):
            if k: b[i][i%k]=max([omega]+b[i])+1
        for mode in range(12):
            phi,psi=funcs(mode,m)
            assert solve(b,w,phi,psi) is not None
            cnt['guaranteed']+=1
    # φ=0 allows unqualified edges to tie in unrestricted matching, but restriction excludes them.
    b=[[F(0),F(2)],[F(2),F(0)]]; w=[F(1),F(1),F(0)]
    phi,psi=funcs(5,5)
    assert solve(b,w,phi,psi) is not None
    # Raw coverage fails although unrestricted φ=0 permits arbitrary matching.
    b=[[F(0),F(2)],[F(0),F(2)]]
    assert solve(b,w,phi,psi) is None
    print(dict(sorted(cnt.items())))
if __name__=='__main__': main()
