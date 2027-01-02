#!/usr/bin/env python3
"""Part IX, Chapter 156: all complete allocations of the printed examples; for each one the
allocations in which nobody loses, and which of them are EFX or Pareto optimal. The last line
is a small example with three goods that is not printed in the chapter.

One example uses decimal numbers, all others exact ones. There is no solver. It checks examples and is not a proof.
"""
import itertools
def allocs(m,n): return itertools.product(range(n),repeat=m)
def bund(a,n):
    B=[[] for _ in range(n)]
    for g,i in enumerate(a): B[i].append(g)
    return [frozenset(b) for b in B]
def efx(B,v):
    return all(v[i](B[i])>=v[i](B[j]-{g}) for i in range(len(B)) for j in range(len(B)) if i!=j for g in B[j])
def run(name,goods,v,seed,wit,free=''):
    n=len(v); ix={c:k for k,c in enumerate(goods)}
    S=[frozenset(ix[c] for c in s) for s in seed]; W=[frozenset(ix[c] for c in s) for s in wit]
    fl=[v[i](S[i]) for i in range(n)]
    allB=[bund(a,n) for a in allocs(len(goods),n)]
    U=[tuple(v[i](B[i]) for i in range(n)) for B in allB]
    dom=lambda u: any(all(x>=y for x,y in zip(w,u)) and w!=u for w in U)
    ok=[(B,u) for B,u in zip(allB,U) if all(x>=y for x,y in zip(u,fl))]
    sh=lambda B:'/'.join(''.join(goods[g] for g in sorted(b)) for b in B)
    print(name,'seedEFX',efx(S,v),'| floors kept by:',[sh(B)+(' EFX' if efx(B,v) else ' not')+(' PO' if not dom(u) else ' dominated') for B,u in ok][:8],len(ok),'EFX among them:',sum(efx(B,v) for B,u in ok),'EFX and PO:',sum(efx(B,v) and not dom(u) for B,u in ok),
      '| witness EFX',efx(W,v),'PO',not dom(tuple(v[i](W[i]) for i in range(n))))
def add(w): return lambda S:sum(w[g] for g in S)
def strictlex(order,goods):
    w={goods.index(c):2**(len(order)-1-k) for k,c in enumerate(order)}; return lambda S:sum(w[g] for g in S)
g='abzxycd'
C=add([1,1,5,5,1,5,1])
run('lex one tied',g,[strictlex('ayxcdzb',g),strictlex('bzxycda',g),C],['ax','bzy','cd'],['ay','bz','cxd'])
g='abcde'
run('width5',g,[add([5001,10002,1004,3008,3116]),add([10501,10802,1004,5008,5116])],['ab','cde'],['bd','ace'])
g='abcxyz'
# six goods, personal priorities, width 3: triple c,x,z
A=strictlex('ayxczb',g);B=strictlex('bzxcya',g)
c=dict(c=64,x=48,z=32,y=8,a=4,b=2)
run('width3 personal',g,[A,B,add([c[k] for k in g])],['ax','bzy','c'],['ay','bz','cx'])
run('weak width3 common',g,[add([100000,10000,1000,50,20,25]),add([10000,100000,1000,50,30,35]),add([1000,10000,10000,10,20,40])],['ayz','bx','c'],['ax','bz','cy'])
g='abcxyzd'
run('weak width2 personal',g,[add([64,8,4,16,32,2,1]),add([1,64,32,8,4,16,2]),add([2,64,64,32,4,8,16])],['ax','bzy','cd'],['ay','bz','cdx'])
# raw width 5, two agents, one unallocated good
g='abcdg'
def base(l):
    L=[(frozenset(g.index(c) for c in s),x) for s,x in l]
    return lambda S:max([0]+[x for t,x in L if t<=S])+len(S)/100+sum(2**k for k in S)/10000
run('raw width5',g,[base([('ab',10),('cg',11)]),base([('cd',10),('ag',11)])],['ab','cd'],['cg','abd'])
g='1234567'
P=[[8,2,12,2,0,17,1],[5,0,9,4,10,0,3],[0,0,0,0,9,10,2]]
v=[add([10000*x+2**k for k,x in enumerate(r)]) for r in P]
run('raw width7',g,v,['234','15','6'],['6','347','125'])
n=3;e=0
for a in allocs(7,3):
    B=bund(a,3)
    if efx(B,v): e+=1; last=B
print('CGM complete EFX',e,last)
for r in P: 
    s=sorted(sum(x for k,x in enumerate([10000*y+2**j for j,y in enumerate(r)]) if m>>k&1) for m in range(128)); assert len(set(s))==128
# leximin example
import fractions
ep=fractions.Fraction(1,100)
v=[add([2,2+ep,1]),add([1,2-ep,1])]
L=sorted([(sorted([v[i](b) for i,b in enumerate(bund(a,2))]),a) for a in allocs(3,2)],reverse=True)
print('leximin',L[:2],efx(bund(L[0][1],2),v))
