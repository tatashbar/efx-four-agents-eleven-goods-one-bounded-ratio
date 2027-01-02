#!/usr/bin/env python3
"""Part VIII, Chapter 103: goods of one weighted type and chores of one weighted type.

The program checks twelve examples for the conditions under which an EFX and fractionally
Pareto optimal allocation exists. With --exhaustive it also goes through a grid of 450 cases.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
import argparse, time, sys

def compositions(m,n):
    if n==1:
        yield (m,)
    else:
        for a in range(m+1):
            for tail in compositions(m-a,n-1):
                yield (a,)+tail

def literal_efx(A,rs):
    # Unit-copy counts expanded to signed values; tests every deletion.
    for i,r in enumerate(rs):
        own = [F(1)]*A[i][0]+[-r]*A[i][1]
        for j,(g,c) in enumerate(A):
            if i==j: continue
            rival=[F(1)]*g+[-r]*c
            u,v=sum(own,F(0)),sum(rival,F(0))
            for x in own:
                if x<0 and u-x<v: return False
            for x in rival:
                if x>0 and u<v-x: return False
    return True

def weighted_support(A,rs):
    # Select and check a supporting price/weight system.
    # In a two-ray model support forces every mixed owner to have equal
    # ratio, which must be the global minimum: any smaller-ratio row
    # would require a weight simultaneously >1 (chores) and <=1 (goods).
    # Test literal weighted utility of each owned unit against all bidders.
    mixed={r for (g,c),r in zip(A,rs) if g and c}
    if len(mixed)>1: return False
    s=next(iter(mixed)) if mixed else min(rs)
    weights=[]
    for (g,c),r in zip(A,rs):
        if g: lam=F(1)
        elif c: lam=s/r
        else:
            if s>r: return False
            lam=(F(1)+s/r)/2
        weights.append(lam)
    for (g,c),r,lam in zip(A,rs,weights):
        if g and any(lam<z for z in weights): return False
        if c and any(lam*r>z*t for z,t in zip(weights,rs)): return False
    return True

def brute(G,C,rs):
    for gs in compositions(G,len(rs)):
        for cs in compositions(C,len(rs)):
            A=list(zip(gs,cs))
            if literal_efx(A,rs) and weighted_support(A,rs): return A
    return None

def solve(G,C,rs):
    n=len(rs); r=min(rs)
    P=[i for i,t in enumerate(rs) if t==r]
    D=[i for i,t in enumerate(rs) if t>r]
    vals=sorted({F(g)-r*c for g in range(G+1) for c in range(C+1)})
    trims=sorted({F(g-1)-r*c for g in range(1,G+1) for c in range(C+1)})
    for mode,stock in [('good',G),('chore',C)]:
        for d in (range(stock+1) if D else [0]):
            fixed={}
            if D:
                q,b=divmod(d,len(D))
                order=sorted(D,key=lambda i:rs[i],reverse=(mode=='chore'))
                for rank,i in enumerate(order):
                    a=q+(rank<b)
                    fixed[i]=(a,0) if mode=='good' else (0,a)
            remG=G-d if mode=='good' else G
            remC=C-d if mode=='chore' else C
            for U,T in product(vals,trims):
                if any(F(g)-r*c>U or (g>0 and F(g-1)-r*c>T)
                       for g,c in fixed.values()): continue
                allowed=[]
                for g in range(remG+1):
                    for c in range(remC+1):
                        u=F(g)-r*c
                        if u>U or u<T or (g and u-1>T) or (c and u+r<U):
                            continue
                        ok=True
                        for i,(a,b) in fixed.items():
                            s=rs[i]; own=F(a)-s*b; other=F(g)-s*c
                            if g and own<other-1: ok=False; break
                            if b and own+s<other: ok=False; break
                        if ok: allowed.append((g,c))
                layer={(0,0):None}
                for _ in P:
                    nxt={}
                    for (a,b) in layer:
                        for g,c in allowed:
                            z=a+g,b+c
                            if z[0]<=remG and z[1]<=remC and z not in nxt:
                                nxt[z]=(layer[(a,b)],(g,c))
                    layer=nxt
                    if not layer: break
                if (remG,remC) in layer:
                    chain=layer[(remG,remC)]
                    A=[None]*n
                    for i,v in fixed.items(): A[i]=v
                    for i in reversed(P):
                        chain,v=chain
                        A[i]=v
                    assert chain is None
                    assert sum(g for g,c in A)==G and sum(c for g,c in A)==C
                    assert literal_efx(A,rs) and weighted_support(A,rs)
                    return A
    return None

def check(G,C,rs,expected=None):
    a=solve(G,C,rs); b=brute(G,C,rs)
    assert (a is not None)==(b is not None),(G,C,rs,a,b)
    if expected is not None: assert (a is not None)==expected
    return a

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('--exhaustive',action='store_true')
    args=parser.parse_args(); start=time.monotonic()
    fixtures=[
      (2,2,[F(1,10),F(1,5)],False),
      (2,2,[F(1,10),F(1,2)],True),
      (2,2,[F(2),F(3)],True),
      (2,2,[F(21,10),F(3)],False),
      (2,2,[F(1,10),F(1,10)],True),
      (2,2,[F(1,10),F(1,5),F(1,3)],False),
      (2,2,[F(3),F(3),F(4)],True),
      (2,2,[F(2),F(1),F(3)],True),
      (2,1,[F(1,10),F(1,5),F(1,4)],True),
      (1,2,[F(2),F(3),F(4)],True),
      (3,3,[F(1,3),F(1,3),F(2)],None),
      (4,3,[F(1,2),F(1),F(1),F(2)],None),
    ]
    for G,C,rs,e in fixtures: check(G,C,rs,e)
    print('examples passed:',len(fixtures),flush=True)
    if args.exhaustive:
        grid=[F(1,3),F(1,2),F(1),F(2),F(3)]
        tests=feasible=0
        for n in (2,3):
            for rs in combinations_with_replacement(grid,n):
                for G,C in product(range(1,4),repeat=2):
                    if time.monotonic()-start>45:
                        print('stopped at the time limit',tests,feasible,flush=True); return 2
                    a=check(G,C,rs)
                    tests+=1; feasible+=a is not None
        assert tests==450
        print('grid passed:',tests,feasible,flush=True)
    print('PYTHON',sys.version.split()[0],'ELAPSED',time.monotonic()-start)
    return 0
if __name__=='__main__': raise SystemExit(main())
