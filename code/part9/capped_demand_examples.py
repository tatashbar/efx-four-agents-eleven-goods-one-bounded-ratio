#!/usr/bin/env python3
"""Part IX, Chapters 150 to 155: small examples with agents who value a bundle at its two
best goods. The allocations of the proofs are built and their EFX, PMMS and GMMS factors and
Pareto optimality are checked; the examples that reach the limits are enumerated.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, permutations, combinations
import platform

class Row:
    def __init__(self, weights, pair=None):
        self.w=tuple(map(F,weights)); self.m=len(weights)
        self.pair=pair
        self.val=[F(0)]*(1<<self.m)
        for s in range(1,1<<self.m):
            a=[i for i in range(self.m) if s>>i&1]
            z=max(self.w[i] for i in a)
            for i,j in combinations(a,2):
                z=max(z,F(pair(self.w[i],self.w[j])) if pair else self.w[i]+self.w[j])
            self.val[s]=z
        self.mu=lru_cache(None)(self._mu)
    def _mu(self,s,k):
        if k==1:return self.val[s]
        if k>s.bit_count():return F(0)
        bit=s&-s; ans=F(0); u=s
        while u:
            if u&bit and (s^u).bit_count()>=k-1:
                ans=max(ans,min(self.val[u],self.mu(s^u,k-1)))
            u=(u-1)&s
        return ans

def masks(groups):
    return tuple(sum(1<<i for i in g) for g in groups)

def allocs(n,m):
    for owners in product(range(n),repeat=m):
        x=[0]*n
        for g,i in enumerate(owners):x[i]|=1<<g
        yield tuple(x)

def utility(rows,x):
    return tuple(r.val[s] for r,s in zip(rows,x))

def clipped(u,b):
    return min(F(1),u/b) if b else F(1)

def fair(rows,x):
    n=len(rows); e=p=g=F(1)
    for i,r in enumerate(rows):
        u=r.val[x[i]]
        for j,s in enumerate(x):
            if i==j:continue
            for a in range(r.m):
                if s>>a&1:e=min(e,clipped(u,r.val[s^(1<<a)]))
            p=min(p,clipped(u,r.mu(x[i]|s,2)))
        for c in range(1<<n):
            if not(c>>i&1):continue
            s=sum(x[j] for j in range(n) if c>>j&1)
            g=min(g,clipped(u,r.mu(s,c.bit_count())))
    return e,p,g

def profiles(rows):
    return [(x,utility(rows,x)) for x in allocs(len(rows),rows[0].m)]

def dominates(u,v):
    return u!=v and all(a>=b for a,b in zip(u,v))

def po(rows,x,allp=None):
    u=utility(rows,x)
    return not any(dominates(v,u) for _,v in (profiles(rows) if allp is None else allp))

def nonloss(rows,seed):
    p=profiles(rows); u=utility(rows,seed)
    d=[(x,v) for x,v in p if all(a>=b for a,b in zip(v,u))]
    z=[(x,v) for x,v in d if not any(dominates(w,v) for _,w in d)]
    return len(d),len(z),max(fair(rows,x)[2] for x,_ in z)

def show(tag,*args):
    print(tag, *args)

def binary_smoke():
    # Fixed patterns: p index zero; actual heads coordinate monotone.
    tests=[
      ([[8,3,1,3,1,3],[5,1,4,1,4,1],[4,3,3,1,1,3]],0),
      ([[4,3,1,3,1,3,1],[6,2,5,2,5,2,5],[4,4,1,1,4,1,4]],1),
      ([[6,3,1,3,1,3,1],[5,2,4,2,4,2,4],[4,3,3,1,1,3,1],[7,4,1,4,4,1,1]],1)
    ]
    for W,kind in tests:
        head=(lambda a,b:max(a,b)+min(a,b)**2) if kind==0 else (lambda a,b:max(a,b,3*((a+b+2)//3)))
        rows=[Row(w,head) for w in W]
        count=0
        for x in allocs(len(rows),len(W[0])):
            count+=1
            if fair(rows,x)==(1,1,1):break
        else:raise AssertionError("no exact witness in small example")
        show("nonlinear_binary_smoke",len(rows),len(W[0]),"checked",count,"witness",x,"fair",fair(rows,x))

def opposite(weights):
    n=len(weights);m=len(weights[0]);rows=[Row(w) for w in weights]
    t=max(0,2*n-m)
    slots=[]
    for j in range(n):
        k=2*n-1-j
        slots.append((1<<j)|((1<<k) if k<m else 0))
    def qualify(i,s):return s.bit_count()==1 or not t<n or rows[i].val[s]>=rows[i].w[t]
    q=[x for x in permutations(slots) if all(qualify(i,s) for i,s in enumerate(x))]
    options=q if q else list(permutations(slots))
    x=max(options,key=lambda x:sum(utility(rows,x)))
    # PO construction among all weak slot dominators of chosen qualification
    u=utility(rows,x)
    x=max((y for y in permutations(slots) if all(a>=b for a,b in zip(utility(rows,y),u))),key=lambda x:sum(utility(rows,x)))
    if m>2*n:
        source=next(i for i in range(n) if all(rows[j].val[x[j]]>=rows[j].val[x[i]] for j in range(n)))
        z=list(x);z[source]|=((1<<m)-1)^((1<<(2*n))-1);x=tuple(z)
    p=profiles(rows)
    assert po(rows,x,p) and fair(rows,x)[1:]==(1,1)
    actual=any(fair(rows,y)==(1,1,1) and po(rows,y,p) for y,_ in p)
    assert actual==bool(q)
    show("opposite_Hall",n,m,"qualified_assignments",len(q),"joint_exists",actual,"PMMS_GMMS_PO",x,fair(rows,x))

def marker(weights):
    rows=[Row(w) for w in weights];n=len(rows);m=len(weights[0])
    lows=list(range(n,m));l=min(n,len(lows))
    options=[]
    for agents in combinations(range(n),l):
        for gs in permutations(lows,l):
            x=[1<<i for i in range(n)]
            for i,g in zip(agents,gs):x[i]|=1<<g
            options.append(tuple(x))
    x=max(options,key=lambda x:sum(utility(rows,x)))
    missing=((1<<m)-1)^sum(x)
    if missing:
        source=next(i for i in range(n) if all(rows[j].val[x[j]]>=rows[j].val[x[i]] for j in range(n)))
        z=list(x);z[source]|=missing;x=tuple(z)
    assert fair(rows,x)==(1,1,1) and po(rows,x)
    show("favorite_marker",n,m,x,utility(rows,x),"fair",fair(rows,x),"PO")

def sharp(a,b=None,n=3):
    ae=a if b is None else max(a,4*b/(3*b+2))
    M=1/ae;Y=M-F(1,2);h=2*M-F(3,2)
    w=[F(1,2),F(1,2),h,Y,h,Y] if n==3 else [F(1,2),F(1,2),min(1/a,1/b+F(1,2))-F(1,2),min(1/a,1/b+F(1,2))-F(1,2)] if b else [F(1,2),F(1,2),1/a-F(1,2),1/a-F(1,2)]
    rows=[Row(w)]
    for i in range(1,n):rows.append(Row([1000 if g//2==i else 1 for g in range(2*n)]))
    x=tuple(3<<(2*i) for i in range(n));v=fair(rows,x)
    target=a/(2-a) if b is None else max(a/(2-a),2*b/(2+b))
    if n==2:target=a if b is None else max(a,2*b/(2+b))
    assert v[1]>=a and v[2]==target and (b is None or v[0]>=b)
    p=profiles(rows);u=utility(rows,x)
    assert sum(u)==max(sum(t) for _,t in p)
    assert sum(sum(t)==sum(u) for _,t in p)==1
    show("sharp_alpha_beta",n,a,b,"EFX_PMMS_GMMS",v,"unique_W")

def nonloss_fixtures():
    H=100;eps=F(1,100);d=F(1,200)
    # three agents, one good more than agents
    rows=[Row([1,1,eps,H]),Row([1,10,5,10]),Row([1,1,10,10])]
    seed=masks([[0],[1,2],[3]])
    alt=masks([[3],[1],[0,2]])
    assert fair(rows,seed)==(1,1,1) and fair(rows,alt)==(1,1,1) and po(rows,alt)
    z=nonloss(rows,seed);assert z[2]==F(1,2)
    show("nonloss_n3_m4",z,"seed",seed,"ordinary_joint_PO",alt)
    # n3 padded exact infimum
    rows=[Row([1,1-eps,eps,H,d,d]),Row([1,10,5,10,1,1]),Row([1,1,10,10,1,1])]
    seed=masks([[0,4,5],[1,2],[3]])
    assert fair(rows,seed)==(1,1,1)
    z=nonloss(rows,seed);assert z[2]<F(51,100)
    show("nonloss_n3_padded",z)
    # n4 marker-count zero limit, with one more good and with further goods
    for extras in (0,2):
        rows=[Row([1,1,1,H,H]+[d]*extras),Row([1,6,6,10,10]+[1]*extras),
              Row([1,10,1,10,1]+[1]*extras),Row([1,1,10,10,10]+[1]*extras)]
        seed=masks([[0]+list(range(5,5+extras)),[1,2],[3],[4]])
        alt=masks([[0,3],[4]+([5] if extras else []),[1]+([6] if extras>=2 else []),[2]])
        assert fair(rows,seed)==(1,1,1) and fair(rows,alt)==(1,1,1) and po(rows,alt)
        z=nonloss(rows,seed);assert z[2]<=F(1+d,H)
        show("nonloss_n4",5+extras,z,"ordinary_joint_PO",alt)
    # nonlinear coordinate plateau zero, padded
    for extras in (0,2):
        W=[1,1,eps,H]+[d]*extras
        def head(a,b):return H if max(a,b)==H or a==b==1 else max(a,b)
        rows=[Row(W,head),Row([1,10,5,10]+[1]*extras),Row([1,1,10,10]+[1]*extras)]
        seed=masks([[0]+list(range(4,4+extras)),[1,2],[3]])
        alt=masks([[3]+list(range(5,4+extras)),[1]+([4] if extras else []),[0,2]])
        assert fair(rows,seed)==(1,1,1) and fair(rows,alt)==(1,1,1) and po(rows,alt)
        z=nonloss(rows,seed);assert z[2]==F(1,H)
        show("nonlinear_nonloss",4+extras,z,"ordinary_joint_PO",alt)

def core_allocs(n,m):
    if m<=2*n:
        for x in allocs(n,m):
            if all(1<=z.bit_count()<=2 for z in x):yield x
    else:
        for x in allocs(n+1,m):
            if all(z.bit_count()==2 for z in x[:n]):yield x[:n]

def ftable(tails,h=None):
    b,c=max(tails),min(tails)
    if b==c:f={c:F(2),2*c:F(3)}
    else:f={c:F(0),2*c:F(2),b+c:F(3),2*b:F(4),b:F(3,2) if b<2*c else F(2) if b==2*c else F(5,2)}
    if h is not None and h not in f:
        ks=sorted(f)
        if h>ks[-1]:f[h]=f[ks[-1]]+h-ks[-1]
        else:
            a=max(k for k in ks if k<h);z=min(k for k in ks if k>h)
            f[h]=f[a]+(f[z]-f[a])*(h-a)/(z-a)
    return f

def high_count(w,mask,tail=False):
    vals=w[1:] if tail else w
    return sum(1 for j,x in enumerate(w) if (not tail or j) and mask>>j&1 and max(vals)>min(vals) and x==max(vals))

def transformed_binary(W):
    rows=[Row(w) for w in W];n=len(rows);m=len(W[0]);fs=[ftable(r.w) for r in rows]
    def key(x):
        return sum(fs[i][rows[i].val[s]] for i,s in enumerate(x)),-sum(high_count(rows[i].w,s)**2 for i,s in enumerate(x))
    x=max(core_allocs(n,m),key=key)
    if m>2*n:
        missing=((1<<m)-1)^sum(x)
        source=next(i for i in range(n) if all(rows[j].val[x[j]]>=rows[j].val[x[i]] for j in range(n)))
        z=list(x);z[source]|=missing;x=tuple(z)
    assert fair(rows,x)[1:]==(1,1) and po(rows,x)
    show("pure_binary_transform",n,m,x,"fair",fair(rows,x),"PO")

def dense_common_binary(W):
    rows=[Row(w) for w in W];n=len(rows);m=len(W[0])
    scale=[1/(max(r.w[1:])-min(r.w[1:])) if max(r.w[1:])>min(r.w[1:]) else F(1) for r in rows]
    def key(x):
        owner=next(i for i,s in enumerate(x) if s&1)
        return sum(scale[i]*rows[i].val[s] for i,s in enumerate(x)),-high_count(rows[owner].w,x[owner],True),-sum(high_count(rows[i].w,s,True)**2 for i,s in enumerate(x) if i!=owner)
    x=max((x for x in core_allocs(n,m) if sum(x)&1),key=key)
    missing=((1<<m)-1)^sum(x);z=list(x);z[0]|=missing;x=tuple(z)
    assert fair(rows,x)[1:]==(1,1) and po(rows,x)
    show("dense_common_binary",n,m,x,"fair",fair(rows,x),"PO")

def sparse_common_binary(W):
    rows=[Row(w) for w in W];n=len(rows);m=len(W[0])
    D=[i for i,r in enumerate(rows) if max(r.w[1:])>min(r.w[1:]) and max(r.w[1:])>=2*min(r.w[1:])]
    def maxmatch(k,used):
        if k==len(D):return 0
        i=D[k];r=rows[i]
        return max([maxmatch(k+1,used)]+[1+maxmatch(k+1,used|{g}) for g in range(1,m) if g not in used and r.w[g]==max(r.w[1:])])
    r=maxmatch(0,set());fs=[ftable(z.w[1:],z.w[0]) for z in rows]
    def ok(x):
        if 1 not in x:return False
        P=x.index(1);covered=sum(high_count(rows[i].w,x[i],True)>0 for i in D if i!=P)
        return covered==(len(D)-(P in D)) if r==len(D) else P in D and covered==r
    def key(x):
        return sum(fs[i][rows[i].val[s]] for i,s in enumerate(x)),-sum(high_count(rows[i].w,s,True)**2 for i,s in enumerate(x))
    x=max((x for x in core_allocs(n,m) if ok(x)),key=key)
    assert fair(rows,x)[1:]==(1,1) and po(rows,x)
    if r==len(D):assert fair(rows,x)==(1,1,1)
    show("sparse_common_binary",n,m,"D",len(D),"matching",r,x,"fair",fair(rows,x),"PO")

if __name__=="__main__":
    show("Python",platform.python_version(),"exact fractions; fixed examples")
    binary_smoke()
    for W in (
      [[9,6,4,1],[8,5,3,2],[10,7,4,1]],
      [[12,11,3,2,1]]*3,
      [[12,6,5,4,3,2]]*3,
      [[7,6,5,4,3,2,1],[14,12,11,10,9,8,1],[9,8,7,6,5,4,1]],
    ):opposite(W)
    for W in (
      [[10,7,4,3,1],[2,10,8,4,3],[6,2,10,1,7]],
      [[10,10,3,5,3,1,2],[4,9,9,2,5,3,1],[8,2,8,1,4,6,3]],
    ):marker(W)
    for a in (F(1),F(4,5),F(2,3),F(1,2),F(1,4)):
        sharp(a)
        for b in (F(1),F(3,4),F(1,2)):sharp(a,b)
    sharp(F(3,4),F(1),2)
    sharp(F(1,4),F(1,2),2)
    nonloss_fixtures()
    transformed_binary([[4,1,1,1,1],[4,4,1,1,1],[1,1,4,1,1]])
    transformed_binary([[4,1,1,1,1,1,1],[4,4,1,1,1,4,1],[1,1,4,1,1,1,4]])
    dense_common_binary([[9,4,1,4,1,1,4],[5,2,4,2,4,2,4],[7,3,3,1,1,3,1]])
    sparse_common_binary([[5,2,1,1,1],[5,2,1,1,1],[5,2,1,1,1],[5,2,1,1,1]])
    sparse_common_binary([[7,4,2,2,2,2],[6,2,4,2,2,2],[5,3,3,1,1,1],[8,2,2,2,4,2]])
    sparse_common_binary([[7,4,4,2,2],[8,2,4,2,4],[6,4,2,4,2]])
    show("PASS")
