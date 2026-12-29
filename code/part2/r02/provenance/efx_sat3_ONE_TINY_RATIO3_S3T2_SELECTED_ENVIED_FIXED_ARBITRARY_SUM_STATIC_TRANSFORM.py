# Selected t endpoint (one tiny regular ratio3), fixed arbitrary-pair objective.
# Input latest independently audited ordinary-Pmax t source generator text.
# Adds exact max-e+n floor witness blockers, not endpoint-pair e+t.
# Static source only, no solver.
import hashlib
def transform_t_source(old):
    assert hashlib.sha256(old.encode()).hexdigest()=="d05ea0035767a8d364c1f8ebf6d125c0025ee4c4ddf47d34a6817e0f867309fa"
    def sub(a,b):
        nonlocal old
        assert old.count(a)==1,(a,old.count(a))
        old=old.replace(a,b)
    sub('  C0 += [gt(3,F0,J)]','  C0 += [gt(3,F0,J)]\n  C0 += [f\'(> {theta(3)} {val(3,p|L|(1<<g))})\' for g in bits(T)]')
    # Add shape-conditioned floor-witness score blocker to static generator.
    sub('    efxcl,witcl,picl=ns["efxcl"],ns["witcl"],ns["picl"]',
'''    efxcl,witcl,picl=ns["efxcl"],ns["witcl"],ns["picl"]
    val,theta,A,Or,failcuts=ns["val"],ns["theta"],ns["A"],ns["Or"],ns["failcuts"]
    def scorecl(shape,B):
        assert len(B)==3 and all(B) and not ((B[0]|B[1]|B[2])&ns["G"])
        assert all(not(a&b) for a,b in itertools.combinations(B,2))
        oldshape=OLD[shape]
        Q=["(not shapeA)" if shape==0 else "shapeA"]
        Q += [f'(< {val(i,B[i-1])} {theta(i)})' for i in (1,2,3)]
        # Objective is ONLY the two arbitrary rows e=1,native n=2.
        Q += [f'(<= (+ {val(1,B[0])} {val(2,B[1])}) (+ {val(1,oldshape[1])} {val(2,oldshape[2])}))']
        Q += [f for i in (1,2,3) for j in (1,2,3) if i!=j
              for f in failcuts(i,B[i-1],B[j-1])]
        return A(Or(Q))''')
    # Replace broad added PI assertions by max-e+n score assertions.
    # Retain all original exact learned ordinary PI origins.
    sub('for shape in (0,1):add(picl(shape,H),"all_pair_PI")',
        'for shape in (0,1):add(scorecl(shape,H),"all_pair_score")')
    # Include ALL one-charity score layouts (not merely focused PI).
    sub('if useful:add(picl(shape,H),"focused_one_charity_PI")',
        'add(scorecl(shape,H),"all_one_charity_score")')
    return old
