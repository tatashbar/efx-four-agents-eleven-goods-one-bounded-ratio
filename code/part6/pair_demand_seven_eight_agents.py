"""Part VI, Chapter 78: the examples with seven and eight agents; all allocations that keep the lower bounds.
A check of examples, not a proof. Only the standard library; exact arithmetic.
"""
from itertools import combinations, product

H = 100

def example(even):
    k = 3
    A = [f"A{i}" for i in range(k)]
    C = [f"C{i}" for i in range(k)]
    rows = A + C + ["E"] + (["F"] if even else [])
    goods = [f"{kind}{i}" for i in range(k)
             for kind in ("a", "x", "c", "d")] + ["p", "z", "g"]
    if even:
        goods += ["r", "s0"]
    w = {i: {g: 1 for g in goods} for i in rows}
    for i in rows:
        w[i]["p"] = H
    for i in range(k):
        w[A[i]].update({f"a{i}": 90, f"x{i}": 10,
                        f"c{i}": 60, f"d{i}": 60})
        w[C[i]].update({f"a{(i+1)%k}": 90, f"c{i}": 50,
                        f"d{i}": 50, "g": 20, "z": 20})
    w["E"]["z"] = 10
    if even:
        w["F"].update({"r": 50, "s0": 50})
        w[A[0]].update({"r": 60, "s0": 60})
    seed = {A[i]: {f"a{i}", f"x{i}"} for i in range(k)}
    seed.update({C[i]: {f"c{i}", f"d{i}"} for i in range(k)})
    seed["E"] = {"p", "z"}
    if even:
        seed["F"] = {"r", "s0"}
    return rows, goods, w, seed

def V(w, row, bundle):
    return sum(sorted((w[row][g] for g in bundle), reverse=True)[:2])

def is_partition(rows, goods, X, complete=True):
    if set(X) != set(rows):
        return False
    flat = [g for i in rows for g in X[i]]
    return (len(flat) == len(set(flat))
            and set(flat) <= set(goods)
            and (not complete or set(flat) == set(goods)))

def efx0(rows, goods, w, X, complete=True):
    return is_partition(rows, goods, X, complete) and all(
        V(w, i, X[i]) >= V(w, i, X[j] - {g})
        for i in rows for j in rows for g in X[j])

def minimal_heads(goods, w, row, threshold):
    # Exact for positive threshold and top-two. Pairs containing a
    # qualifying singleton need not be enumerated.
    singleton = [g for g in goods if w[row][g] >= threshold]
    available = [g for g in goods if g not in singleton]
    return ([frozenset([g]) for g in singleton]
            + [frozenset([a,b]) for a,b in combinations(available, 2)
               if w[row][a] + w[row][b] >= threshold])

def every_disjoint_head_packing(rows, goods, w, threshold):
    options = {i: minimal_heads(goods, w, i, threshold) for i in rows}
    # Fixed row ordering is complete; choose smallest choice count first.
    order = sorted(rows, key=lambda i: (len(options[i]), i))
    def dfs(k, used, heads):
        if k == len(order):
            yield dict(heads)
            return
        i = order[k]
        for head in options[i]:
            if not (used & head):
                heads[i] = head
                yield from dfs(k+1, used | head, heads)
        heads.pop(i, None)
    yield from dfs(0, frozenset(), {})

def verify(even):
    rows, goods, w, seed = example(even)
    n = len(rows)
    assert len(goods) == 2*n + 1
    assert all(w[i]["p"] == H and
               all(w[i][g] < H for g in goods if g != "p")
               for i in rows)
    assert efx0(rows, goods, w, seed, complete=False)
    assert all(V(w, i, seed[i]) >= H for i in rows)
    assert set(goods) - set().union(*seed.values()) == {"g"}

    expected = {i: frozenset(seed[i]) for i in rows}
    expected["E"] = frozenset(["p"])
    # For every threshold-H allocation we isolate one minimal H head
    # in each row, then explicitly enumerate all leftover assignments.
    packings = 0
    completions = 0
    for heads in every_disjoint_head_packing(rows, goods, w, H):
        packings += 1
        assert heads == expected, (n, heads)
        remaining = sorted(set(goods) - set().union(*heads.values()))
        assert remaining == ["g", "z"]
        for owners in product(rows, repeat=len(remaining)):
            X = {i: set(heads[i]) for i in rows}
            for atom, owner in zip(remaining, owners):
                X[owner].add(atom)
            assert is_partition(rows, goods, X)
            assert all(V(w, i, X[i]) >= H for i in rows)
            assert not efx0(rows, goods, w, X), (n, X)
            completions += 1
    assert packings == 1 and completions == n*n

    # Ordinary explicit EFX, two H-loss rows.
    X = {i: set(seed[i]) for i in rows}
    X["E"] = {"p"}
    X["A0"] = {"a0", "g"}
    X["A1"] = {"a1", "z"}
    X["A2"] = {"a2", "x2", "x0", "x1"}
    assert efx0(rows, goods, w, X)
    utilities = {i: V(w, i, X[i]) for i in rows}
    assert utilities["A0"] == utilities["A1"] == 91
    assert all(utilities[i] == H for i in rows
               if i not in {"A0", "A1"})

    # A different explicit ordinary EFX, exactly one H-loss guard E.
    Y = {i: set(seed[i]) for i in rows}
    Y["A0"] = {"p"}
    Y["E"] = {"z", "g"}
    Y["A1"] = {"a1", "x1", "a0", "x0"}
    assert efx0(rows, goods, w, Y)
    assert V(w, "E", Y["E"]) == 11
    assert all(V(w, i, Y[i]) >= H for i in rows if i != "E")
    print(f"n={n}: {packings} forced head packing, "
          f"{completions} all-H completions; all fail EFX. "
          f"Two ordinary EFX witnesses verified.")

if __name__ == "__main__":
    verify(False)
    verify(True)
