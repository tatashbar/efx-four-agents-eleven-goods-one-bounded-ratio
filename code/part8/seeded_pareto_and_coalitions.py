#!/usr/bin/env python3
"""Part VIII, Chapters 148 and 149: a partial division whose completions are never both
EFX and Pareto optimal (two agents, four goods), and the examples with five and six goods in
which every fair rule can be manipulated by both agents together.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import product
import platform

def subsets(m):
    return [frozenset(i for i in range(m) if mask >> i & 1) for mask in range(1 << m)]

def allocations(m):
    universe = frozenset(range(m))
    for s in subsets(m):
        yield s, universe-s

def utils(rows, labels):
    return tuple(v(s) for v,s in zip(rows,labels))

def efx(rows, labels):
    return all(rows[i](labels[i]) >= rows[i](labels[j]-{g})
               for i,j in [(0,1),(1,0)] for g in labels[j])

def dominates(x,y):
    return all(a >= b for a,b in zip(x,y)) and x != y

def mms(v,m):
    return max(min(v(a),v(b)) for a,b in allocations(m))

def fmt(s,names):
    return '{'+','.join(names[i] for i in sorted(s))+'}'

def chapter148():
    # Atom order p,a,b,c. Pure values common. All numbers exact.
    pure = {1:F(1,2),2:F(2),3:F(1)}
    pvals = (
        [F(3,5),F(2),F(5),F(6),F(5),F(6),F(6),F(7)],
        [F(2,5),F(1),F(3),F(9,2),F(3,2),F(4),F(9,2),F(6)]
    )
    def row(vals):
        def v(s):
            if 0 not in s: return sum((pure[i] for i in s),F(0))
            return vals[sum(1 << (i-1) for i in s if i)]
        return v
    rows=tuple(map(row,pvals))
    for v in rows:
        for s in subsets(4):
            for g in set(range(4))-s:
                assert v(s|{g})>v(s)
    X=(frozenset({0,1}),frozenset({2,3}))
    Y=(frozenset({2}),frozenset({0,1,3}))
    W=(frozenset({0,3}),frozenset({1,2}))
    all_a=list(allocations(4)); all_u=[utils(rows,a) for a in all_a]
    floors=utils(rows,X)
    floor_allocs=[]
    names='pabc'
    print('Chapter 148, all 16 complete labelled assignments: A;B; utilities; EFX; globally PO; seed-floor feasible')
    for a,u in zip(all_a,all_u):
        is_efx=efx(rows,a)
        po=not any(dominates(z,u) for z in all_u)
        floor=all(x>=f for x,f in zip(u,floors))
        if floor: floor_allocs.append(a)
        print(fmt(a[0],names),fmt(a[1],names),','.join(map(str,u)),is_efx,po,floor)
    assert set(floor_allocs)=={X,Y}
    assert efx(rows,X) and not efx(rows,Y) and dominates(utils(rows,Y),floors)
    assert efx(rows,W) and not any(dominates(z,utils(rows,W)) for z in all_u)
    print('Chapter 148 passed: exactly X and Y meet floors; only X EFX; Y dominates X; W EFX and globally PO.')

def chapter149():
    for m in (5,6):
        ex=tuple(F(1,k+1) for k in range(m-4))
        weights={'L':tuple(map(F,(10,9,8,6)))+ex,
                 'H':(F(10),F(9),F(8),F(79,10))+ex,
                 'D':tuple(map(F,(100,9,8,6)))+ex}
        def row(w): return lambda s: sum(sorted((w[i] for i in s),reverse=True)[:2],F(0))
        types={k:row(w) for k,w in weights.items()}
        mu={k:mms(v,m) for k,v in types.items()}
        assert mu=={'L':F(16),'H':F(17),'D':F(17)}
        P=frozenset({0,3}); Q=frozenset({1,2})
        def head(s): return frozenset(sorted(s)[:2]) # public ranking
        fair={}
        print('Chapter 149, goods',m,'MMS', {k:str(v) for k,v in mu.items()})
        for a,b in product(types,repeat=2):
            rows=types[a],types[b]
            fs=[]
            for x in allocations(m):
                u=utils(rows,x)
                if efx(rows,x) and u[0]>=mu[a] and u[1]>=mu[b]: fs.append(x)
            assert fs
            fair[a,b]=fs
            outcomes={tuple(head(s) for s in x) for x in fs}
            if (a,b)==('L','H'): assert outcomes=={(Q,P)}
            if (a,b)==('H','L'): assert outcomes=={(P,Q)}
            if (a,b)==('L','L'): assert outcomes=={(P,Q),(Q,P)}
            if (a,b)==('D','D'):
                assert all(x[0]=={0} or x[1]=={0} for x in fs)
            print(a+b,'fair assignments',len(fs),'head outcomes',sorted(tuple(tuple(sorted(s)) for s in x) for x in outcomes))
        for x in fair['D','D']:
            u=utils((types['D'],types['D']),x)
            dev=('H','L') if x[0]=={0} else ('L','H')
            assert all(dominates(utils((types['D'],types['D']),y),u) for y in fair[dev])
        print('Chapter 149 passed: forced mixed orientations and strict weak-coalition benefit for every DD fair outcome.')

if __name__=='__main__':
    print('Python',platform.python_version(),'; exact fractions; no external dependencies.')
    chapter148()
    chapter149()
