#!/usr/bin/env python3
"""Exact integer replay for the ten-good signed-comparison separator.

No solver, no dependencies beyond Python standard library. Construct the
four rational valuation rows with a common denominator and enumerate all
3^10 disjoint signed comparison forms. All computations are integers.
"""
from itertools import product, combinations
from math import gcd

m, N = 10, 6
D = 2000 * m * 16**N
labels = ("a", "b", "c", "d", "x", "y", "z", "p", "q", "r")


def make_row(M, perturb):
    t = [M[j] * D + D // (10 * 16**(j+1)) for j in range(N)]
    row = [t[0], t[0], t[1], t[1], t[2]+t[3], t[2], t[3],
           t[4]+t[5], t[4], t[5]]
    for g, s in zip((0, 2, 4, 7), perturb):
        row[g] += s  # scaled delta/2 is one exactly
    return row


rows = [
    make_row((10, 2, 3, 7, 4, 6), (1,-1,1,-1)),
    make_row((10, 2, 3, 7, 4, 6), (-1,1,-1,1)),
    make_row((1, 12, 8, 3, 6, 2), (1,1,-1,-1)),
    make_row((1, 12, 8, 3, 6, 2), (-1,-1,1,1)),
]


def sign(z):
    return (z > 0) - (z < 0)


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))

assert all(x>0 for r in rows for x in r)
assert D == 335544320000
counts = {-1:0, 0:0, 1:0}
cross_differences = 0
min_nonzero = [None] * 4
for c in product((-1,0,2), repeat=m):
    values = [dot(c,r) for r in rows]
    signs = [sign(v) for v in values]
    assert signs[0] == signs[1]
    assert signs[2] == signs[3]
    assert not any(c) or all(signs)  # only zero form has zero value
    counts[signs[0]] += 1
    cross_differences += signs[0] != signs[2]
    for i,v in enumerate(values):
        if v:
            a = abs(v)
            min_nonzero[i] = a if min_nonzero[i] is None else min(a,min_nonzero[i])

assert counts == {-1:14068,0:1,1:44980}
assert sum(counts.values()) == 3**m == 59049
assert cross_differences == 13342
assert min_nonzero == [958001,957999,992000,992000]
assert 2*rows[0][2]-rows[0][0] < 0 < 2*rows[2][2]-rows[2][0]

# All four distinct even after independent normalization.
for i,j in combinations(range(4),2):
    si,sj = sum(rows[i]),sum(rows[j])
    assert any(a*sj != b*si for a,b in zip(rows[i],rows[j]))
    # A singleton rank comparison disagrees between each pair.
    assert any((rows[i][a]-rows[i][b])*(rows[j][a]-rows[j][b]) < 0
               for a,b in combinations(range(m),2))
    # An explicit one-vs-two bundle comparison disagrees.
    flips = [r[4]-r[5]-r[6] for r in rows]
    flipp = [r[7]-r[8]-r[9] for r in rows]
    assert flips[i]*flips[j] < 0 or flipp[i]*flipp[j] < 0
    # All rows agree x > y, so no pair has opposite total singleton rank.
    assert rows[i][4] > rows[i][5] and rows[j][4] > rows[j][5]
for r in rows:
    assert max(r) * 2 < sum(r)  # no dominant singleton
    assert len(set(r)) > 2
    # Same physical item x has a strict leap in each row.
    B,A = sorted((r[5],r[6]))
    assert B < A < B + r[4]

print("Exact common denominator:", D)
for i,r in enumerate(rows,1):
    print("row",i,*r)
print("Disjoint signed forms:",3**m)
print("Row 1 sign counts:",counts)
print("Cross-type differences:",cross_differences)
print("Minimum nonzero scaled magnitude by row:",min_nonzero)
print("PASS: paired signed types equal, four distinct ordinal types.")
