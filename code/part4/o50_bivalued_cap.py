"""O50 exact polynomial local-improvement construction for uniform k, ratios<=2.
No solver required. High-set indicators may be personalized.
"""
from fractions import Fraction
from random import Random
from collections import defaultdict
def efx(W,k,A):
    def v(i,S):return sum(sorted((W[i][g] for g in S),reverse=True)[:k])
    return all(v(i,A[i])>=v(i,A[j]-{g}) for i in range(len(A)) for j in range(len(A)) for g in A[j])
def allocate(W,k):
    W=[[Fraction(x) for x in row] for row in W]
    n=len(W);m=len(W[0]);G=set(range(m));k=min(k,max(1,m))
    if not m:return [set() for _ in W]
    if m<=n:return [{i} if i<m else set() for i in range(n)]
    assert all(min(x)>0 and len(set(x))<=2 and max(x)<=2*min(x) for x in W)
    H=[{g for g in G if row[g]>min(row)} for row in W]
    large=m>n*k
    A=[set(range(i*k,(i+1)*k)) for i in range(n)] if large else [set(range(i,m,n)) for i in range(n)]
    F=G-set.union(*A)
    def score(A):
        h=[len(A[i]&H[i]) for i in range(n)]
        return sum(h),-sum(x*x for x in h),-sum(h[i]*len(A[i]) for i in range(n))
    # Polynomial lexicographically increasing integer potential.
    steps=0
    while True:
        old=score(A); found=None
        for i in range(n):
            if found:break
            for j in range(i+1,n):
                if found:break
                for g in sorted(A[i]):
                    if found:break
                    for h in sorted(A[j]):
                        B=[set(s) for s in A];B[i].remove(g);B[j].remove(h);B[i].add(h);B[j].add(g)
                        if score(B)>old:found=(B,F);break
                if not large and not found and len(A[i])!=len(A[j]):
                    donor,rec=(i,j) if len(A[i])>len(A[j]) else (j,i)
                    for g in sorted(A[donor]):
                        B=[set(s) for s in A];B[donor].remove(g);B[rec].add(g)
                        if score(B)>old:found=(B,F);break
        if large and not found:
            for i in range(n):
                if found:break
                for x in sorted(A[i]):
                    if found:break
                    for y in sorted(F):
                        B=[set(s) for s in A];B[i].remove(x);B[i].add(y)
                        if score(B)>old:found=(B,(F-{y})|{x});break
        if not found:break
        A,F=found;steps+=1
    if large:
        host=min(range(n),key=lambda i:len(A[i]&H[i]))
        A[host].update(F)
    assert set.union(*A)==G and sum(map(len,A))==m
    assert efx(W,k,A),(W,k,A)
    assert sum(len(s)>k for s in A)<=1
    return A
if __name__=='__main__':
    rng=Random(50)
    for t in range(360):
        n=rng.randint(2,6);m=rng.randint(1,22);k=rng.randint(1,6)
        W=[]
        for i in range(n):
            lo=Fraction(rng.randint(1,7),rng.randint(1,7));hi=lo*Fraction(rng.randint(4,8),4)
            W.append([rng.choice([lo,hi]) for _ in range(m)])
        allocate(W,k)
    print("360 deterministic exact-rational O50 instances: PASS; EFX and one-bulky property checked.")

def ample_any_ratio(W,k):
    """O50 ample-stock extension, exact integer min-cost flow and deficit graph."""
    from math import ceil
    W=[[Fraction(x) for x in row] for row in W];n=len(W);m=len(W[0])
    assert m>=n*k and k>=1 and all(min(x)>0 and len(set(x))<=2 for x in W)
    H=[{g for g in range(m) if W[i][g]>min(W[i])} for i in range(n)]
    R=[max(row)/min(row) for row in W]
    # Three objective levels: total highs, sorted counts, ratio-priority counts.
    order=sorted(range(n),key=lambda i:(-R[i],i)); pri={i:n-1-t for t,i in enumerate(order)}
    P=n*k+1;B=n+1
    tertiary=[P**pri[i] for i in range(n)]
    L=n*k*max(tertiary)+1;W0=L*(n*k*B**k+1)+1
    # Successive shortest augmenting paths in a finite integral residual network.
    adj=[]
    def node():adj.append([]);return len(adj)-1
    def edge(a,b,cap,cost):
        e=[b,len(adj[b]),cap,cost];rev=[a,len(adj[a]),0,-cost]
        adj[a].append(e);adj[b].append(rev);return e
    s=node(); t=node(); goods=[node() for _ in range(m)]
    highs=[node() for _ in range(n)];lows=[node() for _ in range(n)];rows=[node() for _ in range(n)]
    refs={}
    for g in range(m):
        edge(s,goods[g],1,0)
        for i in range(n):
            refs[g,i]=edge(goods[g],highs[i] if g in H[i] else lows[i],1,0)
    for i in range(n):
        for slot in range(1,k+1):edge(highs[i],rows[i],1,-(W0+L*B**(k-slot)+tertiary[i]))
        edge(lows[i],rows[i],k,0);edge(rows[i],t,k,0)
    for _ in range(n*k):
        d=[None]*len(adj);prev=[None]*len(adj);d[s]=0
        for __ in range(len(adj)-1):
            change=False
            for a,l in enumerate(adj):
                if d[a] is None:continue
                for z,e in enumerate(l):
                    b,_,cap,c=e
                    if cap and (d[b] is None or d[b]>d[a]+c):
                        d[b]=d[a]+c;prev[b]=(a,z);change=True
            if not change:break
        assert d[t] is not None
        b=t
        while b!=s:
            a,z=prev[b]; e=adj[a][z];e[2]-=1;adj[b][e[1]][2]+=1;b=a
    A=[{g for g in range(m) if refs[g,i][2]==0} for i in range(n)]
    assert all(len(x)==k for x in A)
    a=[len(A[i]&H[i]) for i in range(n)];b=min(a); E=[]
    for i in range(n):
        if a[i]==k:continue
        for j in range(n):
            if i==j:continue
            h=len(A[j]&H[j]&H[i])
            if h:E.append((i,j,ceil((h-a[i])*(R[i]-1)-1)))
    D=[0]*n
    for _ in range(n-1):
        dp=D.copy()
        for i,j,w in E:dp[j]=max(dp[j],D[i]+w)
        D=dp
    assert all(D[j]>=D[i]+w for i,j,w in E)
    assert all(D[i]<=(a[i]-b)*(R[i]-1) for i in range(n))
    free=set(range(m))-set.union(*A)
    for i in range(n):
        rem=set(sorted(A[i]-H[i])[:min(k-a[i],D[i])])
        A[i]-=rem;free|=rem
    host=a.index(b);A[host]|=free
    assert set.union(*A)==set(range(m)) and sum(map(len,A))==m
    assert efx(W,k,A),(W,k,A,D)
    return A
if __name__=='__main__':
    rng=Random(1050)
    for t in range(100):
        n=rng.randint(2,5);k=rng.randint(1,4);m=n*k+rng.randint(0,4)
        W=[]
        for i in range(n):
            lo=F=Fraction(rng.randint(1,7),rng.randint(1,7));hi=lo*Fraction(rng.randint(1,28),rng.randint(1,7))
            hi=max(hi,lo)
            W.append([rng.choice([lo,hi]) for _ in range(m)])
        ample_any_ratio(W,k)
    print("100 deterministic exact-rational unrestricted-ratio ample-stock O50 instances: PASS.")

def all_stock_bivalued(W,k):
    """Final O50 theorem: all stock, all nonnegative personalized bivalued weights.
    Fixed weighted high-slot matching, activate one slot at a time; exact
    integer deficit paths and predecessor-closed increments.
    """
    from math import ceil
    W=[[Fraction(x) for x in row] for row in W];n=len(W);m=len(W[0])
    assert n and k>=1 and all(len(r)==m and len(set(r))<=2 and min(r,default=0)>=0 for r in W)
    if m<=n:return [{i} if i<m else set() for i in range(n)]
    k=min(k,m); G=set(range(m))
    # Finite gap-preserving zero-low perturbation.
    V=[]
    for row in W:
        H0=max(row)
        if H0==0: V.append([Fraction(1)]*m)
        elif min(row)==0:V.append([x if x else H0/(2*k+1) for x in row])
        else:V.append(row)
    H=[{g for g in G if row[g]>min(row)} for row in V];R=[max(row)/min(row) for row in V]
    order=sorted(range(n),key=lambda i:(-R[i],i));pri={i:n-1-t for t,i in enumerate(order)}
    P=n*k+1;B=n+1;ter=[P**pri[i] for i in range(n)]
    L=n*k*max(ter)+1;W0=L*(n*k*B**k+1)+1
    def optimum(caps):
        # Bipartite high-only matching, all weights positive and first-level
        # cardinality dominance; successive shortest-path exact mincost.
        adj=[]
        def node():adj.append([]);return len(adj)-1
        def edge(a,b,c,w):
            e=[b,len(adj[b]),c,w];adj[a].append(e);adj[b].append([a,len(adj[a])-1,0,-w]);return e
        s=node();t=node();slots={(i,r):node() for i,c in enumerate(caps) for r in range(1,c+1)}
        goods=[node() for _ in G];refs={}
        for slot,u in slots.items():
            i,r=slot;edge(s,u,1,-(W0+L*B**(k-r)+ter[i]))
            for g in sorted(H[i]): refs[slot,g]=edge(u,goods[g],1,0)
        for g in G:edge(goods[g],t,1,0)
        while True:
            d=[None]*len(adj);prev=[None]*len(adj);d[s]=0
            for _ in range(len(adj)-1):
                change=False
                for a,lst in enumerate(adj):
                    if d[a] is None:continue
                    for z,e in enumerate(lst):
                        b,_,cap,c=e
                        if cap and (d[b] is None or d[b]>d[a]+c):
                            d[b]=d[a]+c;prev[b]=(a,z);change=True
                if not change:break
            if d[t] is None:break
            b=t
            while b!=s:
                a,z=prev[b];e=adj[a][z];e[2]-=1;adj[b][e[1]][2]+=1;b=a
        return {slot:g for (slot,g),e in refs.items() if e[2]==0}
    def activate(old,new,slot):
        if slot not in new:return old
        # Only retain symmetric-difference component containing new slot.
        sd=set(old.items())^set(new.items());adj=defaultdict(set)
        for s,g in sd:adj[('s',s)].add(('g',g));adj[('g',g)].add(('s',s))
        stack=[('s',slot)];seen=set(stack)
        while stack:
            x=stack.pop()
            for y in adj[x]:
                if y not in seen:seen.add(y);stack.append(y)
        ss={x[1] for x in seen if x[0]=='s'}
        out={s:g for s,g in old.items() if s not in ss}
        out.update({s:g for s,g in new.items() if s in ss})
        assert len(set(out.values()))==len(out)
        return out
    def graph(M,t):
        A=[{g for (i,r),g in M.items() if i==j} for j in range(n)]
        a=[len(x) for x in A]; E=[]
        for i in range(n):
            if a[i]>=t:continue
            for j in range(n):
                if i==j:continue
                h=len(H[i]&A[j])
                if h:E.append((i,j,ceil((h-a[i])*(R[i]-1)-1)))
        D=[0]*n
        for _ in range(n-1):
            D0=D.copy()
            for i,j,w in E:D0[j]=max(D0[j],D[i]+w)
            D=D0
        assert all(D[j]>=D[i]+w for i,j,w in E)
        assert all(D[i]<=(a[i]-min(a))*(R[i]-1) for i in range(n))
        N=lambda s:sum(max(a[i],s-D[i]) for i in range(n))
        return A,a,E,D,N(t),N(t+1)
    caps=[1]*n; M=optimum(caps)
    for t in range(1,k+1):
        A,a,E,D,Nlo,Nhi=graph(M,t)
        assert Nlo<=m,(W,k,t,Nlo,Nhi)
        if t==k or m<=Nhi:
            free=sorted(G-set(M.values())); pos=0
            for i in range(n):
                need=max(0,t-D[i]-a[i])
                A[i].update(free[pos:pos+need]);pos+=need
            leftover=free[pos:]
            if t==k:
                host=a.index(min(a));A[host].update(leftover)
            else:
                eligible={i for i in range(n) if a[i]<=t-D[i]}
                pred={j:{i for i,l,w in E if l==j and i in eligible and D[j]==D[i]+w} for j in eligible}
                prefix=[]; todo=set(eligible)
                while todo:
                    i=min(j for j in todo if not(pred[j]&todo))
                    prefix.append(i);todo.remove(i)
                assert len(leftover)<=len(prefix)
                for i,g in zip(prefix,leftover):A[i].add(g)
            assert set.union(*A)==G and sum(map(len,A))==m and sum(len(x)>k for x in A)<=1
            assert efx(W,k,A),(W,k,A,t,D)
            return A
        for i in range(n):
            caps[i]+=1
            M=activate(M,optimum(caps),(i,t+1))
        assert graph(M,t+1)[4]<=Nhi
    raise AssertionError("virtual cap loop did not terminate")
if __name__=='__main__':
    from collections import defaultdict
    rng=Random(2050)
    for t in range(180):
        n=rng.randint(2,5);k=rng.randint(1,5);m=rng.randint(1,21)
        W=[]
        for i in range(n):
            lo=Fraction(rng.randint(0,7),rng.randint(1,7));hi=max(lo,Fraction(rng.randint(0,50),rng.randint(1,7)))
            W.append([rng.choice([lo,hi]) for _ in range(m)])
        all_stock_bivalued(W,k)
    print("180 deterministic exact-rational arbitrary-stock, arbitrary nonnegative bivalued O50 instances: PASS.")
