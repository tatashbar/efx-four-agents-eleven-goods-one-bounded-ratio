# Triangle all-{opposite shared,z} regime, n actual G4: FOURTEEN support orbits after exact eliminations.
# New all-T1 native decomposition, star/cross, shrink and isolated-ell ranks. No native before fresh audit and explicit go.
import ctypes as C,itertools,time,json,hashlib,random,math
from fractions import Fraction
START=time.monotonic();DEADLINE=START+55
n,m=4,11;F=(1<<m)-1;perms=list(itertools.permutations(range(4)))
def mask(G):return sum(1<<g for g in G)
def bits(B):return [g for g in range(m) if B>>g&1]
def v(i,g):return f'v{i}_{g}'
def A(a):return '(assert '+a+')'
def Or(a):return '(or '+' '.join(a)+')'
def And(a):return '(and '+' '.join(a)+')'
def add(a):
 a=list(a);return '0' if not a else a[0] if len(a)==1 else '(+ '+' '.join(a)+')'
def val(i,B):return add(v(i,g) for g in bits(B))
def ge(i,B,Q):return f'(>= {val(i,B)} {val(i,Q)})'
def gt(i,B,Q):return f'(> {val(i,B)} {val(i,Q)})'
def lt(i,B,Q):return f'(< {val(i,B)} {val(i,Q)})'
def le(i,B,Q):return f'(<= {val(i,B)} {val(i,Q)})'
def cuts(i,B,Q):return [ge(i,B,Q^(1<<g)) for g in bits(Q)]
def failcuts(i,B,Q):return [lt(i,B,Q^(1<<g)) for g in bits(Q)]

# cap supports fixed triangle, x physical0, shared (01)=1,(03)=2,(13)=3, z=10
AR=(0,1,3);X=1;Z=1<<10
FIX={0:mask([1,2,4,5]),1:mask([1,3,6,7]),3:mask([2,3,8,9])}
PRI={0:mask([4,5]),1:mask([6,7]),3:mask([8,9])}
D=[];I=[]
def decl(a,ty='Real'):D.append(f'(declare-fun {a} () {ty})')
def ass(q):I.append(A(q))
def imp(p,q):return f'(=> {p} {q})'
def onehot(xs):
 xs=list(xs);return [Or(xs)]+[Or([f'(not {a})',f'(not {b})']) for a,b in itertools.combinations(xs,2)]
def smt_sum(x):
 x=list(x);return add(x)
def count(xs):return add(f'(ite {a} 1.0 0.0)' for a in xs)
# Exact support orbit group: 3! owner/incident-shared relabelings, 2^3 private-pair flips; fixes x,z.
sh={(0,1):1,(0,2):2,(1,2):3};pr=[[4,5],[6,7],[8,9]];maps=[]
for p in itertools.permutations(range(3)):
 for b in range(8):
  mp=list(range(11))
  for i in range(3):
   for j in range(2):mp[pr[i][j]]=pr[p[i]][j^((b>>i)&1)]
  for i,j in itertools.combinations(range(3),2):mp[sh[i,j]]=sh[tuple(sorted((p[i],p[j])))]
  maps.append(mp)
assert len({tuple(z) for z in maps})==48
CAND=set();RAW={4:0}
for gs in itertools.combinations(range(1,11),4):
 B=mask(gs)
 if sum(int(g in (1,2,3,10)) for g in gs)>=3:continue # audited private-low native pair scarcity
 if any(B&S==B for S in FIX.values()):continue
 if any((B&(PRI[c]|Z))==(PRI[c]|Z) and any((B>>g&1) and (FIX[c]>>g&1) for g in (1,2,3)) for c in AR):continue # stock+incident share complete closure
 RAW[4]+=1;CAND.add(min(mask(mp[g] for g in gs) for mp in maps))
CAND=sorted(CAND);assert RAW=={4:176} and len(CAND)==14
SEL=[f'sel_{z}' for z in CAND]
for a in SEL:decl(a,'Bool')
for q in onehot(SEL):ass(q)
def opts(c):return [('true',FIX[c])] if c in FIX else list(zip(SEL,CAND))
def inc(c,g):
 if c in FIX:return 'true' if FIX[c]>>g&1 else 'false'
 Z0=[a for a,S in opts(c) if S>>g&1]
 return Or(Z0) if Z0 else 'false'
def CU(c,i):return f'cap_{c}_{i}'
def TH(c,i):return f'theta_{c}_{i}'
def MN(i):return f'min_{i}'
def U(c,i,j):return f'oldU_{c}_{i}_{j}'
def H(c,j,g):return f'hold_{c}_{j}_{g}'
def ROL(c,e,t):return f'role_{c}_{e}_{t}'
def OLDN(c,j):return count(H(c,j,g) for g in range(m))
for i in range(4):
 decl(MN(i));ass(f'(> {MN(i)} 0)')
 for g in range(m):
  decl(v(i,g));ass(f'(>= {v(i,g)} {MN(i)})')
  if i==2:ass(f'(<= {v(i,g)} (* 3 {MN(i)}))')
 ass(f'(= {val(i,F)} 1)')
 ass(Or(f'(= {MN(i)} {v(i,g)})' for g in range(m)))
 if i in AR:
  for g in range(1,m):ass(gt(i,X,1<<g))
# All caps and row-specific literal maximum trim exact.
for c in range(4):
 for i in range(4):
  decl(CU(c,i));decl(TH(c,i))
  for se,S in opts(c):
   ass(imp(se,f'(= {CU(c,i)} {val(i,S)})'))
   for g in bits(S):ass(imp(se,f'(>= {TH(c,i)} {val(i,S^(1<<g))})'))
   ass(imp(se,Or(f'(= {TH(c,i)} {val(i,S^(1<<g))})' for g in bits(S))))
 ass(f'(> (* 4 {CU(c,c)}) 1)') # actual cap>proportional in truebad (size-free audited)
# Triangle exact arbitrary cap and n pair offer envelopes.
for c in AR:
 S=FIX[c]
 for g in bits(S):
  ass(gt(c,S^(1<<g),X))
  for i in AR:
   if i!=c:ass(lt(i,S^(1<<g),X))
 for h in range(1,10):ass(gt(c,S,X|(1<<h))) # every atom except external z
 for i in AR:
  if i!=c:ass(f'(> {v(i,0)} {TH(c,i)})')
 # bounded n full residual two-budget, cap4 T1
 ass(f'(> (- 1 {CU(c,2)} {v(2,0)}) (* 2 {TH(c,2)}))')
 ass(f'(> {TH(c,2)} (* 3 {MN(2)}))')
 # both endpoints Eq12 strictly half residual.
 for i in AR:
  if i!=c:ass(f'(> (* 2 {TH(c,i)}) (- 1 {CU(c,i)} {v(i,0)}))')
 # each owner z-triple high and wholly low in both other arbitrary rows.
 T0=PRI[c]|Z;ass(gt(c,T0,X))
 for i in AR:
  if i!=c:ass(lt(i,T0,X))
for g,h in itertools.combinations(range(m),2):
 ass(f'(>= {CU(2,2)} {val(2,(1<<g)|(1<<h))})')
# n chooser G4 excludes x and has T1 by outside cardinality; opposite score.
ass(f'(< (- 1 {CU(2,2)} {v(2,0)}) (* 2 {TH(2,2)}))')
# All-{u,z} max-pair regime and its consequences.
SH=[1,2,3];PV=list(range(4,10))
for c in AR:
 S=FIX[c];u=next(h for h in SH if not(S>>h&1));R=(F^S)^X;M0=Z|(1<<u)
 ass(f'(>= {val(2,M0)} {TH(c,2)})')
 for pp in itertools.combinations(bits(R),2):ass(ge(2,M0,mask(pp)))
for h in SH:ass(f'(>= {v(2,10)} (+ {v(2,h)} {MN(2)}))')
for i in AR:
 for h in bits(PRI[i]):
  for g in SH:
   if FIX[i]>>g&1:ass(le(2,1<<h,1<<g))
 for p in itertools.combinations(PV,2):ass(lt(i,mask(p),X))
 # every arbitrary owner has at least one incident-share high pair, else isolated-owner closure
 ass(Or(gt(i,(1<<h)|(1<<g),X) for h in bits(PRI[i]) for g in SH if FIX[i]>>g&1))
for g in SH:
 ass(Or(gt(i,(1<<h)|(1<<g),X) for i in AR if FIX[i]>>g&1 for h in bits(PRI[i])))
# x below n top3, n z largest follows above+private bounds.
ass(f'(>= {add(f"(ite {gt(2,1<<g,X)} 1.0 0.0)" for g in range(1,11))} 3.0)')
# Compact actual old partial witness booleans for each chooser, exactly one charity.
# Holds physical row labels directly; 3 means actual arbitrary row3, charity label4.
for c in range(4):
 rows=[i for i in range(4) if i!=c]
 labs=rows+[4]
 for g in range(m):
  for j in labs:decl(H(c,j,g),'Bool')
  ass(imp(inc(c,g),And(f'(not {H(c,j,g)})' for j in labs)))
  for q in onehot(H(c,j,g) for j in labs):ass(imp(f'(not {inc(c,g)})',q))
 ass(f'(= {OLDN(c,4)} 1.0)')
 for j in rows:ass(f'(>= {OLDN(c,j)} 1.0)')
 for i in range(4):
  for j in rows:
   decl(U(c,i,j));ass(f'(= {U(c,i,j)} {add(f"(ite {H(c,j,g)} {v(i,g)} 0)" for g in range(m))})')
 for i in rows:
  ass(f'(> {U(c,i,i)} {TH(c,i)})') # disjoint strict generic floors
  ass(f'(< {U(c,i,i)} {CU(i,i)})') # ordinary cap no-coattainment strict rank
  for g in range(m):ass(imp(H(c,4,g),f'(> {U(c,i,i)} {v(i,g)})'))
 for i in range(4):
  own=CU(c,c) if i==c else U(c,i,i)
  for j in rows:
   if i==j:continue
   for g in range(m):ass(imp(H(c,j,g),f'(>= {own} (- {U(c,i,j)} {v(i,g)}))'))
 # unique ordinary envier e -> t, remaining b bystander. n fixed bystander for c arbitrary.
 roles=[]
 for e,t in itertools.permutations(rows,2):
  b=next(i for i in rows if i!=e and i!=t)
  if c!=2 and b!=2:continue
  q=ROL(c,e,t);roles.append(q);decl(q,'Bool')
  ass(imp(q,f'(>= {OLDN(c,e)} 2.0)'));ass(imp(q,f'(>= {OLDN(c,b)} 2.0)'))
  for i in rows:
   for j in rows:
    if i==j:continue
    op='<' if (i,j)==(e,t) else '>'
    ass(imp(q,f'({op} {U(c,i,i)} {U(c,i,j)})'))
  # Eq12: endpoint theta>R/2,N,rho T; K not encoded.
  for i in (e,t):
   ass(imp(q,f'(> (* 2 {TH(c,i)}) (- 1 {CU(c,i)} {U(c,i,t)}))'))
   ass(imp(q,f'(> {TH(c,i)} {U(c,i,b)})'))
   for g in range(m):ass(imp(And([q,H(c,t,g)]),f'(> {TH(c,i)} (- {U(c,i,t)} {v(i,g)}))'))
  # Every retained chooser is T1, with unique bystander cutoff >x.
  ass(imp(q,f'(= {OLDN(c,t)} 1.0)'));ass(imp(q,H(c,t,0)))
  for i in (e,t):ass(imp(q,f'(> {v(i,0)} {TH(c,i)})'))
  ass(imp(q,f'(> {TH(c,b)} {v(b,0)})'))
 for q in onehot(roles):ass(q)
# Explicit necessary Li native decomposition (same physical residual witness).
def NK(c,g):return f'natK_{c}_{g}'
def NF(c,g):return f'natF_{c}_{g}'
def NW(c,g):return f'natW_{c}_{g}'
def NVAL(c,i,t):
 fn={'K':NK,'F':NF,'W':NW}[t]
 return add(f'(ite {fn(c,g)} {v(i,g)} 0)' for g in range(m))
def NC(c,t):
 fn={'K':NK,'F':NF,'W':NW}[t]
 return count(fn(c,g) for g in range(m))
def star(i,R,lim):
 # all high pairs must have a common center (empty graph permitted).
 return Or(And(f'(< {val(i,mask(P))} {lim})' if lim!=v(i,0) else f'(<= {val(i,mask(P))} {lim})' for P in itertools.combinations([g for g in bits(R) if g!=h],2)) for h in bits(R))
def star_bound(i,R,lim,degree):
 return f'(<= {add(f"(ite (>= {val(i,mask(P))} {lim}) 1.0 0.0)" for P in itertools.combinations(bits(R),2))} {degree}.0)'
for c in range(4):
 rows=[i for i in range(4) if i!=c]
 for g in range(m):
  for f in (NK,NF,NW):decl(f(c,g),'Bool')
  ass(imp(inc(c,g),And(f'(not {f(c,g)})' for f in (NK,NF,NW))))
  if g==0:
   for f in (NK,NF,NW):ass(f'(not {f(c,g)})')
  ass(imp(H(c,4,g),And([NK(c,g),NF(c,g),f'(not {NW(c,g)})'])))
  ass(imp(NW(c,g),f'(not {NF(c,g)})'))
 for t0 in ('K','F','W'):
  ass(f'(>= {NC(c,t0)} 2.0)')
  ass(f'(<= {NC(c,t0)} {3 if t0=="K" else 2}.0)')
 for e,t in itertools.permutations(rows,2):
  b=next(i for i in rows if i!=e and i!=t)
  if c!=2 and b!=2:continue
  q=ROL(c,e,t)
  # K=U+p subset E+p, F=V+p subset N+p, L=E\U, H=N\V.
  for g in range(m):
   ass(imp(And([q,NK(c,g)]),Or([H(c,e,g),H(c,4,g)])))
   ass(imp(And([q,NF(c,g)]),Or([H(c,b,g),H(c,4,g)])))
   ass(imp(And([q,NW(c,g)]),Or([And([NK(c,g),H(c,e,g)]),And([H(c,b,g),f'(not {NF(c,g)})'])])))
  ass(imp(q,f'(>= {OLDN(c,e)} {NC(c,"K")})'))
  ass(imp(q,f'(>= {OLDN(c,b)} {NC(c,"F")})'))
  ass(imp(q,Or(And([NW(c,g),H(c,e,g)]) for g in range(m))))
  ass(imp(q,Or(And([NW(c,g),H(c,b,g)]) for g in range(m))))
  ass(imp(q,f'(< {NC(c,"W")} (+ (- {NC(c,"K")} 1.0) (- {OLDN(c,b)} (- {NC(c,"F")} 1.0))))'))
  # Native endpoint strict gains above x, bystander K>N; max endpoint selector gives each W,F full below theta.
  ass(imp(q,f'(> {NVAL(c,e,"W")} {v(e,0)})'))
  ass(imp(q,f'(> {NVAL(c,t,"F")} {v(t,0)})'))
  ass(imp(q,f'(> {NVAL(c,b,"K")} {U(c,b,b)})'))
  for t0 in ("W","F"):ass(imp(q,f'(< {NVAL(c,b,t0)} {TH(c,b)})'))
  # K cuts accepted by old endpoints (native safe); F cuts by old e.
  for g in range(m):
   for i in (e,t):ass(imp(And([q,NK(c,g)]),f'(>= {U(c,i,i)} (- {NVAL(c,i,"K")} {v(i,g)}))'))
   ass(imp(And([q,NF(c,g)]),f'(>= {U(c,e,e)} (- {NVAL(c,e,"F")} {v(e,g)}))'))
  # Audited isolated ell native-pair augmentation gate. R6, ell=E−U singleton, h other leftover.
  for se,S in opts(c):
   R=(F^S)^X;ctx0=And([q,se])
   for ell,h0 in itertools.permutations(bits(R),2):
    pre=And([ctx0,H(c,e,ell),f'(not {NK(c,ell)})',f'(not {NW(c,h0)})',f'(not {NF(c,h0)})'])
    ass(imp(pre,Or([f'(< {val(b,X|(1<<h0))} {TH(c,b)})',lt(b,1<<h0,1<<ell)])))
 # Coalesce e/t orientations for guards depending ONLY on physical bystander b and endpoint set.
 for b in rows:
  if c!=2 and b!=2:continue
  e,t=[i for i in rows if i!=b]
  qq=Or([ROL(c,e,t),ROL(c,t,e)])
  for se,S in opts(c):
   R=(F^S)^X;ctx0=And([qq,se])
   ass(imp(ctx0,star(b,R,TH(c,b))))
   ass(imp(ctx0,star_bound(b,R,TH(c,b),2)))
   for i in (e,t):ass(imp(ctx0,star(i,R,v(i,0))))
   pairs=[mask(p0) for p0 in itertools.combinations(bits(R),2)]
   for i in (e,t):
    for Q in pairs:
     qpre=And([ctx0,gt(i,Q,X)])
     # every endpoint high pair hits both disjoint bystander native high bundles N,K.
     ass(imp(qpre,Or(H(c,b,g) for g in bits(Q))))
     ass(imp(qpre,Or(NK(c,g) for g in bits(Q))))
     for P0 in pairs:
      if P0&Q:continue
      ass(imp(qpre,f'(< {val(b,P0)} {TH(c,b)})'))
   if c==2:
    # Intact other endpoint cap4 impossible with guaranteed bystander high pair.
    if any(not(S&FIX[i]) for i in (e,t)):ass(f'(not {ctx0})')
    # Stock+opposite share when stock owner is bystander already fully excluded.
    if (S&(PRI[b]|Z))==(PRI[b]|Z) and any(S>>g&1 for g in (1,2,3)):ass(f'(not {ctx0})')
    # Exact native G4 shrink rank. If dropping g leaves n-triple covering every R pair,
    # and k x+g reaches theta, augment W,F with leftovers ⇒ complete EFX.
    for g in bits(S):
     ass(imp(And([ctx0,f'(>= {val(b,X|(1<<g))} {TH(c,b)})']),
             Or(lt(2,S^(1<<g),P0) for P0 in pairs)))
    for i in (e,t):
     for gg in bits(FIX[i]):
      Q=FIX[i]^(1<<gg)
      if Q&R!=Q:continue
      for P0 in pairs:
       if not(P0&Q):ass(imp(ctx0,f'(< {val(b,P0)} {TH(c,b)})'))
# Exact native pair safe complete-partner rank per arbitrary chooser.
for c in AR:
 S=FIX[c];R=(F^S)^X;rows=[i for i in AR if i!=c]
 pairs=[mask(t) for t in itertools.combinations(bits(R),2)]
 for i,k in (rows,rows[::-1]):
  for Q in pairs:
   RR=R^Q
   for a in bits(RR):
    B=RR^(1<<a);K0=X|(1<<a)
    cond=And([gt(i,Q,X)]+cuts(k,K0,B))
    ass(imp(cond,f'(< {val(2,B)} {TH(c,2)})'))
# Exact physical partitions and blockers.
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
RP={S:list(parts(F^S,3)) for S in list(FIX.values())+CAND}
assert all(len(Q)==(301 if S.bit_count()==4 else 966) for S,Q in RP.items())
def efxcl(B):
 assert len(B)==4 and all(B) and all(not (a&b) for a,b in itertools.combinations(B,2)) and sum(B)==F
 return A(Or(s for i in range(4) for j in range(4) if i!=j for s in failcuts(i,B[i],B[j])))
def selected(c,S):
 return next(a for a,Z0 in opts(c) if Z0==S)
def guards(c,S):
 a=selected(c,S);return [] if a=='true' else [f'(not {a})']
def witcl(c,S,B):
 rows=[i for i in range(4) if i!=c];assert all(B) and sum(B)==F^S and all(not(a&b) for a,b in itertools.combinations(B,2))
 Q=guards(c,S)+[s for r,i in enumerate(rows) for s in failcuts(i,B[r],S)]
 Q += [s for r,i in enumerate(rows) for t,j in enumerate(rows) if i!=j for s in failcuts(i,B[r],B[t])]
 return A(Or(Q))
def offercl(c,Q,B):
 rows=[i for i in range(4) if i!=c];assert all(B) and all(not(a&b) for a,b in itertools.combinations(B,2)) and not(sum(B)&Q)
 Z0=[f'(>= {CU(c,c)} {val(c,Q)})']+[s for r,i in enumerate(rows) for s in failcuts(i,B[r],Q)]
 Z0 += [s for r,i in enumerate(rows) for t,j in enumerate(rows) if i!=j for s in failcuts(i,B[r],B[t])]
 return A(Or(Z0))
def picl(c,S,B):
 rows=[i for i in range(4) if i!=c];assert all(B) and not(sum(B)&S) and all(not(a&b) for a,b in itertools.combinations(B,2))
 Q=guards(c,S)+[f'(< {val(i,B[r])} {U(c,i,i)})' for r,i in enumerate(rows)]
 Q.append(And(f'(<= {val(i,B[r])} {U(c,i,i)})' for r,i in enumerate(rows)))
 Q += [s for r,i in enumerate(rows) for t,j in enumerate(rows) if i!=j for s in failcuts(i,B[r],B[t])]
 return A(Or(Q))
def maxcl(c,S,B):
 assert c!=2
 rows=[i for i in range(4) if i!=c];assert all(B) and not(sum(B)&S) and all(not(a&b) for a,b in itertools.combinations(B,2))
 e,t=[i for i in AR if i!=c]
 Q=guards(c,S)+[f'(< {val(i,B[r])} {TH(c,i)})' for r,i in enumerate(rows)]
 Q.append(f'(<= (+ {val(e,B[rows.index(e)])} {val(t,B[rows.index(t)])}) (+ {U(c,e,e)} {U(c,t,t)}))')
 Q += [s for r,i in enumerate(rows) for j,t0 in enumerate(rows) if i!=t0 for s in failcuts(i,B[r],B[j])]
 return A(Or(Q))
rng=random.Random(140014);LEARN=set();orig=[]
def seed(cl,tag):
 if cl not in LEARN:LEARN.add(cl);orig.append(tag)
for c in range(4):
 for _,S in opts(c):
  for P0 in rng.sample(RP[S],2):
   for B in itertools.permutations(P0):seed(witcl(c,S,B),['witness',c,S,B])
byshape={}
for j,B in enumerate(P):byshape.setdefault(tuple(sorted(a.bit_count() for a in B)),[]).append(j)
for J in byshape.values():
 for j in rng.sample(J,1):
  for p in perms:
   B=tuple(P[j][i] for i in p);seed(efxcl(B),['full',B])
I+=sorted(LEARN)
decls='\n'.join(D)+'\n';base=decls+'\n'.join(I)+'\n'
print('BASE',json.dumps({'sha':hashlib.sha256(base.encode()).hexdigest(),'bytes':len(base),'assertions':len(I),'initial':orig,'orbits':CAND,'raw':RAW,'physical_count':len(P)}),flush=True)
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

RV=[[ast(v(i,g),realsort) for g in range(m)] for i in range(n)]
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
 rows0=[[rat(model,a) for a in row] for row in RV];V=[]
 for i in range(4):
  den=math.lcm(*(a.denominator for a in rows0[i]));V.append([int(a*den) for a in rows0[i]])
 S,T=sums(V);assert all(x>0 for row in V for x in row)
 assert max(V[2])<=3*min(V[2])
 gg=[B for se,B in opts(2) if bo(model,ast(se,boolsort))];assert len(gg)==1
 caps=dict(FIX);caps[2]=gg[0]
 old={}
 for c in range(4):
  B=[caps[c] if i==c else mask(g for g in range(m) if bo(model,ast(H(c,i,g),boolsort))) for i in range(4)]
  assert all(B) and all(not(a&b) for a,b in itertools.combinations(B,2)) and (F^sum(B)).bit_count()==1
  assert all(S[i][B[i]]>=T[i][B[j]] for i in range(4) for j in range(4) if i!=j)
  old[c]=B
 return V,caps,old,S,T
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
 for B0 in (RP[Q] if Q in RP else parts(F^Q,3)):
  for B in itertools.permutations(B0):
   if all(S[i][B[r]]>=max(T[i][Q],max(T[i][b] for b in B)) for r,i in enumerate(rows)):
    yield B
def partials(R):
 a=R
 while a:
  rest=R^a;b=rest
  while b:
   cc=rest^b;d=cc
   while d:
    yield (a,b,d);d=(d-1)&cc
   b=(b-1)&rest
  a=(a-1)&R
def mine(c,S0,old,S,T,k=100):
 rows=[i for i in range(4) if i!=c]
 own=[S[i][old[i]] for i in rows];floor=[T[i][S0] for i in rows]
 ep=[i for i in AR if i!=c];r0=rows.index(ep[0]);r1=rows.index(ep[1])
 goal=own[r0]*S[ep[1]][F]+own[r1]*S[ep[0]][F]
 out=[]
 for B in partials(F^S0):
  v0=[S[i][B[r]] for r,i in enumerate(rows)]
  pi=all(x>=y for x,y in zip(v0,own)) and v0!=own
  mx=c!=2 and all(x>=y for x,y in zip(v0,floor)) and v0[r0]*S[ep[1]][F]+v0[r1]*S[ep[0]][F]>goal
  if (pi or mx) and all(S[i][B[r]]>=max(T[i][b] for b in B) for r,i in enumerate(rows)):
   if pi:
    cl=picl(c,S0,B)
    if cl not in LEARN:out.append((cl,['pi',c,S0,B]))
   if mx:
    cl=maxcl(c,S0,B)
    if cl not in LEARN:out.append((cl,['max',c,S0,B]))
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
 model=getmodel(ctx,solver);modelinc(ctx,model);V,caps,old,S,T=read_model(model);modeldec(ctx,model)
 E=census(S,T)
 W={c:list(residual_labels(c,Q,S,T)) for c,Q in caps.items()}
 print('MODEL',json.dumps({'round':rounds,'V':V,'caps':caps,'old':old,'efx_phys':len(E),'efx_labels':sum(z.bit_count() for _,z in E),'witness_labels':{c:len(z) for c,z in W.items()},'seconds':time.monotonic()-START}),flush=True)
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
    for c in range(4):
     if S[c][L[c]]>S[c][caps[c]]:
      Q=L[c];BB=tuple(L[i] for i in range(4) if i!=c)
      put(offercl(c,Q,BB),['offer',c,Q,BB])
 for c in range(4):
  for cl,tag in mine(c,caps[c],old[c],S,T):put(cl,tag)
 for c in range(4):
  S0=caps[c];cand=[Q for Q in range(1,F+1) if 2<=Q.bit_count()<=4 and S[c][Q]>S[c][S0]]
  cand.sort(key=lambda Q:S[c][Q],reverse=True)
  for Q in cand[:12]:
   if time.monotonic()>DEADLINE-2:break
   B=next(residual_labels(c,Q,S,T),None)
   if B:put(offercl(c,Q,B),['offer',c,Q,B])
 print('LEARN',json.dumps({'round':rounds,'n':len(new),'sha':hashlib.sha256(('\n'.join(new)+'\n').encode()).hexdigest(),'origins':origin},separators=(',',':')),flush=True)
 if not new:print('NO_NEW',flush=True);break
 add_assertions(new)
else:print('TIMEBOX',flush=True)
print('END',flush=True)
