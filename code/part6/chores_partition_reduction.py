"""Part VI, Chapter 73: four agents, two instances of the reduction from PARTITION; all assignments by types.
A check of examples, not a proof. Only the standard library; exact arithmetic.
"""
from math import factorial, comb
from itertools import product

def comps(m, n):
    if n == 1:
        yield (m,); return
    for x in range(m+1):
        for tail in comps(m-x,n-1):
            yield (x,)+tail

def enumerate_classes(classes, n=4):
    # classes (multiplicity, rowA cost,rowB cost), exact integers
    options=[]
    for m,A,B in classes:
        opts=[]
        for v in comps(m,n):
            w=factorial(m)
            den=1
            for x in v: den*=factorial(x)
            opts.append((v,w//den))
        options.append(opts)
    totals=[[0]*n for _ in range(2)]
    minima=[[None]*n for _ in range(2)]
    visits=accepted=weighted=0
    def rec(k,w):
        nonlocal visits,accepted,weighted
        if k==len(classes):
            visits+=1
            for i in range(n):
                r=0 if i<2 else 1
                own=0 if minima[r][i] is None else totals[r][i]-minima[r][i]
                if own>min(totals[r]): return
            accepted+=1; weighted+=w; return
        _,A,B=classes[k]
        old=[row[:] for row in minima]
        for v,z in options[k]:
            for r,c in enumerate((A,B)):
                for i,x in enumerate(v):
                    totals[r][i]+=x*c
                    minima[r][i]=(old[r][i] if not x else
                                  c if old[r][i] is None else min(c,old[r][i]))
            rec(k+1,w*z)
            for r,c in enumerate((A,B)):
                for i,x in enumerate(v): totals[r][i]-=x*c
        for r in range(2): minima[r][:]=old[r]
    rec(0,1)
    return visits,accepted,weighted

def reduction(data,n=4):
    D=sum(data); assert D%2==0
    a=n-2; b=4*a+4; c=2*a
    p=2*D+1; q=(b+1)*p+D+1; Q=10*(c+D+1)
    HA=(b//2)*p+a*q+D//2; HB=(b-a)*Q-(c+D+1)
    from collections import Counter
    return [(n-1,HA,HB),(b,p,Q),(c,q,1)]+[(u,d,d) for d,u in Counter(data).items()]

if __name__=='__main__':
    yes=enumerate_classes(reduction([2,2]))
    no=enumerate_classes(reduction([2,4]))
    expected=2*comb(3,2)**2*factorial(1)*comb(12,6)*comb(4,2)*2
    assert yes==(3185000,6,expected)==(3185000,6,199584)
    assert no==(5096000,0,0)
    print('Exact composition replay:',yes,no)
