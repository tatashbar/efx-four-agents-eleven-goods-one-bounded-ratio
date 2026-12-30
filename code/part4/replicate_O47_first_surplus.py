#!/usr/bin/env python3
"""Exact replication of O47 first-surplus counterexamples, n=4,5,6.

Python 3 standard library only. All arithmetic uses fractions.Fraction.
The analytic reduction implies any simultaneous positive-factor EF1
allocation on n+1 goods with positive singleton values has one pair and
n-1 singleton bundles: an empty observer would otherwise envy a positive
rival cut. This checker enumerates every such allocation exactly once.

Usage:
    python replicate_O47_first_surplus.py
    python replicate_O47_first_surplus.py --alpha 1/3 --beta 1/7
The default checks exact EF1 using linear ranks. If a factor is below 1,
exponential ranks with a suitable integer H are used instead.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, factorial

ORDERS_4 = (
    ("0", "*", "1", "3", "2"),
    ("1", "*", "2", "0", "3"),
    ("2", "*", "3", "1", "0"),
    ("3", "*", "0", "2", "1"),
)
ORDERS_6 = (
    ("5", "1", "4", "2", "3", "inf", "0"),
    ("3", "inf", "0", "5", "1", "4", "2"),
    ("0", "2", "5", "3", "4", "inf", "1"),
    ("4", "inf", "1", "0", "2", "5", "3"),
    ("1", "3", "0", "4", "5", "inf", "2"),
    ("5", "inf", "2", "1", "3", "0", "4"),
)

def reversal_profiles(orders, H=None):
    m = len(orders[0])
    goods = tuple(orders[0])
    assert all(len(row) == m and set(row) == set(goods) for row in orders)
    value = (lambda r: F(r)) if H is None else (lambda r: F(H ** r))
    A = [{g: value(r) for r, g in enumerate(row, 1)} for row in orders]
    B = [{g: value(m + 1 - r) for r, g in enumerate(row, 1)}
         for row in orders]
    return goods, A, B

def lift_five(H=None):
    goods, A, B = reversal_profiles(ORDERS_4, H)
    # Copy row zero; the new physical marker is high for row 0 and its clone.
    # Both profiles give x a value below every original singleton in other rows.
    high, low = (F(6), F(1, 2)) if H is None else (F(H ** 6), F(1))
    out = []
    for V in (A, B):
        W = [dict(row) for row in V]
        W.append(dict(V[0]))
        for i, row in enumerate(W):
            row["x"] = high if i in (0, 4) else low
        out.append(W)
    return goods + ("x",), out[0], out[1]

def ef1_pair_shape(V, bundles, factor):
    # A direct deletion test for each ordered comparison, no shared deletion.
    for i, own in enumerate(bundles):
        own_value = sum((V[i][g] for g in own), F(0))
        for j, rival in enumerate(bundles):
            if i == j or not rival:
                continue
            if not any(
                own_value >= factor * sum(
                    (V[i][h] for h in rival if h != g), F(0))
                for g in rival
            ):
                return False
    return True

def verify(goods, A, B, alpha, beta):
    n = len(A)
    assert len(B) == n and len(goods) == n + 1
    assert len(set(goods)) == len(goods)
    assert all(set(row) == set(goods) and min(row.values()) > 0
               for V in (A, B) for row in V)
    total = a_ok = b_ok = both = 0
    by_pair = {}
    witness = None
    for pair in combinations(goods, 2):
        pool = (tuple(pair),) + tuple((g,) for g in goods if g not in pair)
        pair_count = 0
        for bundles in permutations(pool):
            total += 1
            ok_a = ef1_pair_shape(A, bundles, alpha)
            ok_b = ef1_pair_shape(B, bundles, beta)
            a_ok += int(ok_a)
            b_ok += int(ok_b)
            if ok_a and ok_b:
                both += 1
                pair_count += 1
                if witness is None:
                    witness = bundles
        by_pair[pair] = pair_count
    expected = comb(n + 1, 2) * factorial(n)
    assert total == expected
    print(f"n={n} m={n+1}: checked={total}, A_ok={a_ok}, "
          f"B_ok={b_ok}, simultaneous={both}")
    print(f"  pair types checked={len(by_pair)}, "
          f"pair types with simultaneous witness={sum(x > 0 for x in by_pair.values())}")
    assert both == 0, f"COUNTEREXAMPLE REFUTED by {witness!r}"

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--alpha", type=F, default=F(1))
    parser.add_argument("--beta", type=F, default=F(1))
    args = parser.parse_args()
    assert 0 < args.alpha <= 1 and 0 < args.beta <= 1
    H = None
    if args.alpha != 1 or args.beta != 1:
        q = max(1 / args.alpha, 1 / args.beta)
        H = q.numerator // q.denominator + 1
    print(f"alpha={args.alpha}, beta={args.beta}, H={H}")
    for data in (reversal_profiles(ORDERS_4, H),
                 lift_five(H),
                 reversal_profiles(ORDERS_6, H)):
        verify(*data, args.alpha, args.beta)

if __name__ == "__main__":
    main()
