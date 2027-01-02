#!/usr/bin/env python3
"""Part VIII, Chapter 100: one yes and one no instance of the reductions for EFX with a
lower bound for every agent, enumerated over all allocations.

The same program belongs to the separate text "The Computational Limits of EFX for
Goods and Chores: No FPTAS Unless P = NP", with other names for its functions.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from itertools import product, permutations
from fractions import Fraction
import json
from math import ceil

def n3dm(X,Y,Z,B):
    n=len(X)
    assert len(Y)==len(Z)==n and sum(X)+sum(Y)+sum(Z)==n*B
    assert all(0<a<B for a in X+Y+Z)
    return any(all(X[a[i]]+Y[b[i]]+Z[i]==B for i in range(n))
               for a in permutations(range(n)) for b in permutations(range(n)))

def ranks(seq):
    R=[0]*len(seq)
    for k,j in enumerate(sorted(range(len(seq)),key=lambda j:(seq[j],j)),1):
        R[j]=k
    return R

def promised(X,Y,Z,B):
    n=len(X);L=4*n+2;Bp=L*B
    D0=100*(Bp+(2*n+4)**2+1);C=D0+3*Bp+4*n
    T=3*(C+D0+Bp);H=3*(C+D0)
    rx,ry=ranks(X),ranks(Y)
    # physical X indices 0..n-1, Y n..2n-1; g1,g2,g3,p
    g1,g2,g3,p=range(2*n,2*n+4);m=2*n+4
    W=[]
    for z in Z:
        W.append([3*(C+L*(x+z)+r) for x,r in zip(X,rx)]
                 +[3*(D0+L*y+r) for y,r in zip(Y,ry)]
                 +[T//2-2,T//2-1,T//2+1,H])
    # Two identical further agents; all rows share
    # strict order Y < triggers < X < p. Guard pure values near H/3.
    guard=[H//3+1+r for r in rx]+[H//3-3*n-3+r for r in ry]+[H//3-1,H//3,H//3+1,H]
    W.append(list(guard));W.append(list(guard))
    assert 2*max(guard[:-1])<H
    assert 2*max(guard[:-1])+max(guard[n:2*n])<H
    order=lambda row: sorted(range(m),key=lambda g:row[g])
    assert all(len(set(row))==m and max(row)==row[p]==H and min(row)>0 for row in W)
    assert all(order(row)==order(W[0]) for row in W)
    for i,z in enumerate(Z):
        assert W[i][g2]+W[i][g3]==T
        for j,x in enumerate(X):
            for l,y in enumerate(Y):
                assert W[i][j]+W[i][n+l]>H
                assert (W[i][j]+W[i][n+l]>=T)==(x+y+z>=B)
    floor=[[i,n+i] for i in range(n)]+[[p],[g1,g2,g3]]
    # Regular ordinary witness: two smallest Y + lowest trigger; XX;
    # remaining XY. P p singleton, D two higher triggers.
    yy=sorted(range(n),key=lambda j:(Y[j],j))
    ox=list(range(n))
    efx=[[n+yy[0],n+yy[1],g1],[ox[0],ox[1]]]
    efx += [[ox[k],n+yy[k]] for k in range(2,n)]
    efx += [[p],[g2,g3]]
    return W,H,floor,efx

def bare(X,Y,Z,B,eta=Fraction(1,4)):
    n=len(X);L=4*n+2;Bp=L*B
    D=ceil((10+4/eta)*(Bp+n+1));C=D+3*Bp+4*n;H=C+D+Bp
    rx,ry=ranks(X),ranks(Y)
    p=2*n;m=2*n+1;W=[]
    for z in Z:
        W.append([C+L*(x+z)+r for x,r in zip(X,rx)]
                 +[D+L*y+r for y,r in zip(Y,ry)]+[H])
    W.append([H//2-(2*n-(n+r)+1) for r in rx]
             +[H//2-(2*n-r+1) for r in ry]+[H])
    order=lambda row:sorted(range(m), key=lambda g:row[g])
    assert all(len(set(row))==m and min(row)>0 and max(row)==row[p]==H for row in W)
    assert all(order(row)==order(W[0]) for row in W)
    assert all(abs(Fraction(v)-Fraction(H,2))<eta*Fraction(H,2)
               for row in W for v in row[:-1])
    efx=[[i,n+i] for i in range(n)]+[[p]]
    return W,H,efx

def enumerate_exact(W,H,cap=None,efx_witness=None,floor_witness=None):
    N=len(W);m=len(W[0]);M=(1<<m)-1
    bits=[tuple(g for g in range(m) if s>>g&1) for s in range(1<<m)]
    V=[[sum(sorted((row[g] for g in bb),reverse=True)[:cap]) for bb in bits] for row in W]
    def masks(A):
        assert len(A)==N and sorted(g for B in A for g in B)==list(range(m))
        return tuple(sum(1<<g for g in B) for B in A)
    def vals(a):return [V[i][a[i]] for i in range(N)]
    def E(a,u):
        return all(u[i]>=V[i][a[j]^(1<<g)] for i in range(N) for j in range(N) if i!=j for g in bits[a[j]])
    if efx_witness is not None:
        a=masks(efx_witness);assert E(a,vals(a))
    if floor_witness is not None:
        a=masks(floor_witness);assert min(vals(a))>=H
    total=floors=efx=both=0;best=-1;bestmask=None
    for owners in product(range(N),repeat=m):
        aa=[0]*N
        for g,i in enumerate(owners):aa[i]|=1<<g
        a=tuple(aa);u=vals(a);total+=1
        fl=min(u)>=H
        if fl:floors+=1
        if E(a,u):
            efx+=1
            if fl:both+=1
            if min(u)>best:best=min(u);bestmask=a
    return {"N":N,"m":m,"H":H,"cap":cap,"total":total,"floors":floors,
            "EFX":efx,"both":both,"egalitarian_EFX_optimum":best,
            "bestmask":bestmask}

def main():
    for name,X,Y,Z,B in [("YES",[1,1],[1,2],[1,2],4),("NO",[1,1],[1,3],[1,1],4)]:
        yes=n3dm(X,Y,Z,B);assert yes==(name=="YES")
        W,H,F,E=promised(X,Y,Z,B)
        result=enumerate_exact(W,H,efx_witness=E,floor_witness=F)
        assert result["floors"]>0 and result["EFX"]>0
        assert bool(result["both"])==yes
        assert (result["egalitarian_EFX_optimum"]==H) if yes else (result["egalitarian_EFX_optimum"]<H)
        print(json.dumps({"case":name,"scope":"both-requirements-met-separately",**result},sort_keys=True),flush=True)
        W,H,E=bare(X,Y,Z,B)
        for cap in (None,2):
            result=enumerate_exact(W,H,cap=cap,efx_witness=E)
            assert bool(result["both"])==yes and bool(result["floors"])==yes
            assert result["EFX"]>0
            print(json.dumps({"case":name,"scope":"smallest-number-of-goods",**result},sort_keys=True),flush=True)
if __name__=="__main__":
    main()
