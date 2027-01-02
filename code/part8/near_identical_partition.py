#!/usr/bin/env python3
"""Part VIII, Chapter 105: the reduction from equal division of numbers to EFX with
fractional Pareto optimality for nearly identical agents, on small instances.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import product
import time, sys

def profile(weights,n,mode):
    p=F(1,4*n); e=p/4
    goods=(mode!='chore')
    common=[F(w if goods else -w) for w in weights]
    V=[]
    for i in range(n):
        if goods:
            marks=[p if i==j else p-e for j in range(n)]
        else:
            marks=[-(p-e) if i==j else -p for j in range(n)]
        v=common+marks
        if mode=='mixed':
            H=2*(sum(weights)+n*p)+1
            v += [H,-H]
        V.append(v)
    return V

def utils(A,V):
    return [sum((V[i][g] for g,o in enumerate(A) if o==i),F(0))
            for i in range(len(V))]

def efx(A,V):
    n=len(V); m=len(A)
    for i in range(n):
        own=sum((V[i][g] for g in range(m) if A[g]==i),F(0))
        for j in range(n):
            if i==j: continue
            rival=sum((V[i][g] for g in range(m) if A[g]==j),F(0))
            for g,o in enumerate(A):
                v=V[i][g]
                if o==j and v>0 and own<rival-v: return False
                if o==i and v<0 and own-v<rival: return False
    return True

def fpo(A,V):
    # Objective signs; positive support iff product lower cycle obstruction absent.
    # Edge u->v multiplier b means lambda[v]<=b*lambda[u].
    n=len(V); edges=[]
    for g,o in enumerate(A):
        s=V[o][g]
        for j in range(n):
            if j==o: continue
            t=V[j][g]
            if s>0:
                assert t>0
                edges.append((o,j,s/t))
            else:
                assert s<0 and t<0
                edges.append((j,o,t/s))
    d=[F(1)]*n
    for _ in range(n-1):
        changed=False
        for u,v,b in edges:
            z=d[u]*b
            if z<d[v]: d[v]=z; changed=True
        if not changed: break
    return all(d[v]<=d[u]*b for u,v,b in edges)

def common_count(weights,n):
    count=0
    for A in product(range(n),repeat=len(weights)):
        L=[0]*n
        for w,o in zip(weights,A): L[o]+=w
        if len(set(L))==1: count+=1
    return count

def witness(weights,n,mode):
    L=[0]*n; A=[None]*(len(weights)+n)
    for g in sorted(range(len(weights)),key=lambda i:(-weights[i],i)):
        i=min(range(n),key=lambda i:(L[i],i))
        A[g]=i; L[i]+=weights[g]
    K=[i for i in range(n) if L[i]==min(L)]
    counts=[0]*n
    for i in K: A[len(weights)+i]=i; counts[i]=1
    for m in range(n):
        if m in K: continue
        i=min(K,key=lambda j:(counts[j],j))
        A[len(weights)+m]=i; counts[i]+=1
    if mode=='mixed': A += [0,0]
    return tuple(A)

def check(weights,n,mode,start):
    V=profile(weights,n,mode); m=len(V[0])
    expected=common_count(weights,n)*(n if mode=='mixed' else 1)
    W=witness(weights,n,mode); U=utils(W,V)
    assert efx(W,V),(weights,n,mode,'ordinary witness EFX')
    exact=0; ordinary=0; tested=0
    for A in product(range(n),repeat=m):
        tested+=1
        if tested%1024==0 and time.monotonic()-start>45:
            raise TimeoutError
        U2=utils(A,V)
        assert not (all(a>=b for a,b in zip(U2,U)) and
                    any(a>b for a,b in zip(U2,U))),(weights,n,mode,'IPO',A,W)
        if efx(A,V):
            ordinary+=1
            if fpo(A,V): exact+=1
    assert exact==expected,(weights,n,mode,exact,expected)
    return tested,ordinary,exact

def main():
    start=time.monotonic(); total=0; results=[]
    fixtures=[
        ((1,1),2),((1,2),2),((2,2,1,1),2),((1,1,3),2),
        ((1,1,1),3),((1,1,2),3),((2,3,5),3),((1,1,1,3),3)
    ]
    try:
        for weights,n in fixtures:
            for mode in ('good','chore','mixed'):
                if time.monotonic()-start>45: raise TimeoutError
                a,b,c=check(weights,n,mode,start)
                total+=a
                results.append((weights,n,mode,a,b,c))
                print('PASS',weights,n,mode,'maps',a,'EFX',b,'EFX+fPO',c,flush=True)
    except TimeoutError:
        print('stopped at the time limit',len(results),total,flush=True); return 2
    print('all passed:',len(results),'MAPS',total,'PYTHON',sys.version.split()[0],
          'ELAPSED',time.monotonic()-start,flush=True)
    return 0
if __name__=='__main__': raise SystemExit(main())
