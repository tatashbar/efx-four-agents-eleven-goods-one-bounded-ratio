"""Exact small-fixture checker for Chapter 14 of Part III: two unrestricted pair-demand
rows + hereditary tier companions. Standard-library rational arithmetic only.

This verifies domain membership and supplied complete literal EFX allocations.
Optional bounded exhaustive search on tiny fixtures is a replication aid, not
the theorem's polynomial construction and not evidence replacing its proof.
"""
from fractions import Fraction
from itertools import product


def rational(x):
    if isinstance(x, bool) or not isinstance(x, (str, int, Fraction)):
        raise TypeError("Use exact int, rational string, or Fraction, not float")
    return Fraction(x)


def parse(matrix):
    if not matrix:
        raise ValueError("Positive population required")
    m = len(matrix[0])
    out = tuple(tuple(rational(x) for x in row) for row in matrix)
    if any(len(row) != m or any(x < 0 for x in row) for row in out):
        raise ValueError("Nonnegative rectangular matrix required")
    return out


def top2(weights):
    return sum(sorted(weights, reverse=True)[:2], Fraction(0))


def pair_value(row, goods):
    return top2(row[g] for g in goods)


def tier_violation(row):
    """Return first exact (H, lower-two sum) violation, or None.

    L=min physical weight. Every distinct H>2L must dominate TWO largest
    strictly lower physical atom weights, multiplicity respected, missing zero.
    """
    if not row:
        return None
    L = min(row)
    for H in sorted(set(row)):
        if H > 2 * L:
            lower = top2(w for w in row if w < H)
            if lower > H:
                return H, lower
    return None


def verify_domain(matrix, unrestricted):
    W = parse(matrix)
    q = set(unrestricted)
    if len(q) > 2 or any(not isinstance(i, int) or isinstance(i, bool) or
                          not 0 <= i < len(W) for i in q):
        raise ValueError("At most two valid unrestricted row indices")
    errors = [(i, tier_violation(row)) for i, row in enumerate(W)
              if i not in q and tier_violation(row) is not None]
    return W, errors


def literal_efx(matrix, bundles):
    """Return (ok, witness). Check complete disjoint partition, literal all cuts."""
    W = parse(matrix)
    n, m = len(W), len(W[0])
    if len(bundles) != n:
        raise ValueError("One label per row")
    flat = [g for B in bundles for g in B]
    if len(flat) != m or set(flat) != set(range(m)):
        raise ValueError("Every physical good must occur exactly once")
    for i, row in enumerate(W):
        own = pair_value(row, bundles[i])
        for j, B in enumerate(bundles):
            for deleted in B:
                cut = pair_value(row, [g for g in B if g != deleted])
                if own < cut:
                    return False, (i, j, deleted, own, cut)
    return True, None


def compact_efx(matrix, bundles):
    """Independent direct size-based max-trim checker."""
    W = parse(matrix)
    n, m = len(W), len(W[0])
    flat = [g for B in bundles for g in B]
    if len(bundles) != n or len(flat) != m or set(flat) != set(range(m)):
        raise ValueError("Not a complete allocation")
    for i, row in enumerate(W):
        own = pair_value(row, bundles[i])
        for B in bundles:
            if len(B) <= 1:
                cut = 0
            elif len(B) == 2:
                cut = max(row[g] for g in B)
            else:
                cut = pair_value(row, B)
            if own < cut:
                return False
    return True


def bounded_search(matrix, cap=300000):
    """Optional exact exhaustive tiny instance search, no external solver.
    Refuses before search if n**m exceeds fixed cap. Not polynomial construction.
    """
    W = parse(matrix)
    n, m = len(W), len(W[0])
    if n ** m > cap:
        raise ValueError("Exhaustive owner-vector hard cap exceeded")
    for owner in product(range(n), repeat=m):
        bundles = tuple(tuple(g for g, j in enumerate(owner) if j == i)
                        for i in range(n))
        if compact_efx(W, bundles):
            return bundles
    return None


FIXTURES = (
    {
        "name": "two_arbitrary_no_regular_four_rows",
        "unrestricted": (0, 1),
        "weights": (
            (8, 7, 6, 4, 3, 2, 1, 1, 1),
            (6, 5, 8, 7, 4, 3, 2, 1, 1),
            (5, 2, 5, 1, 12, 12, 1, 2, 1),
            (2, 1, 2, 1, 5, 5, 12, 12, 1),
        ),
        "bundles": ((0, 1), (2, 3), (4, 5), (6, 7, 8)),
    },
    {
        "name": "mixed_hall_closure_equal_pair_forward",
        "unrestricted": (0, 1),
        "weights": (
            (10, 7, 6, 5, 2, 1, 1),
            (10, 7, 5, 6, 1, 2, 1),
            (12, 12, 5, 5, 2, 2, 1),
        ),
        "bundles": ((0, 4), (2, 3, 6), (1, 5)),
    },
    {
        "name": "mixed_hall_closure_equal_pair_reverse",
        "unrestricted": (0, 1),
        "weights": (
            (11, 8, 6, 6, "1/2", "1/2", "1/2"),
            (11, 8, 6, 6, "1/2", "1/2", "1/2"),
            (12, 12, 5, 5, 2, 2, 1),
        ),
        "bundles": ((2, 3), (0, 5, 6), (1, 4)),
    },
    {
        "name": "singleton_failure_new_anchor_reservoir",
        "unrestricted": (0, 1),
        "weights": (
            (20, 11, 10, 5, 4, 3, 2, 1, 1),
            (15, 7, 6, 10, 5, 4, 3, 2, 1),
            (2, 12, 5, 5, 2, 12, 1, 1, 1),
            (2, 5, 12, 5, 2, 1, 12, 1, 1),
        ),
        "bundles": ((0,), (3, 4, 7, 8), (1, 5), (2, 6)),
    },
    {
        "name": "zero_levels_and_physical_multiplicity",
        "unrestricted": (),
        "weights": (
            (8, 4, 4, 2, 2, 0, 0),
            (2, 8, 4, 4, 2, 0, 0),
            (2, 2, 8, 4, 4, 0, 0),
        ),
        "bundles": ((0, 5), (1, 3), (2, 4, 6)),
    },
)


def self_test(exhaustive=False):
    """Exact fixture verification. Optional exhaustive tiny controls only."""
    for case in FIXTURES:
        W, err = verify_domain(case["weights"], case["unrestricted"])
        assert not err, (case["name"], err)
        ok, witness = literal_efx(W, case["bundles"])
        assert ok, (case["name"], witness)
        assert compact_efx(W, case["bundles"])
        if exhaustive and len(W) ** len(W[0]) <= 300000:
            found = bounded_search(W)
            assert found is not None and literal_efx(W, found)[0]
        print(case["name"], "exact domain + literal EFX checks passed")
    # Multiplicity is essential: H=3 would pass an incorrect distinct-lower
    # check using 2+1, but fails physical lower-top-two 2+2.
    assert tier_violation(tuple(map(Fraction, (1, 2, 2, 3)))) == (3, 4)
    print("Physical multiplicity negative control passed")


if __name__ == "__main__":
    self_test()

