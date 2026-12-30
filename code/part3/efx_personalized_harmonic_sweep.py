#!/usr/bin/env python3
"""Exact harmonic sweep for positive personalized bivalued EFX + integral PO.
Input to solve: ratios (int/Fraction/string), high[n][m] bool matrix.
Return owners list length m. No optimization solver or PO verification oracle.
"""
from fractions import Fraction as F
from collections import deque
from itertools import product

def ceil(x): return -((-x.numerator)//x.denominator)
def floor(x): return x.numerator//x.denominator

def match_slots(slots, goods, high, initial=None):
    """Maximum bipartite matching. slots = [(agent,slot_index),...]."""
    gm = {} if initial is None else dict(initial)
    sm = {s:g for g,s in gm.items()}
    adj={s:[g for g in goods if high[s[0]][g]] for s in slots}
    def aug(s, seen):
        for g in adj[s]:
            if g in seen: continue
            seen.add(g)
            old=gm.get(g)
            if old is None or aug(old,seen):
                gm[g]=s; sm[s]=g
                return True
        return False
    for s in slots:
        if s not in sm: aug(s,set())
    return gm

def dm(slots,goods,high,gm):
    sm={s:g for g,s in gm.items()}
    reachable=set(s for s in slots if s not in sm)
    todo=deque(reachable)
    seen_goods=set()
    while todo:
        s=todo.popleft()
        for g in goods:
            if not high[s[0]][g] or g in seen_goods: continue
            seen_goods.add(g)
            assert g in gm, "augmenting path in maximum matching"
            other=gm[g]
            if other not in reachable:
                reachable.add(other);todo.append(other)
    return {s[0] for s in reachable}

def greedy_basis(order,H,high):
    basis=[]
    for s in order:
        cand=basis+[s]
        if len(match_slots(cand,H,high))==len(cand):
            basis.append(s)
        if len(basis)==len(H): break
    assert len(basis)==len(H)
    return set(basis)

def path_transfer(donor,receiver,owners,H,high,P):
    """One unit of net high ownership donor -> receiver along simple LL path."""
    prev={donor:None};todo=deque([donor])
    while todo and receiver not in prev:
        u=todo.popleft()
        for g in H:
            if owners[g]!=u: continue
            for v in P:
                if v not in prev and high[v][g]:
                    prev[v]=(u,g);todo.append(v)
    assert receiver in prev, "missing LL alternating path"
    v=receiver; edges=[]
    while v!=donor:
        u,g=prev[v];edges.append((g,v));v=u
    for g,v in edges:owners[g]=v

def singleton_matching(r,high):
    """Max-weight matching to distinct agents; successive shortest augmenting paths."""
    n=len(r);m=len(high[0]) if n else 0
    # Directed residual min-cost flow: source, goods, agents, sink.
    N=n+m+2;src=N-2;sink=N-1;G=[[] for _ in range(N)]
    def add(u,v,c,w):
        G[u].append([v,len(G[v]),c,F(w)])
        G[v].append([u,len(G[u])-1,0,-F(w)])
    for g in range(m):
        add(src,g,1,0)
        for i in range(n): add(g,m+i,1,-(r[i] if high[i][g] else F(1)))
    for i in range(n):add(m+i,sink,1,0)
    for _ in range(m):
        d=[None]*N;pr=[None]*N;d[src]=F(0)
        for __ in range(N-1):
            changed=False
            for u in range(N):
                if d[u] is None:continue
                for k,(v,rv,c,w) in enumerate(G[u]):
                    if c and (d[v] is None or d[u]+w<d[v]):
                        d[v]=d[u]+w;pr[v]=(u,k);changed=True
            if not changed:break
        assert pr[sink] is not None
        v=sink
        while v!=src:
            u,k=pr[v];edge=G[u][k];rv=edge[1]
            edge[2]-=1;G[v][rv][2]+=1;v=u
    return [next(v-m for v,_,c,_ in G[g] if m<=v<m+n and c==0) for g in range(m)]

def solve(ratios,high,trace=None):
    r=list(map(F,ratios));n=len(r);m=len(high[0]) if n else 0
    assert n>=1 and all(x>1 for x in r)
    assert len(high)==n and all(len(z)==m for z in high)
    if not m:return []
    if n==1:return [0]*m
    if m<n:return singleton_matching(r,high)
    goods=list(range(m));owners=[None]*m;q=1
    slots=[(i,1) for i in range(n)]
    gm=match_slots(slots,goods,high)
    P=dm(slots,goods,high,gm);Q=set(range(n))-P
    for g,s in gm.items():owners[g]=s[0]
    def hg():return [g for g in goods if any(high[i][g] for i in P)]
    def remaining():return [g for g in goods if owners[g] is None]
    def stats():
        H=hg();h=[0]*n;mu=r[:]
        edge=[set() for _ in range(n)]
        for g in H:
            j=owners[g];assert j in P and high[j][g]
            h[j]+=1
            edge[j].update(i for i in P if high[i][g])
        for _ in range(n):
            for j in P:
                for i in edge[j]:
                    if mu[j]<mu[i]:mu[i]=mu[j]
        return h,mu,H
    def budget(T):
        h,mu,H=stats();A={};B={}
        for i in P:
            b=mu[i]*h[i]
            A[i]=max(0,ceil(T-1-b));B[i]=max(0,floor(T-b))
            if mu[i]<r[i]:B[i]=min(B[i],ceil(mu[i])-1)
            assert A[i]<=B[i], ("cap interval",T,i,h[i],mu[i],A[i],B[i])
        return A,B,h,mu,H
    def test(T):
        A,B,h,mu,H=budget(T);left=remaining();L=len(left)
        amin=sum(A.values());bmax=sum(B.values())
        if trace is not None:trace.append(("test",q,str(T),L,amin,bmax,tuple(sorted(P))))
        assert L>=amin, ("skipped low interval",q,T,L,amin,bmax)
        if L>bmax:return None
        result=owners[:];cnt=A.copy();extra=L-amin
        for i in sorted(P):
            d=min(extra,B[i]-cnt[i]);cnt[i]+=d;extra-=d
        assert extra==0
        at=0
        for i in sorted(P):
            for g in left[at:at+cnt[i]]:result[g]=i
            at+=cnt[i]
        assert at==L and all(x is not None for x in result)
        return result
    def sweep(start,end):
        H=hg();cap=min(q,m)
        slots=[(i,k) for i in sorted(P) for k in range(1,cap+1)]
        h,_,_=stats()
        basis={(i,k) for i in P for k in range(1,h[i]+1)}
        def wt(s,T):return min(r[s[0]],T/s[1])
        order=sorted(slots,key=lambda s:(-wt(s,start),s not in basis,s[0],s[1]))
        assert greedy_basis(order,H,high)==basis, "not optimal starting harmonic basis"
        points=sorted({r[i]*k for i in P for k in range(1,cap+1)
                       if start<r[i]*k<end})
        event_at=0;T=start
        ans=test(T)
        if ans is not None:return ans
        while T<end:
            # Stable right-side order within exact ties.
            pos={s:k for k,s in enumerate(order)}
            def slope(s):return F(1,s[1]) if T<r[s[0]]*s[1] else F(0)
            want=sorted(order,key=lambda s:(-wt(s,T),-slope(s),pos[s]))
            for k,s in enumerate(want):
                p=order.index(s)
                while p>k:
                    a,b=order[p-1],order[p]
                    assert wt(a,T)==wt(b,T), ("non-tie order",T,a,b)
                    order[p-1],order[p]=b,a;p-=1
                    nb=greedy_basis(order,H,high)
                    if nb!=basis:
                        drop=basis-nb;add=nb-basis
                        assert len(drop)==len(add)==1
                        sa=next(iter(drop));sb=next(iter(add))
                        assert sa[0]!=sb[0]
                        path_transfer(sa[0],sb[0],owners,H,high,P)
                        if trace is not None:trace.append(("exchange",q,str(T),sa,sb))
                        basis=nb
                        ans=test(T)
                        if ans is not None:return ans
            while event_at<len(points) and points[event_at]<=T:event_at+=1
            E=points[event_at] if event_at<len(points) else end
            h,mu,_=stats()
            for i in P:
                base=mu[i]*h[i]
                for d in range(m+2):
                    x=base+d
                    if T<x<E:E=x
            assert E>T
            ans=test((T+E)/2)
            if ans is not None:return ans
            T=E;ans=test(T)
            if ans is not None:return ans
        return None
    while True:
        start=F(q)
        end=F(m)*max(r)+m+2 if q==m+1 else F(q+1)
        ans=sweep(start,end)
        if ans is not None:
            assert verify_efx(ans,r,high)
            assert verify_cap_certificate(ans,r,high,P)
            return ans
        assert q<=m,"sweep crossed final too-few point"
        # Augment Q high matching within residual goods (unit for old P).
        H=set(hg());res=[g for g in goods if g not in H]
        qslots=[(i,k) for i in sorted(Q) for k in range(1,q+1)]
        old={}
        for i in sorted(Q):
            own=[g for g in res if owners[g]==i]
            assert len(own)==q
            for k,g in enumerate(own,1):old[g]=(i,k)
        for i in sorted(Q):
            qslots.append((i,q+1))
            new=match_slots(qslots,res,high,old)
            assert len(new) in (len(old),len(old)+1)
            old=new
            for g in res:owners[g]=old[g][0] if g in old else None
            ans=test(end)
            if ans is not None:
                assert verify_efx(ans,r,high)
                assert verify_cap_certificate(ans,r,high,P)
                return ans
        E=dm(qslots,res,high,old)
        P|=E;Q-=E
        if trace is not None:trace.append(("quota",q+1,tuple(sorted(P)),tuple(sorted(Q))))
        q+=1

def verify_efx(owners,r,high):
    n=len(r);m=len(owners);r=list(map(F,r))
    for i in range(n):
        v=[r[i] if high[i][g] else F(1) for g in range(m)]
        own=sum((v[g] for g in range(m) if owners[g]==i),F(0))
        for j in range(n):
            vals=[v[g] for g in range(m) if owners[g]==j]
            if vals and own<sum(vals,F(0))-min(vals):return False
    return True

def verify_cap_certificate(owners,r,high,P):
    n=len(r);r=list(map(F,r));mu=r[:];l=[0]*n;edges=[set() for _ in r]
    for g,j in enumerate(owners):
        if high[j][g]:
            for i in range(n):
                if high[i][g]:
                    if j not in P and i in P:return False
                    edges[j].add(i)
        else:
            if j not in P or any(high[i][g] for i in P):return False
            l[j]+=1
    for _ in range(n):
        for j in range(n):
            for i in edges[j]:mu[i]=min(mu[i],mu[j])
    return all(mu[i]==r[i] or l[i]<ceil(mu[i]) for i in range(n))

def verify_po_bruteforce(owners,r,high):
    """Small fixture validation only, not used by solve."""
    r=list(map(F,r));n=len(r);m=len(owners)
    def uv(a):
        v=[F(0)]*n
        for g,i in enumerate(a):v[i]+=r[i] if high[i][g] else 1
        return v
    x=uv(owners)
    for a in product(range(n),repeat=m):
        y=uv(a)
        if all(y[i]>=x[i] for i in range(n)) and any(y[i]>x[i] for i in range(n)):return False
    return True

if __name__=="__main__":
    fixtures=[
        # common high2, adjacent and wide-ratio examples
        (["6","3"],[[1,1,0,0],[1,1,0,0]]),
        (["21/10","22/10"],[[1,0,0,0],[1,0,0,0]]),
        (["3","13/2","13/2"],[[1]+[0]*9]*3),
        # heterogeneous masks, same integer interval and mixed rationals
        (["11/5","13/5","17/6"],[[1,0,1,0,0,0],[0,1,1,0,1,0],[1,1,0,1,0,0]]),
        (["2","7/3","11/4","5"],[[1,0,0,1,1,0,0],[0,1,0,1,0,0,1],[1,1,0,0,0,1,0],[0,0,1,0,1,1,0]]),
        (["100","3/2","5"],[[1,0],[1,1],[0,1]]),
        (["2","3","4"],[[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]),
        (["2","7/2","9/2"],[[1,1,1,0,0,0,0],[1,1,0,1,0,0,0],[0,0,1,1,0,1,0]]),
    ]
    total_ex=total_q=0
    for idx,(r,h) in enumerate(fixtures):
        tr=[];a=solve(r,h,tr)
        assert verify_efx(a,r,h) and verify_po_bruteforce(a,r,h)
        ex=sum(x[0]=="exchange" for x in tr);qq=sum(x[0]=="quota" for x in tr)
        total_ex+=ex;total_q+=qq
        print(idx,a,"EFX+PO PASS","exchanges",ex,"quota transitions",qq)
    print("PASS",len(fixtures),"fixtures; exchanges",total_ex,"quota transitions",total_q)

if __name__=="__main__":
    # Explicit event-coverage controls.
    event_fixtures=[
        (["7/5","9/5"],[[1,0,0],[1,0,0]],"exchange"),
        (["2","3","4"],[[0]*7]*3,"quota"),
        (["2","5/2"],[[1,1]+[0]*6,[0]*8],"quota"),
    ]
    for idx,(r,h,event) in enumerate(event_fixtures):
        tr=[];a=solve(r,h,tr)
        assert verify_efx(a,r,h) and verify_po_bruteforce(a,r,h)
        assert any(x[0]==event for x in tr),(idx,event,tr)
        print("boundary",idx,a,"EFX+PO PASS",event,"observed")

