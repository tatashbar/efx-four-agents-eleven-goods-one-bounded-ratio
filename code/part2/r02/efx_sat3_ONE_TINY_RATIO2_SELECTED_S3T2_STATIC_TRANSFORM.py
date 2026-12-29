# Selected S3/T2 fixed n bystander; one exceptional tiny atom; other ten ratio <=2.
# Input: EXACT frozen prior SMT bytes decoded from five original b64 parts.
# Source-only transformation. No native solver.
import hashlib
def transform(old):
    assert len(old)==817237 and hashlib.sha256(old).hexdigest()=="eee0abd78ff286d551773c424fec9cceb842e8183b29a74edc3bfeb594718016"
    lines=old.decode().splitlines()
    erases={f"(assert (>= v2_{g} min2))" for g in range(11)}|{f"(assert (<= v2_{g} (* 3 min2)))" for g in range(11)}
    erases.add("(assert (or "+" ".join(f"(= min2 v2_{g})" for g in range(11)) +"))")
    erases.add("(assert (> th2 (* 3 min2)))")
    assert len(erases)==24 and sum(x in erases for x in lines)==24
    ans=[x for x in lines if x not in erases]
    cases=[]
    for z in range(11):
        c=[f"(> v2_{z} 0)",f"(< v2_{z} min2)"]
        others=[g for g in range(11) if g!=z]
        c += [f"(>= v2_{g} min2)" for g in others]
        c += [f"(<= v2_{g} (* 2 min2))" for g in others]
        c += ["(or "+" ".join(f"(= min2 v2_{g})" for g in others)+")"]
        # Native J={4,6,7}, full n value < floor in both shapes.
        c += [f"(> th2 (* {2 if z in (4,6,7) else 3} min2))"]
        cases.append("(and "+" ".join(c)+")")
    ans.append("(assert (or "+" ".join(cases)+"))")
    return ("\n".join(ans)+"\n").encode()
