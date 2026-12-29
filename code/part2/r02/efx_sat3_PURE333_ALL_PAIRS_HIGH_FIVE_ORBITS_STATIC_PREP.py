#!/usr/bin/env python3
"""Pure333 five incidence n-free static QF_LRA relaxation.
Upstream bounded n ratio<=3 common x fixed T1, m11, all cap3 owner pairs
high; any cap3 overlap2 peer impossible; own/active residual pair stars.
No solver invoked. Default compact genuine subset of universal n-safe
direct layouts; --full permits all physical high-pair cases.
"""
import argparse,itertools as it,hashlib
X=0;G=tuple(range(1,11));R=range(3)
def caps(ix):
    return (
      ((1,2,3),(4,5,6),(7,8,9)),
      ((1,2,3),(1,4,5),(6,7,8)),
      ((1,2,3),(1,4,5),(2,6,7)),
      ((1,2,4),(1,3,5),(2,3,6)),
      ((1,2,3),(1,4,5),(1,6,7))
    )[ix]
def V(i,g):return "1" if g==0 else f"v_{i}_{g}"
def sm(i,S):
    a=[V(i,g) for g in S]
    if len(a)==0:return "0"
    if len(a)==1:return a[0]
    return "(+ "+" ".join(a)+")"
def lt(a,b):return f"(< {a} {b})"
def le(a,b):return f"(<= {a} {b})"
def gt(a,b):return f"(> {a} {b})"
def OR(a):
    a=list(a)
    if len(a)==1:return a[0]
    return "(or "+" ".join(a)+")"
def subsets(S,k):return it.combinations(tuple(sorted(S)),k)
def generate(ix,full=False):
    S=caps(ix);O=[set(G)-set(s) for s in S]
    out=["(set-logic QF_LRA)"];stats={}
    def add(expr,typ):
        out.append("(assert "+expr+")");stats[typ]=stats.get(typ,0)+1
    for i in R:
        for g in G:
            out.append(f"(declare-fun {V(i,g)} () Real)")
            add(gt(V(i,g),"0"),"atomic");add(lt(V(i,g),"1"),"atomic")
        for p in subsets(S[i],2):add(gt(sm(i,p),"1"),"own")
        for j in R:
            if i==j:continue
            for p in subsets(S[j],2):add(lt(sm(i,p),"1"),"foreign")
            add(lt(sm(i,O[j]),"2"),"active_total")
        for j in R:
            for t in subsets(O[j],3):
                add(OR(le(sm(i,p),"1") for p in subsets(t,2)),"triangle")
        for t in subsets(O[i],4):
            a,b,c,d=t
            for p,q in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
                add(OR((le(sm(i,p),"1"),le(sm(i,q),"1"))),"own_matching")
    # Actual strict favorite offered cap: disjoint active high pairs
    # and n old full cap witness x+g in residual.
    for i in R:
        j,k=[r for r in R if r!=i]
        for w in subsets(O[i],2):
            for t in subsets(O[i]-set(w),2):
                for g in sorted(O[i]-set(w)-set(t)):
                    add(OR((le(sm(j,w),"1"),le(sm(k,t),"1"),
                            gt(sm(i,S[i]),sm(i,(X,g))))),"offer")
    def possible(i,w):
        return not any(set(w)<=set(S[j]) for j in R if i!=j)
    def blocker(H,N,typ,guards):
        add(OR(list(guards)+[gt(sm(r,p),sm(r,H[r])) for r in R
                             for p in subsets(N,len(N)-1)]),typ)
    # n5: all arbitrary pair atomics, n five atoms >=5m.
    # x in arbitrary repair pair. Default requires at least one of two
    # high endpoints to use its own actual cap proper pair.
    for i in R:
        j,k=[r for r in R if r!=i]
        for g in G:
            for w in subsets(set(G)-{g},2):
                if not possible(j,w):continue
                for t in subsets(set(G)-{g}-set(w),2):
                    if not possible(k,t):continue
                    if not full and not(set(w)<=set(S[j]) or set(t)<=set(S[k])):continue
                    H={i:(X,g),j:w,k:t};N=set(G)-{g}-set(w)-set(t)
                    assert len(N)==5
                    blocker(H,N,"n5_x_arbitrary",(le(sm(j,w),"1"),le(sm(k,t),"1")))
    # n5 x in n. Default at least two arbitrary pairs from own caps.
    for w in subsets(G,2):
        if not possible(0,w):continue
        for t in subsets(set(G)-set(w),2):
            if not possible(1,t):continue
            for z in subsets(set(G)-set(w)-set(t),2):
                if not possible(2,z):continue
                if not full and sum((set(w)<=set(S[0]),set(t)<=set(S[1]),set(z)<=set(S[2])))<2:continue
                H={0:w,1:t,2:z};N=({X}|set(G))-set(w)-set(t)-set(z)
                assert len(N)==5
                blocker(H,N,"n5_x_n",(le(sm(0,w),"1"),le(sm(1,t),"1"),le(sm(2,z),"1")))
    # n6 x singleton, two disjoint high pairs, all atomics accepted
    # (x holder top, others >x, n six atoms >=6m). Only n fivecuts.
    # Default at least one endpoint uses actual own proper pair.
    for i in R:
        j,k=[r for r in R if r!=i]
        for w in subsets(G,2):
            if not possible(j,w):continue
            for t in subsets(set(G)-set(w),2):
                if not possible(k,t):continue
                if not full and not(set(w)<=set(S[j]) or set(t)<=set(S[k])):continue
                H={i:(X,),j:w,k:t};N=set(G)-set(w)-set(t)
                assert len(N)==6
                blocker(H,N,"n6_x_singleton",(le(sm(j,w),"1"),le(sm(k,t),"1")))
    out.append("(check-sat)")
    return "\n".join(out)+"\n",S,stats
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--pattern",type=int,required=True,choices=range(5))
    ap.add_argument("--full",action="store_true")
    ap.add_argument("--output",required=True);a=ap.parse_args()
    text,S,stats=generate(a.pattern,a.full)
    with open(a.output,"w") as f:f.write(text)
    print({"pattern":a.pattern,"caps":S,"full":a.full,"bytes":len(text),
           "assert_counts":stats,"sha256":hashlib.sha256(text.encode()).hexdigest()})
if __name__=="__main__":main()
