"""Exact branch/DP count for heterogeneous capped-demand literal EFX (O46).
The independent exhaustive oracle is intended only for tiny regression inputs.
"""
from fractions import Fraction
from itertools import combinations, product
from collections import defaultdict

def brute(W,K):
    n=len(W); m=len(W[0]); W=[[Fraction(x) for x in r] for r in W]
    def val(i,S): return sum(sorted((W[i][g] for g in S),reverse=True)[:K[i]])
    ans=0
    for a in product(range(n),repeat=m):
        A=[[g for g in range(m) if a[g]==j] for j in range(n)]
        u=[val(i,A[i]) for i in range(n)]
        ans+=all(u[i]>=val(i,[x for x in A[j] if x!=g]) for i in range(n) for j in range(n) for g in A[j])
    return ans

def count_exact(W,K):
    n=len(W); m=len(W[0]); W=[[Fraction(x) for x in r] for r in W]
    assert n and len(K)==n and all(k>=1 for k in K)
    assert all(len(r)==m and all(x>=0 for x in r) for r in W)
    if m==0:return 1
    K=[min(k,m) for k in K]; C=max(K); universe=set(range(m))
    order=[sorted(universe,key=lambda g:(-W[i][g],g)) for i in range(n)]
    rank=[{g:r for r,g in enumerate(row)} for row in order]
    def val(i,S):return sum(sorted((W[i][g] for g in S),reverse=True)[:K[i]])
    ans=0
    # Enumerate exact small labels and canonical owner heads of large labels.
    def anchors(j,sets,large,used):
        nonlocal ans
        if j==n:
            u=[val(i,sets[i]) for i in range(n)]
            if any(u[i]<val(i,sets[j]-{g}) for i in range(n) for j in range(n) if not large[j] for g in sets[j]):return
            H=[{g for g in universe if K[i]*W[i][g]>u[i]} for i in range(n)]
            if any(len(h)>C*n for h in H):return
            high=sorted(set.union(*H)-used)
            bins=[j for j in range(n) if large[j]]
            fixed=[set(s) for s in sets]
            owner_cut=[max((rank[j][g] for g in sets[j]),default=-1) for j in range(n)]
            def compatible_owner(j,g):return rank[j][g]>owner_cut[j]
            def high_assign(t):
                if t==len(high):
                    if any(len(fixed[j]&H[i])>=K[i] for j in bins for i in range(n)):return
                    pairs=[(i,j,K[i]-len(fixed[j]&H[i])-1) for i in range(n) for j in bins if fixed[j]&H[i]]
                    witnesses=[]
                    def add_witness(t):
                        nonlocal ans
                        if t==len(pairs):
                            owned=set.union(*fixed)
                            # Each globally low decision is independent once witnesses are frozen.
                            def ok(i,j,g):
                                # no high in bin -> all low heads safe
                                if not fixed[j]&H[i]:return True
                                L,lim,budget=witness_map[i,j]
                                return g in L or (rank[i][g]>lim and W[i][g]<=budget)
                            for j in bins:
                                for g in fixed[j]:
                                    if g not in sets[j] and not compatible_owner(j,g):return
                                    for i in range(n):
                                        if g not in H[i] and not ok(i,j,g):return
                                if any(val(i,fixed[j])>u[i] for i in range(n)):return
                            if not bins:
                                ans+=int(owned==universe);return
                            state=tuple(max(0,C+1-len(fixed[j])) for j in bins)
                            dp={state:1}
                            for g in sorted(universe-owned):
                                eligible=[z for z,j in enumerate(bins) if compatible_owner(j,g) and all(ok(i,j,g) for i in range(n))]
                                if not eligible:return
                                nxt=defaultdict(int)
                                for s,num in dp.items():
                                    for z in eligible:
                                        t=list(s);t[z]=max(0,t[z]-1);nxt[tuple(t)]+=num
                                dp=nxt
                            ans+=dp.get((0,)*len(bins),0)
                            return
                        i,j,r=pairs[t]
                        other=set.union(*(fixed[l] for l in range(n) if l!=j)) if n>1 else set()
                        pool=universe-other-H[i]
                        for L0 in combinations(sorted(pool),r):
                            L=set(L0)
                            if any(g not in fixed[j] and not compatible_owner(j,g) for g in L):continue
                            lim=max((rank[i][g] for g in L),default=-1)
                            budget=u[i]-sum(W[i][g] for g in fixed[j]&H[i])-sum(W[i][g] for g in L)
                            if budget<0:continue
                            if any(rank[i][g]<=lim or W[i][g]>budget for g in fixed[j]-H[i]-L):continue
                            new=L-fixed[j]; fixed[j].update(new);witness_map[i,j]=(L,lim,budget)
                            add_witness(t+1)
                            del witness_map[i,j];fixed[j].difference_update(new)
                    witness_map={};add_witness(0);return
                g=high[t]
                for j in bins:
                    if compatible_owner(j,g):
                        fixed[j].add(g); high_assign(t+1);fixed[j].remove(g)
            high_assign(0);return
        avail=sorted(universe-used)
        for size in range(min(C,len(avail))+1):
            for S0 in combinations(avail,size):
                S=set(S0);anchors(j+1,sets+[S],large+[False],used|S)
        if m>C:
            for S0 in combinations(avail,K[j]):
                S=set(S0);anchors(j+1,sets+[S],large+[True],used|S)
    anchors(0,[],[],set());return ans

if __name__=='__main__':
    cases=[
      ([[3,2,1]]*2,[2,2],2),([[1,1,0]]*2,[2,2],4),
      ([[0,0,0]]*2,[2,2],8),([[3,2,1]]*2,[1,2],2),
      ([[3,2,2,0]]*2,[1,2],2),([[1]*4]*3,[2,2,2],36),
      ([[1]*4]*2,[2,2],6),([[1]*5]*2,[2,2],20),
      ([[10,1,1,1,1]]*2,[2,2],2),([[],[],[]],[1,2,3],1)]
    for i,(W,K,e) in enumerate(cases):
        b=brute(W,K);a=count_exact(W,K)
        assert a==b==e,(i,a,b,e)
    print("10 analytic expected-count fixtures: PASS (XP and exhaustive oracle)")
    import random
    rng=random.Random(261230)
    for t in range(40):
        n=rng.choice([2,3]);m=rng.randrange(1,6);K=[rng.randint(1,3) for i in range(n)]
        W=[[rng.randrange(4) for g in range(m)] for i in range(n)]
        a=count_exact(W,K);b=brute(W,K)
        assert a==b,(W,K,a,b)
    print("40 deterministic random tiny exact cross-checks: PASS")
