# Sum-three-smallest positive n-spread, common singleton mixed334 or 344.
# Normalize third minimum=1; exact alpha<gamma<1, beta<=alpha+gamma+1.
# Prior completed beta<=alpha+2gamma excluded. No pure333 run (analytic).
import hashlib
H={
"334":"6dff514fe511a4103606871138230a8a945b39614fb28843f1636f1364f12371",
"344":"df37622e1b1983887e3236d7c5e5f4c9daa7bd79059ccb891471183455ace2a5"}
def transform(old,shape):
    assert shape in ("334","344")
    assert hashlib.sha256(old.encode()).hexdigest()==H[shape]
    def sub(a,b):
        nonlocal old
        assert old.count(a)==1,(shape,a,old.count(a))
        old=old.replace(a,b)
    bounds='''        pass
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
    add(OR(gt(nv(g),"(+ alpha (* 2 gamma))") for g in sorted(ALL)),"outside_old_min2second")'''
    sub('        add(ge(nv(g),"1"),"n_bounds")\n        add(le(nv(g),"3"),"n_bounds")\n    # Normalization by minimum n atom. Positive ratio<=3 -> at least one 1.\n    add(OR(eq(nv(g),"1") for g in sorted(ALL)),"n_min")',bounds)
    sub('        if len(S[i])==3:add(gt(theta,"4"),"theta3")','        if len(S[i])==3:add(gt(theta,"(+ alpha gamma 2)"),"theta3")')
    sub('        else:add(le(theta,"6"),"theta4")','        else:add(le(theta,"(+ (* 2 alpha) (* 2 gamma) 2)"),"theta4")')
    sub('        sizes=(3,) if len(S[i])==3 else (1,2,3)','        sizes=(2,3) if len(S[i])==3 else (1,2,3)')
    sub('                if len(S[i])==3:\n                    h2=[AND((gt(nv(a),"2"),gt(nv(b),"2"))) for a,b in subsets(O[i],2)]\n                    hp=[gt(nv(g),"2") for g in sorted(P)]\n                    f.append(OR(h2+hp))\n','')
    if shape=="344":
        sub('                add(OR(pre+[gt("theta_0","5"),le(nv(z),"2")]),"both_rich_theta5_noncenters_low")',
            '                add(OR(pre+[lt(f"(+ {nv(z)} alpha gamma 1)","theta_0")]),"both_rich_n4_noncenter_floor")')
    return old
