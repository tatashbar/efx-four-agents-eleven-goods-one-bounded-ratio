#!/usr/bin/env python3
"""Mixed344 four-incidence n-free direct-layout relaxation, source only.
Upstream n ratio<=3 T1 common x, actual cap3 all owner pairs high, cap4 all
owner proper triples high, cap3 overlap2 impossible; B/C cap4 overlap exactly2.
All arbitrary own residual high-pair graphs star via some peer overlap<=1.
Default n5 subsets; --full adds every physical high-pair n5 layout.
"""
import argparse,itertools as it,hashlib
X=0
G=tuple(range(1,11));R=range(3)
def caps(ix):
    return ((7,8,9),(1,2,3,4),(1,2,5,6)) if ix==0 else (
           (3,7,8),(1,2,3,4),(1,2,5,6)) if ix==1 else (
           (3,5,7),(1,2,3,4),(1,2,5,6)) if ix==2 else (
           (1,7,8),(1,2,3,4),(1,2,5,6))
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
        for p in subsets(S[i],len(S[i])-1):
            add(gt(sm(i,p),"1"),"own")
        for j in R:
            if i==j:continue
            for p in subsets(S[j],len(S[j])-1):
                add(lt(sm(i,p),"1"),"foreign")
            add(lt(sm(i,O[j]),"2"),"active_total")
        for j in R:
            for t in subsets(O[j],3):
                add(OR(le(sm(i,p),"1") for p in subsets(t,2)),"triangle")
        for t in subsets(O[i],4):
            a,b,c,d=t
            for p,q in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
                add(OR((le(sm(i,p),"1"),le(sm(i,q),"1"))),"own_matching")
    # Offer rank via pair/pair and n full old cap.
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
    # n4 currency: either cap4 own proper trio, another high pair, x+g.
    for c in (1,2):
        for t in subsets(S[c],3):
            for i in R:
                if i==c:continue
                j=next(r for r in R if r!=c and r!=i)
                for g in sorted(set(G)-set(t)):
                    for w in subsets(set(G)-set(t)-{g},2):
                        if not possible(j,w):continue
                        H={i:(X,g),j:w,c:t};N=set(G)-set(t)-set(w)-{g}
                        assert len(N)==4
                        blocker(H,N,"n4",(le(sm(j,w),"1"),))
    # n3 currency: cap4 overlap2, split shared physical pair.
    I=set(S[1])&set(S[2]);U=set(S[1])-I;Vv=set(S[2])-I
    E=set(G)-set(S[1])-set(S[2])
    assert len(I)==len(U)==len(Vv)==2 and len(E)==4
    for h in sorted(I):
        t=U|{h};z=Vv|(I-{h})
        for g in sorted(E):
            H={0:(X,g),1:t,2:z};N=E-{g}
            assert len(N)==3
            blocker(H,N,"n3",())
    # n5 3-pair currency with x in one arbitrary pair; default restrict
    # cap3 endpoint to own pair, and if both cap4 endpoints at least one
    # own-cap physical pair. Restrictions only weaken relaxation.
    for i in R:
        j,k=[r for r in R if r!=i]
        for g in G:
            for w in subsets(set(G)-{g},2):
                if not possible(j,w) or (not full and j==0 and not set(w)<=set(S[j])):continue
                for t in subsets(set(G)-{g}-set(w),2):
                    if not possible(k,t) or (not full and k==0 and not set(t)<=set(S[k])):continue
                    if not full and i==0 and not(set(w)<=set(S[j]) or set(t)<=set(S[k])):continue
                    H={i:(X,g),j:w,k:t};N=set(G)-{g}-set(w)-set(t)
                    assert len(N)==5
                    blocker(H,N,"n5_x_arbitrary",(le(sm(j,w),"1"),le(sm(k,t),"1")))
    # n5 3-pair currency with x in n. Default restrict A to own pair
    # and require at least one cap4 own-cap physical pair.
    for w in subsets(G,2):
        if not possible(0,w) or (not full and not set(w)<=set(S[0])):continue
        for t in subsets(set(G)-set(w),2):
            if not possible(1,t):continue
            for z in subsets(set(G)-set(w)-set(t),2):
                if not possible(2,z):continue
                if not full and not(set(t)<=set(S[1]) or set(z)<=set(S[2])):continue
                H={0:w,1:t,2:z};N=({X}|set(G))-set(w)-set(t)-set(z)
                assert len(N)==5
                blocker(H,N,"n5_x_n",(le(sm(0,w),"1"),le(sm(1,t),"1"),le(sm(2,z),"1")))
    # n5 with x singleton, high pair, own cap4 proper trio.
    for c in (1,2):
        for t in subsets(S[c],3):
            for i in R:
                if i==c:continue
                j=next(r for r in R if r!=i and r!=c)
                for w in subsets(set(G)-set(t),2):
                    if not possible(j,w):continue
                    H={i:(X,),j:w,c:t};N=set(G)-set(t)-set(w)
                    assert len(N)==5
                    blocker(H,N,"n5_singleton_trio",(le(sm(j,w),"1"),))
    out.append("(check-sat)")
    return "\n".join(out)+"\n",S,stats
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--pattern",type=int,required=True,choices=range(4))
    ap.add_argument("--full",action="store_true")
    ap.add_argument("--output",required=True);a=ap.parse_args()
    text,S,stats=generate(a.pattern,a.full)
    with open(a.output,"w") as f:f.write(text)
    print({"pattern":a.pattern,"caps":S,"full":a.full,"bytes":len(text),
           "assert_counts":stats,"sha256":hashlib.sha256(text.encode()).hexdigest()})
if __name__=="__main__":main()
