"""Exact independent finite controls for analytical constructions.
These checks verify specified fixtures, not universal theorems.
"""
from fractions import Fraction as F
from itertools import product,combinations
def valuations(W,A,k=None):
    return tuple(sum(sorted((W[i][g] for g in A[i]),reverse=True)[:k]) if k else sum(W[i][g] for g in A[i]) for i in range(len(W)))
def efx(W,A,k=None):
    def v(i,S): return sum(sorted((W[i][g] for g in S),reverse=True)[:k]) if k else sum(W[i][g] for g in S)
    return all(v(i,A[i])>=v(i,A[j]-{g}) for i in range(len(W)) for j in range(len(W)) for g in A[j])
def all_maps(n,m):
    return ([{g for g in range(m) if y[g]==i} for i in range(n)] for y in product(range(n),repeat=m))
def po_efx(W,k=None):
    a=list(all_maps(len(W),len(W[0])));u=[valuations(W,x,k) for x in a]
    return [x for x,t in zip(a,u) if efx(W,x,k) and not any(all(z>=y for z,y in zip(s,t)) and s!=t for s in u)]
def O44():
    e=F(1,20); a=[1,e,1-2*e]; b=[e,1,1-2*e]
    true=po_efx([a,b]); assert len(true)==2
    ae=po_efx([[F(3,4),1,F(3,4)],b]);be=po_efx([a,[1,F(3,4),F(3,4)]])
    assert ae==[[{0,2},{1}]] and be==[[{0},{1,2}]]
    assert valuations([a,b],ae[0])[0]==2-2*e
    assert valuations([a,b],be[0])[1]==2-2*e
    print("O44: truth and two deviations, all eight allocations/profile; exact fixture PASS")
def O29():
    s=3; goods=['p']+[f'{x}{i}' for i in range(1,s+1) for x in 'axuv']+[f't{j}' for j in range(1,s)]
    ids={g:i for i,g in enumerate(goods)}; rows=[]
    def row(kw):
        r=[F(1,10)]*len(goods);r[ids['p']]=20
        for g,v in kw.items():r[ids[g]]=v
        rows.append(r)
    for i in range(1,s+1):
        row({f'a{i}':15,f'x{i}':5,f'u{i}':11,f'v{i}':11})
        row({f'u{i}':10,f'v{i}':10,f'a{i%s+1}':15,**{f't{j}':6 for j in range(1,s)}})
    row({'a1':11,'a2':11})
    B=[]
    for i in range(1,s+1):B.extend([{ids[f'a{i}'],ids[f'x{i}']},{ids[f'u{i}'],ids[f'v{i}']}])
    B.append({ids['p'],ids['t1']})
    assert efx(rows,B,2) and min(valuations(rows,B,2))>=20
    A=[set(x) for x in B];A[0]={ids['a1'],ids['v1'],ids['x1']};A[1]={ids['u1'],ids['t1'],ids['t2']};A[-1]={ids['p']}
    assert len(set.union(*A))==len(goods) and sum(map(len,A))==len(goods)
    assert efx(rows,A,2) and valuations(rows,A,2)==(26,16,20,20,20,20,20)
    print("O29: all-H partial seed and explicit ordinary complete witness PASS (nonexistence proof analytic)")
def O21():
    # identical capped valuations: high goods must be bare when H > k*L.
    n=3;k=2;W=[[5,5,1,1,1,1]]*n; a=list(all_maps(n,6))
    ef=[x for x in a if efx(W,x,k)]
    opt=max(sum(valuations(W,x,k)) for x in a); efopt=max(sum(valuations(W,x,k)) for x in ef)
    assert opt==14 and efopt==12 and not po_efx(W,k)
    print("O21/O22: identical capped high/low fixture, EFX welfare=12 vs optimum=14; no EFX+PO PASS")
def O33():
    # Exhaustively compare bilateral Pareto-improvement criterion for two physical types.
    from random import Random
    rng=Random(33)
    for _ in range(15):
        n=3;m=5;W=[[rng.randint(1,8)]*2+[rng.randint(1,8)]*3 for i in range(n)]
        a=list(all_maps(n,m));u=[valuations(W,x) for x in a]
        for x,t in zip(a,u):
            glob=any(all(z>=y for z,y in zip(s,t)) and s!=t for s in u)
            bi=False
            for i,j in combinations(range(n),2):
                S=sorted(x[i]|x[j])
                for reassign in product((i,j),repeat=len(S)):
                    ui=sum(W[i][g] for g,k in zip(S,reassign) if k==i)
                    uj=sum(W[j][g] for g,k in zip(S,reassign) if k==j)
                    if ui>=t[i] and uj>=t[j] and (ui>t[i] or uj>t[j]):bi=True;break
                if bi:break
            assert glob==bi
    print("O33: 15 two-type integer profiles, all assignments and bilateral reallocations PASS")
def O43():
    # Algebraic EF1-to-EF finite-n inequality on a sample of exact fractions.
    for n in range(2,10):
        for th in [F(1,4),F(1,2),F(1),F(3,2)]:
            beta=max(F(0),1-th+th/n);alpha=beta/(1+th/n)
            assert 0<=alpha<=beta<=1
            for a in [F(1,n),F(1,2),F(1)]:
                if n*a+(n-1)*th/n>=1: assert a>=beta/n
    print("O43: finite-n algebra controls PASS (not a construction proof)")
if __name__=='__main__':
    O21();O29();O33();O43();O44()
