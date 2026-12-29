# Exact source-only transform, n designated bystander.
# alpha=min2, gamma=second2, delta=third2, beta<=alpha+gamma+delta.
# Prior completed beta<=alpha+2gamma excluded. Positive distinct order stats.
import hashlib,itertools
def transform(old):
    assert len(old)==817237 and hashlib.sha256(old).hexdigest()=="eee0abd78ff286d551773c424fec9cceb842e8183b29a74edc3bfeb594718016"
    lines=old.decode().splitlines()
    erases={f"(assert (<= v2_{g} (* 3 min2)))" for g in range(11)}
    erases.add("(assert (> th2 (* 3 min2)))")
    assert len(erases)==12 and sum(x in erases for x in lines)==12
    ans=[x for x in lines if x not in erases]
    ans+=["(declare-fun second2 () Real)","(declare-fun third2 () Real)",
          "(assert (> second2 min2))","(assert (> third2 second2))"]
    for g in range(11):ans.append(f"(assert (<= v2_{g} (+ min2 second2 third2)))")
    for var in ("second2","third2"):
        ans.append("(assert (or "+" ".join(f"(= v2_{g} {var})" for g in range(11))+"))")
    for a,b in itertools.combinations(range(11),2):
        ans.append(f"(assert (or (>= v2_{a} second2) (>= v2_{b} second2)))")
    for t in itertools.combinations(range(11),3):
        ans.append("(assert (or "+" ".join(f"(>= v2_{g} third2)" for g in t)+"))")
    ans.append("(assert (or "+" ".join(f"(> v2_{g} (+ min2 (* 2 second2)))" for g in range(11))+"))")
    ans.append("(assert (> th2 (+ min2 second2 third2)))")
    return ("\n".join(ans)+"\n").encode()
