#!/usr/bin/env python3
"""Part VIII, Chapters 121, 122 and 127: the small numerical examples printed there.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import combinations as C, product
def val(w,B): return sum(w[g] for g in B)
def efx(vs,A):
    return all(vs[i](A[i])>=vs[i]([x for x in A[j] if x!=g]) for i in range(len(A)) for j in range(len(A)) if i!=j for g in A[j])
# 122: residual example with eight goods
n8='abcdxyzg'
T=[[990,10,505,505,110,110,10,5],[1,1,500,500,1,1,520,490],[750,10,10,10,300,300,600,500]];K=[1000,1000,1200]
def resid(names,T,K):
    vs=[(lambda B,w=dict(zip(names,r)):val(w,B)) for r in T]; out=[]
    for c in product(range(4),repeat=len(names)):
        A=[[g for g,x in zip(names,c) if x==i] for i in range(4)]
        if all(vs[i](A[i])>=K[i] for i in range(3)) and efx(vs,A[:3]): out.append([''.join(b) for b in A])
    return out
print('eight goods:',resid(n8,T,K))
n7='abhxyzg'
for eps in (1,10):
    T7=[[990,10,1000+eps,110,110,10,5],[1,1,1000,1,1,520,490],[750,10,20,300,300,600,500]]
    print('seven goods, eps',eps/100,resid(n7,T7,K))
    full=[dict(zip(n7+'uv',r+s)) for r,s in zip(T7,([1000,5],[1000,1],[10,1200]))]+[dict(zip(n7+'uv',[1]*7+[100,100]))]
    vs=[(lambda B,w=w:val(w,B)) for w in full]
    print(' tops',[max(w,key=w.get) for w in full[:3]],'ordinary EFX',efx(vs,['hx','gz','vay','ub']))
S='123'
full=[dict(zip(n8+S,r+s)) for r,s in zip(T,([995,5,5],[100,900,100],[200,200,1000]))]+[dict(zip(n8+S,[1]*8+[100]*3))]
vs=[(lambda B,w=w:val(w,B)) for w in full]
print('eleven goods ordinary EFX',efx(vs,['abg','cd','3xyz','12']),'cuts of S',[max(val(w,x) for x in C(S,2)) for w in full[:3]])
# 121: negative caps
def top(w,B,k): return sum(sorted((w[g] for g in B),reverse=True)[:k])
def ex(l,k):
    a=[F(3,2),F(5,4)]+([F(1)]*(l-2) if l<=k-1 else [F(1)]*(k-3)+[F(1,4)]*(l-k+1))
    y=[F(1)]*(2*k-l-1)+[F(1,4)] if l<=k-1 else [F(1)]*k
    X=list(range(l)); Y=list(range(l,l+len(y))); g=l+len(y)
    wB=a+y+[F(1)]; wA=[F(1)]*l+[F(1,10)]*(len(y)+1)
    return X,Y,g,wA,wB
def mms(w,G,k):
    G=list(G); return max(min(top(w,[x for i,x in enumerate(G) if s>>i&1],k),top(w,[x for i,x in enumerate(G) if not s>>i&1],k)) for s in range(1<<(len(G)-1)))
for l in range(2,6):
    for k in range(3,6):
        X,Y,g,wA,wB=ex(l,k); M=X+Y+[g]
        ok=[top(wA,X,l)==l>=mms(wA,X+Y,l), top(wB,Y,k)==k==mms(wB,X+Y,k)]
        v=[lambda B:top(wA,B,l),lambda B:top(wB,B,k)]
        ok+=[efx(v,[X,Y])]; mA,mB=mms(wA,M,l),mms(wB,M,k); bad=0; exist=0
        for s in range(1<<len(M)):
            A=[x for i,x in enumerate(M) if s>>i&1];B=[x for i,x in enumerate(M) if not s>>i&1]
            if v[0](A)>=mA and v[1](B)>=mB and efx(v,[A,B]):
                exist=1; bad+= v[0](A)>=l and v[1](B)>=k
        print('caps',l,k,ok,'complete without loss:',bad,'complete exists:',exist)
# 127: triples in six ranks
Tr=list(C(range(1,7),3)); dom=lambda P,Q: all(p<=q for p,q in zip(P,Q)); co=lambda P: tuple(x for x in range(1,7) if x not in P)
print('least number of triples:',min(sum(dom(R,P) or dom(R,co(P)) for R in Tr) for P in Tr),
      'split property:',all(dom(Q,P) or dom(Q,co(P)) or dom(co(Q),P) or dom(co(Q),co(P)) for P in Tr for Q in Tr))
# 127: the two six-good examples
c=set('xy'); G='xyabcd'
def best(f,k): return lambda B: max([f(U) for r in range(0,min(k,len(B))+1) for U in C(B,r)])
def two(vA,vB):
    al=[([g for g,s in zip(G,t) if s],[g for g,s in zip(G,t) if not s]) for t in product((0,1),repeat=6)]
    mA=max(min(vA(a),vA(b)) for a,b in al); mB=max(min(vB(a),vB(b)) for a,b in al)
    return mA,mB,max(min(F(vA(a))/mA,F(vB(b))/mB) for a,b in al),max(min(F(vA(a))/mA,F(vB(b))/mB) for a,b in al if efx([vA,vB],[a,b]))
s=lambda U,t:max([1 if g in c else t for g in U],default=0)
for t,L in ((F(1,2),F(5)),(F(3,4),F(3,2)),(F(9,10),F(9,5))):
    A=best(lambda U:L if len(c&set(U))==2 or len(U)>=4 else s(U,t),4); B=best(lambda U:L if c&set(U) and len(U)>=3 else s(U,t),3)
    print('tail',t,'win',L,two(A,B))
A=lambda S:max(F(len(c&set(S))),F(min(4,len(S)),2)); B=lambda S:max(F(min(3,len(S)),2),1+F(min(2,len(S)-1),2) if c&set(S) else F(0))
print('XOS',two(A,B))
