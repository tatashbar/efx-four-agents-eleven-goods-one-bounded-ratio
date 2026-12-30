#!/usr/bin/env python3
"""Exact rational harmonic sweep for personalized bivalued EFX+integral PO.
Standard library only. Uses explicit goods indexed 0..m-1, agents 0..n-1.
The analytic proof establishes polynomial time; optional fixed tests enumerate
all allocations ONLY to check EFX+integral PO independently.
"""
from fractions import Fraction as Q
from math import ceil, floor
from itertools import product

def augment(slot, matching, neighbors):
    """Add an unmatched slot via breadth-first alternating path."""
    from collections import deque
    assert slot not in matching
    owner={g:s for s,g in matching.items()}
    parent={slot:None}; seen=set(); todo=deque([slot])
    last=None
    while todo and last is None:
        s=todo.popleft()
        for g in neighbors[s[0]]:
            if g in seen:continue
            seen.add(g);old=owner.get(g)
            if old is None:
                last=(s,g);break
            if old not in parent:
                parent[old]=(s,g);todo.append(old)
    if last is None:return False
    s,g=last
    while True:
        matching[s]=g
        if parent[s] is None:break
        s,g=parent[s]
    return True

def greedy_basis(order, neighbors):
    M={}
    for s in order:
        augment(s,M,neighbors)
    return M

def deficient(rows,cap,M,neighbors):
    """Alternating reachable agent closure from all unmatched slots."""
    own={g:s[0] for s,g in M.items()}
    D={i for i in rows if sum((i,k) in M for k in range(1,cap+1))<cap}
    todo=list(D)
    while todo:
        i=todo.pop()
        for g in neighbors[i]:
            assert g in own, ("augmenting path in claimed maximum matching",i,g)
            j=own[g]
            if j not in D:
                D.add(j);todo.append(j)
    return D

def mu_counts(M, ratios, highs):
    n=len(ratios)
    h=[0]*n; reach=[[i==j for j in range(n)] for i in range(n)]
    for (i,k),g in M.items():
        assert g in highs[i]
        h[i]+=1
        for j in range(n):
            if g in highs[j]:reach[i][j]=True
    for k in range(n):
        for i in range(n):
            if reach[i][k]:
                for j in range(n):reach[i][j]|=reach[k][j]
    mu=[min(ratios[j] for j in range(n) if reach[j][i]) for i in range(n)]
    return mu,h

def check_budget(T,P,PM,QM,ratios,highs,m):
    allM={**PM,**QM}
    assert len(set(allM.values()))==len(allM)
    mu,h=mu_counts(allM,ratios,highs)
    leftover=sorted(set(range(m))-set(allM.values()))
    assert all(g not in highs[i] for i in P for g in leftover)
    assert all(g not in highs[i] for i in P for g in QM.values())
    A={};B={}
    for i in P:
        d=T-mu[i]*h[i]
        A[i]=max(0,ceil(d-1))
        B[i]=max(0,floor(d))
        if mu[i]<ratios[i]:B[i]=min(B[i],ceil(mu[i])-1)
        assert A[i]<=B[i], ("interval failure",T,i,mu[i],h[i],A[i],B[i])
    L=len(leftover)
    if sum(A.values())<=L<=sum(B.values()):
        counts=A.copy();rem=L-sum(counts.values())
        for i in sorted(P):
            add=min(rem,B[i]-counts[i]);counts[i]+=add;rem-=add
        assert rem==0
        X=[[] for _ in ratios]
        for (i,k),g in allM.items():X[i].append(g)
        start=0
        for i in sorted(P):
            X[i]+=leftover[start:start+counts[i]];start+=counts[i]
        assert start==L
        return X
    assert L>sum(B.values()), ("skipped low interval",T,L,sum(A.values()),sum(B.values()))
    return None

def harmonic_sweep(start,end,cap,P,PM,QM,ratios,highs,m,stats):
    slots=[(i,k) for i in sorted(P) for k in range(1,cap+1)]
    H=set().union(*(highs[i] for i in P)) if P else set()
    neigh={i:sorted(highs[i]&H) for i in P}
    weight=lambda s,T:min(ratios[s[0]],T/s[1])
    # A current optimal basis is greedy for a weight-sorted, basis-first tie order.
    order=sorted(slots,key=lambda s:(-weight(s,start),s not in PM,s[0],s[1]))
    assert set(greedy_basis(order,neigh))==set(PM)
    critical=sorted({start,end}|{k*r for i,r in enumerate(ratios) if i in P for k in range(1,cap+1) if start<=k*r<=end})
    def budget(T):return check_budget(T,P,PM,QM,ratios,highs,m)
    def swaps(T):
        nonlocal order,PM
        # Within an equal weight, promote slots still linear on the right,
        # leaving all remaining ties in their old relative order.
        target=sorted(order,key=lambda s:(-weight(s,T),0 if T/s[1]<ratios[s[0]] else 1,
                                         Q(1,s[1])*-1 if T/s[1]<ratios[s[0]] else Q(0)))
        for p,want in enumerate(target):
            j=order.index(want)
            while j>p:
                a,b=order[j-1],order[j]
                assert weight(a,T)==weight(b,T)
                order[j-1],order[j]=b,a;j-=1
                new=set(greedy_basis(order,neigh));old=set(PM)
                if new==old:continue
                assert len(old-new)==len(new-old)==1
                donor=next(iter(old-new));rec=next(iter(new-old))
                assert donor[0]!=rec[0]
                assert ratios[donor[0]]==weight(donor,T)==weight(rec,T)
                assert T/rec[1]==weight(rec,T)
                del PM[donor]
                assert augment(rec,PM,neigh)
                assert set(PM)==new
                stats['exchanges']+=1
                X=budget(T)
                if X is not None:return X
        return None
    for index,T in enumerate(critical):
        X=budget(T)
        if X is not None:return X,PM
        X=swaps(T)
        if X is not None:return X,PM
        if index+1==len(critical):break
        U=critical[index+1]
        mu,h=mu_counts({**PM,**QM},ratios,highs)
        events=sorted({mu[i]*h[i]+d for i in P for d in range(m+2) if T<mu[i]*h[i]+d<U})
        for t in events:
            X=budget(t)
            if X is not None:return X,PM
    return None,PM

def solve(ratios,highsets,m,stats=None):
    if stats is None:stats={}
    stats.update(exchanges=0,quota_transitions=0,Q_augments=0,marked_expansions=0)
    ratios=tuple(Q(x) for x in ratios);n=len(ratios)
    highs=tuple(set(h) for h in highsets)
    assert n>=1 and all(r>1 for r in ratios) and all(0<=g<m for H in highs for g in H)
    if n==1:return [list(range(m))]
    if m==0:return [[] for _ in ratios]
    if m<n:
        # Exact polynomial maximum-weight assignment of all goods to distinct agents
        # via successive shortest augmenting paths in a min-cost flow network.
        # Unit flow, rational edge costs, Bellman-Ford on residual arcs.
        N=2+n+m;s=N-2;t=N-1;G=[[] for _ in range(N)]
        def arc(u,v,cap,cost):
            G[u].append([v,cap,Q(cost),len(G[v])])
            G[v].append([u,0,-Q(cost),len(G[u])-1])
        for g in range(m):arc(s,g,1,0)
        for i in range(n):
            arc(m+i,t,1,0)
            for g in range(m):arc(g,m+i,1,-(ratios[i] if g in highs[i] else Q(1)))
        for _ in range(m):
            d=[None]*N;pred=[None]*N;d[s]=Q(0)
            for k in range(N-1):
                changed=False
                for u in range(N):
                    if d[u] is None:continue
                    for e,(v,c,w,rev) in enumerate(G[u]):
                        if c and (d[v] is None or d[u]+w<d[v]):
                            d[v]=d[u]+w;pred[v]=(u,e);changed=True
                if not changed:break
            assert pred[t] is not None
            v=t
            while v!=s:
                u,e=pred[v];z=G[u][e];z[1]-=1;G[v][z[3]][1]+=1;v=u
        X=[[] for _ in ratios]
        for g in range(m):
            for v,c,w,rev in G[g]:
                if m<=v<m+n and c==0:X[v-m].append(g)
        return X
    neighbors={i:sorted(highs[i]) for i in range(n)}
    M=greedy_basis([(i,1) for i in range(n)],neighbors)
    P=deficient(range(n),1,M,neighbors)
    PM={s:g for s,g in M.items() if s[0] in P}
    QM={s:g for s,g in M.items() if s[0] not in P}
    for q in range(1,m+1):
        T=Q(q+1)
        X,PM=harmonic_sweep(Q(q),T,q,P,PM,QM,ratios,highs,m,stats)
        if X is not None:return X
        stats['quota_transitions']+=1
        Qrows=set(range(n))-P
        HP=set(PM.values())
        residual={i:sorted(highs[i]-HP) for i in Qrows}
        # Old Q agents each already have q slots. Try adding all next slots;
        # a failed augment never needs retry once subsequent slots are added.
        for i in sorted(Qrows):
            if augment((i,q+1),QM,residual):
                stats['Q_augments']+=1
                X=check_budget(T,P,PM,QM,ratios,highs,m)
                if X is not None:return X
        E=deficient(Qrows,q+1,QM,residual)
        if E:stats['marked_expansions']+=1
        PM.update({s:g for s,g in QM.items() if s[0] in E})
        QM={s:g for s,g in QM.items() if s[0] not in E};P|=E
        X=check_budget(T,P,PM,QM,ratios,highs,m)
        if X is not None:return X
    assert len(P)==n and not QM
    X,PM=harmonic_sweep(Q(m+1),m*max(ratios)+m+2,m,P,PM,QM,ratios,highs,m,stats)
    assert X is not None
    return X

def verify(ratios,H,m,X,exhaustive=False):
    n=len(ratios);r=tuple(Q(x) for x in ratios)
    assert sorted(g for B in X for g in B)==list(range(m))
    v=lambda i,B:sum((r[i] if g in H[i] else Q(1) for g in B),Q(0))
    own=[v(i,B) for i,B in enumerate(X)]
    assert all(own[i]>=v(i,[x for x in B if x!=g]) for i in range(n) for B in X for g in B)
    if exhaustive:
        for owner in product(range(n),repeat=m):
            u=[Q(0)]*n
            for g,i in enumerate(owner):u[i]+=r[i] if g in H[i] else Q(1)
            assert not (all(u[i]>=own[i] for i in range(n)) and any(u[i]>own[i] for i in range(n)))
    return own

def main():
    fixtures=[
        ((Q(6,5),Q(3,2),Q(9,5)),((0,2,4),(1,2,5),(0,3,5)),6),
        ((Q(5,2),Q(11,4),Q(14,5)),((0,1,4),(1,2,5),(0,3,4)),6),
        ((Q(1001,1000),Q(1002,1000),Q(1003,1000)),((0,2,4),(0,1,5),(1,3,4)),6),
        ((Q(9,8),Q(11,8),Q(13,8),Q(15,8)),((0,1,3),(1,2,4),(0,4,5),(2,5,6)),7),
        ((Q(7,4),Q(5,2),Q(11,4),Q(13,4)),((0,1,3),(1,2,4),(0,4,5),(2,5,6)),7),
        ((Q(1000000000000000000000),Q(2)),((0,1),(0,1)),5),
        ((Q(2),Q(3),Q(5)),((0,),(0,1),(1,)),2),
        ((Q(3,2),Q(5,2),Q(7,2)),((),(),()),7),
        ((Q(5,2),Q(7,2)),((0,),(0,)),4), # forced harmonic slot exchange
        ((Q(3,2),Q(5,2)),(tuple(range(5)),tuple(range(5))),5), # Q augment
        ((Q(3,2),Q(5,2)),((0,),(1,)),5) # mark expansion
    ]
    for ratios,H,m in fixtures:
        stats={}; X=solve(ratios,H,m,stats);u=verify(ratios,H,m,X,exhaustive=True)
        if ratios==(Q(5,2),Q(7,2)) and m==4:assert stats['exchanges']>=1
        if ratios==(Q(3,2),Q(5,2)) and m==5:
            if len(H[0])==5:assert stats['Q_augments']>=1
            else:assert stats['marked_expansions']>=1
        print("ratios",tuple(map(str,ratios)),"allocation",X,"utility",tuple(map(str,u)),"EFX+PO PASS",stats)
    print("Fixed exact harmonic fixtures PASS. General theorem is analytic.")

if __name__=="__main__":
    main()

