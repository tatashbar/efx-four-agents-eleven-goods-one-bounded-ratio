# Exact source-only compact common-singleton formulas for positive spread
# alpha=min>0, gamma=second smallest, beta=max<=2alpha+gamma.
# Normalize alpha=1; exact original independently audited compact sources.
import hashlib
H={
"334":"6dff514fe511a4103606871138230a8a945b39614fb28843f1636f1364f12371",
"344":"df37622e1b1983887e3236d7c5e5f4c9daa7bd79059ccb891471183455ace2a5",
"333":"08075e997dbb65bb266390a3db850782327571133eadff3d8e69977243ff7b48"}
def transform(old,shape):
    assert hashlib.sha256(old.encode()).hexdigest()==H[shape]
    def sub(a,b):
        nonlocal old
        assert old.count(a)==1,(shape,a,old.count(a))
        old=old.replace(a,b)
    if shape=="333":
        sub('        add(ge(nv(g),"1"),"n_bounds");add(le(nv(g),"3"),"n_bounds")\n    add(OR(eq(nv(g),"1") for g in sorted(ALL)),"n_min")',
'''        pass
    out.append("(declare-fun gamma () Real)")
    add(gt("gamma","1"),"new_region_second_lower")
    add(lt("gamma","2"),"new_region_second_upper")
    for g in sorted(ALL):
        add(ge(nv(g),"1"),"n_bounds")
        add(le(nv(g),"(+ 2 gamma)"),"n_bounds")
    add(OR(gt(nv(g),"3") for g in sorted(ALL)),"outside_old_ratio3")
    add(OR(gt(nv(g),"(* 2 gamma)") for g in sorted(ALL)),"outside_old_tiny_ratio2")
    cases=[]
    for a in sorted(ALL):
        for b in sorted(ALL-{a}):
            others=ALL-{a,b}
            cases.append(AND([eq(nv(a),"1"),eq(nv(b),"gamma")]+
                [ge(nv(g),"gamma") for g in sorted(others)]))
    add(OR(cases),"exact_first_second")''')
        sub('        add(gt(theta,"4"),"theta3")','        add(gt(theta,"(+ 1 (* 3 gamma))"),"theta3")')
        oldguard='unsafe=AND((gt(nv(p),"2"),lt(nv(X),"2")))'
        newguard='unsafe=AND((gt(nv(p),"(+ 1 gamma)"),lt(nv(X),"(+ 1 gamma)")))'
        assert old.count(oldguard)==2
        old=old.replace(oldguard,newguard)
    else:
        sub('        add(ge(nv(g),"1"),"n_bounds")\n        add(le(nv(g),"3"),"n_bounds")\n    # Normalization by minimum n atom. Positive ratio<=3 -> at least one 1.\n    add(OR(eq(nv(g),"1") for g in sorted(ALL)),"n_min")',
'''        pass
    out.append("(declare-fun gamma () Real)")
    add(gt("gamma","1"),"new_region_second_lower")
    add(lt("gamma","2"),"new_region_second_upper")
    for g in sorted(ALL):
        add(ge(nv(g),"1"),"n_bounds")
        add(le(nv(g),"(+ 2 gamma)"),"n_bounds")
    add(OR(gt(nv(g),"3") for g in sorted(ALL)),"outside_old_ratio3")
    add(OR(gt(nv(g),"(* 2 gamma)") for g in sorted(ALL)),"outside_old_tiny_ratio2")
    cases=[]
    for a in sorted(ALL):
        for b in sorted(ALL-{a}):
            others=ALL-{a,b}
            cases.append(AND([eq(nv(a),"1"),eq(nv(b),"gamma")]+
                [ge(nv(g),"gamma") for g in sorted(others)]))
    add(OR(cases),"exact_first_second")''')
        sub('        if len(S[i])==3:add(gt(theta,"4"),"theta3")','        if len(S[i])==3:add(gt(theta,"(+ 1 (* 3 gamma))"),"theta3")')
        sub('        else:add(le(theta,"6"),"theta4")','        else:add(le(theta,"(+ 4 (* 2 gamma))"),"theta4")')
        # Mixed old no-valid-2/5 and H counts are not assumed here.
        sub('        sizes=(3,) if len(S[i])==3 else (1,2,3)','        sizes=(2,3) if len(S[i])==3 else (1,2,3)')
        sub('                if len(S[i])==3:\n                    h2=[AND((gt(nv(a),"2"),gt(nv(b),"2"))) for a,b in subsets(O[i],2)]\n                    hp=[gt(nv(g),"2") for g in sorted(P)]\n                    f.append(OR(h2+hp))\n','')
        if shape=="344":
            # Both rich private centers: full-A n4 repair for >=2 choices
            # of rich B partner y outside c. For each z in F choose y!=z.
            # n F-y >= nz+1+2gamma and must be <theta_A.
            sub('                add(OR(pre+[gt("theta_0","5"),le(nv(z),"2")]),"both_rich_theta5_noncenters_low")',
                '                add(OR(pre+[lt(f"(+ {nv(z)} 1 (* 2 gamma))","theta_0")]),"both_rich_n4_noncenter_floor")')
    return old
