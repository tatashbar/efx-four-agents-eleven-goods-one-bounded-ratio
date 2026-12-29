#!/usr/bin/env python3
"""Exact necessary QF_LRA relaxation of ALL remaining m9 native T2 shapes:
U2/H1/V2, U2/H2/V1, U3/H1/V1 (L singleton).
Three additive rows, distinct chosen maxima, strict singleton-exceeding floors.
No solver invocation. Default prints static receipt; --output writes assertions.
"""
from itertools import product
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROWS=("e","n","t")
GOODS=("u","z","r","v","s","l","p","a","b")
masks={g:1<<i for i,g in enumerate(GOODS)}
def M(*goods): return sum(masks[g] for g in goods)
L,P,T=M("l"),M("p"),M("a","b")
R=M("u","z","r","v","s","l","p")
SHAPES=(
    ("extra_V",M("u","z"),M("v","r"),M("s")),
    ("extra_H",M("u","z"),M("v"),M("s","r")),
    ("extra_U",M("u","z","r"),M("v"),M("s")),
)
def B(i,mask): return "0" if not mask else f"sum_{i}_{mask:03x}"
def C(i,g): return B(i,M(g))
def Q(i): return f"theta_{i}"
def op(s,*args): return "(" + s + " " + " ".join(args) + ")"
def gt(a,b): return op(">",a,b)
def ge(a,b): return op(">=",a,b)
def lt(a,b): return op("<",a,b)
def V(i,block): return f"native_{i}_{block}"
def old(i):
    return V(i,{"e":"E","n":"N","t":"T"}[i])
def fail_cuts(bs):
    out=[]
    for i,row in enumerate(ROWS):
        for j in range(3):
            if i==j or bs[j].bit_count()<3:
                continue
            for k in range(9):
                if bs[j] & (1<<k):
                    out.append(gt(B(row,bs[j]^(1<<k)),B(row,bs[i])))
    return out
def allocs(nlabels):
    for lab in product(range(nlabels),repeat=9):
        if nlabels==4 and 3 not in lab:
            continue
        bs=[0,0,0]
        for k,i in enumerate(lab):
            if i<3: bs[i]|=1<<k
        if min(x.bit_count() for x in bs)>=2:
            yield bs,lab.count(3)
def native_masks(U,VV,H):
    return {"U":U,"V":VV,"H":H,"L":L,"P":P,"T":T,"R":R,
            "E":U|L,"N":VV|H,"K":U|P,"F":VV|P}
def generate():
    lines=["(set-logic QF_LRA)"]
    base=[]
    def A(s): base.append(s)
    for shape,*_ in SHAPES:
        lines.append(f"(declare-const {shape} Bool)")
    names=[x[0] for x in SHAPES]
    A(op("or",*names))
    for i in range(3):
        for j in range(i+1,3):
            A(op("not",op("and",names[i],names[j])))
    for i in ROWS:
        for g in GOODS:
            lines.append(f"(declare-const {i}_{g} Real)")
        lines.append(f"(declare-const {Q(i)} Real)")
        for mask in range(1,1<<9):
            args=[f"{i}_{g}" for k,g in enumerate(GOODS) if mask & (1<<k)]
            val=args[0] if len(args)==1 else op("+",*args)
            lines.append(f"(define-fun {B(i,mask)} () Real {val})")
        maps=[native_masks(U,VV,H) for _,U,VV,H in SHAPES]
        for block in maps[0]:
            v0,v1,v2=(B(i,d[block]) for d in maps)
            val=v0 if v0==v1==v2 else op("ite",names[0],v0,op("ite",names[1],v1,v2))
            lines.append(f"(define-fun {V(i,block)} () Real {val})")
        for g in GOODS:
            A(gt(C(i,g),"0"))
            A(gt(Q(i),C(i,g)))
            terms=[gt(C(i,g),C(i,h)) for h in GOODS if h!=g]
            lines.append(f"(define-fun top_{i}_{g} () Bool {op('and',*terms)})")
        A(op("or",*[f"top_{i}_{g}" for g in GOODS]))
    for g in GOODS:
        for i in range(3):
            for j in range(i+1,3):
                A(op("not",op("and",f"top_{ROWS[i]}_{g}",f"top_{ROWS[j]}_{g}")))
    # Exact native physical old seed and existence of proper cross W with e W>T.
    # Relabel within U/V/H/T freely; no value-order symmetry restrictions.
    for shape,U,VV,H in SHAPES:
        d=native_masks(U,VV,H)
        bs=[d["E"],d["N"],T]
        for bad in fail_cuts(bs):
            A(op("=>",shape,op("not",bad)))
        wh=U|H
        cross=[m for m in range(1,1<<9)
               if (m&wh)==m and m!=wh and (m&U) and (m&H)]
        assert cross
        A(op("=>",shape,op("or",*[gt(B("e",m),B("e",T)) for m in cross])))
    for i in ROWS: A(ge(old(i),Q(i)))
    # Ordinary native envy-path ranks and n/t gains.
    A(gt(V("e","T"),V("e","E")))
    A(gt(V("e","E"),V("e","N")))
    A(gt(V("n","N"),V("n","E")))
    A(gt(V("n","N"),V("n","T")))
    A(gt(V("t","T"),V("t","E")))
    A(gt(V("t","T"),V("t","N")))
    A(gt(V("n","K"),V("n","N")))
    A(gt(V("t","F"),V("t","T")))
    # Audited arbitrary-floor transfer: active N/K full-low and half-R.
    for i in ("e","t"):
        A(lt(V(i,"N"),Q(i))); A(lt(V(i,"K"),Q(i)))
        A(gt(op("*","2",Q(i)),V(i,"R")))
    # Native ordinary-Pmax ranks (weaker than all possible native consequences).
    A(gt(V("e","H"),V("e","L"))); A(gt(V("e","L"),V("e","P")))
    A(gt(V("n","H"),V("n","P"))); A(gt(V("n","P"),V("n","L")))
    A(gt(V("t","P"),V("t","H"))); A(gt(V("t","P"),V("t","L")))
    A(gt(V("e","U"),V("e","V"))); A(gt(V("n","U"),V("n","V")))
    A(gt(V("t","V"),V("t","U")))
    for g in ("a","b"):
        A(gt(V("e","U"),C("e",g)))
        A(gt(C("e",g),V("e","L")))
        A(gt(V("t","V"),C("t",g)))
        A(gt(C("t",g),V("t","P")))
        A(ge(V("n","N"),B("n",M(g,"p"))))
    A(lt(V("e","F"),Q("e")))  # F<N from e H>p.
    # In singleton-V branches t global max physical v follows native ranks.
    for shape in ("extra_H","extra_U"):
        A(op("=>",shape,"top_t_v"))
    lines.extend(op("assert",x) for x in base)
    counts={str(k):0 for k in range(4)}
    for bs,c in allocs(3):
        assert c==0
        fail=[lt(B(i,bs[j]),Q(i)) for j,i in enumerate(ROWS)]+fail_cuts(bs)
        lines.append(op("assert",op("or",*fail)))
        counts["0"]+=1
    for bs,c in allocs(4):
        assert 1<=c<=3
        fail=[lt(B(i,bs[j]),old(i)) for j,i in enumerate(ROWS)]+fail_cuts(bs)
        fail.append(op("and",*[op("=",B(i,bs[j]),old(i)) for j,i in enumerate(ROWS)]))
        lines.append(op("assert",op("or",*fail)))
        counts[str(c)]+=1
    assert counts=={"0":11508,"1":26460,"2":22680,"3":7560}
    out=("\n".join(lines)+"\n").encode("ascii")
    receipt={"base_assertions":len(base),"blockers_by_charity":counts,
             "assertions":len(base)+sum(counts.values()),
             "smt_bytes":len(out),"smt_sha256":sha256(out).hexdigest(),
             "source_scope":"m9 remaining T2 extra-V U2/H1, extra-UH U2/H2 or U3/H1",
             "solver_executed":False}
    return out,receipt

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output")
    args=parser.parse_args()
    out,receipt=generate()
    if args.output: Path(args.output).write_bytes(out)
    print(json.dumps(receipt,sort_keys=True))
if __name__=="__main__": main()
