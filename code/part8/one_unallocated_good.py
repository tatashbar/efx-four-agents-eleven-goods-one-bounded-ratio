#!/usr/bin/env python3
"""Part VIII, Chapter 111: the examples behind the exact limits for at most one unallocated
good. The program checks the numbers of the examples for 5, 6, 7, 8 and 12 agents, that the
given partial allocation is EFX, the number of agents below their best good, and one complete
EFX allocation. It does not go through all allocations.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from fractions import Fraction as F
from itertools import combinations

def val(v,i,S): return sum((v[i][g] for g in S),F(0))

def partition_check(rows, goods, alloc, complete=False):
    assert set(alloc)==set(rows)
    flat=[g for i in rows for g in alloc[i]]
    assert len(flat)==len(set(flat))
    assert set(flat)<=set(goods)
    if complete: assert set(flat)==set(goods)

def efx_check(rows, goods, v, alloc, complete=False):
    partition_check(rows,goods,alloc,complete)
    for i in rows:
        for j in rows:
            for g in alloc[j]:
                assert val(v,i,alloc[i])>=val(v,i,set(alloc[j])-{g}), (i,j,g,alloc)

def lows(rows,goods,v,alloc):
    return [i for i in rows if val(v,i,alloc[i])<max(v[i][g] for g in goods)]

def build5(b,extras):
    assert 0<=b<=5 and extras>=0
    # both guards bare: b=0 (m13), P singleton only: b=1 (m12),
    # both singletons: b>=2 (m11).
    P=("p",) if b>=1 else ("p1","p2")
    Q=("q",) if b>=2 else ("q1","q2")
    rows=("A","B","C","P","Q")
    seed={"A":("a","u","w"),"B":("b","v"),"C":("c","d"),"P":P,"Q":Q}
    bg=tuple("extra"+str(j) for j in range(extras))
    goods=tuple(g for i in rows for g in seed[i])+("g","h")+bg
    eps=F(1,1000*len(goods)); E=len(goods)*eps
    v={i:{g:eps for g in goods} for i in rows}
    v["A"].update(a=F(7,10),u=F(3,20),w=F(3,20),c=F(41,50),g=F(1,5),h=F(1,5))
    v["B"].update(b=F(9,10),v=F(1,10))
    v["C"].update(c=F(19,20),d=F(1,20),u=F(2,5))
    v["P"].update(a=F(15,16),g=F(1,8),h=F(1,8))
    v["Q"].update(b=F(15,16),g=F(1,8),h=F(1,8))
    for x in P:
        v["P"][x]=F(1) if len(P)==1 else F(1,2)
        v["B"][x]=F(6,5) if len(P)==1 else F(3,5)
    for x in Q:
        v["Q"][x]=F(1) if len(Q)==1 else F(1,2)
        v["C"][x]=F(6,5) if len(Q)==1 else F(51,100)
    witness={"A":("c","w","v","d")+bg,"B":P,"C":Q+("u",),
             "P":("a","g"),"Q":("b","h")}
    # Exact consequences of a loss.
    assert v["A"]["u"]+v["A"]["w"]+v["A"]["g"]+v["A"]["h"]+E < 1
    q_partial=F(0) if len(Q)==1 else max(v["C"][x] for x in Q)
    assert q_partial+v["C"]["u"]+v["C"]["d"]+E < 1
    p_partial=F(0) if len(P)==1 else max(v["B"][x] for x in P)
    assert p_partial+v["B"]["v"]+E < 1
    for i,critical in (("P","a"),("Q","b")):
        assert v[i]["g"]+v[i]["h"]+E < 1
        assert v[i][critical]+E < 1
        # Once designated critical locked, guard cannot lose any part.
        partial=F(0) if len(seed[i])==1 else max(v[i][x] for x in seed[i])
        assert partial+v[i]["g"]+v[i]["h"]+E < 1
    # Both coins consumed by guards forces both A residual mates.
    assert v["A"]["c"]+max(v["A"]["u"],v["A"]["w"])+E < 1
    # C's mixed proper-cut veto after A receives c,u,w.
    assert v["C"]["c"]+v["C"]["u"] > val(v,"C",Q)+v["C"]["d"]+E
    # Original critical/guard stock stays: lock B v, forbid P coin, A coin.
    assert v["B"]["b"]+E < 1
    assert val(v,"B",P)>1+E
    assert v["A"]["a"]+max(v["A"]["g"],v["A"]["h"]) < 1
    assert min(v["P"]["a"]+v["P"][x] for x in ("g","h"))>1+E
    assert v["A"]["a"]+max(v["A"]["u"],v["A"]["w"])+E < 1
    assert v["C"]["c"]+E < 1
    assert val(v,"C",Q)>1+E
    assert min(v["Q"]["b"]+v["Q"][x] for x in ("g","h"))>1+E
    assert min(v["A"]["c"]+v["A"][x] for x in ("g","h"))>1+E
    return rows,goods,v,seed,witness,min(b,2)

def build_large(n,b,extras):
    assert n>=6 and 0<=b<=n and extras>=0
    r=min(b,3)
    rows=tuple("A"+str(i) for i in range(1,4))+tuple("B"+str(i) for i in range(1,4))+tuple("G"+str(j) for j in range(n-6))
    seed={}
    for i in range(1,4):
        seed["A"+str(i)]=("a"+str(i),"b"+str(i))
        seed["B"+str(i)]=("z"+str(i),) if i<=r else ("c"+str(i),"d"+str(i))
    for j in range(n-6):
        seed["G"+str(j)]=("p"+str(j),) if r else ("p"+str(j),"p_other"+str(j))
    bg=tuple("extra"+str(j) for j in range(extras))
    goods=tuple(x for i in rows for x in seed[i])+("g","h")+bg
    eps=F(1,800*len(goods)); E=len(goods)*eps
    tau=F(15,16); coin=F(1,8)
    v={i:{g:eps for g in goods} for i in rows}
    for i in range(1,4):
        A,B="A"+str(i),"B"+str(i)
        a,b0=seed[A]
        v[A][a]=F(9,10); v[A][b0]=F(1,10)
        for x in seed[B]:
            v[A][x]=F(6,5) if i<=r else F(3,5)
            v[B][x]=F(1) if i<=r else F(1,2)
        v[B]["a"+str(i%3+1)]=tau
        v[B]["g"]=v[B]["h"]=coin
        partial=F(0) if i<=r else F(3,5)
        assert partial+F(1,10)+E<1
        assert 2*coin+E<1 and tau+E<1
        own_partial=F(0) if i<=r else F(1,2)
        assert own_partial+2*coin+E<1
        assert F(9,10)+E<1
        assert val(v,A,seed[B])>1+E
        assert tau+coin>1+E
    for j in range(n-6):
        G="G"+str(j)
        for x in seed[G]:
            v[G][x]=F(1) if r else F(1,2)
            v["A1"][x]=F(6,5) if r else F(3,5)
        partial=F(0) if r else F(1,2)
        assert partial+E<1
        assert val(v,"A1",seed[G])>1+E
    witness={"A"+str(i):seed["B"+str(i)] for i in range(1,4)}
    witness.update(B1=("a2","g"),B2=("a3","h"),B3=("a1","b1","b2","b3")+bg)
    for j in range(n-6):
        key="G"+str(j); witness[key]=seed[key]
    return rows,goods,v,seed,witness,r

def boundary(n,b):
    if n==5: return 12 if b==0 else 11 if b==1 else 10
    return 2*n+1 if b==0 else n+6 if b==1 else n+5 if b==2 else n+4

def verify(n,b,extras):
    rows,goods,v,seed,witness,r=build5(b,extras) if n==5 else build_large(n,b,extras)
    assert len(rows)==n and len(goods)==boundary(n,b)+1+extras
    assert all(v[i][g]>0 for i in rows for g in goods)
    assert all(val(v,i,seed[i])==1 for i in rows)
    assert len(lows(rows,goods,v,seed))==r<=b
    charity=set(goods)-set(g for i in rows for g in seed[i])
    assert len(charity)==2+extras and {"g","h"}<=charity
    assert all(val(v,i,charity)<=1 for i in rows)
    efx_check(rows,goods,v,seed)
    efx_check(rows,goods,v,witness,True)
    sacrificed="A" if n==5 else "B3"
    assert val(v,sacrificed,witness[sacrificed])<1
    print(f"PASS n={n} b={b} m={len(goods)} extras={extras} low={r} "
          f"ordinary_sacrifice={val(v,sacrificed,witness[sacrificed])}")

if __name__=="__main__":
    for n in (5,6,7,8,12):
        for b in (0,1,2,3,n):
            for extras in (0,1,4):
                verify(n,b,extras)
    print("all examples passed")
