"""Exact check of a certificate made by guided.py (no floating point, no LP, no z3).
(1) each lemma is a list of constraints f<0 or f<=0 with positive rational multipliers whose combination is a constant c,
    c>0, or c=0 with a strict constraint used: these constraints cannot all hold;
(2) the propositional encoding of final.smt2 (value of shapeA fixed) plus the lemma clauses is unsatisfiable (three SAT solvers)."""
import sys, json, hashlib
from fractions import Fraction as Q
from pysat.solvers import Solver
from enc import load
path, sh, cert = sys.argv[1], sys.argv[2] == 'A', json.load(open(sys.argv[3])); assert cert['shapeA'] == sh
print('formula sha256', hashlib.sha256(open(path, 'rb').read()).hexdigest())
E, roots = load(path, sh); n0 = len(E.atom); new = []
for L in cert['lemmas']:
    s = {}; strict = False; cl = []
    for op, f, w in L:
        f = {k: int(c) for k, c in f}; w = Q(w); assert w > 0 and op in ('lt', 'le') and 'shapeA' not in f
        strict |= op == 'lt'; F = {k: Q(c) for k, c in f.items()}
        cl.append(-(E.lt(F, {}) if op == 'lt' else -E.lt({}, F)))
        for k, c in f.items(): s[k] = s.get(k, 0) + w * c
    c0 = s.pop('1', Q(0)); assert not any(s.values()) and (c0 > 0 or (c0 == 0 and strict)); new.append(cl)
base = E.out + [[r] for r in roots]
print('shapeA', sh, 'atoms in file', n0, 'with lemmas', len(E.atom), 'clauses', len(base), 'lemmas checked exactly', len(new), flush=True)
for nm in ('cadical153', 'glucose4', 'minisat22'):
    with Solver(name=nm, bootstrap_with=base) as S: r0 = S.solve()
    with Solver(name=nm, bootstrap_with=base + new) as S: r = S.solve()
    print(nm, 'without lemmas', 'SAT' if r0 else 'UNSAT', '| with lemmas', 'SAT' if r else 'UNSAT', flush=True)
