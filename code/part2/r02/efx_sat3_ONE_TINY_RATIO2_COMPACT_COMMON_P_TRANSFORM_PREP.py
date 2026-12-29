# One exceptional tiny, all other n atom values in [1,2), attained.
# Static transformation of three independently audited compact common-p source files.
# No solver import or call. Input Python source bytes; exact original hashes.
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
    reg=set().union(*map(set,S))
    cases=[]
    for z in sorted(ALL-reg):
        others=ALL-{z}
        cases.append(AND([gt(nv(z),"0"),lt(nv(z),"1")]+
            [ge(nv(g),"1") for g in sorted(others)]+
            [lt(nv(g),"2") for g in sorted(others)]+
            [OR(eq(nv(g),"1") for g in sorted(others))]))
    add(OR(cases),"one_tiny_n_bounds")''')
        sub('        add(gt(theta,"4"),"theta3")','        add(gt(theta,"3"),"theta3")')
        sub('            unsafe=AND((gt(nv(p),"2"),lt(nv(X),"2")))','            unsafe=lt(nv(perm[i]),"1")')
        sub('    unsafe=AND((gt(nv(p),"2"),lt(nv(X),"2")))\n    for k in (1,2):\n        for q in sorted(S[k]):\n            add(OR((unsafe,gt(D[0],sm(0,(X,q))))),"A_directed_both")',
'''    for k in (1,2):
        for q in sorted(S[k]):
            add(gt(D[0],sm(0,(X,q))),"A_directed_both")''')
    else:
        sub('        add(ge(nv(g),"1"),"n_bounds")\n        add(le(nv(g),"3"),"n_bounds")\n    # Normalization by minimum n atom. Positive ratio<=3 -> at least one 1.\n    add(OR(eq(nv(g),"1") for g in sorted(ALL)),"n_min")',
'''        pass
    reg=set().union(*(set(S[i]) for i in R if len(S[i])==3))
    cases=[]
    for z in sorted(ALL-reg):
        others=ALL-{z}
        cases.append(AND([gt(nv(z),"0"),lt(nv(z),"1")]+
            [ge(nv(g),"1") for g in sorted(others)]+
            [lt(nv(g),"2") for g in sorted(others)]+
            [OR(eq(nv(g),"1") for g in sorted(others))]))
    add(OR(cases),"one_tiny_n_bounds")''')
        sub('        if len(S[i])==3:add(gt(theta,"4"),"theta3")','        if len(S[i])==3:add(gt(theta,"3"),"theta3")')
        sub('        sizes=(3,) if len(S[i])==3 else (1,2,3)','        sizes=(2,3) if len(S[i])==3 else (2,3)')
        sub('                if len(S[i])==3:\n                    h2=[AND((gt(nv(a),"2"),gt(nv(b),"2"))) for a,b in subsets(O[i],2)]\n                    hp=[gt(nv(g),"2") for g in sorted(P)]\n                    f.append(OR(h2+hp))\n','')
        # cap4 theta>2 since disjoint native table W,F,J pairs; use strict floor.
        sub('        else:add(le(theta,"6"),"theta4")','        else:\n            add(le(theta,"6"),"theta4");add(gt(theta,"2"),"theta4_lower")')
        # 344 theta5 noncenter H clause tautological with all atoms <2, keep it unchanged.
    return old
