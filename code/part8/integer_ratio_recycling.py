#!/usr/bin/env python3
"""Part VIII, Chapter 106: two weights one and H with an integer H. Three agents and five
goods; the exchange steps of the proof are carried out for every profile.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from itertools import combinations_with_replacement
from collections import deque
from time import monotonic
from math import comb
import sys
N=3;M=5;agents=tuple(range(N))
HS=(2,3,4,7,100000000000000000000000000003)
t0=monotonic()
tested=macros=swaps=0
casecount=[0]*8

def reachpath(G,a,b):
    todo=deque([a]); prev={a:None}
    while todo:
        v=todo.popleft()
        if v==b:
            P=[]
            while v is not None:P.append(v);v=prev[v]
            return P[::-1]
        for w in sorted(G[v]):
            if w not in prev:prev[w]=v;todo.append(w)
    return None

def run(C,H):
    global macros,swaps
    m=len(C);B=[set() for _ in agents];P=set(range(m))
    def value(i,S):return sum(C[g][i] for g in S)
    def U():return tuple(value(i,B[i]) for i in agents)
    def potential():return sum(U()),m-len(P)
    def verify():
        groups=B+[P]
        assert sum(map(len,groups))==m and set().union(*groups)==set(range(m))
        u=U()
        for i in agents:
            for j in agents:
                if i==j:continue
                for g in B[j]:assert u[i]>=value(i,B[j]-{g}),(H,C,B,P,i,j,g)
    def release(i,S):
        assert S<=B[i]
        B[i]-=S;P.update(S)
    def append(i,g):
        assert g in P
        P.remove(g);B[i].add(g)
    def high(g):
        prev=None;old_u=None;neutral=0
        while True:
            u=U()
            i=min((i for i in agents if C[g][i]==H),key=lambda i:(u[i],i))
            if prev is not None:
                assert old_u==u and u[i]<prev
            zero={h for h in B[i] if C[h][i]==0}
            low={h for h in B[i] if C[h][i]==1}
            l=len(low)
            if u[i]<H:
                casecount[0]+=1;release(i,set(B[i]));append(i,g);return neutral
            if l>=H-1:
                casecount[1]+=1
                release(i,zero|set(sorted(low)[:H-1]));append(i,g);return neutral
            if l or zero:
                casecount[2]+=1;release(i,low|zero);append(i,g);return neutral
            if not any(C[g][k]==0 and value(k,B[i])>u[k] for k in agents if k!=i):
                casecount[3]+=1;append(i,g);return neutral
            # pure positive high bundle, old full envier is a strictly lower claimant of old h
            old=sum(u);prev=u[i];old_u=u
            h=min(B[i]);assert C[h][i]==H
            release(i,{h});append(i,g);g=h
            neutral+=1;casecount[4]+=1
            assert neutral<=N-1 and sum(U())==old
            verify()
    def low(g):
        u=U()
        G=[set() for _ in agents];strict=set()
        for i in agents:
            for j in agents:
                if i==j:continue
                D=B[j]|{g}
                if any(u[i]<value(i,D-{d}) for d in D):
                    G[i].add(j)
                    if value(i,B[j])>u[i]:strict.add((i,j))
                    else:assert value(i,B[j])==u[i] and C[g][i]==1
        for i,j in sorted(strict):
            path=reachpath(G,j,i)
            if path is not None:
                cycle=[i]+path[:-1]
                assert len(set(cycle))==len(cycle)
                orig=[set(B[v]) for v in cycle]
                for pos,v in enumerate(cycle):B[v]=orig[(pos+1)%len(cycle)]
                casecount[5]+=1;return
        comp=[];rem=set(agents)
        while rem:
            a=min(rem)
            S={b for b in rem if reachpath(G,a,b) is not None and reachpath(G,b,a) is not None}
            assert S;comp.append(S);rem-=S
        S=min((S for S in comp if not any(j in S for i in agents if i not in S for j in G[i])),
              key=lambda S:min(S))
        j=min(S,key=lambda j:(u[j],j))
        if len(S)>1:
            assert C[g][j]==1
            casecount[6]+=1
            release(j,{h for h in B[j] if C[h][j]==0})
        else:casecount[7]+=1
        append(j,g)
    count=0
    while P:
        if monotonic()-t0>110:
            print('stopped at the time limit',H,tested,macros,swaps,casecount,flush=True);sys.exit(2)
        v=potential();g=min(P)
        if max(C[g])==H:swaps+=high(g)
        else:low(g)
        macros+=1;count+=1
        assert count<=(m+1)**3 and potential()>v,(H,C,B,P,v,potential())
        verify()

for H in HS:
    cols=tuple(tuple(w if s>>i&1 else 0 for i in agents)
               for w in (1,H) for s in range(1,1<<N))
    for m in range(M+1):
        for ids in combinations_with_replacement(range(len(cols)),m):
            if monotonic()-t0>110:
                print('stopped at the time limit',H,tested,macros,swaps,casecount,flush=True);sys.exit(2)
            run(tuple(cols[j] for j in ids),H)
            tested+=1
    print('H',H,'profiles',tested,'macros',macros,'neutral_swaps',swaps,
          'cases',casecount,flush=True)
assert tested==len(HS)*comb(14+M,M)
print('all profiles passed:',tested,macros,swaps,casecount,
      'seconds',monotonic()-t0)
