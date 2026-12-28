"""Exact illustrative checks for revision 3. These finite checks do NOT prove
the universal mathematical theorems. They verify scope separation and sample
high-matching threshold witnesses using exact integer subset sums."""
from itertools import combinations, product
from functools import lru_cache

def subset_values(row):
    n=len(row); val=[0]*(1<<n); cut=[0]*(1<<n)
    for a in range(1,1<<n):
        bit=a&-a; val[a]=val[a^bit]+row[bit.bit_length()-1]
        cut[a]=val[a]-min(row[g] for g in range(n) if a>>g&1)
    return val,cut

def complete_efx(rows, floors=None):
    n,m=len(rows),len(rows[0]); allmask=(1<<m)-1
    vs,cs=zip(*(subset_values(r) for r in rows))
    if floors is None: floors=[0]*n
    def rec(i,left,masks):
        if i==n-1:
            b=left
            if vs[i][b]<floors[i]: return
            if any(vs[j][masks[j]]<cs[j][b] or vs[i][b]<cs[i][masks[j]] for j in range(i)): return
            return masks+[b]
        b=left
        while True:
            if vs[i][b]>=floors[i] and all(vs[j][masks[j]]>=cs[j][b] and vs[i][b]>=cs[i][masks[j]] for j in range(i)):
                ans=rec(i+1,left^b,masks+[b])
                if ans is not None: return ans
            if b==0: break
            b=(b-1)&left
    ans=rec(0,allmask,[])
    assert ans is not None, "No exact witness"
    assert sum(ans)==allmask and all((a&b)==0 for a,b in combinations(ans,2))
    assert all(vs[i][ans[i]]>=max([floors[i]]+[cs[i][j] for j in ans]) for i in range(n))
    return [list(g+1 for g in range(m) if a>>g&1) for a in ans], [vs[i][a] for i,a in enumerate(ans)]

def matching_number(row,h):
    m=len(row)
    @lru_cache(None)
    def f(mask):
        if not mask:return 0
        a=mask&-mask; i=a.bit_length()-1; tail=mask^a
        v=f(tail)
        for j in range(m):
            if tail>>j&1 and row[i]+row[j]>h:
                v=max(v,1+f(tail^(1<<j)))
        return v
    return f((1<<m)-1)

def outcomes(row):
    s=sorted(row)
    return s[-1]<=s[0]+s[1], s[-1]<=2*s[0]+s[1], s[-1]<=sum(s[:3])

unbounded=[[j*j+1 for j in range(1,12)],[2**j+1 for j in range(1,12)],[(12-j)**3+1 for j in range(1,12)]]
one=[[1]+[100]*10]+unbounded
assert outcomes(one[0])[0] and max(one[0])>2*min(one[0])
assert all(not any(outcomes(r)) for r in one[1:])
print("Pair-dominance profile outside ratio two:",complete_efx(one))
r=[10,20]+list(range(1000,1009))
three=[r,r[4:]+r[:4],list(reversed(r)),unbounded[1]]
assert all(outcomes(x)==(False,False,True) for x in three[:3])
assert not any(outcomes(three[3]))
print("Three-row sum-three profile outside both earlier classes:",complete_efx(three))
zero=[[0,0]+[100]*9,[100,0,0]+[100]*8,[100]*9+[0,0],unbounded[2]]
assert all(outcomes(x)==(False,False,True) for x in zero[:3])
print("Three-row two-zero outlier profile:",complete_efx(zero))

seeded=[[7,8,6,7,8,6,7,8,6,7,7],
        [8,6,7,8,6,7,8,6,7,6,8],
        [10,1,1,1,1,1,1,1,1,1,1]]
seeded=[[4096*x+(1<<g) for g,x in enumerate(row)] for row in seeded]
h=[4096*10+1024]*3
assert all(len(set(subset_values(row)[0]))==2**len(row) for row in seeded)
assert [matching_number(r,t) for r,t in zip(seeded,h)]==[5,5,1]
seed=[(1<<2)|(1<<3),(1<<4)|(1<<5),(1<<0)|(1<<1)]
v,c=zip(*(subset_values(r) for r in seeded))
assert all(v[i][seed[i]]>h[i] and v[i][seed[i]]>=max(c[i][b] for b in seed) for i in range(3))
print("Eleven residual goods, two dense rows and one sparse seeded row:",complete_efx(seeded,h))
all_dense=[seeded[0],seeded[1],[4096*x+(1<<g) for g,x in enumerate([6,8,7,6,8,7,6,8,7,6,7])]]
assert all(matching_number(r,t)>=3 for r,t in zip(all_dense,h))
print("Eleven residual goods, unseeded three dense rows:",complete_efx(all_dense,h))
print("All exact illustrative checks passed.")
