#!/usr/bin/env python3
"""Part VIII, Chapters 146 and 147: small examples for the margins needed when a fixed
part of every bundle has to stay where it is.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import product
import json,sys

def margins(rows,core_masks,free, floors):
 n=len(rows);bestEF=None;bestEFX=None;count=0
 for own in product(range(n),repeat=len(free)):
  bundles=[set(s) for s in core_masks]
  for g,j in zip(free,own):bundles[j].add(g)
  u=[sum(rows[i][g] for g in bundles[i]) for i in range(n)]
  if any(x<y for x,y in zip(u,floors)):continue
  count+=1
  ef=max([F(0)]+[sum(rows[i][g] for g in bundles[j])-u[i] for i in range(n) for j in range(n) if i!=j])
  efx=max([F(0)]+[sum(rows[i][g] for g in bundles[j] if g!=h)-u[i] for i in range(n) for j in range(n) if i!=j for h in bundles[j]])
  bestEF=ef if bestEF is None else min(ef,bestEF)
  bestEFX=efx if bestEFX is None else min(efx,bestEFX)
 return count,bestEF,bestEFX
# Fixed cores {0,1},{2,3}; all tail goods may be reassigned if floors respected.
a=margins([[F(1),F(1),F(3,2),F(3,2),F(1),F(1),F(1,4)],[F(3,2),F(3,2),F(1),F(1),F(1),F(1),F(1,4)]],[{0,1},{2,3}],[4,5,6],[F(3),F(3)])
assert a[2]==1
b=margins([[F(1)]*4+[F(3,2)]]*2,[{0,1},{2,3}],[4],[F(2),F(2)])
assert b[2]==F(1,2) and b[1]==F(3,2)
c=margins([[F(1)]*4+[F(4),F(1,4)]]*2,[{0,1},{2,3}],[4,5],[F(9,4),F(6)])
assert c[1]==F(15,4) and c[2]==F(11,4)
print('Chapter 146, limits reached in three examples',[(x[0],str(x[1]),str(x[2])) for x in (a,b,c)])

def minimum_gap(vals,n,extra=F(0),delta=F(1,2)):
 # Scale to integers for exhaustive exact evaluation. The fixed core is positive and delta smallest.
 from math import lcm
 q=lcm(*(z.denominator for z in [F(x) for x in vals]+[extra,delta]))
 v=[int(F(x)*q) for x in vals]+([int(extra*q)] if extra else [])
 best=None; best_range=None; maps=0
 for lab in product(range(n),repeat=len(v)):
  t=[0]*n
  for x,i in zip(v,lab):t[i]+=x
  rng=max(t)-min(t);z=max(0,rng-int(delta*q));maps+=1
  if best is None or z<best:best=z;best_range=rng
 return maps,F(best,q),F(best_range,q)
Y=[4,5,6]*3;N=[4]*4+[6]*4+[5]
assert sum(Y)==sum(N)==45 and all(F(15,4)<z<F(15,2) for z in Y+N)
for name,v,yes in [('YES',Y,True),('NO',N,False)]:
 w=minimum_gap(v,3); w2=minimum_gap(v,3,extra=F(1,4),delta=F(3,16));
 assert (w[1]==0)==yes
 assert w2[1]==F(1,16) if yes else w2[1]>=F(9,16)
 print('Chapter 147',name,'integer',tuple(map(str,w)),'positive optimum',tuple(map(str,w2)))
print('PASS',sys.version)
