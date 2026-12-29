#!/usr/bin/env python3
"""Source-only QF_LRA relaxation for mixed334, 7 physical cap incidences.
No solver invoked by this generator. Every assertion is a necessary condition
on arbitrary rows of a truebad under upstream bounded n/common x/T1 m11.
See accompanying proof note. --full enables all 2+2+2+5 high-pair layouts;
default encodes all C proper-trio n4 layouts and own-cap pair n5 layouts.
"""
import argparse,itertools as it,hashlib
X=0
G=tuple(range(1,11))
R=range(3)
def incs():
    for ab in (0,1):
        for ac,bc in ((0,0),(0,1),(1,1)):
            yield (ab,ac,bc,0)
    yield (1,1,1,1)
def caps(pattern):
    ab,ac,bc,t=pattern
    S=[set() for _ in R]; q=1
    for rows in ((0,1,2),) if t else ():
        for i in rows:S[i].add(q)
        q+=1
    if not t:
        for present,rows in zip((ab,ac,bc),((0,1),(0,2),(1,2))):
            if present:
                for i in rows:S[i].add(q)
                q+=1
    for i,k in enumerate((3,3,4)):
        while len(S[i])<k:S[i].add(q); q+=1
    assert q<=11
    return tuple(tuple(sorted(s)) for s in S)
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
def generate(pattern,full=False):
    S=caps(pattern); O=[set(G)-set(s) for s in S]
    out=["(set-logic QF_LRA)"]; stats={}
    def add(expr,typ):
        out.append("(assert "+expr+")");stats[typ]=stats.get(typ,0)+1
    for i in R:
        for g in G:
            out.append(f"(declare-fun {V(i,g)} () Real)")
            add(gt(V(i,g),"0"),"atomic")
            add(lt(V(i,g),"1"),"atomic")
        for p in subsets(S[i],len(S[i])-1):
            add(gt(sm(i,p),"1"),"own")
        for j in R:
            if i==j:continue
            for p in subsets(S[j],len(S[j])-1):
                add(lt(sm(i,p),"1"),"foreign")
            add(lt(sm(i,O[j]),"2"),"active_total")
        # All own residual high graph and active residual high graph star.
        # Active: valid first blocks => triangle-free, total<2 disjoint impossible.
        # Own: all own maximal proper subsets high and peer overlap<=1 => star
        # (choose high own subset avoiding peer, outside-peer full-low,
        # peer proper pairs low; crossing matching2 contradiction).
        for j in R:
            for t in subsets(O[j],3):
                add(OR(le(sm(i,p),"1") for p in subsets(t,2)),"triangle")
        for t in subsets(O[i],4):
            a,b,c,d=t
            for p,q in (((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))):
                add(OR((le(sm(i,p),"1"),le(sm(i,q),"1"))),"own_matching")
    # Actual favorite cap rank: two disjoint high pairs in residual, each
    # held by other arbitrary row, plus n own cap as witness for x+g.
    for i in R:
        j,k=[r for r in R if r!=i]
        for w in subsets(O[i],2):
            for t in subsets(O[i]-set(w),2):
                for g in sorted(O[i]-set(w)-set(t)):
                    add(OR((le(sm(j,w),"1"),le(sm(k,t),"1"),
                            gt(sm(i,S[i]),sm(i,(X,g))))),"offer")
    # Universal n4 direct currency: C gets own proper trio; A/B roles
    # repaired x+g and arbitrary high pair. If latter high, all mutual
    # cuts safe; need at least one arbitrary row veto n's literal triple.
    for t in subsets(S[2],3):
        for i,j in ((0,1),(1,0)):
            for g in sorted(set(G)-set(t)):
                for w in subsets(set(G)-set(t)-{g},2):
                    H={i:(X,g),j:w,2:t}
                    N=set(G)-set(t)-set(w)-{g}
                    assert len(N)==4
                    add(OR([le(sm(j,w),"1")]+[
                        gt(sm(r,p),sm(r,H[r])) for r in R
                        for p in subsets(N,3)]),"n4")
    # Universal n5 direct currency: all arbitrary receive pairs, one
    # contains x. Default only own proper pairs for cap3 endpoint,
    # arbitrary pairs for cap4 endpoint (may not be high; guard).
    # --full permits every physical pair in both endpoints.
    for i in R:
        j,k=[r for r in R if r!=i]
        for g in G:
            Pj=set(G)-{g} if full or j==2 else set(S[j])-{g}
            for w in subsets(Pj,2):
                Pk=set(G)-{g}-set(w) if full or k==2 else set(S[k])-{g}-set(w)
                for t in subsets(Pk,2):
                    H={i:(X,g),j:w,k:t}
                    N=set(G)-{g}-set(w)-set(t)
                    assert len(N)==5
                    add(OR([le(sm(j,w),"1"),le(sm(k,t),"1")]+[
                       gt(sm(r,p),sm(r,H[r])) for r in R
                       for p in subsets(N,4)]),"n5")
    out.append("(check-sat)")
    return "\n".join(out)+"\n",S,stats
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--pattern",type=int,required=True,choices=range(7))
    ap.add_argument("--full",action="store_true")
    ap.add_argument("--output",required=True)
    a=ap.parse_args()
    pattern=list(incs())[a.pattern]
    text,S,stats=generate(pattern,a.full)
    with open(a.output,"w") as f:f.write(text)
    print({"pattern":pattern,"caps":S,"full":a.full,"bytes":len(text),
           "assert_counts":stats,"sha256":hashlib.sha256(text.encode()).hexdigest()})
if __name__=="__main__":main()
