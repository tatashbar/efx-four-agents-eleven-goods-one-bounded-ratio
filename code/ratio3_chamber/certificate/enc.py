"""Full propositional encoding shared by guided.py (search) and check_cert.py (check). Exact integers only."""
from fractions import Fraction as Q
from math import gcd, lcm
def read(t):
    st = [[]]
    for x in t.replace('(', ' ( ').replace(')', ' ) ').split():
        if x == '(': st.append([])
        elif x == ')':
            y = st.pop()
            if len(y) == 2 and y[0] == '-' and isinstance(y[1], str): y = '-' + y[1]
            st[-1].append(y)
        else: st[-1].append(x)
    assert len(st) == 1; return st[0]
def lin(e):
    if isinstance(e, str): return {e: Q(1)} if e[0].isalpha() else {'1': Q(e)}
    if e[0] == '+':
        d = {}
        for x in e[1:]:
            for k, c in lin(x).items(): d[k] = d.get(k, 0) + c
        return d
    assert e[0] == '*' and len(e) == 3 and not e[1][0].isalpha(), e
    return {k: Q(e[1]) * c for k, c in lin(e[2]).items()}
class Enc:
    """One variable per strict atom 'form < 0' (primitive integer form); 'form <= 0' is the negation of '-form < 0'.
    and/or get a defining variable with both directions."""
    def __init__(s): s.n = 0; s.atom = {}; s.form = {}; s.gate = {}; s.defs = {}; s.out = []; s.true = s.new(); s.out.append([s.true])
    def new(s): s.n += 1; return s.n
    def lt(s, a, b):
        d = dict(a)
        for k, c in b.items(): d[k] = d.get(k, 0) - c
        d = {k: c for k, c in d.items() if c}
        if not d or set(d) == {'1'}: return s.true if d.get('1', 0) < 0 else -s.true
        m = lcm(*(c.denominator for c in d.values())); g = gcd(*(int(c * m) for c in d.values()))
        f = tuple(sorted((k, int(c * m) // g) for k, c in d.items()))
        if f not in s.atom: s.atom[f] = s.new(); s.form[s.atom[f]] = f
        return s.atom[f]
    def g_and(s, ls):
        ls = tuple(sorted(set(ls) - {s.true}))
        if -s.true in ls or any(-x in ls for x in ls): return -s.true
        if not ls: return s.true
        if len(ls) == 1: return ls[0]
        if ls not in s.gate:
            z = s.gate[ls] = s.new(); s.defs[z] = ls
            s.out += [[-z, x] for x in ls]; s.out.append([z] + [-x for x in ls])
        return s.gate[ls]
    def lit(s, e):
        if isinstance(e, str):
            if e in ('true', 'false'): return s.true if e == 'true' else -s.true
            assert e == 'shapeA'; return s.lt({'shapeA': Q(1)}, {'1': Q(0)})      # used only as a Boolean name
        h = e[0]
        if h == 'not': return -s.lit(e[1])
        if h == 'and': return s.g_and([s.lit(x) for x in e[1:]])
        if h == 'or': return -s.g_and([-s.lit(x) for x in e[1:]])
        a, b = lin(e[1]), lin(e[2])
        if h == '<': return s.lt(a, b)
        if h == '>': return s.lt(b, a)
        if h == '<=': return -s.lt(b, a)
        if h == '>=': return -s.lt(a, b)
        assert h == '='; return s.g_and([-s.lt(b, a), -s.lt(a, b)])
    def ineq(s, l):
        """constraint meant by literal l: (op, form) with form op 0"""
        f = s.form[abs(l)]
        return ('lt', f) if l > 0 else ('le', tuple((k, -c) for k, c in f))
def load(path, shape):
    E = Enc(); roots = []
    for c in read(open(path).read()):
        if c[0] == 'assert': roots.append(E.lit(c[1]))
        else: assert c[0] == 'declare-fun'
    a = E.lit('shapeA'); roots.append(a if shape else -a)
    return E, roots
