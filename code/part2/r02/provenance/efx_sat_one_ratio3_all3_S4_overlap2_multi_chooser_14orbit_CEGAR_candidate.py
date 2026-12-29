# Multi-chooser all-three-cap4, common x, pair overlap2. Frozen CANDIDATE, no native before audit + parent go.
# Actual arbitrary rows 0,1,3; n=2. x physical0, A={1,2,3,4}, B={1,2,5,6}.
# Every chosen local rank block is exact reuse of previously independently audited S4/T1 source.
# Third cap C canonical 14 incidence orbits under permutations of shared, privateA,privateB,external classes.
import ctypes as C,itertools,time,json,hashlib,random,math
from fractions import Fraction
START=time.monotonic();DEADLINE=START+55
n,m=4,11;F=(1<<m)-1;G=15;R=F^G;perms=list(itertools.permutations(range(4)))
pre=""
def mask(G):return sum(1<<g for g in G)
def bits(B):return [g for g in range(m) if B>>g&1]
def v(i,g):return f'{pre}v{i}_{g}'
def theta(i):return f'{pre}th{i}'
def low(i):return f'{pre}min{i}'
def A(a):return '(assert '+a+')'
def Or(a):return '(or '+' '.join(a)+')'
def And(a):return '(and '+' '.join(a)+')'
def add(a):
 a=list(a);return '0' if not a else a[0] if len(a)==1 else '(+ '+' '.join(a)+')'
def val(i,B):return add(v(i,g) for g in bits(B))
def cap(i):return val(i,G)
def ge(i,B,Q):return f'(>= {val(i,B)} {val(i,Q)})'
def gt(i,B,Q):return f'(> {val(i,B)} {val(i,Q)})'
def lt(i,B,Q):return f'(< {val(i,B)} {val(i,Q)})'
def le(i,B,Q):return f'(<= {val(i,B)} {val(i,Q)})'
def cuts(i,B,Q):return [ge(i,B,Q^(1<<g)) for g in bits(Q)]
def failcuts(i,B,Q):return [lt(i,B,Q^(1<<g)) for g in bits(Q)]

D=[];I=[]
def decl(v,typ='Real'):D.append(f'(declare-fun {v} () {typ})')
def imp(p,q):return f'(=> {p} {q})'
def onehot(xs):
 xs=list(xs)
 return [Or(xs)]+[Or([f'(not {a})',f'(not {b})']) for a,b in itertools.combinations(xs,2)]
def pv(i,g):return f'phys_v{i}_{g}'
def pval(i,B):return add(pv(i,g) for g in bits(B))
def pge(i,B,Q):return f'(>= {pval(i,B)} {pval(i,Q)})'
def pgt(i,B,Q):return f'(> {pval(i,B)} {pval(i,Q)})'
def plt(i,B,Q):return f'(< {pval(i,B)} {pval(i,Q)})'
def pcuts(i,B,Q):return [pge(i,B,Q^(1<<g)) for g in bits(Q)]
def pfail(i,B,Q):return [plt(i,B,Q^(1<<g)) for g in bits(Q)]
AR=(0,1,3);x=1
CAPA=mask([1,2,3,4]);CAPB=mask([1,2,5,6]);CAPC=[];ORB=[]
for s in range(3):
 for a in range(3-s):
  for b in range(3-s):
   l=4-s-a-b
   if not 0<=l<=4:continue
   ORB.append((s,a,b,l))
   CAPC.append(mask(list(range(1,1+s))+list(range(3,3+a))+list(range(5,5+b))+list(range(7,7+l))))
assert len(CAPC)==14 and len(set(CAPC))==14
SEL=[f'Csel_{j}' for j in range(14)]
for z in SEL:decl(z,'Bool')
I+=list(map(A,onehot(SEL)))
def supportoptions(c):
 return [('true',CAPA if c==0 else CAPB)] if c!=3 else list(zip(SEL,CAPC))
def shape_name(c):return f'c{c}_shapeA'
def orient(c):return f'c{c}_orient'
slots=(4,5,6,8,9,10)
def mp(c,q,g):return f'c{c}_map{q}_{g}'
def physical_role(c,r,g):
 if r==0:return pv(c,g)
 if r==2:return pv(2,g)
 e,t=[i for i in AR if i!=c]
 return f'(ite {orient(c)} {pv(e if r==1 else t,g)} {pv(t if r==1 else e,g)})'
for i in range(4):
 for g in range(m):decl(pv(i,g));I.append(A(f'(> {pv(i,g)} 0)'))
 I.append(A(f'(= {pval(i,F)} 1)'))
 if i in AR:
  for g in range(1,m):I.append(A(pgt(i,x,1<<g)))

def localblock(c):
 global pre,shapevar,OLD,I,D
 pre=f'c{c}_';shapevar=shape_name(c)
 SH=[({8},{9,10},{8,9}),({8,9},{10},{8,10})]
 OLD=[]
 
 for i in range(4):
  for g in range(m):D.append(f'(declare-fun {v(i,g)} () Real)')
  D.extend([f'(declare-fun {theta(i)} () Real)',f'(declare-fun {low(i)} () Real)'])
  I.append(A(f'(= {val(i,F)} 1)'))
  I.append(A(f'(> {low(i)} 0)'))
  for g in range(m):
   I.append(A(f'(>= {v(i,g)} {low(i)})'))
   if i==2:I.append(A(f'(<= {v(i,g)} (* 3 {low(i)}))'))
  I.append(A(Or(f'(= {low(i)} {v(i,g)})' for g in range(m))))
  I += [A(f'(>= {theta(i)} {val(i,G^(1<<g))})') for g in bits(G)]
  I.append(A(Or(f'(= {theta(i)} {val(i,G^(1<<g))})' for g in bits(G))))
  # e,t theta>R/2>=3min; n theta=sum3 S>3min generic and ratio<=3.
  for g in range(m):
   if i in (0,1,3) and g!=7:I.append(A(f'(> {v(i,7)} {v(i,g)})'))
  if i in (1,2,3):I.append(A(f'(> {theta(i)} (* 3 {low(i)}))'))
  if i in (1,3):I.append(A(f'(> {v(i,7)} {theta(i)})'))
  if i==2:
   for g in bits(R):I.append(A(f'(> {theta(i)} {v(i,g)})'))
 D.append(f'(declare-fun {shapevar} () Bool)')
 # Truebad actual chooser cap strictly above proportional total (audited size-free Li argument).
 I.append(A(f'(> (* 4 {cap(0)}) 1)'))
 for q,(U0,H0,W0) in enumerate(SH):
  U,H,W=map(mask,(U0,H0,W0));L,V,T,p=mask([5]),mask([6]),mask([7]),mask([4])
  E=U|L;N=V|H;K=U|p;F0=V|p;RR=E|N|p
  old=[G,E,N,T];OLD.append(old);C0=[]
  # Literal all-four partial EFX, residual sole ordinary e->t, p unenvied.
  for i in range(4):
   for j in range(4):
    if i!=j:C0+=cuts(i,old[i],old[j])
  for i in (1,2,3):
   C0 += [gt(i,old[i],p),f'(> {val(i,old[i])} {theta(i)})']
   for j in (1,2,3):
    if i==j:continue
    C0 += [lt(i,old[i],old[j]) if (i,j)==(1,3) else gt(i,old[i],old[j])]
  # c actual favorite cap: E,N,T,K,p and all literal deletions of T+p are offers distinct from S.
  for B in (E,N,T,K,p)+tuple((T^(1<<g))|p for g in bits(T)):C0.append(f'(< {val(0,B)} {cap(0)})')
  # Eq12 endpoints theta > K,N,R/2,rhoT=0.
  for i in (1,3):
   C0 += [f'(> {theta(i)} {val(i,K)})',f'(> {theta(i)} {val(i,N)})',f'(> (* 2 {theta(i)}) {val(i,RR)})']
   C0 += [f'(> {theta(i)} {val(i,T^(1<<g))})' for g in bits(T)]
  # §7.1 ranks, minimal W; e E>N+p by Eq12 and E>theta.
  C0 += [gt(1,H,L),gt(1,L,p),gt(2,H,p),gt(2,p,L),gt(3,p,H),gt(3,p,L),
         gt(1,U,V),gt(2,U,V),gt(3,V,U),lt(3,V|L,T),gt(1,E,N|p)]
  C0 += [gt(1,U,T^(1<<g)) for g in bits(T)]
  C0 += [gt(3,V,T^(1<<g)) for g in bits(T)]
  C0 += [gt(3,1<<g,p) for g in bits(T)]
  C0 += [gt(1,W,T),lt(2,W,N),lt(3,W,T)]
  C0 += [lt(1,W^(1<<g),T) for g in bits(W)]
  # Lemma4 K/F oldsafe, strict actual champions, Eq4/5.
  for i in (1,2,3):C0+=cuts(i,old[i],K)+cuts(i,old[i],F0)
  C0 += [gt(2,K,N),gt(3,F0,T),lt(1,K,E),lt(3,K,T),lt(1,F0,E),lt(2,F0,N),gt(3,K,E)]
  C0 += [gt(3,N,T^(1<<g)) for g in bits(T)]
  C0 += [gt(1,K,T^(1<<g)) for g in bits(T)]
  for i in (1,2,3):
   for g in bits(T):C0.append(lt(i,(T^(1<<g))|p,old[i]))
  # Canonical e-max mixed pair, native table for both remaining atoms l and z.
  z=(U|H)^W;J=T|L;Jz=T|z
  u=W&U;b=W&H
  C0 += [gt(1,b,z) if q==0 else gt(1,u,z)]
  for B in (W,F0,J,Jz):C0.append(f'(< {val(2,B)} {theta(2)})');C0.append(f'(< {val(0,B)} {cap(0)})')
  for other,A0 in ((z,J),(L,Jz)):
   for B in (W|other,F0|other,A0|other):
    for g,h in itertools.combinations(bits(B),2):C0.append(f'(< {val(2,mask([g,h]))} {theta(2)})')
  C0 += [gt(2,W|z,N),gt(2,F0|z,N),gt(1,W,J)]
  # e native-pair or t native-pair remains high, partner favorite of other endpoint.
  # If favorite partner chosen and n leftover meets theta, direct complete residual EFX:
  # endpoint with native pair sees total remaining R below x, partner endpoint x+fav sees all rival pair cuts.
  for arm,chooser in ((W,3),(F0,1)):
   R0=RR^arm
   for g in bits(R0):
    other=R0^(1<<g)
    C0.append(Or([gt(chooser,1<<h,1<<g) for h in bits(R0) if h!=g]+[f'(< {val(2,other)} {theta(2)})']))
  # t J versus n F+z direct witness blocked in truebad (e W sees F+z, n high).
  C0.append(Or([gt(3,V|p,J),gt(3,V|z,J),gt(3,p|z,J)]))
  # Self/atomic PI ranks independent of arbitrary endpoints' ratio.
  C0 += [lt(1,b|L,E),lt(2,b|L,N),lt(2,b|p,N),gt(3,p,b|L),lt(3,V|b|L,T)]
  if q==0:
   C0 += [lt(2,z|L,N),gt(3,p,z|L),lt(3,V|z|L,T)]
  # First P/Q cut of R; e/t full each<theta; c both<max(theta_c,rho_cT) by direct symmetric score.
  choices=[];lo=RR&-RR
  for a0 in range(1,F+1):
   if a0&~RR or not a0&lo or a0==RR:continue
   b0=RR^a0;z0=[ge(2,a0,N),ge(2,b0,N)]+cuts(2,a0,b0)+cuts(2,b0,a0)
   for i in (1,3):z0 += [f'(< {val(i,a0)} {theta(i)})',f'(< {val(i,b0)} {theta(i)})']
   z0 += [f'(< {val(0,a0)} {theta(0)})',f'(< {val(0,b0)} {theta(0)})']
   choices.append(And(z0))
  C0.append(Or(choices))
  I.append(A(Or([f'(not {shapevar})' if q==0 else shapevar,And(C0)])))
 
 # All variables in virtual block normalized and exact physical mapping.
 decl(orient(c),'Bool')
 for q in slots:
  for g in range(1,m):decl(mp(c,q,g),'Bool')
  I+=list(map(A,onehot(mp(c,q,g) for g in range(1,m))))
 for g in range(1,m):
  for q,r in itertools.combinations(slots,2):I.append(A(Or([f'(not {mp(c,q,g)})',f'(not {mp(c,r,g)})'])))
 for sel,S0 in supportoptions(c):
  for g in bits(S0):
   for q in slots:I.append(A(imp(sel,f'(not {mp(c,q,g)})')))
  for q,g in enumerate(bits(S0)):
   for i in range(4):I.append(A(imp(sel,f'(= {v(i,q)} {physical_role(c,i,g)})')))
  # Actual own cap4 all triple cuts >x; inherited other-row cap proper cuts<x.
  for g in bits(S0):
   I.append(A(imp(sel,pgt(c,S0^(1<<g),x))))
   for i in AR:
    if i!=c:I.append(A(imp(sel,plt(i,S0^(1<<g),x))))
 for i in range(4):I.append(A(f'(= {v(i,7)} {physical_role(c,i,0)})'))
 for q in slots:
  for g in range(1,m):
   for i in range(4):I.append(A(imp(mp(c,q,g),f'(= {v(i,q)} {physical_role(c,i,g)})')))
for c in AR:localblock(c)
pre=""
# Localblock uses global I,D lists; assignments I+= inside require global declaration.
# Physical mask partitions and exact blockers.
def parts(B,k):
 if k==1:
  yield (B,);return
 lo=B&-B; rest=B^lo;s=rest
 while True:
  a=lo|s;r=B^a
  if r.bit_count()>=k-1:
   for tail in parts(r,k-1):yield (a,)+tail
  if s==0:break
  s=(s-1)&rest

P=list(parts(F,4));assert len(P)==145750
RP={S0:list(parts(F^S0,3)) for S0 in [CAPA,CAPB]+CAPC}
assert all(len(Q)==301 for Q in RP.values())
def efxcl(B):
 assert len(B)==4 and all(B) and all(not(a&b) for a,b in itertools.combinations(B,2)) and sum(B)==F
 return A(Or(s for i in range(4) for j in range(4) if i!=j for s in pfail(i,B[i],B[j])))
def witcl(c,S0,B):
 rows=[i for i in range(4) if i!=c]
 assert all(B) and sum(B)==F^S0 and all(not(a&b) for a,b in itertools.combinations(B,2))
 g=[f'(not {sel})' for sel,Z in supportoptions(c) if Z==S0 and sel!='true']
 Q=g+[s for r,i in enumerate(rows) for s in pfail(i,B[r],S0)]
 Q += [s for r,i in enumerate(rows) for t,j in enumerate(rows) if i!=j for s in pfail(i,B[r],B[t])]
 return A(Or(Q))
def offercl(c,S0,Q,B):
 rows=[i for i in range(4) if i!=c]
 assert all(B) and all(not(a&b) for a,b in itertools.combinations(B,2)) and not (sum(B)&Q)
 g=[f'(not {sel})' for sel,Z in supportoptions(c) if Z==S0 and sel!='true']
 a=g+[pge(c,S0,Q)]+[s for r,i in enumerate(rows) for s in pfail(i,B[r],Q)]
 a += [s for r,i in enumerate(rows) for t,j in enumerate(rows) if i!=j for s in pfail(i,B[r],B[t])]
 return A(Or(a))
def picl(c,shape,B):
 global pre
 pre=f'c{c}_'
 old=OLD[shape]
 assert all(B) and not(sum(B)&G) and all(not(a&b) for a,b in itertools.combinations(B,2))
 Q=[f'(not {shape_name(c)})' if shape==0 else shape_name(c)]+[lt(i,B[i-1],old[i]) for i in (1,2,3)]
 Q.append(And(le(i,B[i-1],old[i]) for i in (1,2,3)))
 Q += [s for i in (1,2,3) for j in (1,2,3) if i!=j for s in failcuts(i,B[i-1],B[j-1])]
 return A(Or(Q))
def maxcl(c,shape,B):
 global pre
 pre=f'c{c}_'
 old=OLD[shape]
 assert all(B) and not(sum(B)&G) and all(not(a&b) for a,b in itertools.combinations(B,2))
 Q=[f'(not {shape_name(c)})' if shape==0 else shape_name(c)]+[f'(< {val(i,B[i-1])} {theta(i)})' for i in (1,2,3)]
 Q.append(f'(<= (+ {val(1,B[0])} {val(3,B[2])}) (+ {val(1,old[1])} {val(3,old[3])}))')
 Q += [f for i in (1,2,3) for j in (1,2,3) if i!=j for f in failcuts(i,B[i-1],B[j-1])]
 return A(Or(Q))
rng=random.Random(3140211);LEARN=set();orig=[]
def seed(cl,tag):
 if cl not in LEARN:LEARN.add(cl);orig.append(tag)
for c in AR:
 for sel,S0 in supportoptions(c):
  # Deterministic complete-witness samples per support, all labels.
  for B0 in rng.sample(RP[S0],8):
   for B in itertools.permutations(B0):seed(witcl(c,S0,B),["witness",c,S0,B])
byshape={}
for j,B in enumerate(P):byshape.setdefault(tuple(sorted(a.bit_count() for a in B)),[]).append(j)
for J in byshape.values():
 for j in rng.sample(J,1):
  for p in perms:
   B=tuple(P[j][i] for i in p);seed(efxcl(B),["full",B])
I+=sorted(LEARN)
decls='\n'.join(D)+'\n';base=decls+'\n'.join(I)+'\n'
print('BASE',json.dumps({'sha':hashlib.sha256(base.encode()).hexdigest(),'bytes':len(base),'assertions':len(I),'initial':orig,'orbits':ORB,'caps':CAPC,'physical_count':len(P)}),flush=True)
# Source-only audit may invoke --base-only; never touches solver.
import sys
if '--base-only' in sys.argv:sys.exit(0)
L=C.CDLL('libz3.so.4')
Ptr=C.c_void_p;UInt=C.c_uint;Str=C.c_char_p;Int=C.c_int
def bind(name,res,args):
 f=getattr(L,name);f.restype=res;f.argtypes=args;return f
cfg=bind('Z3_mk_config',Ptr,[])()
ctx=bind('Z3_mk_context',Ptr,[Ptr])(cfg)
bind('Z3_del_config',None,[Ptr])(cfg)
solver=bind('Z3_mk_solver',Ptr,[Ptr])(ctx)
bind('Z3_solver_inc_ref',None,[Ptr,Ptr])(ctx,solver)
parse=bind('Z3_parse_smtlib2_string',Ptr,[Ptr,Str,UInt,C.POINTER(Ptr),C.POINTER(Ptr),UInt,C.POINTER(Ptr),C.POINTER(Ptr)])
assertast=bind('Z3_solver_assert',None,[Ptr,Ptr,Ptr])
vecinc=bind('Z3_ast_vector_inc_ref',None,[Ptr,Ptr]);vecdec=bind('Z3_ast_vector_dec_ref',None,[Ptr,Ptr]);vecsize=bind('Z3_ast_vector_size',UInt,[Ptr,Ptr]);vecget=bind('Z3_ast_vector_get',Ptr,[Ptr,Ptr,UInt])
toapp=bind('Z3_to_app',Ptr,[Ptr,Ptr]);getdecl=bind('Z3_get_app_decl',Ptr,[Ptr,Ptr])
check=bind('Z3_solver_check',Int,[Ptr,Ptr])
getmodel=bind('Z3_solver_get_model',Ptr,[Ptr,Ptr])
modelinc=bind('Z3_model_inc_ref',None,[Ptr,Ptr])
modeldec=bind('Z3_model_dec_ref',None,[Ptr,Ptr])
mkparams=bind('Z3_mk_params',Ptr,[Ptr]);paramsinc=bind('Z3_params_inc_ref',None,[Ptr,Ptr]);paramsdec=bind('Z3_params_dec_ref',None,[Ptr,Ptr])
sym=bind('Z3_mk_string_symbol',Ptr,[Ptr,Str]);mkreal=bind('Z3_mk_real_sort',Ptr,[Ptr]);mkbool=bind('Z3_mk_bool_sort',Ptr,[Ptr]);mkconst=bind('Z3_mk_const',Ptr,[Ptr,Ptr,Ptr])
paramsset=bind('Z3_params_set_uint',None,[Ptr,Ptr,Ptr,UInt]);solset=bind('Z3_solver_set_params',None,[Ptr,Ptr,Ptr])
evalm=bind('Z3_model_eval',C.c_bool,[Ptr,Ptr,Ptr,C.c_bool,C.POINTER(Ptr)])
numstr=bind('Z3_get_numeral_string',Str,[Ptr,Ptr]);boolval=bind('Z3_get_bool_value',Int,[Ptr,Ptr])
reason=bind('Z3_solver_get_reason_unknown',Str,[Ptr,Ptr])
realsort=mkreal(ctx);boolsort=mkbool(ctx)
decl_names=[];decl_objects=[];ast_cache={}
for s0 in D:
 name=s0.split()[1];sort=realsort if s0.endswith('Real)') else boolsort
 s=sym(ctx,name.encode());a=mkconst(ctx,s,sort);ast_cache[name]=a;decl_names.append(s);decl_objects.append(getdecl(ctx,toapp(ctx,a)))
NDECL=len(decl_names);SYMARR=(Ptr*NDECL)(*decl_names);DECARR=(Ptr*NDECL)(*decl_objects)
def ast(name,sort):return ast_cache[name]
def add_assertions(assertions):
 vec=parse(ctx,('\n'.join(assertions)+'\n').encode(),0,None,None,NDECL,SYMARR,DECARR);vecinc(ctx,vec)
 assert vecsize(ctx,vec)==len(assertions)
 for q in range(len(assertions)):assertast(ctx,solver,vecget(ctx,vec,q))
 vecdec(ctx,vec)

RV=[[ast(pv(i,g),realsort) for g in range(m)] for i in range(n)]
def me(model,a):
 out=Ptr();assert evalm(ctx,model,a,True,C.byref(out));return out
def rat(model,a):return Fraction(numstr(ctx,me(model,a)).decode())
def bo(model,a):return boolval(ctx,me(model,a))==1
add_assertions(I)
def sums(V):
 S=[];T=[]
 for row in V:
  z=[0]*(F+1);mi=[0]*(F+1)
  for a in range(1,F+1):
   l=a&-a;g=l.bit_length()-1;b=a^l;z[a]=z[b]+row[g];mi[a]=min(row[g],mi[b]) if b else row[g]
  S.append(z);T.append([z[a]-mi[a] for a in range(F+1)])
 return S,T

def read_model(model):
 R0=[[rat(model,a) for a in row] for row in RV]
 V=[]
 for i in range(4):
  den=math.lcm(*(a.denominator for a in R0[i]));V.append([int(a*den) for a in R0[i]])
 assert all(a>0 for row in V for a in row)
 assert max(V[2])<=3*min(V[2])
 assert all(V[i][0]>V[i][g] for i in AR for g in range(1,m))
 z=[k for k,s in enumerate(SEL) if bo(model,ast(s,boolsort))];assert len(z)==1
 caps={0:CAPA,1:CAPB,3:CAPC[z[0]]};loc={}
 for c in AR:
  E,T0=[i for i in AR if i!=c]
  if not bo(model,ast(orient(c),boolsort)):E,T0=T0,E
  rowmap=[c,E,2,T0];gmap=bits(caps[c])+[None]*7;gmap[7]=0
  for q in slots:
   y=[g for g in range(1,m) if bo(model,ast(mp(c,q,g),boolsort))];assert len(y)==1;gmap[q]=y[0]
  assert sorted(gmap)==list(range(11))
  W=[[V[rowmap[i]][gmap[g]] for g in range(m)] for i in range(4)];U,Z=sums(W)
  shape=0 if bo(model,ast(shape_name(c),boolsort)) else 1
  assert all(U[i][OLD[shape][i]]>=Z[i][OLD[shape][j]] for i in range(4) for j in range(4) if i!=j)
  loc[c]=(shape,U,Z,rowmap,gmap)
 S,T=sums(V)
 return V,caps,loc,S,T
def census(S,T):
 out=[]
 try:
  import numpy as np
  if max(z[F] for z in S)<2**62:
   if not hasattr(census,'Q'):census.Q=np.array(P,dtype=np.int32)
   Q=census.Q
   elig=[np.array(S[i],dtype=np.int64)[Q]>=np.array(T[i],dtype=np.int64)[Q].max(axis=1)[:,None] for i in range(4)]
   flags=np.zeros(len(P),dtype=np.uint32)
   for q,p in enumerate(perms):
    yes=elig[0][:,p[0]]&elig[1][:,p[1]]&elig[2][:,p[2]]&elig[3][:,p[3]]
    flags|=yes.astype(np.uint32)<<q
   return [(int(j),int(flags[j])) for j in np.flatnonzero(flags)]
 except ImportError:pass
 for j,Q in enumerate(P):
  elig=[]
  for i in range(4):
   t=max(T[i][b] for b in Q);elig.append([S[i][b]>=t for b in Q])
  z=0
  for q,p in enumerate(perms):
   if all(elig[i][p[i]] for i in range(4)):z|=1<<q
  if z:out.append((j,z))
 return out


def residual_labels(c,Q,S,T):
 rows=[i for i in range(4) if i!=c]
 for B0 in RP[Q] if Q in RP else parts(F^Q,3):
  for B in itertools.permutations(B0):
   if all(S[i][B[r]]>=max(T[i][Q],max(T[i][b] for b in B)) for r,i in enumerate(rows)):
    yield B
def all_partials():
 for a in range(1,F+1):
  if a&~R:continue
  rest=R^a;b=rest
  while b:
   c=rest^b
   while c:
    yield (a,b,c);c=(c-1)&(rest^b)
   b=(b-1)&rest
PART=list(all_partials())
def mine_local(c,shape,S,T,k=80):
 old=OLD[shape];floor=[T[i][G] for i in (1,2,3)]
 own=[S[i][old[i]] for i in (1,2,3)]
 goal=own[0]*S[3][F]+own[2]*S[1][F]
 out=[]
 for B in PART:
  u=[S[i][B[i-1]] for i in (1,2,3)]
  pi=all(a>=b for a,b in zip(u,own)) and u!=own
  mx=all(a>=b for a,b in zip(u,floor)) and u[0]*S[3][F]+u[2]*S[1][F]>goal
  if (pi or mx) and all(S[i][B[i-1]]>=max(T[i][q] for q in B) for i in (1,2,3)):
   if pi:
    cl=picl(c,shape,B)
    if cl not in LEARN:out.append((cl,['pi',c,shape,B]))
   if mx:
    cl=maxcl(c,shape,B)
    if cl not in LEARN:out.append((cl,['max',c,shape,B]))
  if len(out)>=k or time.monotonic()>DEADLINE-2:break
 return out
def choose_shape(L,P0,k):
 buckets={}
 for j,b in L:buckets.setdefault(tuple(sorted(a.bit_count() for a in P0[j])),[]).append((j,b))
 for B in buckets.values():rng.shuffle(B)
 out=[]
 while len(out)<k and any(buckets.values()):
  for z in buckets.values():
   if z and len(out)<k:out.append(z.pop())
 return out

rounds=0
while time.monotonic()<DEADLINE-3:
 pa=mkparams(ctx);paramsinc(ctx,pa);paramsset(ctx,pa,sym(ctx,b'timeout'),max(50,int((DEADLINE-time.monotonic()-2)*1000)));solset(ctx,solver,pa);paramsdec(ctx,pa)
 res=check(ctx,solver);rounds+=1
 if res!=1:
  print('DONE',json.dumps({'result':res,'reason':reason(ctx,solver).decode() if res==0 else '', 'rounds':rounds,'seconds':time.monotonic()-START,'learned':len(LEARN)}),flush=True);break
 model=getmodel(ctx,solver);modelinc(ctx,model);V,caps,loc,S,T=read_model(model);modeldec(ctx,model)
 E=census(S,T)
 W={c:list(residual_labels(c,Q,S,T)) for c,Q in caps.items()}
 print('MODEL',json.dumps({'round':rounds,'V':V,'caps':caps,'local':{c:[t[0],t[3],t[4]] for c,t in loc.items()},'efx_phys':len(E),'efx_labels':sum(z.bit_count() for _,z in E),'witness_labels':{c:len(z) for c,z in W.items()},'seconds':time.monotonic()-START}),flush=True)
 if not E:print('ZERO_EFX_CANDIDATE',flush=True);break
 new=[];origin=[]
 def put(cl,tag):
  if cl not in LEARN:LEARN.add(cl);new.append(cl);origin.append(tag)
 for c,L in W.items():
  rng.shuffle(L)
  for B in L[:48]:put(witcl(c,caps[c],B),['witness',c,caps[c],B])
 for j,B in choose_shape(E,P,12):
  for q,p in enumerate(perms):
   if B>>q&1:
    L=tuple(P[j][p[i]] for i in range(4));put(efxcl(L),['full',L])
    for c in AR:
     if S[c][L[c]]>S[c][caps[c]]:
      Q=L[c];BB=tuple(L[i] for i in range(4) if i!=c)
      put(offercl(c,caps[c],Q,BB),['offer',c,caps[c],Q,BB])
 for c in AR:
  shape,SS,TT,_,_=loc[c]
  for cl,tag in mine_local(c,shape,SS,TT):put(cl,tag)
 # All additional offer blockers are literal complete witnesses of Q, not conjectural cap maximality.
 for c in AR:
  S0=caps[c];cand=[Q for Q in range(1,F+1) if 2<=Q.bit_count()<=4 and S[c][Q]>S[c][S0]]
  cand.sort(key=lambda Q:S[c][Q],reverse=True)
  for Q in cand[:12]:
   if time.monotonic()>DEADLINE-2:break
   B=next(residual_labels(c,Q,S,T),None)
   if B:put(offercl(c,S0,Q,B),['offer',c,S0,Q,B])
 print('LEARN',json.dumps({'round':rounds,'n':len(new),'sha':hashlib.sha256(('\n'.join(new)+'\n').encode()).hexdigest(),'origins':origin},separators=(',',':')),flush=True)
 if not new:print('NO_NEW',flush=True);break
 add_assertions(new)
else:print('TIMEBOX',flush=True)
print('END',flush=True)
