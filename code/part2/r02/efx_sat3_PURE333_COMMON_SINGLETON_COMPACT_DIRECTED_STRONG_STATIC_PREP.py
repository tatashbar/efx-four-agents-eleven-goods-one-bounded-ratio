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

# New compact n-specific common-singleton strengthening (source only).
def nv(g):return "n_"+str(g)
def nsm(S):
    a=[nv(g) for g in sorted(S)]
    if not a:return "0"
    return a[0] if len(a)==1 else "(+ "+" ".join(a)+")"
def ge(a,b):return f"(>= {a} {b})"
def eq(a,b):return f"(= {a} {b})"
def AND(a):
    a=list(a)
    if len(a)==1:return a[0]
    return "(and "+" ".join(a)+")"
def allsm(i,S):return nsm(S) if i==3 else sm(i,S)
def n_specific():
    text,S,stats=generate(4,False)
    out=text.strip().splitlines();assert out.pop()=="(check-sat)"
    O=[set(G)-set(s) for s in S];ALL=set(G)|{X}
    common=set(S[0])&set(S[1])&set(S[2]);assert len(common)==1
    p=next(iter(common));P=[set(s)-{p} for s in S]
    E=set(G)-set().union(*map(set,S));assert len(E)==3
    def add(expr,typ):
        out.append("(assert "+expr+")");stats[typ]=stats.get(typ,0)+1
    for g in sorted(ALL):
        out.append(f"(declare-fun {nv(g)} () Real)")
        add(ge(nv(g),"1"),"n_bounds");add(le(nv(g),"3"),"n_bounds")
    add(OR(eq(nv(g),"1") for g in sorted(ALL)),"n_min")
    for i in R:
        theta=f"theta_{i}";out.append(f"(declare-fun {theta} () Real)")
        cuts=list(subsets(S[i],2))
        for t in cuts:add(ge(theta,nsm(t)),"theta_max")
        add(OR(eq(theta,nsm(t)) for t in cuts),"theta_attain")
        add(gt(theta,"4"),"theta3")
        j,k=[r for r in R if r!=i]
        # Pure333: permit both 2/5 and 3/4 valid first partitions.
        # Smaller block1 impossible from theta>4, n atom<=3.
        parts=[]
        for t in (2,3):
            for P0 in subsets(O[i],t):
                W=set(P0);Z=O[i]-W
                f=[ge(nsm(W),theta),ge(nsm(Z),theta)]
                for r in (j,k):f.extend((lt(sm(r,W),"1"),lt(sm(r,Z),"1")))
                parts.append(AND(f))
        add(OR(parts),"first_cut")
        # Native active arms disjoint high, n each full strictly below theta.
        opts=[]
        for a,b in ((2,2),(2,3),(3,2)):
            for W in subsets(O[i],a):
                for T in subsets(O[i]-set(W),b):
                    f=[gt(sm(j,W),"1"),gt(sm(k,T),"1"),lt(nsm(W),theta),lt(nsm(T),theta)]
                    for z in subsets(T,b-1):f.append(ge(sm(j,W),sm(j,z)))
                    for z in subsets(W,a-1):f.append(ge(sm(k,T),sm(k,z)))
                    opts.append(AND(f))
        add(OR(opts),"native_arms")
        # Common-p full A observer rank: any active high pair W and other
        # favorite g in remaining5, n four-good repair floor must fail.
        for j,k in ((j,k),(k,j)):
            for W in subsets(O[i],2):
                F=O[i]-set(W)
                highF=[gt(sm(k,a),"1") for a in subsets(F,2)]
                for g in sorted(F):
                    floor=lt(nsm(F-{g}),theta);invalid=le(sm(j,W),"1")
                    higher=[gt(V(k,a),V(k,g)) for a in sorted(F-{g})]
                    add(OR([invalid,floor]+higher),"universal_favorite_n4_floor")
                    higher3=[AND(gt(V(k,a),V(k,g)) for a in t) for t in subsets(F-{g},3)]
                    add(OR([invalid,floor]+highF+higher3),"conditional_pairlow_n4_floor")
        for j in R:
            if i!=j:add(lt(sm(i,P[j]|E),"1"),"private_E_full_low")
        for e in sorted(E):add(lt(V(i,e),V(i,p)),"exterior_below_p")
    # Sort only within identical cap-membership classes (private pairs, E).
    for C in P+[E]:
        C=sorted(C)
        for a,b in zip(C,C[1:]):add(ge(nv(a),nv(b)),"n_symmetry")
    em=min(E) # first label is n-largest under ordering
    K={}
    for i in R:
        for e in sorted(E):
            z=f"K_{i}_{e}";K[i,e]=z
            out.append(f"(declare-fun {z} () Real)")
            t=list(subsets(P[i]|{e},2))
            for w in t:add(ge(z,nsm(w)),"K_max")
            add(OR(eq(z,nsm(w)) for w in t),"K_attain")
    D=[sm(i,P[i]) for i in R]
    # Canonicalize row0 as global largest possible K, assigning E's
    # largest-n atom. For each row K weakly increasing with n external,
    # so this row can be chosen by arbitrary permutation symmetry.
    for i in (1,2):add(ge(K[0,em],K[i,em]),"A_global_Kmax")
    add(gt(D[0],sm(0,(X,p))),"A_strong_p")
    # For every exterior bijection, initial all private+ext triples and
    # n x+p pair is arbitrary-safe. Max offending n paircut >n x+p.
    # Unique maximum recipient must have strong private D_i>x+p.
    for perm in it.permutations(sorted(E)):
        add(OR(gt(K[i,perm[i]],nsm((X,p))) for i in R),"offending_exists")
        for i in R:
            js=[j for j in R if j!=i]
            notmax=[gt(K[j,perm[j]],K[i,perm[i]]) for j in js]
            add(OR(notmax+[gt(D[i],sm(i,(X,p)))]),"offender_strong_p")
            # Directed refinement: if n p<=2 OR n x>=2, and other row j
            # prefers own ext to k's, repair i by favorite of S_k,
            # k receives S_k minus that atom + its ext, n offending trio.
            unsafe=AND((gt(nv(p),"2"),lt(nv(X),"2")))
            for j,k in (tuple(js),tuple(reversed(js))):
                envy=lt(V(j,perm[j]),V(j,perm[k]))
                for q in sorted(S[k]):
                    add(OR(notmax+[unsafe,envy,gt(D[i],sm(i,(X,q)))]),"directed_strong")
    # Global max recipient A remains offending when given max-n ext,
    # choose either other row its favorite of remaining2 to force
    # strong relative both other caps in safe n regime.
    unsafe=AND((gt(nv(p),"2"),lt(nv(X),"2")))
    for k in (1,2):
        for q in sorted(S[k]):
            add(OR((unsafe,gt(D[0],sm(0,(X,q))))),"A_directed_both")
    # No two rows strong relative same third cap (seven-good packing).
    for k in R:
        j,i=[r for r in R if r!=k]
        add(OR([le(D[i],sm(i,(X,q))) for q in S[k]]+
               [le(D[j],sm(j,(X,q))) for q in S[k]]),"no_two_strong_same_donor")
    # Selected exact complete all-row layout blockers (no n currency).
    seen=set()
    def complete(H,typ):
        H=tuple(tuple(sorted(H[r])) for r in range(4))
        assert all(H) and sum(map(len,H))==11 and set().union(*map(set,H))==ALL
        if H in seen:return
        seen.add(H)
        terms=[]
        for i in range(4):
            for j in range(4):
                if i==j:continue
                for cut in subsets(H[j],len(H[j])-1):
                    if cut:terms.append(gt(allsm(i,cut),allsm(i,H[i])))
        add(OR(terms),typ)
    for perm in it.permutations(sorted(E)):
        H={i:P[i]|{perm[i]} for i in R}
        complete({**H,3:(X,p)},"initial_private_ext")
        for i in R:
            j,k=[r for r in R if r!=i]
            old=H[i]
            complete({**H,i:(X,p),3:old},"offender_swap_p")
            for j,k in ((j,k),(k,j)):
                for q in sorted(S[k]):
                    complete({i:(X,q),j:H[j],k:(set(S[k])-{q})|{perm[k]},3:old},"offender_directed_swap")
    # Two fixed private pairs, arbitrary split of remaining seven C/n.
    for k in R:
        i,j=[r for r in R if r!=k]
        left=ALL-P[i]-P[j];assert len(left)==7
        for z in (2,3,4):
            for W in subsets(left,z):
                complete({i:P[i],j:P[j],k:W,3:left-set(W)},"two_private_fixed")
    # Strong A fixed, local pools for B/C (own cap + E + x), n leftovers.
    pools=[set(s)|E|{X} for s in S]
    for b in (2,3,4):
        for W in subsets(pools[1]-P[0],b):
            for c in (2,3,4):
                for T in subsets(pools[2]-P[0]-set(W),c):
                    N=ALL-P[0]-set(W)-set(T)
                    if len(N)<2:continue
                    complete({0:P[0],1:W,2:T,3:N},"A_fixed_local_pool")
    out.append("(check-sat)")
    return "\n".join(out)+"\n",S,stats
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--output",required=True);a=ap.parse_args()
    text,S,stats=n_specific()
    with open(a.output,"w") as f:f.write(text)
    print({"pattern":4,"scope":"compact common-p directed strong","caps":S,
           "bytes":len(text),"assert_counts":stats,"sha256":hashlib.sha256(text.encode()).hexdigest()})
if __name__=="__main__":main()
