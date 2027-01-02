#!/usr/bin/env python3
"""Part VIII, Chapters 128 and 132: the tables and counts of the two chapters, by a program
that was written from their text.

Chapter 128: all 729 allocations of the example with six goods. Chapter 132: the example with
eight goods, all 6561 allocations, and the 1728 rank orders with seven goods.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from itertools import combinations, permutations
P=list(combinations(range(1,7),2))
A=dict(zip(P,[6,5,2,2,4,2,3,5,4,4,6,5,4,6,3])); B=dict(zip(P,[3,5,2,2,3,2,2,5,3,2,4,2,3,5,4]))
def sp(t): return lambda S: 0 if not S else 5 if len(S)==1 else max(4+t[p] for p in combinations(sorted(S),2))
V=[sp(A),sp(B),lambda S:sum(100+g for g in S)]
def subs(U):
    U=list(U)
    for k in range(1<<len(U)): yield frozenset(u for i,u in enumerate(U) if k>>i&1)
def pmms(V,X):
    for i in range(3):
        for j in range(3):
            if i!=j:
                U=X[i]|X[j]
                if any(min(V[i](S),V[i](U-S))>V[i](X[i]) for S in subs(U)): return False
    return True
def allocs(G):
    G=list(G)
    for c in range(3**len(G)):
        X=[set(),set(),set()]
        for g in G: X[c%3].add(g); c//=3
        yield [frozenset(x) for x in X]
L=list(allocs(range(1,7)))
print('six goods',len(L),'PMMS',sum(pmms(V,X) for X in L), 'pairs only',sum(all(len(x)==2 for x in X) for X in L))
# eight goods: bit masks
N=['c','d','a','b','x1','x2','y1','y2']; ix={n:1<<i for i,n in enumerate(N)}
wa=[110,109,108,98,106,105,100,99]; wb=[110,109,98,108,100,99,106,105]
m=lambda s:sum(ix[t] for t in s.split())
four2=[m('c d'),m('c a'),m('c b')]; tails=m('x1 x2 y1 y2')
T4={m(s) for s in ['d a b','d a x1','d b x1','a x1 x2','d a y1','d b y1','c x1 y1','d x1 y1','b y1 y2']}
T3={m(s) for s in ['d a x2','c x1 x2','d x1 x2','d b y2','c y1 y2','d y1 y2']}
def s0(H):
    k=bin(H).count('1')
    if k==0: return 0
    if k==1: return 1 if H==1 else 0
    if k==2: return 4 if H in four2 else 0 if H&~tails==0 else 1
    if any(H&p==p for p in four2) or H in T4: return 4
    return 3 if H in T3 else 2
heads=[H for H in range(1,256) if bin(H).count('1')<=3]; sc={H:s0(H) for H in heads}
VS=[0]+[8+max(sc[H] for H in heads if H&U==H) for U in range(1,256)]
from fractions import Fraction as F
xos=[max((F((8+sc[H])*bin(H&U).count('1'),bin(H).count('1')) for H in heads),default=0) for U in range(256)]
print('clauses',len(heads),'XOS = heads',xos==VS,'singles',[VS[1<<i] for i in range(8)])
top=lambda w:[sum(sorted((w[i] for i in range(8) if U>>i&1),reverse=True)[:2]) for U in range(256)]
W=[top(wa),top(wb),VS]
def ms(U,v):
    b=0;S=U
    while True:
        b=max(b,min(v[S],v[U^S]))
        if S==0: return b
        S=(S-1)&U
MM=[[ms(U,v) for U in range(256)] for v in W]
np=ne=g=0
for a in range(256):
    r=255^a;b=r
    while True:
        X=(a,b,r^b)
        ok=[all(W[i][X[i]]>=MM[i][X[i]|X[j]] for j in range(3) if j!=i) for i in range(3)]
        np+=all(ok); g+=ok[0] and ok[1]
        ne+=all(W[i][X[i]]>=W[i][X[j]^(1<<t)] for i in range(3) for j in range(3) if i!=j for t in range(8) if X[j]>>t&1)
        if b==0: break
        b=(b-1)&r
print('eight goods: PMMS',np,'guards fine',g,'EFX',ne)
# seven goods, rank certificate
n=7;SZ=128
def hd(rank):
    h=[]
    for U in range(SZ):
        r=sorted((rank[i] for i in range(n) if U>>i&1),reverse=True)+[0,0]; h.append((r[0],r[1]))
    return h
subm=[[x for x in range(SZ) if x&u==x] for u in range(SZ)]
def safe(rank):
    h=hd(rank); cnt=[[sum(1 for i in range(n) if U>>i&1 and rank[i]>t) for U in range(SZ)] for t in range(8)]
    def f(p,q):
        a=cnt[h[p][0]][p|q]; b=cnt[h[p][1]][p|q]
        return not(a>=2 or a>=1 and b>=3 or b>=4)
    return f
al=[];  # labelled allocations
for a in range(SZ):
    for b in subm[127^a]: al.append((a,b,127^a^b))
fa=safe([7-i for i in range(7)]); aa=[x for x in al if fa(x[0],x[1]) and fa(x[0],x[2])]
hist={};tot=0
for o in permutations(range(7)):
    if sum(i<3 for i in o[:3])!=2: continue
    rk=[0]*7
    for k,j in enumerate(o): rk[j]=7-k
    fb=safe(rk); Wt=[x for x in aa if fb(x[1],x[0]) and fb(x[1],x[2])]
    live=bytearray(SZ)
    for x in Wt:
        for y in subm[x[2]]: live[y]=1
    while True:
        bad={}
        def B_(u):
            if u not in bad: bad[u]=any(not live[z] and not live[u^z] for z in subm[u])
            return bad[u]
        nx=bytearray(SZ)
        for G in {x[2] for x in Wt if not B_(x[0]|x[2]) and not B_(x[1]|x[2])}:
            for y in subm[G]: nx[y]=1
        if nx==live: break
        live=nx
    k=sum(live); hist[k]=hist.get(k,0)+1; tot+=1
print('seven goods',len(al),len(aa),tot,dict(sorted(hist.items())))
