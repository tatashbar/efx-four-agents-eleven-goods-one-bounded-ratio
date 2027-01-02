#!/usr/bin/env python3
"""Part VIII, Chapters 136 to 142: examples and numbers printed in these chapters, and the
certificate of Chapter 137 from the two tables printed there.

It prints one line for each of Chapters 136, 137, 138, 139 and 141, and stops with an error if
a number does not agree.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import permutations, product, combinations
import random
# ---- Chapter 137: certificate
I="""00012 01213 0 00112 2
00012 01213 1 01233 2
00012 01233 1 01123 1
00012 11203 0 00112 2
00012 11203 1 11233 2
00012 11233 1 11023 1
00123 01002 0 01231 2
00123 01002 1 01012 2
01123 01200 0 01233 1
01123 10002 0 12231 2
01123 10002 1 10012 2
01123 10233 0 11123 1
01123 10233 1 11234 1
01123 12234 0 10123 1
01123 12234 1 00012 1
01234 10123 0 11234 1
01234 10123 1 11123 1
11123 12311 0 01234 1
11123 12311 1 01233 1
11223 00120 0 11230 1
11234 11023 0 00012 1
11234 11023 1 01123 1"""
Z="""00012 01123 7
00012 01213 -8
00012 01233 2
00012 11203 -8
00012 11233 2
00112 01123 4
00112 11023 4
00123 01002 -8
00123 01012 4
01123 00012 7
01123 01200 2
01123 10002 -8
01123 10012 4
01123 10233 -5
01123 11234 5
01123 12234 -5
01234 10123 -5
01234 11123 5
11123 01233 5
11123 12311 -5
11223 00120 2
11234 01123 5
11234 11023 -5"""
I=[l.split() for l in I.split('\n')]; Z=[l.split() for l in Z.split('\n')]
P=list(permutations(range(5)))
def rk(v,S): return len({v[i] for i in S}-{'0'})
def norm(v):
    d={'0':'0'}
    return ''.join(d.setdefault(c,str(len(d))) for c in v)
def act(v,p): return norm(''.join(v[p[i]] for i in range(5)))   # good i of the new profile is good p[i] of the old
def subs(): return [frozenset(i for i in range(5) if s>>i&1) for s in range(32)]
SUB=subs(); ALL=frozenset(range(5))
def ok(a,b,S,po):
    T=ALL-S; u,w=rk(a,S),rk(b,T)
    if u<max(min(rk(a,X),rk(a,ALL-X)) for X in SUB) or w<max(min(rk(b,X),rk(b,ALL-X)) for X in SUB): return False
    if any(u<rk(a,T-{g}) for g in T) or any(w<rk(b,S-{g}) for g in S): return False
    if po: return not any(rk(a,X)>=u and rk(b,ALL-X)>=w and rk(a,X)+rk(b,ALL-X)>u+w for X in SUB)
    return u+w==max(rk(a,X)+rk(b,ALL-X) for X in SUB)
reps=[(a,b,int(z)) for a,b,z in Z]; coeff=[{S:F(0) for S in SUB} for _ in reps]
def add(a,b,true,who,L):
    hit=0
    for r,(x,y,z) in enumerate(reps):
        ps=[p for p in P if act(x,p)==norm(a) and act(y,p)==norm(b)]
        if not ps: continue
        hit+=1
        for S in SUB:
            for p in ps:
                S2=frozenset(i for i in range(5) if p[i] in S)
                coeff[r][S]+=F(L,len(ps))*rk(true,S2 if who==0 else ALL-S2)
    assert hit==1
for a,b,k,l,L in I:
    k=int(k);L=int(L);t=a if k==0 else b
    add(a,b,t,k,-L); add(l if k==0 else a, l if k==1 else b,t,k,L)
tot=0
for (a,b,z),c in zip(reps,coeff):
    p=[S for S in SUB if ok(a,b,S,True)]; w=[S for S in SUB if ok(a,b,S,False)]
    assert p==w and p and min(c[S] for S in p)==z,(a,b,z)
    tot+=z
assert tot==1 and sum(int(x[4]) for x in I)==30
print('137 certificate ok: 22 weights sum 30, 23 profiles sum 1')
# ---- Chapter 136: capacities, small q; exact cover iff violation
def viol136(q,tr):
    s=len(tr); n=s+2; out=[]
    for H in (0,1):
        for r in range(s+1):
            for T in combinations(range(s),r):
                k=1+H+r; C=k            # category G
                C+=q+(q+1)*r+(min(k,s+2) if H else 0)
                C+=sum(min(k,q+1+sum(e in tr[t] for t in T)) for e in range(3*q))
                if C>=k*(4*q+2): out.append((H,T,k,F(C,k)))
    return out
tr=[(0,1,2),(3,4,5),(0,1,3)]; v=viol136(2,tr); assert v==[(1,(0,1),4,F(10))] and not viol136(2,[(0,1,2),(0,1,3),(0,4,5)]); print('136 reduction ok')
# ---- Chapter 138
def top(ws,K): return sum(sorted(ws,reverse=True)[:K])
for K in range(3,7):
    t=F(1,K); q=1-2*t
    for de in (q/3,q/10,q/50):
        d=q-de; s=[de]
        while s[-1]<d/K: s.append(de+(K-1)*s[-1])
        L=len(s)-1; N=[0]*(L+1); N[L]=K
        for l in range(L-1,-1,-1): N[l]=(K-1)*N[l+1]
        assert all(0<x<q for x in s)
        assert all((t+q-s[l])+(t+s[l])==1 for l in range(L+1))
        assert t+q-s[0]+(K-1)*t==1+d and all(t+q-s[l]+(K-1)*(t+s[l-1])==1+d for l in range(1,L+1)) and K*(t+s[L])>=1+d
        assert N[0]*(K-1)>=K
for K in (3,4):
    assert 1/(F(5,2)-F(2,K))==F(2*K,5*K-4)
# K=5 upper example 70/149
old=[[F(1)]*2]*39+[[F(37,70),F(33,70),F(33,70)]]*18+[[F(1,2)]*3]*8+[[F(18,70)]*3+[F(16,70)]*2]*12+[[F(1,5)]*174]
new=[[F(1),F(37,70)]+[F(1,5)]*3]*18+[[F(1),F(33,70),F(18,70)]+[F(1,5)]*2]*36+[[F(1),F(1,2),F(16,70)]+[F(1,5)]*2]*24
assert len(old)==78==len(new) and sorted(sum(old,[]))==sorted(sum(new,[]))
assert min(top(b,5) for b in old)==1 and all(top(b[:i]+b[i+1:],5)<=1 for b in old for i in range(len(b))) and {top(b,5) for b in new}=={F(149,70)}
print('138 ok')
# ---- brute force helper: k-way maximin for a pair valuation given by function on pairs
def mms(vf,goods,k):
    # best min over k disjoint heads of size <=2 (values of a set = best head)
    best=F(0); goods=list(goods)
    for asg in product(range(k),repeat=len(goods)):
        bs=[[g for g,a in zip(goods,asg) if a==j] for j in range(k)]
        best=max(best,min(vf(b) for b in bs))
    return best
# EFX for pair demand, example 2/3
W=[F(1)]*3+[F(1,2)]*3; f=lambda b: top([W[g] for g in b],2)
assert mms(f,range(6),3)==F(3,2) and mms(f,[0,1,2],2)==1 and mms(f,[0,3,4,5],2)==1
# ---- Chapter 139: relay structure, N=6
def relay(N): 
    q=N//3; X=[tuple((3*r+i)%N for i in range(3)) for r in range(q)]; Y=[tuple((3*r+1+i)%N for i in range(3)) for r in range(q)]
    return X,Y
def viol139(N,C):
    X,Y=relay(N); out=[]
    for r in range(1,N+1):
        for J in combinations(range(N),r):
            if 0 not in J: continue
            J=set(J)
            if not all(any(j in t and set(t)<=J for t in R) for R in (X,Y) for j in J): continue
            if len(J)%3: continue
            cov=any(sorted(sum(c,()))==sorted(J) for c in combinations(C,len(J)//3))
            if cov: out.append(sorted(J))
    return out
assert viol139(6,[(0,1,2),(3,4,5)])==[list(range(6))] and viol139(6,[(0,1,2),(2,4,5)])==[]
# smallest violating coalition n-1, N=1,2
for N in (1,2):
    de=F(1,5*N); B=[(F(3,5)+(j+F(1,2))*de+F(3,4)*de, 1-(F(3,5)+(j+F(1,2))*de-F(3,4)*de)) for j in range(N)]
    lab=[[F(9,10),F(1,10)],[F(3,5),F(1,5),F(1,5)]]+[list(b) for b in B]+[[F(1,20)]]
    def maxheads(ws):  # maximum number of disjoint heads of value >1
        ws=list(ws)
        def rec(w):
            if not w: return 0
            b=rec(w[1:])
            for i in range(1,len(w)):
                if w[0]+w[i]>1: b=max(b,1+rec(w[1:i]+w[i+1:]))
            return b
        return rec(ws)
    V=[J for r in range(N+3) for J in combinations(range(1,N+3),r) if maxheads(sum([lab[j] for j in (0,)+J],[]))>=r+1]
    assert V==[tuple(range(1,N+2))],V
print('139 ok')
# ---- Chapter 141
def adm(d,e,a): return {(j,s) for j in range(3) for s in (1,-1) if s*d[j]>=-a and s*e[j]<=a}
a,b,c=F(1,10),F(1),F(11,10); X,Y,Zz=(0,-1),(1,1),(2,-1)
d,e=(-b,c,a),(b,a,c)
assert adm(d,e,a)=={X,Y,Zz} and adm((a,b,c),e,a)=={X,Y}==adm((-a,b,c),e,a) and adm(d,(-a,c,b),a)=={X,Zz}==adm(d,(a,c,b),a)
for a,b,c,L in [(F(1),F(2),F(3),F(5)),(F(1,10),F(1),F(11,10),None),(F(1),F(4),F(5),F(7))]:
    if L is None: L=b+(a+b+c)/2
    for p in permutations((a,b,c)):
        for s in product((1,-1),repeat=3):
            d1,d2,d3=[x*y for x,y in zip(p,s)]
            w=[L+(d1+d2+d3)/2,L+(d1-d2-d3)/2,L+(-d1+d2-d3)/2,L+(-d1-d2+d3)/2]
            f=lambda B: top([w[g] for g in B],2)
            assert min(w)>0 and w[0]+w[1]==2*L+d1 and w[0]+w[2]==2*L+d2 and w[0]+w[3]==2*L+d3
            assert mms(f,range(4),2)==2*L-a
            assert max(w)<2*L-a
print('141 ok')
