"""Part VI, Chapter 77: the round-robin construction on given examples.
A check of examples, not a proof. Only the standard library; exact arithmetic.
"""
from fractions import Fraction as F
from itertools import product

def efx_ok(cost, alloc):
    for i,row in enumerate(cost):
        totals=[sum((row[g] for g in a),F(0)) for a in alloc]
        own=alloc[i]
        trim=totals[i]-(min(row[g] for g in own) if own else 0)
        if trim>min(totals): return False
    return True

def matching(cost,labels):
    n=len(cost); owner=[-1]*n
    edges=[]
    for row in cost:
        full=[sum((row[g] for g in a),F(0)) for a in labels]
        mini=min(full)
        edges.append([k for k,a in enumerate(labels)
                      if full[k]-(min(row[g] for g in a) if a else 0)<=mini])
    def dfs(i,seen):
        for k in edges[i]:
            if k in seen: continue
            seen.add(k)
            if owner[k]<0 or dfs(owner[k],seen):
                owner[k]=i; return True
        return False
    for i in range(n):
        if not dfs(i,set()): return None
    ans=[None]*n
    for k,i in enumerate(owner): ans[i]=labels[k][:]
    return ans

def rr_private(cost,lows,remaining=None):
    n=len(cost); R=set(range(len(cost[0]))) if remaining is None else set(remaining)
    q,r=divmod(len(R),n); alloc=[[] for _ in range(n)]
    s=[len(R&L) for L in lows]
    order=sorted(range(n),key=lambda i:(-s[i],i))
    E=order[:r]; O=order[r:]
    def pick(i):
        g=min(R,key=lambda g:(cost[i][g],g not in lows[i],g))
        R.remove(g); alloc[i].append(g)
    if q==0:
        for i in E: pick(i)
        return alloc
    for i in E: pick(i)
    def state_key(i):
        return (0 if R&lows[i] else 1 if s[i] else 2,i)
    E=sorted(E,key=state_key)
    for i in E: pick(i)
    O=sorted(O,key=lambda i:(s[i]==0,i))
    for i in O: pick(i)
    case1=(r==0 or sum(x>=2 for x in s)>=r)
    if q>=2:
        for i in E: pick(i)
        # Crucial delay: inspect ordinary LOW AFTER extras second normal.
        O=sorted(O,key=state_key) if case1 else list(reversed(O))
        for i in O: pick(i)
        for _ in range(2,q):
            for i in E+O: pick(i)
    assert not R
    return alloc

def n3_single_low(cost,ell):
    n=3; R=set(range(len(cost[0]))); removed=[]
    while R:
        mins=[min(row[g] for g in R) for row in cost]
        g=next((g for g in sorted(R)
                if sum(cost[i][g]==mins[i] for i in range(n))>=2),None)
        if g is None: break
        R.remove(g); removed.append(g)
    lows=[{g for g in R if cost[i][g]==ell[i]} for i in range(n)]
    assert all(sum(g in L for L in lows)<=1 for g in R)
    labels=rr_private(cost,lows,R)
    for g in reversed(removed):
        ans=None
        for k in range(n):
            trial=[a[:] for a in labels]; trial[k].append(g)
            ans=matching(cost,trial)
            if ans is not None: break
        assert ans is not None; labels=ans
    assert efx_ok(cost,labels)
    assert sorted(g for a in labels for g in a)==list(range(len(cost[0])))
    return labels

if __name__=='__main__':
    # Deterministic arbitrary incidence examples in {1,2,3}, including ties.
    patterns=list(product((1,2,3),repeat=3))
    for cols in product(patterns,repeat=3):
        cost=list(map(list,zip(*cols))); n3_single_low(cost,[1,1,1])
    for m in range(1,24):
        for t in range(27):
            cols=[patterns[(t+g*g+5*g)%27] for g in range(m)]
            cost=list(map(list,zip(*cols))); n3_single_low(cost,[1,1,1])
    # Arbitrary n with private LOW, broad H/M=2, varying LOW values.
    for n in range(2,7):
        for m in range(1,30):
            for shift in range(n):
                lows=[set() for _ in range(n)]
                cost=[[F(50+(7*g+13*i)%51) for g in range(m)] for i in range(n)]
                for g in range(m):
                    if (g+shift)%4!=0:
                        i=(g*g+shift)%n
                        lows[i].add(g); cost[i][g]=F(1+(g%4),2)
                alloc=rr_private(cost,lows)
                assert efx_ok(cost,alloc)
                assert sorted(g for a in alloc for g in a)==list(range(m))
    print('Exact round-robin and matching examples passed.')
