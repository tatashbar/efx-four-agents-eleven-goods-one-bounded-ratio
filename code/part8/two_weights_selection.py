#!/usr/bin/env python3
"""Part VIII, Chapter 106: three agents, at most five goods of weight one or two, each good
worth its weight or nothing to an agent. Every allocation chosen by the rule is checked for EFX.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from itertools import combinations_with_replacement,product
from fractions import Fraction
from time import monotonic
from math import comb
import sys
t0=monotonic()
N=3
M=5
agents=tuple(range(N))
cols=tuple(tuple(w if s>>i&1 else 0 for i in agents)
           for w in (1,2) for s in range(1,1<<N))
tested=examined=0

def bands(C):
    # Separate Hall-density peeling. The union of all tight minimum
    # subsets is tight by submodularity of neighbor-set size.
    rem=set(agents)
    goods={g for g,c in enumerate(C) if max(c)==2}
    s=[None]*N; bg={}
    while rem:
        S0=tuple(sorted(rem))
        subsets=[{S0[i] for i in range(len(S0)) if mask>>i&1}
                 for mask in range(1,1<<len(S0))]
        def neighbors(S):
            return {g for g in goods if any(C[g][i]==2 for i in S)}
        rho=min(Fraction(len(neighbors(S)),len(S)) for S in subsets)
        U=set().union(*(S for S in subsets if
                        Fraction(len(neighbors(S)),len(S))==rho))
        G=neighbors(U)
        assert len(G)==rho*len(U)
        for i in U:s[i]=rho
        for g in G:bg[g]=rho.numerator//rho.denominator
        rem-=U;goods-=G
    assert not goods
    k=tuple(x.numerator//x.denominator for x in s)
    for g,b in bg.items():
        assert all(k[i]>=b for i in agents if C[g][i]==2)
    for b in set(k):
        assert sum(s[i] for i in agents if k[i]==b)==sum(v==b for v in bg.values())
    return k,bg

def check(C):
    global examined
    k,bg=bands(C)
    cap=tuple(2*x+2 for x in k)
    H=tuple(bg);L=tuple(g for g in range(len(C)) if g not in bg)
    choices=[tuple(i for i in agents if C[g][i]==2 and k[i]==bg[g])
             if g in bg else agents for g in range(len(C))]
    top=None; winners=[]
    for A in product(*choices):
        examined+=1
        h=[sum(A[g]==i for g in H) for i in agents]
        if any(h[i] not in (k[i],k[i]+1) for i in agents):continue
        u=tuple(sum(C[g][i] for g,a in enumerate(A) if a==i) for i in agents)
        rich={i for i in agents if h[i]==k[i]+1}
        P={i for i in agents if i not in rich and u[i]<cap[i]}
        reach=set(P)
        while True:
            new=reach|{A[g] for g in H if any(
                    i in reach and k[i]==k[A[g]] and C[g][i]==2
                    for i in agents)}
            if new==reach:break
            reach=new
        F=rich&reach
        if any(A[g] in F for g in L):continue
        key=(tuple(sorted(min(u[i],cap[i]) for i in agents)),tuple(sorted(u)))
        if top is None or key>top:top=key;winners=[(A,u,F)]
        elif key==top:winners.append((A,u,F))
    assert winners
    # Check EVERY lex-optimal ownership after canonical zero-waste pooling,
    # not just one fortunate optimizer. Pool ties choose lowest row index.
    for A,u,F in winners:
        E=set(agents)-F
        a0=min(E,key=lambda i:(u[i],i))
        assert all(C[g][A[g]]>0 or all(C[g][i]==0 for i in E) for g in L)
        B=list(A)
        for g in L:
            if all(C[g][i]==0 for i in E):B[g]=a0
        assert tuple(sum(C[g][i] for g,a in enumerate(B) if a==i) for i in agents)==u
        for i in agents:
            for j in agents:
                if i==j:continue
                G=[g for g,a in enumerate(B) if a==j]
                for d in G:
                    W=sum(C[g][i] for g in G if g!=d)
                    assert u[i]>=W, (C,k,A,B,u,F,i,j,d,W)

for m in range(M+1):
    for ids in combinations_with_replacement(range(len(cols)),m):
        if monotonic()-t0>110:
            print('stopped at the time limit',tested,examined,flush=True);sys.exit(2)
        C=tuple(cols[j] for j in ids)
        check(C);tested+=1
    print('goods',m,'profiles',tested,'allocations',examined,flush=True)
assert tested==comb(len(cols)+M,M)
assert examined<=tested*N**M
print('all profiles passed:',tested,examined,'seconds',monotonic()-t0)
