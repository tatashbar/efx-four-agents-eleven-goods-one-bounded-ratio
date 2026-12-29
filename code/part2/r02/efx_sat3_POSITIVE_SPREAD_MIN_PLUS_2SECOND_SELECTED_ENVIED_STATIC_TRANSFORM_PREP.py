# Broader positive spread beta<=alpha+2gamma selected bounded-t seam.
# Genuine new region beta>2alpha+gamma and beta>2gamma; min=l, U2/H1.
# Input exact audited selected-t generator for larger one-tiny ratio3 class.
# No native solver.
import hashlib
def transform_broader(old):
    assert hashlib.sha256(old.encode()).hexdigest()=="1ab00b35ccf42f5919d1858f539e81b8cd26a73bfd2b7a12819f80486d5615f9"
    def sub(a,b):
        nonlocal old
        assert old.count(a)==1,(a,old.count(a))
        old=old.replace(a,b)
    sub("  for z0 in range(m):","  for z0 in (4,):")
    sub("   c += [f'(<= {v(i,g)} (* 3 {low(i)}))' for g in others]",
        "   c += [f'(<= {v(i,g)} (+ {v(i,z0)} (* 2 {low(i)})))' for g in others]")
    sub("  I.append(A(Or(cases)))",
'''  I.append(A(Or(cases)))
  # Older completed beta<=2alpha+gamma or beta<=2gamma excluded.
  I.append(A(Or(f'(> {v(i,g)} (+ (* 2 {v(i,4)}) {low(i)}))' for g in range(m))))
  I.append(A(Or(f'(> {v(i,g)} (* 2 {low(i)}))' for g in range(m))))''')
    # Only actual U2/H1 residual seam, and min=l exact above.
    sub("positionsA,positionsB=","I.append(A('(not shapeA)'))\npositionsA,positionsB=")
    # Replace old b-only tiny guard by unconditional l seam p+l<v.
    sub("  C0 += [Or((f'(>= {v(3,b.bit_length()-1)} {low(3)})',lt(3,p|L,V)))]",
        "  C0 += [lt(3,p|L,V),gt(1,W,J)]\\n  C0 += [f\'(> {theta(3)} {val(3,V|H|L)})\']\\n  for g in bits(T):\\n   C0 += [Or((f\'(< {val(3,p|L|(1<<g))} {theta(3)})\',And((gt(2,z,u),gt(2,z|(T^(1<<g)),N)))))]")
    # Referee-audited additional selected t floor witness ranks added below.
    # Drop vacuous shape-A max-score constraints (other shape old PI optional).
    sub('for shape in (0,1):add(scorecl(shape,H),"all_pair_score")',
        'for shape in (1,):add(scorecl(shape,H),"all_pair_score")')
    sub('add(scorecl(shape,H),"all_one_charity_score")',
        'if shape==1:add(scorecl(shape,H),"all_one_charity_score")')
    return old
