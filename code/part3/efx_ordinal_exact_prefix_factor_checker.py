"""Exact supplied-allocation robust EFX factor checker (Part III, Chapter 5).

Standard library only.
This checks a supplied complete allocation, NOT the NP-hard existence problem.
Rankings are strict permutations of 0,...,m-1, owner[g] is row 0,...,n-1.
rho=None means unbounded positive compatible cardinalizations; finite rho is
maximum/minimum weight ratio, normalized minimum one. Every deletion is literal.
The result is an exact infimum over compatible cardinalizations; strict ranks
use limiting prefix steps. See Chapter 5 of Part III.
"""
from fractions import Fraction
from itertools import product


def rational(x):
    if isinstance(x, bool) or not isinstance(x, (str, int, Fraction)):
        raise TypeError("Use exact int, rational string, or Fraction, not float")
    return Fraction(x)


def validate(rankings, owners, rho, strict):
    n, m = len(rankings), len(owners)
    if n < 1:
        raise ValueError("Population must be positive")
    if any(not isinstance(j, int) or isinstance(j, bool) or not 0 <= j < n
           for j in owners):
        raise ValueError("Each physical good must have one valid owner")
    for row in rankings:
        if len(row) != m or set(row) != set(range(m)):
            raise ValueError("Each row must be a permutation of physical goods")
    if rho is not None:
        rho = rational(rho)
        if rho < 1:
            raise ValueError("Spread rho must be >=1")
        if strict and rho == 1 and m > 1:
            raise ValueError("No strict positive cardinalization has rho=1")
    return n, m, rho


def fast_factor(rankings, owners, rho=None, strict=True):
    """Return (exact Fraction factor, witness or None), O(n*m+n) arithmetic.

    Witness: (observer, rival, prefix_length, deleted_good), zero-based rows/goods.
    A factor below 1 has a limiting step witness. For rho=1, use strict=False.
    Empty bundles impose no positive constraint. No claim to find allocations.
    """
    n, m, rho = validate(rankings, owners, rho, strict)
    if m <= 1:
        return Fraction(1), None
    size = {}
    for j in owners:
        size[j] = size.get(j, 0) + 1
    t = {j: b - 1 for j, b in size.items()}
    bounded = rho is not None
    k = rho - 1 if bounded else Fraction(1)
    best = Fraction(1)
    witness = None
    for i, order in enumerate(rankings):
        c = {j: 0 for j in size}
        # Unbounded: proxy max score at prefix zero = 0.
        # Bounded: every step starts with baseline trimmed bundle size.
        if bounded:
            arg = max(t, key=t.get) if t else None
            mx = Fraction(t[arg]) if arg is not None else Fraction(0)
        else:
            arg, mx = None, Fraction(0)

        def consider(r):
            nonlocal best, witness
            if mx <= 0:
                return
            own = (size.get(i, 0) + k * c.get(i, 0)
                   if bounded else c.get(i, 0))
            ratio = Fraction(own) / mx
            if ratio < best:
                best = ratio
                witness = (i, arg, r)

        if bounded:
            consider(0)
        # Finite normalized minimum-one spread: prefixes 0,...,m-1.
        # Unbounded cone: prefixes 1,...,m (all-ones included).
        stop = m - 1 if bounded else m
        for r in range(1, stop + 1):
            j = owners[order[r - 1]]
            c[j] += 1
            score = (t[j] + k * min(c[j], t[j])
                     if bounded else min(c[j], t[j]))
            if score > mx:
                mx, arg = Fraction(score), j
            consider(r)
    if witness is not None:
        i, j, r = witness
        deleted = next(g for g in reversed(rankings[i]) if owners[g] == j)
        witness = i, j, r, deleted
    return best, witness


def direct_factor(rankings, owners, rho=None, strict=True):
    """Slow exact independent oracle: enumerate all prefix steps and deletions."""
    n, m, rho = validate(rankings, owners, rho, strict)
    if m <= 1:
        return Fraction(1)
    bundles = [tuple(g for g, j in enumerate(owners) if j == i)
               for i in range(n)]
    out = Fraction(1)
    for i, order in enumerate(rankings):
        for r in range(1, m + 1) if rho is None else range(m):
            prefix = set(order[:r])
            if rho is None:
                weight = [Fraction(g in prefix) for g in range(m)]
            else:
                weight = [rho if g in prefix else Fraction(1) for g in range(m)]
            own = sum((weight[g] for g in bundles[i]), Fraction(0))
            for B in bundles:
                for deleted in B:
                    cut = sum((weight[g] for g in B if g != deleted), Fraction(0))
                    if cut:
                        out = min(out, own / cut)
    return out


def self_test():
    """Deterministic small controls."""
    positive = ((0, 1, 2, 3), (1, 0, 3, 2))
    negative = ((0, 1, 2, 3), (0, 1, 2, 3))
    good_owner = (0, 1, 0, 1)
    bad_owner = (1, 1, 0, 0)
    for spread in (None, Fraction(201, 100), Fraction(3), Fraction(7, 2)):
        assert fast_factor(positive, good_owner, spread)[0] == 1
        expected = Fraction(0) if spread is None else min(Fraction(1), 2 / spread)
        assert fast_factor(negative, bad_owner, spread)[0] == expected
    # Exact finite comparison of both independent checkers; 3 x 16 x 4 cases.
    profiles = (positive, negative, ((3, 0, 1, 2), (2, 3, 1, 0)))
    for rankings in profiles:
        for owner in product(range(2), repeat=4):
            for spread in (None, Fraction(2), Fraction(201, 100), Fraction(5, 2)):
                assert fast_factor(rankings, owner, spread)[0] == direct_factor(
                    rankings, owner, spread)
    assert fast_factor(((), ()), (), None)[0] == 1
    assert fast_factor(((0,), (0,), (0,)), (2,), Fraction(1))[0] == 1
    assert fast_factor(negative, bad_owner, Fraction(1), strict=False)[0] == 1
    print("Exact ordinal controls and prefix/deletion checker comparisons passed.")


if __name__ == "__main__":
    self_test()

