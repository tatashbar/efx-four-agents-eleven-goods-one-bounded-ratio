#!/usr/bin/env python3
"""Part VIII, Chapter 104: the randomized rule with fixed bundle sizes, on small cases.

For every profile of types and every joint change of reports the program checks that no
coalition gains.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import product, combinations
from collections import deque
from math import lcm
from time import monotonic
import json, sys, platform

START=monotonic()
CAP=110
def guard():
    if monotonic()-START>CAP:
        print('stopped at the time limit',flush=True)
        raise SystemExit(2)

def flow(rows, goods, masks, target):
    # target is dict row->Fraction. Source to goods and goods to row each cap 1.
    # Returns exact mass matrix dict; raises if row targets not all met.
    D=lcm(*(target[i].denominator for i in rows))
    src=('s',0); snk=('t',0); adj={}; cap={}
    def edge(u,v,c):
        adj.setdefault(u,[]).append(v); adj.setdefault(v,[]).append(u)
        cap[u,v]=c; cap[v,u]=0
    for g in goods:
        G=('g',g); edge(src,G,D)
        for i in rows:
            if masks[i]>>g & 1: edge(G,('r',i),D)
    for i in rows:
        v=target[i]*D
        assert v.denominator==1
        edge(('r',i),snk,int(v))
    while True:
        prev={src:None}; Q=deque([src])
        while Q and snk not in prev:
            u=Q.popleft()
            for v in adj.get(u,[]):
                if v not in prev and cap[u,v]>0:
                    prev[v]=u; Q.append(v)
        if snk not in prev: break
        v=snk; delta=10**9
        while prev[v] is not None:
            u=prev[v]; delta=min(delta,cap[u,v]); v=u
        assert delta>0
        v=snk
        while prev[v] is not None:
            u=prev[v]; cap[u,v]-=delta; cap[v,u]+=delta; v=u
    assert all(cap[('r',i),snk]==0 for i in rows)
    return {(i,g):F(cap.get((('r',i),('g',g)),0),D)
            for i in rows for g in goods}

def alloc(masks,m,quo):
    n=len(masks); rows=list(range(n)); goods=list(range(m))
    X=[[F(0) for g in goods] for i in rows]; h=[F(0)]*n
    levels=[]
    while rows:
        guard(); best=None; bs=None; bg=None
        for k in range(1,len(rows)+1):
            for sub in combinations(rows,k):
                union=[g for g in goods if any(masks[i]>>g & 1 for i in sub)]
                val=F(len(union))/sum(quo[i] for i in sub)
                if best is None or val<best or (val==best and len(sub)>len(bs)):
                    best=val; bs=list(sub); bg=union
        if best>=1:
            bs=list(rows); bg=list(goods); level=F(1)
        else:
            level=best
        assert not levels or level>=levels[-1]
        levels.append(level)
        target={i:quo[i]*level for i in bs}
        Z=flow(bs,bg,masks,target)
        for i in bs:
            h[i]=target[i]
            for g in bg: X[i][g]=Z[i,g]
        if level==1: break
        assert all(sum(Z[i,g] for i in bs)==1 for g in bg)
        rows=[i for i in rows if i not in bs]
        goods=[g for g in goods if g not in bg]
    D=sum(quo[i]-h[i] for i in range(n))
    for g in range(m):
        rem=1-sum(X[i][g] for i in range(n))
        assert rem>=0
        if rem:
            assert D>0
            for i in range(n):
                X[i][g]+=rem*(quo[i]-h[i])/D
    assert all(sum(X[i][g] for i in range(n))==1 for g in range(m))
    assert all(sum(X[i])==quo[i] for i in range(n))
    assert all(sum(X[i][g] for g in range(m) if masks[i]>>g&1)==h[i] for i in range(n))
    # Exact check of weighted envy-freeness and of the prices on every used pair.
    weight=[F(1) if h[i]<quo[i] else F(1,2) for i in range(n)]
    for g in range(m):
        vals=[weight[i]*(1+(masks[i]>>g&1)) for i in range(n)]
        assert all(not X[i][g] or vals[i]==max(vals) for i in range(n))
    for i in range(n):
        own=F(h[i],quo[i])
        for j in range(n):
            vis=sum(X[j][g] for g in range(m) if masks[i]>>g&1)
            assert own>=vis/quo[j]
    # Cache every possible actual mask high utility on each row; sizes fixed.
    return [[sum(X[i][g] for g in range(m) if t>>g&1)
             for t in range(1<<m)] for i in range(n)]

def case(n,m,quo):
    profiles=list(product(range(1<<m),repeat=n))
    M={p:alloc(p,m,quo) for p in profiles}
    total=0
    for p in profiles:
        guard(); old=[M[p][i][p[i]] for i in range(n)]
        for q in profiles:
            changed=[i for i in range(n) if p[i]!=q[i]]
            if not changed: continue
            total+=1
            new=[M[q][i][p[i]] for i in range(n)]
            if all(new[i]>=old[i] for i in changed) and any(new[i]>old[i] for i in range(n)):
                print('VIOLATION',n,m,quo,p,q,old,new,flush=True)
                raise SystemExit(1)
    print('PASS',n,m,','.join(str(x) for x in quo),len(profiles),total,flush=True)
    return total

if __name__=='__main__':
    print('PYTHON',platform.python_version(),flush=True)
    total=case(3,3,[F(1)]*3)
    total+=case(3,3,[F(1,2),F(1),F(3,2)])
    total+=case(4,2,[F(1,2)]*4)
    print('all changes of reports checked:',total,'SECONDS',monotonic()-START,flush=True)
