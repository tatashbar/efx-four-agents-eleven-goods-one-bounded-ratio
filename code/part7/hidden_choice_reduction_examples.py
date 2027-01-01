#!/usr/bin/env python3
"""Part VII, Chapter 93: six small instances of the reduction for hidden choices.

For each list of numbers the program goes through all partitions of the chores into
three piles. Chores of one type are counted by their number, and multinomial weights
give the number of labeled partitions. It prints the number of cases, the number of
partitions that are fair for every hidden choice, and the best factor.
This checks examples; it is not a proof.
"""
from itertools import product
from math import factorial
from fractions import Fraction

def comps(k):
    for a in range(k+1):
        for b in range(k-a+1):
            c=k-a-b
            yield (a,b,c), factorial(k)//(factorial(a)*factorial(b)*factorial(c))

def replay(data):
    d=[2*x for x in data]; D=sum(d); p=2*D+1; q=9*p+D; Q=2*(D+2)+2
    weights=((q+4*p+D//2,p,q),(7*Q-(D+3),Q,1))
    visits=count=0; optimum=None
    for (G,gmult),(X,xmult),(Y,ymult) in product(comps(2),comps(8),comps(2)):
        # Fixed structured contributions before each placement of distinguishing data.
        stock=[(G[i],X[i],Y[i]) for i in range(3)]
        base=[[sum(a*b for a,b in zip(stock[j],w)) for j in range(3)] for w in weights]
        minimum=[[min((b for a,b in zip(stock[j],w) if a), default=10**100) for j in range(3)] for w in weights]
        for placement in product(range(3),repeat=len(d)):
            added=[0,0,0]; mind=[10**100]*3
            for j,x in zip(placement,d):
                added[j]+=x; mind[j]=min(mind[j],x)
            arr=[]
            for i in range(2):
                full=[base[i][j]+added[j] for j in range(3)]
                lo=min(full)
                if lo==0:
                    arr.append([Fraction(1) if full[j]<=min(minimum[i][j],mind[j]) else None for j in range(3)])
                else:
                    arr.append([max(Fraction(1),Fraction(full[j]-min(minimum[i][j],mind[j]),lo)) for j in range(3)])
            visits+=1
            # None is infinity.
            big=Fraction(10**100)
            a,b=[[big if x is None else x for x in row] for row in arr]
            f=max(sorted(a)[1],sorted(b)[1],max(min(a[j],b[j]) for j in range(3)))
            if f==1:count+=gmult*xmult*ymult
            if optimum is None or f<optimum:optimum=f
    return visits,count,optimum

cases=[((1,),4860,0,Fraction(66,65)),((1,1),14580,840,Fraction(1)),((1,2),14580,0,Fraction(118,117)),((1,1,1,1),131220,2520,Fraction(1)),((1,1,2,2),131220,1680,Fraction(1)),((1,2,4),43740,0,Fraction(222,221))]
if __name__=='__main__':
    for d,n,c,f in cases:
        observed=replay(d);print(d,observed,flush=True);assert observed==(n,c,f)
