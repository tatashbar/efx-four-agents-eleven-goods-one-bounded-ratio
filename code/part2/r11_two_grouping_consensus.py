#!/usr/bin/env python3
"""Exact integer replication of R11 consensus examples and combinatorial boundaries.
No dependencies. The mathematical theorems do not depend on enumeration.
"""
from itertools import combinations
from fractions import Fraction

A=[99,100,100,101,599,600,600,601,199,200,200,201]
B=[599,600,600,601,101,100,100,99,301,300,300,299]
C=[251,700,100,249,699,100,250,701,101,250,700,99]
D=[401,1100,140,399,601,170,190,599,699,220,240,701]
V=[A,B,C,D]

def determinant(a):
    if len(a)==1: return a[0][0]
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in a[1:]]) for j,x in enumerate(a[0]))

def sums(row,bundles): return [sum(row[g] for g in B) for B in bundles]
def maxcut(row,B): return sum(row[g] for g in B)-min((row[g] for g in B),default=0)
def sym_efx(row,bundles):
    return all(x>=maxcut(row,B) for x in sums(row,bundles) for B in bundles)
def efx(rows,bundles,owners):
    for i,r in enumerate(rows):
        B_i=bundles[owners[i]]
        for B in bundles:
            if sum(r[g] for g in B_i)<maxcut(r,B): return False
    return True

def double_conflict(a,b):
    E=[(x,y) for x,y in combinations(range(len(a)),2) if (a[x]-a[y])*(b[x]-b[y])<0]
    return next(((p,q) for p,q in combinations(E,2) if not set(p)&set(q)),None)

def factor(left,right,n):
    """n edge colors via repeated augmenting-path perfect matchings."""
    remaining=set(range(len(left))); out=[]
    L=sorted(set(left)); R=sorted(set(right))
    assert len(L)==len(R)
    for _ in range(n):
        adj={a:[] for a in L}
        for g in sorted(remaining): adj[left[g]].append(g)
        match={}
        def augment(a,seen):
            for g in adj[a]:
                b=right[g]
                if b in seen: continue
                seen.add(b)
                if b not in match or augment(left[match[b]],seen):
                    match[b]=g; return True
            return False
        for a in L: assert augment(a,set())
        M=sorted(match.values())
        assert len(M)==len(L) and len(set(left[g] for g in M))==len(L)
        out.append(M); remaining-=set(M)
    assert not remaining
    return out

P=[g//4 for g in range(12)]
Q=[(g//4+g%4)%3 for g in range(12)]
for row,partition in zip(V[:3],[P,P,Q]):
    spread=sum(max(row[g] for g in range(12) if partition[g]==j)-min(row[g] for g in range(12) if partition[g]==j) for j in range(3))
    assert spread==6 and min(row)==99
assert determinant([[row[j] for j in [0,1,4,8]] for row in V])==103398780000
assert all(double_conflict(a,b) for a,b in combinations(V,2))
bundles=factor(P,Q,4)
assert all(sym_efx(r,bundles) for r in V[:3])
d=max(range(4),key=lambda k:sums(D,bundles)[k])
owners=[k for k in range(4) if k!=d]+[d]
assert efx(V,bundles,owners)
print("equal example factor",bundles,"owners",owners,"values",[sums(r,bundles) for r in V])

U=[[100,101,102,103,600,601,602,603,200,201,202,203,20],
[600,601,602,603,100,101,102,103,300,301,302,303,20],
[250,701,102,253,700,101,252,703,100,251,702,103,20],
[401,1100,140,399,601,170,190,599,699,220,240,701,5]]
b=[list(range(j,12,4)) for j in range(4)]
b[0].append(12)
assert all(sym_efx(r,b) for r in U[:3])
assert all(double_conflict(a,c) for a,c in combinations(U,2))
d=max(range(4),key=lambda k:sums(U[3],b)[k])
assert efx(U,b,[k for k in range(4) if k!=d]+[d])
print("unequal ordered example",b,"values",[sums(r,b) for r in U])

for n in range(3,31):
    core=set(range(n+1))
    blocks=[core-{x} for x in (0,1,2)]
    assert all(any({a,b}<=S for S in blocks) for a,b in combinations(core,2))
    assert all(len(S)==n for S in blocks)
for n in range(2,31):
    for s in range(1,n):
        t=n+s
        order=list(range(t))
        assert set(order[:2*s])!=set(order[::-1][:2*s])
print("all exact replication assertions PASS")
