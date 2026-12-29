# General positive mixed spread beta<=2*alpha+gamma, gamma second singleton.
# Selected S3/T2 fixed n-bystander ordinary max endpoint witness.
# Exact prior frozen ratio3 formula; source-only transform, no native.
import hashlib
def transform(old):
    assert len(old)==817237 and hashlib.sha256(old).hexdigest()=="eee0abd78ff286d551773c424fec9cceb842e8183b29a74edc3bfeb594718016"
    lines=old.decode().splitlines()
    erases={f"(assert (<= v2_{g} (* 3 min2)))" for g in range(11)}
    erases.add("(assert (> th2 (* 3 min2)))")
    assert len(erases)==12 and sum(x in erases for x in lines)==12
    ans=[x for x in lines if x not in erases]
    ans.append("(declare-fun second2 () Real)")
    ans += [f"(assert (<= v2_{g} (+ (* 2 min2) second2)))" for g in range(11)]
    cases=[]
    for a in range(11):
        for b in range(11):
            if b==a:continue
            others=[g for g in range(11) if g not in (a,b)]
            c=[f"(= v2_{a} min2)",f"(= v2_{b} second2)"]
            c += [f"(>= v2_{g} second2)" for g in others]
            cases.append("(and "+" ".join(c)+")")
    ans.append("(assert (or "+" ".join(cases)+"))")
    # Prior completed positive ratio3 and one-exceptional-low ratio2 theorems.
    ans.append("(assert (> second2 min2))")
    ans.append("(assert (< second2 (* 2 min2)))")
    ans.append("(assert (or "+" ".join(f"(> v2_{g} (* 3 min2))" for g in range(11))+"))")
    ans.append("(assert (or "+" ".join(f"(> v2_{g} (* 2 second2))" for g in range(11))+"))")
    # Native J has three distinct atoms, hence >= alpha+2gamma.
    ans.append("(assert (> th2 (+ min2 (* 2 second2))))")
    return ("\n".join(ans)+"\n").encode()
