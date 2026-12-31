"""Part VI, Chapter 78: the parameterized example for 7 to 20 agents.
A check of examples, not a proof. Only the standard library; exact arithmetic.
"""
from fractions import Fraction as F
from itertools import combinations

def example(n, eps=F(1,100)):
    assert n>=7 and 0<eps<F(1,20)
    k=(n-1)//2
    t=F(3,4)+2*eps; x=1-t; s=F(1,2)+eps; tau=F(1,4)-eps; d=eps
    R=t+d
    rows=[f"A{i}" for i in range(k)]+[f"C{i}" for i in range(k)]+["E"]
    goods=[f"{g}{i}" for i in range(k) for g in "axcd"]+["p","z","g"]
    if n%2==0: rows+=["F"]; goods+=["r","s"]
    assert len(rows)==n and len(goods)==2*n+1
    w={i:{g:d for g in goods} for i in rows}
    for i in rows: w[i]["p"]=F(1)
    for i in range(k):
        w[f"A{i}"].update({f"a{i}":t,f"x{i}":x,f"c{i}":s,f"d{i}":s})
        w[f"C{i}"].update({f"a{(i+1)%k}":t,f"c{i}":F(1,2),f"d{i}":F(1,2),"g":tau,"z":tau})
    w["E"]["z"]=x
    if n%2==0:
        w["F"].update({"r":F(1,2),"s":F(1,2)})
        w["A0"].update({"r":s,"s":s})
    assert all(max(w[i].values())==1 and all(w[i][g]<1 for g in goods if g!="p") for i in rows)
    def v(i,S): return sum(sorted((w[i][g] for g in S),reverse=True)[:2],F(0))
    def check(A,complete):
        used=[g for S in A.values() for g in S]
        assert len(set(used))==len(used) and set(used)<=set(goods)
        if complete: assert set(used)==set(goods)
        assert set(A)==set(rows)
        assert all(v(i,A[i])>=v(i,set(A[j])-{g}) for i in rows for j in rows for g in A[j])
    seed={f"A{i}":[f"a{i}",f"x{i}"] for i in range(k)}
    seed.update({f"C{i}":[f"c{i}",f"d{i}"] for i in range(k)})
    seed["E"]=["p","z"]
    if n%2==0: seed["F"]=["r","s"]
    check(seed,False)
    assert all(v(i,seed[i])>=1 for i in rows)
    witness={i:list(S) for i,S in seed.items()}
    witness.update({"E":["p"],"A0":["a0","g"],"A1":["a1","z"],"A2":["a2","x2","x0","x1"]})
    check(witness,True)
    assert min(v(i,witness[i]) for i in rows)==R
    assert sum(v(i,witness[i])<1 for i in rows)==2
    def heads(i,available):
        return {frozenset(S) for z in (1,2) for S in combinations(available,z) if v(i,S)>R}
    pure=set(goods)-{"p"}
    assert not heads("E",pure)
    if n%2==0:
        assert heads("F",pure)=={frozenset({"r","s"})}
        pure-={"r","s"}
    for i in range(k):
        assert heads(f"A{i}",pure-{f"a{i}"})=={frozenset({f"c{i}",f"d{i}"})}
        assert heads(f"C{i}",pure-{f"c{i}",f"d{i}"})=={frozenset({f"a{(i+1)%k}",z}) for z in ("g","z")}
        assert heads(f"C{i}",pure-{f"a{(i+1)%k}"})=={frozenset({f"c{i}",f"d{i}"})}
        assert heads(f"A{i}",pure-{f"c{i}",f"d{i}"})=={frozenset({f"a{i}",f"x{i}"})}
        assert w[f"A{i}"][f"c{i}"]+w[f"A{i}"][f"d{i}"]>1
        assert w[f"C{i}"][f"a{(i+1)%k}"]+w[f"C{i}"]["g"]>1
        assert w[f"C{i}"]["p"]+w[f"C{i}"]["z"]>1
    return n,len(goods),R

if __name__=="__main__":
    for n in range(7,21): print(example(n))
