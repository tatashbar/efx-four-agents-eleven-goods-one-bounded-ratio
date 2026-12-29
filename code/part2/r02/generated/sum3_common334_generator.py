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
def caps334(pattern):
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
def generate334(pattern,full=False):
    S=caps334(pattern); O=[set(G)-set(s) for s in S]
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

# Inherited independently audited mixed344 generator.
def caps344(ix):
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
def generate344(ix,full=False):
    S=caps344(ix);O=[set(G)-set(s) for s in S]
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

# New n-specific common singleton strengthening (source only).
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
def allsm(i,S):
    return nsm(S) if i==3 else sm(i,S)
def n_specific(shape):
    if shape=="334":
        text,S,stats=generate334((1,1,1,1),False)
    else:
        text,S,stats=generate344(3,False)
    out=text.strip().splitlines()
    assert out.pop()=="(check-sat)"
    O=[set(G)-set(s) for s in S]
    ALL=set(G)|{X}
    common=set(S[0])&set(S[1])&set(S[2])
    assert len(common)==1
    p=next(iter(common))
    EXT=set(G)-set().union(*map(set,S))
    assert len(EXT)==2
    def add(expr,typ):
        out.append("(assert "+expr+")");stats[typ]=stats.get(typ,0)+1
    for g in sorted(ALL):
        out.append(f"(declare-fun {nv(g)} () Real)")
        pass
    out.append("(declare-fun alpha () Real)")
    out.append("(declare-fun gamma () Real)")
    add(gt("alpha","0"),"min_positive")
    add(gt("gamma","alpha"),"min_lt_second")
    add(lt("gamma","1"),"second_lt_third")
    for g in sorted(ALL):
        add(ge(nv(g),"alpha"),"n_bounds")
        add(le(nv(g),"(+ alpha gamma 1)"),"n_bounds")
    for a in ("alpha","gamma","1"):
        add(OR(eq(nv(g),a) for g in sorted(ALL)),"order_attained")
    for pair in subsets(ALL,2):
        add(OR(ge(nv(g),"gamma") for g in pair),"at_most_one_below_second")
    for triple in subsets(ALL,3):
        add(OR(ge(nv(g),"1") for g in triple),"at_most_two_below_third")
    add(OR(gt(nv(g),"(+ alpha (* 2 gamma))") for g in sorted(ALL)),"outside_old_min2second")
    # Exact bounded-row cut scores theta_i = max n of actual cap proper cuts.
    for i in R:
        theta=f"theta_{i}";out.append(f"(declare-fun {theta} () Real)")
        cuts=list(subsets(S[i],len(S[i])-1))
        for t in cuts:add(ge(theta,nsm(t)),"theta_max")
        add(OR(eq(theta,nsm(t)) for t in cuts),"theta_attain")
        # Actual common-x T1 protected rank theta_i>n(x).
        add(gt(theta,nv(X)),"theta_x")
        if len(S[i])==3:add(gt(theta,"(+ alpha gamma 2)"),"theta3")
        else:add(le(theta,"(+ (* 2 alpha) (* 2 gamma) 2)"),"theta4")
        # Each actual cap3 surviving no-valid2/5 has a valid balanced
        # n first cut P3/Q4, both n>=old floor>=theta and both active
        # arbitrary rows value each block <x. Prior mixed all-low and
        # oneH-in-Q excluded, so surviving either >=2 H in residual,
        # or at least one H on chosen P3 (allows more-H cases).
        # Cap4 first cut arbitrary size <=3; only necessary weak budget.
        j,k=[r for r in R if r!=i]
        parts=[]
        sizes=(2,3) if len(S[i])==3 else (1,2,3)
        for t in sizes:
            for P0 in subsets(O[i],t):
                P=set(P0);Q=O[i]-P
                if not Q:continue
                f=[ge(nsm(P),theta),ge(nsm(Q),theta)]
                for r in (j,k):f.extend([lt(sm(r,P),"1"),lt(sm(r,Q),"1")])
                parts.append(AND(f))
        add(OR(parts),"first_cut")
        # Native simultaneous active high arms W,T, at least one pair
        # (cap4 both pairs), n each FULL strictly below theta.
        shapes=((2,2),(2,3),(3,2)) if len(S[i])==3 else ((2,2),)
        options=[]
        for a,b in shapes:
            for W in subsets(O[i],a):
                for T in subsets(O[i]-set(W),b):
                    f=[gt(sm(j,W),"1"),gt(sm(k,T),"1"),
                       lt(nsm(W),theta),lt(nsm(T),theta)]
                    for z in subsets(T,b-1):f.append(ge(sm(j,W),sm(j,z)))
                    for z in subsets(W,a-1):f.append(ge(sm(k,T),sm(k,z)))
                    options.append(AND(f))
        add(OR(options),"native_arms")
        # Native n cutoff-high pair and disjoint triple in cap4 residual.
        if len(S[i])==4:
            options=[]
            for Q in subsets(O[i],2):
                for W in subsets(O[i]-set(Q),3):
                    options.append(AND((ge(nsm(Q),theta),ge(nsm(W),theta))))
            add(OR(options),"cap4_n_cutoff_pair_trio")
    # Sound symmetry: permute exterior atoms within identical cap-incidence
    # classes, and permute each row's private goods, sorting by n values.
    # In mixed344 the second shared B/C atom is alone in its incidence class.
    bymask={}
    for g in G:
        mask=tuple(i for i in R if g in S[i])
        bymask.setdefault(mask,[]).append(g)
    for cls in bymask.values():
        cls=sorted(cls)
        for a,b in zip(cls,cls[1:]):add(ge(nv(a),nv(b)),"n_symmetry")
    # Additional common-p ranks for 334: every other private block+E
    # FULL-low by active total subtracting own private maximal subset.
    # A/B repaired x+p, others private high pair/trio, n own private+E:
    # veto only both own private plus one E (one private+E pair <2-other
    # private <1+p). Exterior atom <p via active high own private pair
    # triangle and owner p+each private high.
    if shape=="334":
        P=[set(s)-{p} for s in S]
        for i in R:
            for j in R:
                if i!=j:add(lt(sm(i,P[j]|EXT),"1"),"private_E_full_low")
        for i in (0,1):
            add(OR(gt(V(i,g),V(i,p)) for g in sorted(P[i])),"common_p_not_max")
            for g in sorted(EXT):add(lt(V(i,g),V(i,p)),"exterior_below_p")
            add(OR(gt(sm(i,P[i]|{g}),sm(i,(X,p))) for g in sorted(EXT)),"private_veto")
    # Exact all-row failure of a proposed COMPLETE allocation.
    # Every term is a literal EFX violation, no high/currency guard needed.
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
    # New analytically certified exactly-one-strong rank, choose A strong
    # by A/B symmetry; B weak. This replaces thousands of broad blockers
    # by compact necessary rank clauses and selected exact layouts.
    assert shape=="334"
    P=[set(s)-{p} for s in S]
    U,Vv,T=P
    assert len(U)==len(Vv)==2 and len(T)==3
    DA=sm(0,U); DB=sm(1,Vv)
    for q in sorted(S[2]):
        add(gt(DA,sm(0,(X,q))),"A_strong")
    add(OR(le(DB,sm(1,(X,q))) for q in sorted(S[2])),"B_weak")
    # Refined private veto rank: repair i with x+favorite C-cap atom q,
    # other cap3 private pair and C cap minus q proper trio; n own U_i+E.
    # One-private+E2 n cut below x+p, so veto both privates + exterior.
    # Quantify all q; equivalent to max exterior sum >x+max C cap.
    for i in (0,1):
        for q in sorted(S[2]):
            add(OR(gt(sm(i,P[i]|{e}),sm(i,(X,q))) for e in sorted(EXT)),"refined_private_veto")
    # For both exterior assignments exact max n paircut of augmented
    # private trio. Strong A must be offending MAX and exceed n value
    # of S_C minus ANY C-top2 cap atom (audited n3 repair swap rank).
    for e in sorted(EXT):
        v=next(iter(EXT-{e}))
        ka=f"kA_{e}";kb=f"kB_{v}"
        out.append(f"(declare-fun {ka} () Real)")
        out.append(f"(declare-fun {kb} () Real)")
        for K,Q in ((ka,U|{e}),(kb,Vv|{v})):
            pairs=list(subsets(Q,2))
            for w in pairs:add(ge(K,nsm(w)),"k_max")
            add(OR(eq(K,nsm(w)) for w in pairs),"k_attain")
        add(gt(ka,kb),"A_offending_max")
        for g in sorted(S[2]):
            # If >=2 C atoms strictly above g, g need not be top2.
            higher=[AND((gt(V(2,a),V(2,g)),gt(V(2,b),V(2,g))))
                    for a,b in subsets(set(S[2])-{g},2)]
            add(OR([gt(ka,nsm(set(S[2])-{g}))]+higher),"top2_offending_floor")
    # Unconditional n4 floor obstruction, A/B full-cap with C repaired
    # x+g, g C-FAVORITE of F=T+E. Triangle-free gives low pair plus
    # singleton <=g only for a global favorite; do not extend to top3.
    F=T|EXT
    for g in sorted(F):
        higher=[gt(V(2,a),V(2,g)) for a in sorted(F-{g})]
        for i in (0,1):
            add(OR([lt(nsm(F-{g}),f"theta_{i}")]+higher),"unconditional_n4_floor")
    # Conditional extension only when ALL C pairs F low: then arbitrary
    # C-top3 g suffices, because each remaining triple has one <=g and
    # its complementary pair low. A high F pair disables this rank.
    highF=[gt(sm(2,t),"1") for t in subsets(F,2)]
    for g in sorted(F):
        higher3=[AND(gt(V(2,a),V(2,g)) for a in t) for t in subsets(F-{g},3)]
        for i in (0,1):
            add(OR([lt(nsm(F-{g}),f"theta_{i}")]+highF+higher3),"conditional_pairlow_n4_floor")
    # n3 floor obstructions selecting favorite private atom of repaired
    # cap3 i. C FULL gives theta_C; another cap3 full + C private trio
    # requires max(theta_other,rho_n(T)). Exact favorite guard.
    for i in (0,1):
        other=1-i
        for g in sorted(P[i]):
            h=next(iter(P[i]-{g}))
            N={h}|EXT
            notfav=gt(V(i,h),V(i,g))
            add(OR((notfav,lt(nsm(N),"theta_2"))),"C_full_n3_floor")
            add(OR([notfav,lt(nsm(N),f"theta_{other}")]+[
                lt(nsm(N),nsm(w)) for w in subsets(T,2)]),"cap3_full_n3_floor")
    # Compact exact complete blockers for the natural residual packing:
    # fix strong A private pair U, weak B either private+one exterior
    # or full actual cap; C any pair/trio, n exact leftover, x may be
    # in either C or n. Include only complete physically disjoint.
    Bopts=[tuple(sorted(Vv|{e})) for e in sorted(EXT)]+[S[1]]
    for BW in Bopts:
        left=ALL-U-set(BW)
        assert len(left)==6
        for k in (2,3,4):
            for CW in subsets(left,k):
                N=left-set(CW)
                if len(N)<2:continue
                complete({0:U,1:BW,2:CW,3:N},"strong_A_fixed_layout")
    # Exact complete layouts retaining both private pairs, C/n partition
    # remaining7 with C bundle size2..4; and augmented one private pair.
    left=ALL-U-Vv
    for k in (2,3,4):
        for CW in subsets(left,k):
            complete({0:U,1:Vv,2:CW,3:left-set(CW)},"two_private_fixed_layout")
    # n receives a private+exterior trio, B/A repaired with C cap atom,
    # C keeps proper trio; or C full cap, cap3 one private pair, other
    # repaired x+one private, n remaining3. Exact all-row EFX blockers.
    for i in (0,1):
        j=1-i
        for e in sorted(EXT):
            v=next(iter(EXT-{e}))
            for q in sorted(S[2]):
                complete({i:(X,q),j:P[j]|{v},2:set(S[2])-{q},3:P[i]|{e}},"offender_swap")
        for g in sorted(P[i]):
            complete({i:(X,g),j:P[j],2:S[2],3:(P[i]-{g})|EXT},"C_full_layout")
    out.append("(check-sat)")
    return "\n".join(out)+"\n",S,stats
def main():
    ap=argparse.ArgumentParser();ap.add_argument("--output",required=True);a=ap.parse_args()
    text,S,stats=n_specific("334")
    with open(a.output,"w") as f:f.write(text)
    print({"shape":"334","scope":"compact exactly-one-strong analytic branch","caps":S,
           "bytes":len(text),"assert_counts":stats,"sha256":hashlib.sha256(text.encode()).hexdigest()})
if __name__=="__main__":main()
