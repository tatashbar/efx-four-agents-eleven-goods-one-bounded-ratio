# Exact 3-agent two-designated preservation CEGAR, m=9, hard source2=4 retained2.
# Physical bits a,d,b,b',e,e',c,f,p. Old source1 pair, source2 quad, sink pair.
# Protected row2,3 (zero based1,2). Actual hard graph plus exact remaining direct inequalities.
# Replays the fixed list of literal failure clauses, not a new search.
# Uses the system Z3 C API. Python 3; no network access required.
import ctypes as c,itertools,re,time,json,math
from fractions import Fraction as F
m=9; n=1<<m; ALL=n-1; P=256; OLD=(3,60,192); PAIR=(1,2)
a,d,b,bp,e,ep,cc,ff,p=[1<<g for g in range(m)]; PP=a+p; BB=b+bp; EE=e+ep; TC=p+BB
assert (OLD[0]|OLD[1]|OLD[2]|P)==ALL
z=c.CDLL('libz3.so.4')
z.Z3_mk_config.restype=c.c_void_p
z.Z3_mk_context.argtypes=[c.c_void_p];z.Z3_mk_context.restype=c.c_void_p
z.Z3_eval_smtlib2_string.argtypes=[c.c_void_p,c.c_char_p];z.Z3_eval_smtlib2_string.restype=c.c_char_p
ctx=z.Z3_mk_context(z.Z3_mk_config())
def send(x):
 out=z.Z3_eval_smtlib2_string(ctx,x.encode()).decode()
 if 'error' in out.lower():raise RuntimeError(out)
 return out
def bits(M):return [g for g in range(m) if M>>g&1]
def X(i,g):return 'x%d_%d'%(i,g)
def sx(i,M):
 xs=[X(i,g) for g in bits(M)]
 return '0' if not xs else xs[0] if len(xs)==1 else '(+ '+' '.join(xs)+')'
def lt(i,A,B):return '(< '+sx(i,A)+' '+sx(i,B)+')'
def ge(i,A,B):return '(>= '+sx(i,A)+' '+sx(i,B)+')'
def cuts(M):return [M^(1<<g) for g in bits(M)]
def fail(M):
 out=[lt(i,M[i],OLD[i]) for i in PAIR]
 if (M[0]|M[1]|M[2])!=ALL:out.append('(and '+' '.join(ge(i,OLD[i],M[i]) for i in PAIR)+')')
 for i in range(3):
  for j in range(3):
   if i!=j:out.extend(lt(i,M[i],q) for q in cuts(M[j]))
 return '(assert (or '+' '.join(out)+'))'
def labels():
 for a in range(1,ALL):
  r=ALL^a;b=(r-1)&r
  while b:
   c=r^b
   if c:yield a,b,c
   b=(b-1)&r
LAB=list(labels());assert len(LAB)==3**m-3*2**m+3
# Exact all nonempty partial labeled allocations; order deterministic.
PART=[]
for a0 in range(1,ALL):
 r0=ALL^a0;b0=r0
 while b0:
  r1=r0^b0;c0=r1
  while c0:
   if (a0|b0|c0)!=ALL:PART.append((a0,b0,c0))
   c0=(c0-1)&r1
  b0=(b0-1)&r0
assert len(PART)==4**m-3*3**m+3*2**m-1-len(LAB)
base=['(set-logic QF_LRA)','(set-option :produce-models true)']
for i in range(3):
 for g in range(m):base+=['(declare-const '+X(i,g)+' Real)','(assert (> '+X(i,g)+' 0))']
 base+=['(assert (= '+sx(i,OLD[i])+' 1))']
 for j in range(3):
  if i!=j:
   base+=['(assert '+ge(i,OLD[i],q)+')' for q in cuts(OLD[j])]
   # CGM hard ordinary graph: exactly 0 -> 2.
   base+=['(assert '+(lt(i,OLD[i],OLD[j]) if (i,j)==(0,2) else ge(i,OLD[i],OLD[j]))+')']
# Actual old p unenvied, P and TC literal safety, hard champion minimum size and no-self.
for i in range(3):
 base+=['(assert '+ge(i,OLD[i],p)+')']
 base+=['(assert '+ge(i,OLD[i],q)+')' for q in cuts(PP)+cuts(TC)]
 base+=['(assert '+lt(i,0,OLD[i])+')']
 for q in range(1,n):
  if q&~(OLD[1]|p)==0 and q.bit_count()<3:base+=['(assert '+ge(i,OLD[i],q)+')']
for q in range(1,n):
 if q&~(OLD[1]|p)==0 and q.bit_count()<=3:base+=['(assert '+ge(1,OLD[1],q)+')']
 if q&~(OLD[0]|p)==0 and q.bit_count()<=2:base+=['(assert '+ge(0,OLD[0],q)+')']
 if q&~(OLD[2]|p)==0 and q.bit_count()<=2:base+=['(assert '+ge(2,OLD[2],q)+')']
base+=['(assert '+lt(1,OLD[1],PP)+')','(assert '+lt(2,OLD[2],TC)+')',
 '(assert '+ge(0,OLD[0],PP)+')','(assert '+ge(2,OLD[2],PP)+')']
# Exact remaining branch: c max row1 C atom, c>PP,Q; original CGM veto e+a>C;
# row2 veto f+b>PP; b3<c3 and b'3<c3; row1 H=a+d+e rejects c+b'.
for i,A,B in [(0,ff,cc),(0,PP,cc),(0,OLD[1],cc),(0,OLD[2],a+e),(1,PP,ff+b),(2,b,cc),(2,bp,cc),(0,a+d+e,cc+bp)]:
 base+=['(assert '+lt(i,A,B)+')']
# Hard pair high direct no-match: every pair of X1+E safe for row2, else strict Pareto [C,pair,TC].
for A in range(1,n):
 if A&~(OLD[0]|EE)==0 and A.bit_count()==2:base+=['(assert '+ge(1,OLD[1],A)+')']
# Both d+discarded singleton pairs must be safe for row3, else [C,PP,d+e] directly protects 2&3.
for q in [d+e,d+ep]:base+=['(assert '+ge(2,OLD[2],q)+')']

from pathlib import Path
here=Path(__file__).resolve().parent
certificate=json.loads((here/'source2_quad_certificate.json').read_text())
assert certificate['old']==list(OLD) and certificate['protected']==list(PAIR)
masks=[tuple(M) for M in certificate['masks']]
assert len(masks)==len(set(masks))==certificate['mask_count']
for M in masks:
 assert len(M)==3 and all(0<x<=ALL for x in M)
 assert not (M[0]&M[1] or M[0]&M[2] or M[1]&M[2])
 full=(M[0]|M[1]|M[2])==ALL
 assert (M in LAB if full else M in PART)
print('case source2_quad:',len(masks),'valid unique masks,',sum((a|b|c)==ALL for a,b,c in masks),'complete')
send('\n'.join(base))
stat=send('(check-sat)').strip(); print('necessary-condition base:',stat); assert stat=='sat'
for M in masks:send(fail(M))
stat=send('(check-sat)').strip(); print('base + simultaneous reallocation failures:',stat); assert stat=='unsat'

