#!/usr/bin/env python3
"""Nine goods, four pair-demand agents (Part III, Chapter 11, Example with nine goods).
Enumerates all 4^9 complete allocations with integer weights (all weights doubled).
Standard library only; no input, no output files.
"""
GOODS = ("a", "a'", "b", "b'", "c1", "c2", "d1", "d2", "g")
W = ((20, 2, 0, 0, 12, 12, 0, 0, 1),
     (0, 0, 20, 2, 0, 0, 12, 12, 1),
     (0, 0, 18, 0, 10, 10, 0, 0, 4),
     (18, 0, 0, 0, 0, 0, 10, 10, 4))
M = 9
FULL = (1 << M) - 1


def value(i, s):
    return sum(sorted((W[i][g] for g in range(M) if s >> g & 1), reverse=True)[:2])


V = [[value(i, s) for s in range(1 << M)] for i in range(4)]
CUT = [[max((V[i][s ^ (1 << g)] for g in range(M) if s >> g & 1), default=0)
        for s in range(1 << M)] for i in range(4)]


def efx(alloc):
    return all(V[i][alloc[i]] >= CUT[i][s] for i in range(4) for s in alloc)


def submasks(s):
    t = s
    while True:
        yield t
        if t == 0:
            return
        t = (t - 1) & s


def main():
    seed = (0b000000011, 0b000001100, 0b000110000, 0b011000000)
    assert efx(seed)
    floors = tuple(V[i][seed[i]] for i in range(4))
    total = fair = keeping = 0
    vectors, fair_vectors = set(), set()
    for s0 in submasks(FULL):
        r0 = FULL ^ s0
        for s1 in submasks(r0):
            r1 = r0 ^ s1
            for s2 in submasks(r1):
                alloc = (s0, s1, s2, r1 ^ s2)
                total += 1
                vec = tuple(V[i][alloc[i]] for i in range(4))
                vectors.add(vec)
                if efx(alloc):
                    fair += 1
                    fair_vectors.add(vec)
                    keeping += all(x >= f for x, f in zip(vec, floors))
    maximal = [v for v in vectors
               if not any(w != v and all(x >= y for x, y in zip(w, v)) for w in vectors)]
    both = [v for v in maximal if v in fair_vectors]
    print("complete allocations:", total)
    print("complete EFX allocations:", fair, "with", len(fair_vectors), "value vectors")
    print("complete EFX allocations that keep all four values:", keeping)
    print("value vectors:", len(vectors), "Pareto maximal:", len(maximal),
          "of these with an EFX allocation:", len(both))
    print("their values:", sorted(tuple(x / 2 for x in v) for v in both))
    assert (total, fair, len(fair_vectors), keeping, len(vectors), len(maximal), len(both)) \
        == (4 ** 9, 76, 11, 0, 2699, 16, 2)
    print("PASS")


if __name__ == "__main__":
    main()
