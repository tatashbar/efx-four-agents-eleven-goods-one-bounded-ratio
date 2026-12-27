# Exact 3-agent two-designated preservation CEGAR, m=9, hard source1=3/source2=2/sink=3 retained2.
# Physical bits a,a',d,b,e,c1,c2,f,p. Old source1 triple, source2 pair, sink triple.
# Protected row2,3 (zero based1,2). Actual hard graph plus exact remaining direct inequalities.
# Replays the fixed list of literal failure clauses, not a new search.
# Uses the system Z3 C API. Python 3; no network access required.
import ctypes as c,itertools,re,time,json,math
from fractions import Fraction as F
m=9; n=1<<m; ALL=n-1; P=256; OLD=(7,24,224); PAIR=(1,2)
a,ap,d,b,e,c1,c2,ff,p=[1<<g for g in range(m)]; PP=a+ap+p; TC=p+b; CC=c1+c2+ff; cr=c1+c2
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
# Actual old p unenvied, actual champ2 PP size3, champ3 TC size2.
for i in range(3):
 base+=['(assert '+ge(i,OLD[i],p)+')']
 base+=['(assert '+ge(i,OLD[i],q)+')' for q in cuts(PP)+cuts(TC)]
 for q in range(1,n):
  if q&~(OLD[0]|p)==0 and q.bit_count()<3:base+=['(assert '+ge(i,OLD[i],q)+')']
for q in range(1,n):
 if q&~(OLD[0]|p)==0 and q.bit_count()<=3:base+=['(assert '+ge(0,OLD[0],q)+')']
 if q&~(OLD[1]|p)==0 and q.bit_count()<=2:base+=['(assert '+ge(1,OLD[1],q)+')']
 if q&~(OLD[2]|p)==0 and q.bit_count()<=2:base+=['(assert '+ge(2,OLD[2],q)+')']
 # No sink champion2 of cardinality2 (direct strict gain with old source1 unchanged).
 if q&~(OLD[2]|p)==0 and q.bit_count()==2:base+=['(assert '+ge(1,OLD[1],q)+')']
base+=['(assert '+lt(1,OLD[1],PP)+')','(assert '+lt(2,OLD[2],TC)+')',
 '(assert '+ge(0,OLD[0],PP)+')','(assert '+ge(2,OLD[2],PP)+')']
# Sink champ1 size2, physical c1 chosen row1-max C atom. Generic c1>c2>f.
for i,A,B in [(0,c2,c1),(0,ff,c2),(0,OLD[0],p+c1),(0,PP,cr),(0,OLD[1],cr),(2,b,cr),(0,OLD[2],a+e)]:
 base+=['(assert '+lt(i,A,B)+')']
# Desired pair inside old source1 + discarded e would give [C,pair,TC] strict Pareto.
for A in range(1,n):
 if A&~(OLD[0]|e)==0 and A.bit_count()==2:base+=['(assert '+ge(1,OLD[1],A)+')']
# d+e high in row3 gives [C,PP,d+e] strict protected gains.
base+=['(assert '+ge(2,OLD[2],d+e)+')']
# Replacing sink atom by p directly high if removed f_i<p3 and f_i>=p1 (no champ2).
for q in [c1,c2,ff]:
 base+=['(assert (or '+ge(2,q,p)+' '+lt(0,q,p)+'))']
# Optional deletion criterion via m8 prior theorem: remove any x while active1 still literal EFX,
# PP'=(X1-x)+p desired by row2 and nonenvied row3, would force protected gain/path.
for x in [a,ap,d]:
 A0=OLD[0]^x;P0=A0+p
 defects=[lt(0,A0,c) for j in [1,2] for c in cuts(OLD[j])]
 defects += [ge(1,OLD[1],P0),lt(2,OLD[2],P0)]
 base+=['(assert (or '+' '.join(defects)+'))']

from pathlib import Path
here=Path(__file__).resolve().parent
certificate=json.loads((here/'sink_323_certificate.json').read_text())
assert certificate['old']==list(OLD) and certificate['protected']==list(PAIR)
masks=[tuple(M) for M in certificate['masks']]
assert len(masks)==len(set(masks))==certificate['mask_count']
for M in masks:
 assert len(M)==3 and all(0<x<=ALL for x in M)
 assert not (M[0]&M[1] or M[0]&M[2] or M[1]&M[2])
 full=(M[0]|M[1]|M[2])==ALL
 assert (M in LAB if full else M in PART)
print('case sink_323:',len(masks),'valid unique masks,',sum((a|b|c)==ALL for a,b,c in masks),'complete')
send('\n'.join(base))
stat=send('(check-sat)').strip(); print('necessary-condition base:',stat); assert stat=='sat'
for M in masks:send(fail(M))
stat=send('(check-sat)').strip(); print('base + simultaneous reallocation failures:',stat); assert stat=='unsat'

