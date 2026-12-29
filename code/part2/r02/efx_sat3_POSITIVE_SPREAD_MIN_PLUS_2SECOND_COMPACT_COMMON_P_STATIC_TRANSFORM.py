# Exact source-only compact common-p transforms, positive broader spread:
# alpha=min>0, gamma=second>alpha, beta<=alpha+2gamma.
# Normalize gamma=1. New region beta>2alpha+gamma and beta>2gamma.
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
    bounds='''        pass
    out.append("(declare-fun alpha () Real)")
    add(gt("alpha","0"),"min_positive")
    add(lt("alpha","1"),"min_below_second")
    for g in sorted(ALL):
        add(ge(nv(g),"alpha"),"n_bounds")
        add(le(nv(g),"(+ alpha 2)"),"n_bounds")
    add(OR(gt(nv(g),"(+ (* 2 alpha) 1)") for g in sorted(ALL)),"outside_old_2min_second")
    add(OR(gt(nv(g),"2") for g in sorted(ALL)),"outside_old_tiny_ratio2")
    cases=[]
    for a in sorted(ALL):
        for b in sorted(ALL-{a}):
            others=ALL-{a,b}
            cases.append(AND([eq(nv(a),"alpha"),eq(nv(b),"1")]+
                [ge(nv(g),"1") for g in sorted(others)]))
    add(OR(cases),"exact_first_second")'''
    if shape=="333":
        sub('        add(ge(nv(g),"1"),"n_bounds");add(le(nv(g),"3"),"n_bounds")\n    add(OR(eq(nv(g),"1") for g in sorted(ALL)),"n_min")',bounds)
        sub('        add(gt(theta,"4"),"theta3")','        add(gt(theta,"(+ alpha 3)"),"theta3")')
        # If offender carries min alpha, safe p<=alpha+1 OR x>=2.
        # Otherwise full minus K>=1, safe p<=2 OR x>=alpha+1.
        sub('            unsafe=AND((gt(nv(p),"2"),lt(nv(X),"2")))',
'''            hasmin=OR(lt(nv(g),"1") for g in sorted(P[i]|{perm[i]}))
            unsafe=OR((AND((hasmin,gt(nv(p),"(+ alpha 1)"),lt(nv(X),"2"))),
                       AND((f"(not {hasmin})",gt(nv(p),"2"),lt(nv(X),"(+ alpha 1)")))))''')
        sub('    unsafe=AND((gt(nv(p),"2"),lt(nv(X),"2")))',
'''    hasmin=OR(lt(nv(g),"1") for g in sorted(P[0]|{em}))
    unsafe=OR((AND((hasmin,gt(nv(p),"(+ alpha 1)"),lt(nv(X),"2"))),
               AND((f"(not {hasmin})",gt(nv(p),"2"),lt(nv(X),"(+ alpha 1)")))))''')
    else:
        sub('        add(ge(nv(g),"1"),"n_bounds")\n        add(le(nv(g),"3"),"n_bounds")\n    # Normalization by minimum n atom. Positive ratio<=3 -> at least one 1.\n    add(OR(eq(nv(g),"1") for g in sorted(ALL)),"n_min")',bounds)
        sub('        if len(S[i])==3:add(gt(theta,"4"),"theta3")','        if len(S[i])==3:add(gt(theta,"(+ alpha 3)"),"theta3")')
        sub('        else:add(le(theta,"6"),"theta4")','        else:add(le(theta,"(+ (* 2 alpha) 4)"),"theta4")')
        # Old mixed valid2/5 exclusions and H-count filters not assumed.
        sub('        sizes=(3,) if len(S[i])==3 else (1,2,3)','        sizes=(2,3) if len(S[i])==3 else (1,2,3)')
        sub('                if len(S[i])==3:\n                    h2=[AND((gt(nv(a),"2"),gt(nv(b),"2"))) for a,b in subsets(O[i],2)]\n                    hp=[gt(nv(g),"2") for g in sorted(P)]\n                    f.append(OR(h2+hp))\n','')
        if shape=="344":
            # Two private rich centers: n4 full-A repair leaves z plus
            # three other distinct goods, at least alpha+2.
            sub('                add(OR(pre+[gt("theta_0","5"),le(nv(z),"2")]),"both_rich_theta5_noncenters_low")',
                '                add(OR(pre+[lt(f"(+ {nv(z)} alpha 2)","theta_0")]),"both_rich_n4_noncenter_floor")')
    return old
