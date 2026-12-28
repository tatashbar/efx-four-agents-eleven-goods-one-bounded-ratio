# ONE bounded ratio<=3 row n, other three arbitrary, 4x11 fixed-endpoint-sum selected S3/T2 witness.
# 0/1/2=S,3=p spare,4=L,5=V,6/7=T,8/9/10=U∪H. Rows0=c,1=e,2=n,3=t.
# shapeA U={8},H={9,10},W={8,9}; shapeB U={8,9},H={10},W={8,10}.
# Audited one-ratio3: n is sole fixed bystander for all ordinary extrema of any arbitrary chooser S3 (T1 or T2); choose max actual e+t sum across all floor witnesses, then Pareto refine. This source selects T2 only.
# Actual caps of other rows omitted (safe relaxation); no common caps/top assumption.
import ctypes as C,itertools,time,json,hashlib,random,math
from fractions import Fraction
START=time.monotonic();DEADLINE=START+55
n,m=4,11;F=(1<<m)-1;G=7;R=F^G;perms=list(itertools.permutations(range(4)))
def mask(G):return sum(1<<g for g in G)
def bits(B):return [g for g in range(m) if B>>g&1]
def v(i,g):return f'v{i}_{g}'
def theta(i):return f'th{i}'
def low(i):return f'min{i}'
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
SH=[({8},{9,10},{8,9}),({8,9},{10},{8,10})]
OLD=[]
D=[];I=[]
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
 # Selected T2 gives theta>3min endpoints from R6; n by max endpoint table J3 low.
 # Offering theta>each outside singleton via protected-two compound rank. No chooser theta>3min assertion.
 if i in (1,2,3):
  I.append(A(f'(> {theta(i)} (* 3 {low(i)}))'))
  for g in bits(R):I.append(A(f'(> {theta(i)} {v(i,g)})'))
D.append('(declare-fun shapeA () Bool)')
# Truebad actual chooser cap strictly above proportional total (audited size-free Li argument).
I.append(A(f'(> (* 4 {cap(0)}) 1)'))
for q,(U0,H0,W0) in enumerate(SH):
 U,H,W=map(mask,(U0,H0,W0));L,V,T,p=mask([4]),mask([5]),mask([6,7]),mask([3])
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
 # Eq12 endpoints theta > K,N,R/2,rhoT.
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
 # Canonical e-max mixed pair W in U/H. Reselection remains native n/t low by ordinary PI.
 z=(U|H)^W;J=T|L
 u=W&U;b=W&H
 C0 += [gt(1,b,z) if q==0 else gt(1,u,z)]
 # Fixed-endpoint ACTUAL sum max: native table and any pair from leftover arm+z must be n-low.
 for B in (W,F0,J,z):C0.append(f'(< {val(2,B)} {theta(2)})')
 for B in (W|z,F0|z,J|z):
  for g,h in itertools.combinations(bits(B),2):C0.append(f'(< {val(2,mask([g,h]))} {theta(2)})')
 C0 += [gt(2,W|z,N),gt(2,F0|z,N),gt(1,W,J)]
 if q==1:
  # U2/H1: e b+l<E by strict PI [e:b+l,n:K,t:T], n b+l<N and n b+p<N likewise.
  # Then t p>b+l follows PI [e:T,n:K,t:V+b+l] if t V+b+l>=T.
  C0 += [lt(1,b|L,E),lt(2,b|L,N),lt(2,b|p,N),gt(3,p,b|L),lt(3,V|b|L,T)]
 # First P/Q cut of R; e/t full each<theta; c both<max(theta_c,rho_cT) by direct symmetric score.
 choices=[];lo=RR&-RR
 for a0 in range(1,F+1):
  if a0&~RR or not a0&lo or a0==RR:continue
  b0=RR^a0;z0=[ge(2,a0,N),ge(2,b0,N)]+cuts(2,a0,b0)+cuts(2,b0,a0)
  for i in (1,3):z0 += [f'(< {val(i,a0)} {theta(i)})',f'(< {val(i,b0)} {theta(i)})']
  z0.append(Or(And([f'(< {val(0,a0)} {v0})',f'(< {val(0,b0)} {v0})']) for v0 in [theta(0)]+[val(0,T^(1<<g)) for g in bits(T)]))
  choices.append(And(z0))
 C0.append(Or(choices))
 I.append(A(f'(or {"(not shapeA)" if q==0 else "shapeA"} '+And(C0)+')'))
# Canonical physical partitions for each full4 allocation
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
R3=list(parts(R,3));assert len(R3)==966
def efxcl(B):
 assert len(B)==4 and all(B) and all(not (a&b) for a,b in itertools.combinations(B,2)) and sum(B)==F
 return A(Or(s for i in range(4) for j in range(4) if i!=j for s in failcuts(i,B[i],B[j])))
def witcl(c,B):
 rows=[i for i in range(4) if i!=c];assert len(B)==3 and sum(B)==R and all(B) and all(not(a&b) for a,b in itertools.combinations(B,2))
 assert c==0
 Q=[f'(< {val(i,B[q])} {theta(i)})' for q,i in enumerate(rows)]
 Q += [s for q,i in enumerate(rows) for t,j in enumerate(rows) if i!=j for s in failcuts(i,B[q],B[t])]
 return A(Or(Q))
def picl(shape,B):
 old=OLD[shape];assert len(B)==3 and all(B) and not ((B[0]|B[1]|B[2])&G) and all(not(a&b) for a,b in itertools.combinations(B,2))
 Q=["(not shapeA)" if shape==0 else "shapeA"]+[lt(i,B[i-1],old[i]) for i in (1,2,3)]
 Q.append(And(le(i,B[i-1],old[i]) for i in (1,2,3)))
 Q += [s for i in (1,2,3) for j in (1,2,3) if i!=j for s in failcuts(i,B[i-1],B[j-1])]
 return A(Or(Q))
def maxcl(shape,B):
 old=OLD[shape];assert len(B)==3 and all(B) and not ((B[0]|B[1]|B[2])&G) and all(not(a&b) for a,b in itertools.combinations(B,2))
 Q=["(not shapeA)" if shape==0 else "shapeA"]+[f'(< {val(i,B[i-1])} {theta(i)})' for i in (1,2,3)]
 Q.append(f'(<= (+ {val(1,B[0])} {val(3,B[2])}) (+ {val(1,old[1])} {val(3,old[3])}))')
 Q += [f for i in (1,2,3) for j in (1,2,3) if i!=j for f in failcuts(i,B[i-1],B[j-1])]
 return A(Or(Q))
rng=random.Random(1332311)
LEARN=set();orig=[]
for c in (0,):
 for B in rng.sample(R3,24):
  for p in itertools.permutations(B):
   Z=witcl(c,p);LEARN.add(Z);orig.append(["witness",c,p])
byshape={}
for j,B in enumerate(P):byshape.setdefault(tuple(sorted(a.bit_count() for a in B)),[]).append(j)
for J in byshape.values():
 for j in rng.sample(J,1):
  for p in perms:
   B=tuple(P[j][i] for i in p);LEARN.add(efxcl(B));orig.append(["full",B])
I+=sorted(LEARN)
decl='\n'.join(D)+'\n';base=decl+'\n'.join(I)+'\n'
print('BASE',json.dumps({'sha':hashlib.sha256(base.encode()).hexdigest(),'bytes':len(base),'assertions':len(I),'initial':orig,'physical_count':len(P),'residual_physical_count':len(R3)}),flush=True)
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
RV=[[ast(v(i,g),realsort) for g in range(m)] for i in range(n)]
SHAPE=ast('shapeA',boolsort)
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
 R0=[[rat(model,a) for a in row] for row in RV];shape=0 if bo(model,SHAPE) else 1
 V=[]
 for i in range(4):
  den=math.lcm(*(a.denominator for a in R0[i]))
  V.append([int(a*den) for a in R0[i]])
 S,T=sums(V)
 assert all(x>0 for row in V for x in row)
 assert max(V[2])<=3*min(V[2])
 assert all(T[i][G]>3*min(V[i]) for i in (1,2,3))
 old=OLD[shape]
 assert all(S[i][old[i]]>=T[i][old[j]] for i in range(4) for j in range(4) if i!=j)
 return V,shape,S,T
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

def residual_witnesses(S,T):
 out=[]
 try:
  import numpy as np
  if max(z[F] for z in S)<2**62:
   if not hasattr(residual_witnesses,'Q'):residual_witnesses.Q=np.array(R3,dtype=np.int32)
   Q=residual_witnesses.Q
   for c in (0,):
    rows=[i for i in range(4) if i!=c];elig=[(np.array(S[i],dtype=np.int64)[Q]>=np.array(T[i],dtype=np.int64)[Q].max(axis=1)[:,None])&(np.array(S[i],dtype=np.int64)[Q]>=T[i][G]) for i in rows]
    flags=np.zeros(len(Q),dtype=np.uint8)
    for q,p in enumerate(itertools.permutations(range(3))):
     yes=elig[0][:,p[0]]&elig[1][:,p[1]]&elig[2][:,p[2]];flags|=yes.astype(np.uint8)<<q
    out.append([(int(j),int(flags[j])) for j in np.flatnonzero(flags)])
   return out
 except ImportError:pass
 for c in (0,):
  rows=[i for i in range(4) if i!=c];L=[]
  for j,B in enumerate(R3):
   z=0
   for q,p in enumerate(itertools.permutations(B)):
    if all(S[i][p[r]]>=max(T[i][G],max(T[i][m] for m in p)) for r,i in enumerate(rows)):z|=1<<q
   if z:L.append((j,z))
  out.append(L)
 return out
def partials():
 for a in range(1,F+1):
  if a&~R:continue
  rest=R^a;b=rest
  while b:
   cset=rest^b;c=cset
   while c:
    yield (a,b,c);c=(c-1)&cset
   b=(b-1)&rest
def mine_pi(S,T,shape,k=100):
 old=OLD[shape];floors=[S[i][old[i]] for i in (1,2,3)]
 out=[]
 for B in partials():
  val0=[S[i][B[i-1]] for i in (1,2,3)]
  if any(x<y for x,y in zip(val0,floors)) or val0==floors:continue
  if all(S[i][B[i-1]]>=max(T[i][q] for q in B) for i in (1,2,3)):
   Q=picl(shape,B)
   if Q not in LEARN:out.append((Q,['pi',shape,B]))
  if len(out)>=k or time.monotonic()>DEADLINE-2:break
 return out
def mine_max(S,T,shape,k=400):
 old=OLD[shape];floor=[T[i][G] for i in (1,2,3)]
 goal1=Fraction(S[1][old[1]],S[1][F]);goal3=Fraction(S[3][old[3]],S[3][F])
 # Row sums normalized to1; integer model row scaling differs, compare cross products exactly.
 # Total denominators are integer row sums after rational rescaling.
 goal_num=S[1][old[1]]*S[3][F]+S[3][old[3]]*S[1][F]
 out=[]
 for B in partials():
  val0=[S[i][B[i-1]] for i in (1,2,3)]
  if any(x<y for x,y in zip(val0,floor)):continue
  if val0[0]*S[3][F]+val0[2]*S[1][F]<=goal_num:continue
  if all(S[i][B[i-1]]>=max(T[i][q] for q in B) for i in (1,2,3)):
   Q=maxcl(shape,B)
   if Q not in LEARN:out.append((Q,['max',shape,B]))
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
 model=getmodel(ctx,solver);modelinc(ctx,model);V,shape,S,T=read_model(model);modeldec(ctx,model)
 E=census(S,T);W=residual_witnesses(S,T)
 print('MODEL',json.dumps({'round':rounds,'shape':shape,'V':V,'caps':[z[G] for z in S],'efx_phys':len(E),'efx_labels':sum(z.bit_count() for _,z in E),'witness_phys':[len(L) for L in W],'witness_labels':[sum(z.bit_count() for _,z in L) for L in W],'seconds':time.monotonic()-START}),flush=True)
 if not E:print('ZERO_EFX_CANDIDATE',flush=True);break
 new=[];origin=[]
 def put(cl,tag):
  if cl not in LEARN:LEARN.add(cl);new.append(cl);origin.append(tag)
 for c,L in enumerate(W):
  for j,B in choose_shape(L,R3,64):
   for q,p in enumerate(itertools.permutations(R3[j])):
    if B>>q&1:put(witcl(c,p),['witness',c,p])
 for j,B in choose_shape(E,P,16):
  for q,p in enumerate(perms):
   if B>>q&1:
    L=tuple(P[j][p[i]] for i in range(4));put(efxcl(L),['full',L])
 for cl,tag in mine_max(S,T,shape):put(cl,tag)
 for cl,tag in mine_pi(S,T,shape):put(cl,tag)
 print('LEARN',json.dumps({'round':rounds,'n':len(new),'sha':hashlib.sha256(('\n'.join(new)+'\n').encode()).hexdigest(),'origins':origin},separators=(',',':')),flush=True)
 if not new:print('NO_NEW',flush=True);break
 add_assertions(new)
else:print('TIMEBOX',flush=True)
print('END',flush=True)

