# Source-only exact S3/T2 local ordinary-Pmax endpoint chamber.
# One exceptional positive tiny in bounded role e or t; other ten ratio<=3.
# Input exact old independently audited S3/T2 CEGAR Python and origin log.
# No solver invoked. All selected-endpoint-max assertions and learned max
# blockers removed. Complete/witness/ordinary-PI blockers ratio independent.
import hashlib,json,itertools
OLD_SHA="3e9961248b485269889c03d0a70ecdeea5d11d80765d63ab5369f91389e86cb8"
def build(old,log,role):
    assert role in (1,3)
    assert hashlib.sha256(old.encode()).hexdigest()==OLD_SHA
    code=old[:old.index("rng=random.Random(1332311)")]
    assert "CDLL(" not in code
    def sub(a,b):
        nonlocal code
        assert code.count(a)==1,(a,code.count(a))
        code=code.replace(a,b)
    sub(""" I.append(A(f'(> {low(i)} 0)'))
 for g in range(m):
  I.append(A(f'(>= {v(i,g)} {low(i)})'))
  if i==2:I.append(A(f'(<= {v(i,g)} (* 3 {low(i)}))'))
 I.append(A(Or(f'(= {low(i)} {v(i,g)})' for g in range(m))))""",
""" I.append(A(f'(> {low(i)} 0)'))
 if i==ROLE:
  cases=[]
  for z0 in range(m):
   others=[g for g in range(m) if g!=z0]
   c=[f'(> {v(i,z0)} 0)',f'(< {v(i,z0)} {low(i)})']
   c += [f'(>= {v(i,g)} {low(i)})' for g in others]
   c += [f'(<= {v(i,g)} (* 3 {low(i)}))' for g in others]
   c += [Or(f'(= {low(i)} {v(i,g)})' for g in others)]
   cases.append(And(c))
  I.append(A(Or(cases)))
 else:
  for g in range(m):I.append(A(f'(>= {v(i,g)} {low(i)})'))
  I.append(A(Or(f'(= {low(i)} {v(i,g)})' for g in range(m))))""")
    # Only unbounded e/t endpoint min lower from theta > R/2 (R6).
    # Do NOT use n native J below theta (max-endpoint-sum only).
    sub("  I.append(A(f'(> {theta(i)} (* 3 {low(i)}))'))",
        "  if i in (1,3) and i!=ROLE:I.append(A(f'(> {theta(i)} (* 3 {low(i)}))'))")
    # Remove entire selected MAX native table/unused-pair ranks, including
    # old e W>J derived with n full table inequalities.
    start=code.index(" # Fixed-endpoint ACTUAL sum max:")
    stop=code.index(" if q==1:",start)
    code=code[:start]+code[stop:]
    # Independently audited exact residual location filters from analytic endpoint proofs.
    sub("D.append('(declare-fun shapeA () Bool)')",
'''D.append('(declare-fun shapeA () Bool)')
positionsA,positionsB=((3,5,10),(3,9)) if ROLE==1 else ((4,),(4,10))
I.append(A(Or((And(("shapeA",Or(f'(< {v(ROLE,g)} {low(ROLE)})' for g in positionsA))),
               And(("(not shapeA)",Or(f'(< {v(ROLE,g)} {low(ROLE)})' for g in positionsB)))))))''')
    # t remaining exact ordinary PI and tiny-location guards (Referee PASS).
    sub(" C0.append(Or(choices))",
''' C0.append(Or(choices))
 if ROLE==3 and q==0:
  C0 += [lt(2,p|(1<<g),V|b) for g in bits(T)]
  C0 += [lt(2,T,V|b)]
  C0 += [lt(3,p|L,1<<g) for g in bits(T)]
  C0 += [gt(3,F0,J)]
  C0 += [f'(> {theta(3)} {val(3,p|L|(1<<g))})' for g in bits(T)]
 if ROLE==3 and q==1:
  C0 += [Or((f'(>= {v(3,b.bit_length()-1)} {low(3)})',lt(3,p|L,V)))]
''')
    ns={"ROLE":role,"__name__":"static_only"}
    exec(code,ns)
    D,I0=ns["D"],ns["I"];R=ns["R"];OLD=ns["OLD"]
    efxcl,witcl,picl=ns["efxcl"],ns["witcl"],ns["picl"]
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
        return A(Or(Q))
    seen=set(I0);I=list(I0);counts={"base":len(I0)}
    def add(cl,typ):
        if cl not in seen:
            seen.add(cl);I.append(cl);counts[typ]=counts.get(typ,0)+1
    # Reuse only exact ratio-independent old literal clause origins.
    for line in log.splitlines():
        if line.startswith("BASE "):orig=json.loads(line[5:])["initial"]
        elif line.startswith("LEARN "):orig=json.loads(line[6:])["origins"]
        else:continue
        for o in orig:
            typ=o[0]
            if typ=="max":continue
            if typ=="full":add(efxcl(tuple(o[1])),"old_full")
            elif typ=="witness":add(witcl(o[1],tuple(o[2])),"old_witness")
            elif typ=="pi":add(picl(o[1],tuple(o[2])),"old_pi")
            else:raise ValueError(o)
    # Complete three-row residual witnesses, all non-singleton shapes.
    for B in ns["R3"]:
        if min(x.bit_count() for x in B)<2:continue
        for H in itertools.permutations(B):add(witcl(0,H),"all_residual_witness")
    # All pair/pair/pair partial ordinary-PI possibilities; two charity.
    for charity in itertools.combinations(ns["bits"](R),2):
        Q=R^ns["mask"](charity)
        for B in ns["parts"](Q,3):
            if tuple(x.bit_count() for x in B)!=(2,2,2):continue
            for H in itertools.permutations(B):
                for shape in (0,1):add(scorecl(shape,H),"all_pair_score")
    # Focused one-charity triple+pair+pair ordinary-PI layouts.
    # Require at least one offering row keeps old bundle or a native arm.
    for g in ns["bits"](R):
        Q=R^(1<<g)
        for B in ns["parts"](Q,3):
            if sorted(x.bit_count() for x in B)!=[2,2,3]:continue
            for H in itertools.permutations(B):
                for shape,(U0,H0,W0) in enumerate(ns["SH"]):
                    U=ns["mask"](U0);W=ns["mask"](W0);p=1<<3;l=1<<4;v0=1<<5;T=(1<<6)|(1<<7)
                    oldshape=OLD[shape]
                    useful=(H[0] in (oldshape[1],W,T,T|l,U|p) or
                            H[1] in (oldshape[2],U|p,W,v0|p,T|l) or
                            H[2] in (oldshape[3],v0|p,T|l,W))
                    add(scorecl(shape,H),"all_one_charity_score")
    formula=("\n".join(D)+"\n"+"\n".join(I)+"\n").encode()
    return formula,counts
