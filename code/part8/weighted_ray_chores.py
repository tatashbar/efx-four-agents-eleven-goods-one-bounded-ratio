#!/usr/bin/env python3
"""Part VIII, Chapter 102: chores of two weighted types, a fractionally Pareto optimal
allocation that is EFX up to the golden ratio, and the examples that show the factor is best.

Without options the program checks twelve examples and the two extreme allocations of the
examples for 2 to 7 agents. With --exhaustive it goes through every allocation of small
instances (at most seven chores). With --compressed it compares the short form of the
least-load step with the step done chore by chore. The comparisons with the golden ratio
are done with integers.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import product
import argparse
import json

def le_phi(a,b):
    a,b=F(a),F(b)
    assert a>=0 and b>=0
    return (a==0) if b==0 else a*a-a*b-b*b<=0

def trim(values):
    return sum(values, F(0))-min(values) if values else F(0)

def lpt(items,k,prices):
    assert k>0
    bins=[[] for _ in range(k)]
    loads=[F(0)]*k
    for g in sorted(items,key=lambda g:(-prices[g],g)):
        i=min(range(k),key=lambda j:(loads[j],j))
        bins[i].append(g);loads[i]+=prices[g]
    return bins

def stats(bins,prices):
    return (min(sum((prices[g] for g in B), F(0)) for B in bins),
            max(trim([prices[g] for g in B]) for B in bins))

def check_phi_fpo(items,ratios,bins,s=None,check_fair=True):
    # items = (ray, common positive weight); X coeff1, Y coeff ratio.
    n=len(ratios)
    assert len(bins)==n
    assert sorted(g for B in bins for g in B)==list(range(len(items)))
    # For two positive rays, absence of a strict crossing is equivalent fPO
    # (necessity fractional two-way exchange; sufficiency support threshold).
    xs=[i for i,B in enumerate(bins) if any(items[g][0]=='X' for g in B)]
    ys=[i for i,B in enumerate(bins) if any(items[g][0]=='Y' for g in B)]
    assert not xs or not ys or max(ratios[i] for i in ys)<=min(ratios[i] for i in xs)
    if s is None:
        s=max((ratios[i] for i in ys),default=F(1))
        if xs and not ys:s=min(ratios[i] for i in xs)
    # Separate weighted support check:
    weights=[max(F(1),s/r) for r in ratios]
    for i,B in enumerate(bins):
        for g in B:
            typ,w=items[g]
            own=weights[i]*w*(ratios[i] if typ=='Y' else 1)
            bids=[weights[j]*w*(ratios[j] if typ=='Y' else 1) for j in range(n)]
            assert own==min(bids)
    if check_fair:
        for i,B in enumerate(bins):
            vals=[w*(ratios[i] if typ=='Y' else 1) for typ,w in items]
            own_trim=trim([vals[g] for g in B])
            assert all(le_phi(own_trim,sum((vals[g] for g in C),F(0))) for C in bins)
    return True

def exact_factor(items,ratios,bins):
    factor=F(1)
    for i,B in enumerate(bins):
        vals=[w*(ratios[i] if typ=='Y' else 1) for typ,w in items]
        t=trim([vals[g] for g in B])
        for C in bins:
            full=sum((vals[g] for g in C),F(0))
            if full==0:
                if t>0:return None # infinity
            else:factor=max(factor,t/full)
    return factor

def construct(X,Y,rs):
    # returns items, sorted ratios, allocation, branch, price (if convenient)
    rs=sorted(map(F,rs));n=len(rs)
    items=[('X',F(x)) for x in X]+[('Y',F(y)) for y in Y]
    assert n>=1 and all(r>0 for r in rs) and all(w>0 for _,w in items)
    m=len(items);xx=list(range(len(X)));yy=list(range(len(X),m))
    raw=[w for _,w in items]
    if n==1:return items,rs,[list(range(m))],'one-agent',rs[0]
    if not xx or not yy:
        ray=xx or yy; s=rs[-1] if yy else rs[0]
        return items,rs,lpt(ray,n,raw),'one-ray',s
    if m<=n:
        B=[[] for _ in rs]
        for i,g in enumerate(yy):B[i].append(g)
        for j,g in enumerate(xx):B[n-len(xx)+j].append(g)
        return items,rs,B,'singleton',rs[len(yy)-1]
    pure={}
    sign={0:'Y',n:'X'}
    for j in range(1,n):
        bx=lpt(xx,n-j,raw);by=lpt(yy,j,raw)
        mx,tx=stats(bx,raw);my,ty=stats(by,raw)
        lo,hi=rs[j-1],rs[j]
        # Interval intersection: both endpoint inequalities suffice because
        # intrinsic lower bound <= upper bound from trims <= minima.
        if le_phi(tx,hi*my) and le_phi(lo*ty,mx):
            B=by+bx
            return items,rs,B,'pure',lo
        xbad=not le_phi(tx,lo*my)
        ybad=not le_phi(lo*ty,mx)
        assert xbad!=ybad
        # Failure sign is constant over whole interval in this branch.
        assert (not le_phi(tx,hi*my))==xbad
        assert (not le_phi(hi*ty,mx))==ybad
        sign[j]='X' if xbad else 'Y'
        pure[j]=(bx,by)
    j=next(j for j in range(1,n+1) if sign[j-1]=='Y' and sign[j]=='X')
    pivot=j-1;s=rs[pivot]
    prices=[w*(s if typ=='Y' else 1) for typ,w in items]
    B=[[] for _ in rs];loads=[F(0)]*n
    remaining={'X':sorted(xx,key=lambda g:(-prices[g],g)),
               'Y':sorted(yy,key=lambda g:(-prices[g],g))}
    pure_indices=[i for i in range(n) if i!=pivot]
    def take(i):
        typ='Y' if i<pivot else 'X'
        assert remaining[typ], 'exhausted least ray: contradicted by endpoints'
        g=remaining[typ].pop(0)
        B[i].append(g);loads[i]+=prices[g]
    # Ensure nonempty pure labels before the main loop.
    for _ in pure_indices:
        i=min(pure_indices,key=lambda i:(loads[i],i))
        take(i)
    while True:
        T=min(loads[i] for i in pure_indices)
        P=sum((prices[g] for a in remaining.values() for g in a),F(0))
        if le_phi(P,T):
            B[pivot]=remaining['X']+remaining['Y']
            # If P<T after earlier iteration one checks trims separately;
            # loop only recurs after P>phi*T, so initial singleton case safe.
            return items,rs,B,'mixed',s
        i=min(pure_indices,key=lambda i:(loads[i],i))
        take(i)
        P2=sum((prices[g] for a in remaining.values() for g in a),F(0))
        T2=min(loads[i] for i in pure_indices)
        if le_phi(P2,T2):
            B[pivot]=remaining['X']+remaining['Y']
            # Direct price check includes the crossing-below-T branch.
            totals=[sum((prices[g] for g in S),F(0)) for S in B]
            assert all(le_phi(trim([prices[g] for g in S]),min(totals)) for S in B)
            return items,rs,B,'mixed',s

def enumerate_optimum(items,rs):
    n=len(rs);m=len(items)
    assert m<=7 and n<=4
    best=None;visits=fpo_count=0
    for own in product(range(n),repeat=m):
        visits+=1
        xs=[own[g] for g,(typ,w) in enumerate(items) if typ=='X']
        ys=[own[g] for g,(typ,w) in enumerate(items) if typ=='Y']
        if xs and ys and max(rs[i] for i in ys)>min(rs[i] for i in xs):continue
        fpo_count+=1
        B=[[g for g in range(m) if own[g]==i] for i in range(n)]
        fac=exact_factor(items,rs,B)
        if fac is not None and (best is None or fac<best):best=fac
    assert best is not None and le_phi(best,1)
    return visits,fpo_count,str(best)

def compressed_prefix(loads,steps,K):
    # merging infinite integer arithmetic sequences; tie order = label index
    assert all(w>0 for w in steps) and K>=0
    if K==0:return [0]*len(loads)
    lo=min(loads)-1;hi=max(loads)+K*max(steps)
    def count(T):
        return sum(max(0,(T-x)//w+1) for x,w in zip(loads,steps))
    while hi-lo>1:
        mid=(lo+hi)//2
        if count(mid)>=K:hi=mid
        else:lo=mid
    T=hi
    chosen=[max(0,(T-1-x)//w+1) for x,w in zip(loads,steps)]
    left=K-sum(chosen)
    for i,(x,w) in enumerate(zip(loads,steps)):
        if left and x+chosen[i]*w==T:
            chosen[i]+=1;left-=1
    assert left==0
    return chosen

def check_compressed():
    checked=0
    for loads,steps in [([0,0,0],[2,3,3]),([4,1,7,4],[1,3,2,2]),
                        ([0,10],[7,1]),([8,8,8],[5,2,3])]:
        for K in range(65):
            l=list(loads);cnt=[0]*len(l)
            for _ in range(K):
                i=min(range(len(l)),key=lambda j:(l[j],j))
                cnt[i]+=1;l[i]+=steps[i]
            assert cnt==compressed_prefix(loads,steps,K)
            checked+=1
    return checked

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--exhaustive',action='store_true')
    p.add_argument('--compressed',action='store_true')
    args=p.parse_args()
    cases=[
        ([1,1],[1,1],[1,2]),
        ([F(3,10),F(1,10)],[1,1],[1,F(101,100)]),
        ([1,2],[3,4,5],[1,2,3]),
        ([1],[1,1,1,1],[1,1,1]),
        ([1,2,3,4],[1],[1,1,1]),
        ([2,1,F(1,3)],[4,2,F(1,2)],[F(1,9),1,9]),
        ([7,5,3],[6,4,2],[1,2,3,4]),
        ([1],[1],[1,2,3,4]),
        ([],[1,2,3,4],[1,2,3]),
        ([1,2,3,4],[],[1,2,3]),
        ([1],[1,2],[1,1,2]),
        ([1,1,1,1],[1,1,1],[1,F(3,2),2,3]),
    ]
    out=[];branches={}
    for X,Y,rs in cases:
        items,rr,B,branch,s=construct(X,Y,rs)
        assert check_phi_fpo(items,rr,B,s)
        branches[branch]=branches.get(branch,0)+1
        rec=dict(n=len(rr),m=len(items),branch=branch,ratio=str(exact_factor(items,rr,B)))
        if args.exhaustive and len(items)<=7 and len(rr)<=4:
            rec['all_allocations']=enumerate_optimum(items,rr)
        out.append(rec)
    # The two extreme allocations of the examples that attain the factor.
    sharp=[]
    for n in range(2,8):
        for Q in (20,100):
            a=F(618,1000);eps=a/Q
            rs=[1+F(i,n*Q) for i in range(n)]
            items=[('X',eps)]*Q+[('Y',F(1))]*n
            B1=[[Q+i] for i in range(n)];B1[-1]+=list(range(Q))
            B2=[[Q,Q+1]]+[[Q+i+1] for i in range(1,n-1)]+[list(range(Q))]
            f1=1+(a-eps)/rs[-1];f2=1/a
            assert exact_factor(items,rs,B1)==f1
            assert exact_factor(items,rs,B2)==f2
            assert check_phi_fpo(items,rs,B1,rs[-1])
            assert check_phi_fpo(items,rs,B2,rs[-1],check_fair=False)
            ii,rr,B,branch,s=construct([eps]*Q,[1]*n,rs)
            assert check_phi_fpo(ii,rr,B,s)
            alg=exact_factor(ii,rr,B)
            assert alg>=min(f1,f2) # lower bound derived separately
            sharp.append(dict(n=n,Q=Q,formula_opt=str(min(f1,f2)),algorithm=str(alg),branch=branch))
    result=dict(fixtures=out,branches=branches,sharp=sharp)
    if args.compressed:result['compressed_prefix_cases']=check_compressed()
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__':
    main()
