#!/usr/bin/env python3
"""Exact QF_LRA necessary relaxation: m9, extra-V U1/H2,
t,n chosen maxima a,b in T, t has EMPTY nonanchor bonus eligibility.
No solver invocation. Default prints static reproducibility receipt only.
Use --output PATH to emit frozen SMT-LIB assertions for independently approved run.
"""
from itertools import product
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROWS = ("e", "n", "t")
GOODS = ("u", "v1", "v2", "h1", "h2", "l", "a", "b", "p")
masks = {g: 1 << i for i, g in enumerate(GOODS)}
def M(*goods):
    return sum(masks[g] for g in goods)
U, V, H, L, T, P = M("u"), M("v1","v2"), M("h1","h2"), M("l"), M("a","b"), M("p")
E, N, K = U|L, V|H, U|P
W, F, R = U|M("h1"), V|P, U|V|H|L|P
OLD = (E,N,T)
def B(i, mask):
    return "0" if not mask else f"sum_{i}_{mask:03x}"
def C(i, g):
    return B(i, M(g))
def Q(i):
    return f"theta_{i}"
def op(s, *args):
    return "(" + s + " " + " ".join(args) + ")"
def fail_cuts(bs):
    out = []
    for i, row in enumerate(ROWS):
        for j in range(3):
            if i == j or bs[j].bit_count() < 3:
                continue
            for k in range(9):
                if bs[j] & (1 << k):
                    out.append(op(">",B(row,bs[j] ^ (1 << k)),B(row,bs[i])))
    return out
def allocs(nlabels):
    for lab in product(range(nlabels), repeat=9):
        if nlabels == 4 and 3 not in lab:
            continue
        bs = [0,0,0]
        for k,i in enumerate(lab):
            if i < 3:
                bs[i] |= 1 << k
        if min(x.bit_count() for x in bs) >= 2:
            yield bs, lab.count(3)
def generate():
    lines = ["(set-logic QF_LRA)"]
    for i in ROWS:
        for g in GOODS:
            lines.append(f"(declare-const {i}_{g} Real)")
        lines.append(f"(declare-const {Q(i)} Real)")
        for mask in range(1,1<<9):
            args = [f"{i}_{g}" for k,g in enumerate(GOODS) if mask & (1 << k)]
            val = args[0] if len(args)==1 else op("+",*args)
            lines.append(f"(define-fun {B(i,mask)} () Real {val})")
    base = []
    def A(s): base.append(s)
    def gt(i,x,y): A(op(">",B(i,x),B(i,y)))
    def low(i,x): A(op("<",B(i,x),Q(i)))
    def ge(i,x,y): A(op(">=",B(i,x),B(i,y)))
    # Generic positivity; all thresholds exceed own largest singleton.
    for i in ROWS:
        for g in GOODS:
            A(op(">",C(i,g),"0"))
            A(op(">",Q(i),C(i,g)))
    # Physical native roles: chosen unique max t=a, n=b.
    for i,g0 in (("t","a"),("n","b")):
        for g in GOODS:
            if g != g0:
                A(op(">",C(i,g0),C(i,g)))
    # e's chosen max is u or h1. h1 is e-favorite H (generic).
    gt("e",M("h1"),M("h2"))
    cases = []
    for g0 in ("u","h1"):
        terms = [op(">",C("e",g0),C("e",g)) for g in GOODS if g != g0]
        # E_t empty: every nonanchor g has t(a+g) strictly below floor.
        terms += [op("<",B("t",M("a",g)),Q("t"))
                  for g in GOODS if g not in ("a","b",g0)]
        cases.append(op("and",*terms))
    A(op("or",*cases))
    # Old native E,N,T meet floors and mutually literal EFX.
    for i,bs in zip(ROWS,OLD):
        A(op(">=",B(i,bs),Q(i)))
    for bad in fail_cuts(OLD):
        # not (> cut own) = literal weak cut safety.
        A(op("not",bad))
    # Native envy path and strict gains.
    gt("e",T,E); gt("e",E,N)
    gt("n",N,E); gt("n",N,T)
    gt("t",T,E); gt("t",T,N)
    gt("n",K,N); gt("e",W,T); gt("t",F,T)
    # Endpoint thresholds from exact ordinary-Pmax arbitrary-floor transfer.
    for i in ("e","t"):
        low(i,N); low(i,K)
        A(op(">",op("*","2",Q(i)),B(i,R)))
    # Native §7.1 singleton/block ranks. e U singleton, V two goods.
    gt("e",L,P); gt("e",U,V)
    gt("t",V,U); gt("t",P,H); gt("t",P,L)
    gt("n",H,P); gt("n",P,L)
    for g in ("a","b"):
        gt("e",U,M(g)); gt("e",M(g),L)
        gt("t",V,M(g)); gt("t",M(g),P)
        ge("n",N,M(g,"p"))  # weak native Eq5
    # Native e W uses e-best H atom, and F is e full-low.
    low("e",F)
    # Derived exact PI ranks, independently audited for this geometry.
    gt("n",N,T|L); gt("n",N,T|M("h2"))
    gt("n",P,M("a","l")); gt("n",P,M("a","h2"))
    # Derived t V_i+p>a (strict), from t Eempty and t F>T.
    for g in ("v1","v2"):
        gt("t",M(g,"p"),M("a"))
    lines.extend(op("assert",x) for x in base)
    counts = {str(k):0 for k in range(4)}
    for bs,c in allocs(3):
        assert c == 0
        fail = [op("<",B(i,bs[j]),Q(i)) for j,i in enumerate(ROWS)]
        fail += fail_cuts(bs)
        lines.append(op("assert",op("or",*fail)))
        counts["0"] += 1
    # All partial ordinary-Pareto improvements forbidden: either a strict
    # old-utility loss, a literal cut veto, or all old utilities exactly equal.
    for bs,c in allocs(4):
        assert 1 <= c <= 3
        fail = [op("<",B(i,bs[j]),B(i,OLD[j])) for j,i in enumerate(ROWS)]
        fail += fail_cuts(bs)
        fail.append(op("and",*[op("=",B(i,bs[j]),B(i,OLD[j]))
                               for j,i in enumerate(ROWS)]))
        lines.append(op("assert",op("or",*fail)))
        counts[str(c)] += 1
    assert counts == {"0":11508,"1":26460,"2":22680,"3":7560}
    out = ("\n".join(lines)+"\n").encode("ascii")
    receipt = {"base_assertions":len(base),"blockers_by_charity":counts,
               "assertions":len(base)+sum(counts.values()),
               "smt_bytes":len(out),"smt_sha256":sha256(out).hexdigest(),
               "source_scope":"T2 extra-V U1/H2, t=a,n=b,E_t empty",
               "solver_executed":False}
    return out, receipt

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output")
    args=p.parse_args()
    out, receipt=generate()
    if args.output:
        Path(args.output).write_bytes(out)
    print(json.dumps(receipt,sort_keys=True))
if __name__ == "__main__":
    main()
