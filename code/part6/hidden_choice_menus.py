"""Part VI, Chapter 75: the best factor of a menu for three examples, over all partitions by types.
A check of examples, not a proof. Only the standard library; exact arithmetic.
"""
from fractions import Fraction as F
from itertools import product

def comps(m,n):
    if n==1:
        yield (m,); return
    for x in range(m+1):
        for tail in comps(m-x,n-1): yield (x,)+tail

def optimum(n,s,a,b,stocks):
    # a,b tuples of exact rationals by class; t-1 clones a, one b
    best=None; visits=0
    for vecs in product(*(list(comps(m,n)) for m in stocks)):
        visits+=1
        thresholds=[]
        for row in (a,b):
            costs=[]; trims=[]
            for j in range(n):
                atoms=[(row[k],vecs[k][j]) for k in range(len(stocks)) if vecs[k][j]]
                full=sum((v*x for v,x in atoms),F(0))
                costs.append(full); trims.append(full-min(v for v,x in atoms) if atoms else F(0))
            low=min(costs)
            thresholds.append([max(F(1),w/low) if low else
                               (None if w else F(1)) for w in trims])
        values=sorted({x for row in thresholds for x in row if x is not None})
        for alpha in values:
            if best is not None and alpha>=best: break
            A={j for j,x in enumerate(thresholds[0]) if x is not None and x<=alpha}
            B={j for j,x in enumerate(thresholds[1]) if x is not None and x<=alpha}
            if len(A)>=n-1 and len(B)>=s+1 and len(A|B)==n:
                best=alpha; break
    return best,visits

if __name__=='__main__':
    # original positive exact negative and rational near sqrt6
    assert optimum(3,1,(F(100),F(10),F(1)),(F(1,10),F(4),F(10)),(1,3,2))[0]>1
    # n=4,s=1 example with L=4, K=3, exact 5/4
    assert optimum(4,1,(F(1600),F(4),F(1)),(F(1,10),F(1),F(3)),(1,4,3))[0]==F(5,4)
    # n=4,s=2 example with rational L=11/4>L0=1+sqrt3
    assert optimum(4,2,(F(1600),F(11,4),F(1)),(F(1,10),F(1),F(3)),(1,4,2))[0]==F(15,11)
    print('Exact robust-menu examples passed.')
