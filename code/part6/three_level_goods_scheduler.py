"""Part VI, Chapter 76: the algorithm for common values {1,M,H}, 1<M<H<=M+1.
Exact complete EFX. Rational input; polynomial matching. Pareto optimality is not treated.
Run: python three_level_goods_scheduler.py < profile.json
JSON: {"M":"5/2","H":"3","values":[["1","5/2","3"],["3","1","5/2"]]}
Output: {"bundles":[[...],...],"efx":true}. Zero-based item indices.
Only Python standard library required.
"""
from fractions import Fraction
from collections import deque
import heapq
import json
import sys


def fraction(x):
    # Use integer or string for exact rational JSON input.
    if isinstance(x, float):
        raise ValueError("use an integer or exact rational string, not a float")
    return Fraction(x)


def is_efx(V, A):
    n = len(V)
    m = len(V[0]) if n else 0
    if len(A) != n or sorted(g for B in A for g in B) != list(range(m)):
        return False
    for i in range(n):
        u = sum((V[i][g] for g in A[i]), Fraction(0))
        for B in A:
            if B:
                W = sum((V[i][g] for g in B), Fraction(0))
                if u < W - min(V[i][g] for g in B):
                    return False
    return True


def maximum_desired_matching(V, rows, goods, high, h):
    """Max cardinality, max #H, min sum prior h among matched rows.
    Successive shortest augmenting paths (Bellman-Ford), integer costs.
    """
    nr, ng = len(rows), len(goods)
    source = 0
    sink = 1 + nr + ng
    N = sink + 1
    graph = [[] for _ in range(N)]
    records = []
    weight = len(V) * (len(V[0]) if V else 0) + 1

    def add(u, v, cap, cost):
        e = [v, len(graph[v]), cap, cost]
        rev = [u, len(graph[u]), 0, -cost]
        graph[u].append(e)
        graph[v].append(rev)
        return e

    for a, i in enumerate(rows):
        add(source, 1 + a, 1, 0)
        for z, g in enumerate(goods):
            if V[i][g] > 1:
                cost = h[i] - (weight if V[i][g] == high else 0)
                e = add(1 + a, 1 + nr + z, 1, cost)
                records.append((i, g, e))
    for z in range(ng):
        add(1 + nr + z, sink, 1, 0)

    while True:
        dist = [None] * N
        prev = [None] * N
        dist[source] = 0
        for _ in range(N - 1):
            changed = False
            for u in range(N):
                if dist[u] is None:
                    continue
                for ei, edge in enumerate(graph[u]):
                    v, _, cap, cost = edge
                    if not cap:
                        continue
                    cand = dist[u] + cost
                    if dist[v] is None or cand < dist[v]:
                        dist[v] = cand
                        prev[v] = (u, ei)
                        changed = True
            if not changed:
                break
        if dist[sink] is None:
            break
        v = sink
        while v != source:
            u, ei = prev[v]
            edge = graph[u][ei]
            edge[2] -= 1
            graph[v][edge[1]][2] += 1
            v = u
    return {i: g for i, g, e in records if e[2] == 0}


def solve(values, M, H):
    V = [[fraction(x) for x in row] for row in values]
    M, H = fraction(M), fraction(H)
    n = len(V)
    if n == 0:
        raise ValueError("at least one agent is required")
    m = len(V[0])
    if not (1 < M < H <= M + 1):
        raise ValueError("requires common 1<M<H<=M+1")
    if any(len(row) != m or any(x not in (1, M, H) for x in row)
           for row in V):
        raise ValueError("rows must be normalized common {1,M,H}")
    A = [[] for _ in range(n)]
    remaining = set(range(m))

    if H <= 2:
        q, r = divmod(m, n)
        order = list(range(n)) * q + list(range(n-r, n))
        for i in order:
            g = max(remaining, key=lambda g: (V[i][g], -g))
            A[i].append(g)
            remaining.remove(g)
        assert is_efx(V, A)
        return A

    K = (M - 1).numerator // (M - 1).denominator
    f = M - 1 - K
    beta = H - M
    h = [0] * n
    active_at = [0] * n
    t = 0
    while remaining:
        active = [i for i in range(n) if active_at[i] <= t]
        if not active:
            t = min(active_at)
            continue
        goods = sorted(remaining)
        if len(goods) < len(active):
            # Strict and possible weak terminal edges.
            graph = {i: set() for i in active}
            indeg = {i: 0 for i in active}
            for i in active:
                own = sum((V[i][g] for g in A[i]), Fraction(0))
                medium_active = (
                    any(V[i][g] == M for g in A[i])
                    and all(V[i][g] >= M for g in A[i])
                    and any(V[i][g] == M for g in goods)
                )
                for j in active:
                    if i == j:
                        continue
                    gap = sum((V[i][g] for g in A[j]), Fraction(0)) - own
                    weak = (medium_active and -(M-1) < gap <= 0
                            and any(V[i][g] == 1 for g in A[j]))
                    if gap > 0 or weak:
                        graph[i].add(j)
                        indeg[j] += 1
            ready = [i for i in active if indeg[i] == 0]
            heapq.heapify(ready)
            order = []
            while ready:
                i = heapq.heappop(ready)
                order.append(i)
                for j in sorted(graph[i]):
                    indeg[j] -= 1
                    if indeg[j] == 0:
                        heapq.heappush(ready, j)
            if len(order) != len(active):
                raise AssertionError("terminal graph unexpectedly cyclic")
            for i, g in zip(order, goods):
                A[i].append(g)
                remaining.remove(g)
            break

        matched = maximum_desired_matching(V, active, goods, H, h)
        owner = {g: i for i, g in matched.items()}
        roots = [i for i in active if i not in matched]
        reached = set()
        visited = set(roots)
        queue = deque(roots)
        while queue:
            i = queue.popleft()
            for g in goods:
                if V[i][g] <= 1:
                    continue
                if g not in owner:
                    raise AssertionError("augmenting path at maximum matching")
                j = owner[g]
                reached.add(j)
                if j not in visited:
                    visited.add(j)
                    queue.append(j)

        picks = dict(matched)
        unused = sorted(remaining - set(owner))
        for i, g in zip(roots, unused):
            assert V[i][g] == 1
            picks[i] = g
        assert len(picks) == len(active)
        for i in active:
            g = picks[i]
            A[i].append(g)
            remaining.remove(g)
            h[i] += int(V[i][g] == H)
        for j in reached:
            if f > beta:
                d = K + 1
            elif f + beta < 1:
                d = K
            else:
                d = K + int(V[j][picks[j]] == H)
            active_at[j] = t + d + 1
        t += 1

    assert is_efx(V, A)
    return A


def main():
    profile = json.load(sys.stdin)
    A = solve(profile["values"], profile["M"], profile["H"])
    print(json.dumps({"bundles": A, "efx": True}))


if __name__ == "__main__":
    main()

