#!/usr/bin/env python3
"""Additional bounded, deterministic exact checks, not a proof."""
from fractions import Fraction as Q
import random
from efx_O_HARMONIC_EXACT_ALGORITHM_SOURCE import solve,verify
def main():
    gen=random.Random(20261229)
    n=120
    totals={k:0 for k in ('exchanges','quota_transitions','Q_augments','marked_expansions')}
    # These small, predeclared profiles are only implementation regressions.
    for c in range(n):
        a=2+c%3
        m=3+(c//3)%5
        r=tuple(Q(gen.randrange(11,51),10) for _ in range(a))
        H=tuple(tuple(g for g in range(m) if gen.randrange(2)) for i in range(a))
        stats={}
        X=solve(r,H,m,stats)
        verify(r,H,m,X,exhaustive=True)
        for k in totals:totals[k]+=stats[k]
    print('120 deterministic seeded profiles passed exact EFX and exhaustive integral PO tests; seed=20261229.')
    print(totals)
if __name__=='__main__':main()
