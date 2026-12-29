"""PREP ONLY: t1 exact >=2 E-high arbitrary-row static residual.
n is eliminated by separately independently audited universal direct/no-E four
currency lemmas. Emits QF_LRA only on --emit. No native solver invocation.
Scope and guard map in sibling note. Any SAT is only a method obstruction.
"""
import itertools, hashlib, json, sys
X=0; AR=(0,1,2); N=3; M=set(range(11))
C={0:{1,2,3,5},1:{1,2,4,6},2:{1,3,4,7}}
E={8,9,10}; P={0:5,1:6,2:7}
R={i:M-C[i]-{X} for i in AR}
assert all(len(c)==4 and X not in c for c in C.values())
assert all(len(C[i]&C[j])==2 for i,j in itertools.combinations(AR,2))
assert len(set.intersection(*C.values()))==1
assert all(len(r)==6 for r in R.values())
def comb(a,k):return [frozenset(s) for s in itertools.combinations(sorted(a),k)]
def vi(i,g):return "1" if g==0 else f'v{i}_{g}'
def add(a):
    a=list(a)
    return "0" if not a else a[0] if len(a)==1 else "(+ "+" ".join(a)+")"
def val(i,B):return add(vi(i,g) for g in sorted(B))
def OR(a):
    a=list(a)
    return "false" if not a else a[0] if len(a)==1 else "(or "+" ".join(a)+")"
def AND(a):
    a=list(a)
    return "true" if not a else a[0] if len(a)==1 else "(and "+" ".join(a)+")"
def LT(a,b):return f"(< {a} {b})"
def LE(a,b):return f"(<= {a} {b})"
def GT(a,b):return f"(> {a} {b})"
def GE(a,b):return f"(>= {a} {b})"
def EQ(a,b):return f"(= {a} {b})"
D=[]; I=[]
def decl(v):D.append(f"(declare-fun {v} () Real)")
def ass(a):I.append("(assert "+a+")")
def hi(i,B):return GT(val(i,B),"1")
def low(i,B):return LE(val(i,B),"1")
for i in AR:
    for g in range(1,11):
        v=vi(i,g);decl(v);ass(GT(v,"0"));ass(LT(v,"1"))
    # proper own cap triples high; proper foreign cap triples strictly low
    for j in AR:
        for T in comb(C[j],3):
            ass(hi(i,T) if i==j else LT(val(i,T),"1"))
    # exact foreign cutoff and active budget (old independently audited T1)
    for j in AR:
        if i==j:continue
        t=f"th{i}_{j}";decl(t)
        T=comb(C[j],3)
        for p in T:ass(GE(t,val(i,p)))
        ass(OR(EQ(t,val(i,p)) for p in T))
        ass(LT(t,"1"))
        ass(LT(val(i,R[j]),f"(* 2 {t})"))
        for g in R[j]:ass(GT(t,vi(i,g)))
        # all strict x-high pairs form a star in the active residual
        ass(OR(AND(low(i,p) for p in comb(R[j]-{g},2)) for g in sorted(R[j])))
# At least two E-high rows: exact remaining t1 after audited <=1 proof.
EH={i:OR(hi(i,p) for p in comb(E,2)) for i in AR}
ass(OR(AND([EH[i],EH[j]]) for i,j in itertools.combinations(AR,2)))
# Native active disjoint high pairs and disjoint n pair/triple vertex covers.
# n valuations removed: true actual witness necessarily supplies these Q,W.
for j in AR:
    i,k=[r for r in AR if r!=j]; pairs=comb(R[j],2); triples=comb(R[j],3)
    disj=[AND([hi(i,p),hi(k,q)]) for p in pairs for q in pairs if not p&q]
    assert len(disj)==90
    ass(OR(disj))
    native=[]
    for Q in pairs:
        for W in triples:
            if Q&W:continue
            # Any active >x pair meets BOTH Q and W. By eliminating high edges
            # with empty intersection, the true witness is one allowed term.
            bad=[p for p in pairs if not p&Q or not p&W]
            assert len(bad)==9 # exactly 2*3 crossing edges among six vertices
            native.append(AND(low(r,p) for r in (i,k) for p in bad))
    assert len(native)==60
    ass(OR(native))
DIRECT=[]; NOE=[]
def neg_arb(A):
    assert set(A)=={0,1,2,3}
    assert all(A[i] for i in A)
    assert all(not A[i]&A[j] for i,j in itertools.combinations(A,2))
    assert set.union(*A.values())==M
    # n is always safe by respective universal exact scalar lemma; hence
    # truebad implies one of the actual literal arbitrary-row cuts fails.
    return OR(LT(val(i,A[i]),val(i,A[j]-{g}))
              for i in AR for j in A if j!=i for g in sorted(A[j]))
# Direct: choose any repaired i and any g in its private+exterior stock,
# split common pair of active other caps. n receives other 3 stock atoms.
for i in AR:
    j,k=[r for r in AR if r!=i]; K={P[i]}|E; S=C[j]&C[k]
    for g in sorted(K):
        for s in sorted(S):
            t=next(iter(S-{s}))
            A={i:{0,g},j:C[j]-{s},k:C[k]-{t},N:K-{g}}
            ass(neg_arb(A));DIRECT.append(A)
# No-E: i gets any 2 exterior, j gets x+remaining exterior, k retains
# any proper cap triple, n gets all 3 noncap union atoms plus omitted cap atom.
for i,j in itertools.permutations(AR,2):
    k=3-i-j
    for g in sorted(E):
        for d in sorted(C[k]):
            A={i:E-{g},j:{0,g},k:C[k]-{d}}
            A[N]=M-set.union(*A.values())
            assert A[N] == (M-{0}-E-C[k])|{d}
            ass(neg_arb(A));NOE.append(A)
assert len(DIRECT)==24 and len(NOE)==72
BASE="(set-logic QF_LRA)\n"+"\n".join(D+I)+"\n"
meta={"source_sha":hashlib.sha256(open(__file__,"rb").read()).hexdigest(),
"base_sha":hashlib.sha256(BASE.encode()).hexdigest(),
"base_bytes":len(BASE.encode()),"assertions":len(I),"declarations":len(D),
"direct":len(DIRECT),"no_exterior":len(NOE),"mode":"PREP_ONLY_NO_SOLVER"}
print("META",json.dumps(meta,sort_keys=True),file=sys.stderr)
if "--emit" in sys.argv: print(BASE,end="")
