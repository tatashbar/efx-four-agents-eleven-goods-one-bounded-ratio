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

data=json.loads("{\"models\":[{\"round\":1,\"shape\":0,\"V\":[[22186,10965,3175,3335,7118,6862,14396,21898,7502,13788,3911],[43391,21586,2965,3038,3403,47378,43245,21878,61647,7098,7025],[3396,1574,4492,3369,1777,1619,2467,2688,4722,3121,3157],[6640,28,7564,3831,14,10513,7424,6906,3789,252,3411]],\"caps\":[36326,67942,9462,14232],\"efx_phys\":4069,\"efx_labels\":5447,\"witness_phys\":[45],\"witness_labels\":[49],\"seconds\":14.27460503099428},{\"round\":2,\"shape\":1,\"V\":[[427,4,8,10,4,419,4,427,411,4,2],[387,8,471,4,12,347,391,475,427,423,495],[2637,902,2499,1689,902,2637,879,902,2591,1620,2522],[124,91,1,103,2,114,107,109,2,109,98]],\"caps\":[439,866,6038,216],\"efx_phys\":3524,\"efx_labels\":5262,\"witness_phys\":[50],\"witness_labels\":[51],\"seconds\":19.827628720988287}],\"learned\":[{\"round\":1,\"n\":241,\"sha\":\"f5bdcfb68a2639edb4fd89c11443ca4529c2b38c353cb1933f7f108b0e6280c9\",\"origins\":[[\"witness\",0,[288,1560,192]],[\"witness\",0,[192,1560,288]],[\"witness\",0,[288,536,1216]],[\"witness\",0,[384,1616,40]],[\"witness\",0,[280,1664,96]],[\"witness\",0,[1280,600,160]],[\"witness\",0,[1296,584,160]],[\"witness\",0,[384,1560,96]],[\"witness\",0,[800,1048,192]],[\"witness\",0,[768,1112,160]],[\"witness\",0,[400,1600,40]],[\"witness\",0,[320,1560,160]],[\"witness\",0,[768,1216,56]],[\"witness\",0,[272,1608,160]],[\"witness\",0,[1312,536,192]],[\"witness\",0,[1280,664,96]],[\"witness\",0,[280,1600,160]],[\"witness\",0,[320,1680,40]],[\"witness\",0,[400,1544,96]],[\"witness\",0,[272,1672,96]],[\"witness\",0,[896,1048,96]],[\"witness\",0,[768,1176,96]],[\"witness\",0,[304,1544,192]],[\"witness\",0,[384,1600,56]],[\"witness\",0,[320,1544,176]],[\"witness\",0,[288,1048,704]],[\"witness\",0,[336,1664,40]],[\"witness\",0,[320,1664,56]],[\"witness\",0,[768,1064,208]],[\"witness\",0,[832,1048,160]],[\"witness\",0,[1280,704,56]],[\"witness\",0,[288,1552,200]],[\"witness\",0,[336,1544,160]],[\"witness\",0,[784,1096,160]],[\"witness\",0,[160,784,1096]],[\"witness\",0,[1296,704,40]],[\"witness\",0,[704,1296,40]],[\"witness\",0,[1344,536,160]],[\"witness\",0,[448,1552,40]],[\"witness\",0,[1408,536,96]],[\"witness\",0,[320,1552,168]],[\"witness\",0,[320,1048,672]],[\"witness\",0,[784,1216,40]],[\"witness\",0,[1216,784,40]],[\"witness\",0,[320,536,1184]],[\"witness\",0,[1296,648,96]],[\"witness\",0,[288,1544,208]],[\"witness\",0,[784,1160,96]],[\"witness\",0,[1280,552,208]],[\"full\",[144,65,772,1066]],[\"full\",[650,256,1045,96]],[\"full\",[1154,320,524,49]],[\"full\",[1682,256,13,96]],[\"full\",[129,320,1562,36]],[\"full\",[129,256,1566,96]],[\"full\",[1170,768,76,33]],[\"full\",[154,256,1541,96]],[\"full\",[640,112,1282,13]],[\"full\",[1178,256,517,96]],[\"full\",[129,288,1562,68]],[\"full\",[257,66,1584,140]],[\"full\",[1584,66,257,140]],[\"full\",[646,256,1049,96]],[\"full\",[19,1792,200,36]],[\"full\",[666,256,1029,96]],[\"full\",[65,258,1564,160]],[\"max\",0,[160,784,1096]],[\"max\",0,[192,1552,40]],[\"max\",0,[272,1672,96]],[\"max\",0,[272,1664,96]],[\"max\",0,[272,1664,40]],[\"max\",0,[272,1608,160]],[\"max\",0,[272,1600,160]],[\"max\",0,[272,1600,40]],[\"max\",0,[272,1544,160]],[\"max\",0,[272,1544,96]],[\"max\",0,[272,1160,96]],[\"max\",0,[272,1096,160]],[\"max\",0,[272,648,96]],[\"max\",0,[272,584,160]],[\"max\",0,[280,1664,96]],[\"max\",0,[280,1600,160]],[\"max\",0,[288,1560,192]],[\"max\",0,[288,1552,200]],[\"max\",0,[288,1552,192]],[\"max\",0,[288,1544,208]],[\"max\",0,[288,1544,192]],[\"max\",0,[288,1048,704]],[\"max\",0,[288,1048,192]],[\"max\",0,[288,536,1216]],[\"max\",0,[288,536,192]],[\"max\",0,[304,1544,192]],[\"max\",0,[320,1680,40]],[\"max\",0,[320,1664,56]],[\"max\",0,[320,1664,40]],[\"max\",0,[320,1560,160]],[\"max\",0,[320,1552,168]],[\"max\",0,[320,1552,160]],[\"max\",0,[320,1552,40]],[\"max\",0,[320,1544,176]],[\"max\",0,[320,1544,160]],[\"max\",0,[320,1048,672]],[\"max\",0,[320,1048,160]],[\"max\",0,[320,536,1184]],[\"max\",0,[320,536,160]],[\"max\",0,[336,1664,40]],[\"max\",0,[336,1544,160]],[\"max\",0,[384,1616,40]],[\"max\",0,[384,1600,56]],[\"max\",0,[384,1600,40]],[\"max\",0,[384,1560,96]],[\"max\",0,[384,1552,96]],[\"max\",0,[384,1552,40]],[\"max\",0,[384,1544,96]],[\"max\",0,[384,1048,96]],[\"max\",0,[384,536,96]],[\"max\",0,[400,1600,40]],[\"max\",0,[400,1544,96]],[\"max\",0,[448,1552,40]],[\"max\",0,[704,1296,40]],[\"max\",0,[768,1216,56]],[\"max\",0,[768,1216,40]],[\"max\",0,[768,1176,96]],[\"max\",0,[768,1160,96]],[\"max\",0,[768,1112,160]],[\"max\",0,[768,1096,160]],[\"max\",0,[768,1064,208]],[\"max\",0,[768,1048,192]],[\"max\",0,[768,1048,160]],[\"max\",0,[768,1048,96]],[\"max\",0,[784,1216,40]],[\"max\",0,[784,1160,96]],[\"max\",0,[784,1096,160]],[\"max\",0,[800,1048,192]],[\"max\",0,[832,1048,160]],[\"max\",0,[896,1048,96]],[\"max\",0,[1216,784,40]],[\"max\",0,[1280,704,56]],[\"max\",0,[1280,704,40]],[\"max\",0,[1280,664,96]],[\"max\",0,[1280,648,96]],[\"max\",0,[1280,600,160]],[\"max\",0,[1280,584,160]],[\"max\",0,[1280,552,208]],[\"max\",0,[1280,536,192]],[\"max\",0,[1280,536,160]],[\"max\",0,[1280,536,96]],[\"max\",0,[1296,704,40]],[\"max\",0,[1296,648,96]],[\"max\",0,[1296,584,160]],[\"max\",0,[1312,536,192]],[\"max\",0,[1344,536,160]],[\"max\",0,[1408,536,96]],[\"pi\",0,[160,784,1096]],[\"pi\",0,[192,1552,40]],[\"pi\",0,[272,1672,96]],[\"pi\",0,[272,1664,96]],[\"pi\",0,[272,1664,40]],[\"pi\",0,[272,1608,160]],[\"pi\",0,[272,1600,160]],[\"pi\",0,[272,1600,40]],[\"pi\",0,[272,1544,192]],[\"pi\",0,[272,1544,160]],[\"pi\",0,[272,1544,96]],[\"pi\",0,[272,1160,96]],[\"pi\",0,[272,1096,160]],[\"pi\",0,[272,648,96]],[\"pi\",0,[272,584,160]],[\"pi\",0,[280,1664,96]],[\"pi\",0,[280,1600,160]],[\"pi\",0,[288,1560,192]],[\"pi\",0,[288,1552,200]],[\"pi\",0,[288,1552,192]],[\"pi\",0,[288,1544,208]],[\"pi\",0,[288,1544,192]],[\"pi\",0,[288,1048,704]],[\"pi\",0,[288,1048,192]],[\"pi\",0,[288,536,1216]],[\"pi\",0,[288,536,192]],[\"pi\",0,[304,1544,192]],[\"pi\",0,[320,1680,40]],[\"pi\",0,[320,1664,56]],[\"pi\",0,[320,1664,40]],[\"pi\",0,[320,1560,160]],[\"pi\",0,[320,1552,168]],[\"pi\",0,[320,1552,160]],[\"pi\",0,[320,1552,40]],[\"pi\",0,[320,1544,176]],[\"pi\",0,[320,1544,160]],[\"pi\",0,[320,1048,672]],[\"pi\",0,[320,1048,160]],[\"pi\",0,[320,536,1184]],[\"pi\",0,[320,536,160]],[\"pi\",0,[336,1664,40]],[\"pi\",0,[336,1544,160]],[\"pi\",0,[384,1616,40]],[\"pi\",0,[384,1600,56]],[\"pi\",0,[384,1600,40]],[\"pi\",0,[384,1560,96]],[\"pi\",0,[384,1552,96]],[\"pi\",0,[384,1552,40]],[\"pi\",0,[384,1544,96]],[\"pi\",0,[384,1048,96]],[\"pi\",0,[384,536,96]],[\"pi\",0,[400,1600,40]],[\"pi\",0,[400,1544,96]],[\"pi\",0,[448,1552,40]],[\"pi\",0,[704,1296,40]],[\"pi\",0,[768,1216,56]],[\"pi\",0,[768,1216,40]],[\"pi\",0,[768,1176,96]],[\"pi\",0,[768,1160,96]],[\"pi\",0,[768,1112,160]],[\"pi\",0,[768,1096,160]],[\"pi\",0,[768,1064,208]],[\"pi\",0,[768,1048,192]],[\"pi\",0,[768,1048,160]],[\"pi\",0,[768,1048,96]],[\"pi\",0,[784,1216,40]],[\"pi\",0,[784,1160,96]],[\"pi\",0,[784,1096,160]],[\"pi\",0,[800,1048,192]],[\"pi\",0,[832,1048,160]],[\"pi\",0,[896,1048,96]],[\"pi\",0,[1216,784,40]],[\"pi\",0,[1280,704,56]],[\"pi\",0,[1280,704,40]],[\"pi\",0,[1280,664,96]],[\"pi\",0,[1280,648,96]],[\"pi\",0,[1280,600,160]],[\"pi\",0,[1280,584,160]],[\"pi\",0,[1280,552,208]],[\"pi\",0,[1280,536,192]],[\"pi\",0,[1280,536,160]],[\"pi\",0,[1280,536,96]],[\"pi\",0,[1296,704,40]],[\"pi\",0,[1296,648,96]],[\"pi\",0,[1296,584,160]],[\"pi\",0,[1312,536,192]],[\"pi\",0,[1344,536,160]],[\"pi\",0,[1408,536,96]]]},{\"round\":2,\"n\":259,\"sha\":\"83d61c14f7788c0528043f024498d9f01db9363e7f5467e831757adae6aec0c0\",\"origins\":[[\"witness\",0,[1104,776,160]],[\"witness\",0,[1152,792,96]],[\"witness\",0,[1168,776,96]],[\"witness\",0,[1536,408,96]],[\"witness\",0,[1096,304,640]],[\"witness\",0,[640,304,1096]],[\"witness\",0,[1152,344,544]],[\"witness\",0,[1536,296,208]],[\"witness\",0,[1536,288,216]],[\"witness\",0,[1152,280,608]],[\"witness\",0,[1088,792,160]],[\"witness\",0,[640,280,1120]],[\"witness\",0,[1536,344,160]],[\"witness\",0,[1536,392,112]],[\"witness\",0,[384,1056,600]],[\"witness\",0,[1600,280,160]],[\"witness\",0,[1152,288,600]],[\"witness\",0,[1216,280,544]],[\"witness\",0,[640,288,1112]],[\"witness\",0,[1544,288,208]],[\"witness\",0,[384,560,1096]],[\"witness\",0,[1160,288,592]],[\"witness\",0,[1168,288,584]],[\"witness\",0,[1552,392,96]],[\"witness\",0,[1152,328,560]],[\"witness\",0,[1544,304,192]],[\"witness\",0,[1152,296,592]],[\"witness\",0,[1168,328,544]],[\"witness\",0,[1152,304,584]],[\"witness\",0,[1280,560,200]],[\"witness\",0,[1160,304,576]],[\"witness\",0,[1536,304,200]],[\"witness\",0,[384,1072,584]],[\"witness\",0,[1536,280,224]],[\"witness\",0,[1664,280,96]],[\"witness\",0,[1280,56,704]],[\"witness\",0,[1552,288,200]],[\"witness\",0,[392,1072,576]],[\"witness\",0,[1536,56,448]],[\"witness\",0,[1104,288,648]],[\"witness\",0,[392,1056,592]],[\"witness\",0,[1344,56,640]],[\"witness\",0,[656,288,1096]],[\"witness\",0,[1152,56,832]],[\"witness\",0,[1088,776,176]],[\"witness\",0,[384,1064,592]],[\"witness\",0,[400,1056,584]],[\"witness\",0,[1536,328,176]],[\"witness\",0,[1552,328,160]],[\"witness\",0,[1152,776,112]],[\"witness\",0,[1104,296,640]],[\"full\",[9,1156,784,98]],[\"full\",[129,1280,100,538]],[\"full\",[129,260,1056,602]],[\"full\",[128,1284,33,602]],[\"full\",[129,1792,52,74]],[\"full\",[136,1280,517,114]],[\"full\",[33,1536,260,218]],[\"full\",[128,1060,257,602]],[\"full\",[19,1152,776,100]],[\"full\",[130,1360,548,9]],[\"full\",[129,1280,36,602]],[\"full\",[36,129,1280,602]],[\"full\",[386,1552,36,73]],[\"full\",[9,1360,38,640]],[\"full\",[640,1360,38,9]],[\"full\",[5,384,1056,602]],[\"full\",[384,5,1056,602]],[\"full\",[384,1056,5,602]],[\"full\",[17,268,1058,704]],[\"full\",[17,704,268,1058]],[\"full\",[5,1216,288,538]],[\"full\",[288,1216,5,538]],[\"max\",1,[192,280,544]],[\"max\",1,[384,1072,584]],[\"max\",1,[384,1072,576]],[\"max\",1,[384,1064,592]],[\"max\",1,[384,1056,600]],[\"max\",1,[384,1056,592]],[\"max\",1,[384,1056,584]],[\"max\",1,[384,1056,576]],[\"max\",1,[384,560,1096]],[\"max\",1,[392,1072,576]],[\"max\",1,[392,1056,592]],[\"max\",1,[392,1056,576]],[\"max\",1,[400,1056,584]],[\"max\",1,[400,1056,576]],[\"max\",1,[640,304,1096]],[\"max\",1,[640,288,1112]],[\"max\",1,[640,288,1096]],[\"max\",1,[640,280,1120]],[\"max\",1,[640,280,96]],[\"max\",1,[656,288,1096]],[\"max\",1,[1088,792,160]],[\"max\",1,[1088,776,176]],[\"max\",1,[1088,776,160]],[\"max\",1,[1088,304,640]],[\"max\",1,[1088,296,640]],[\"max\",1,[1088,288,640]],[\"max\",1,[1088,280,640]],[\"max\",1,[1088,280,544]],[\"max\",1,[1088,280,160]],[\"max\",1,[1088,56,640]],[\"max\",1,[1096,304,640]],[\"max\",1,[1096,288,640]],[\"max\",1,[1104,776,160]],[\"max\",1,[1104,296,640]],[\"max\",1,[1104,288,648]],[\"max\",1,[1104,288,640]],[\"max\",1,[1152,792,96]],[\"max\",1,[1152,776,112]],[\"max\",1,[1152,776,96]],[\"max\",1,[1152,344,544]],[\"max\",1,[1152,328,560]],[\"max\",1,[1152,328,544]],[\"max\",1,[1152,304,584]],[\"max\",1,[1152,304,576]],[\"max\",1,[1152,296,592]],[\"max\",1,[1152,288,600]],[\"max\",1,[1152,288,592]],[\"max\",1,[1152,288,584]],[\"max\",1,[1152,288,576]],[\"max\",1,[1152,280,608]],[\"max\",1,[1152,280,576]],[\"max\",1,[1152,280,544]],[\"max\",1,[1152,280,96]],[\"max\",1,[1152,56,832]],[\"max\",1,[1160,304,576]],[\"max\",1,[1160,288,592]],[\"max\",1,[1160,288,576]],[\"max\",1,[1168,776,96]],[\"max\",1,[1168,328,544]],[\"max\",1,[1168,288,584]],[\"max\",1,[1168,288,576]],[\"max\",1,[1216,280,544]],[\"max\",1,[1280,560,200]],[\"max\",1,[1280,56,704]],[\"max\",1,[1280,56,640]],[\"max\",1,[1344,56,640]],[\"max\",1,[1536,408,96]],[\"max\",1,[1536,392,112]],[\"max\",1,[1536,392,96]],[\"max\",1,[1536,344,160]],[\"max\",1,[1536,328,176]],[\"max\",1,[1536,328,160]],[\"max\",1,[1536,304,200]],[\"max\",1,[1536,304,192]],[\"max\",1,[1536,296,208]],[\"max\",1,[1536,288,216]],[\"max\",1,[1536,288,208]],[\"max\",1,[1536,288,200]],[\"max\",1,[1536,288,192]],[\"max\",1,[1536,280,224]],[\"max\",1,[1536,280,192]],[\"max\",1,[1536,280,160]],[\"max\",1,[1536,280,96]],[\"max\",1,[1536,56,448]],[\"max\",1,[1544,304,192]],[\"max\",1,[1544,288,208]],[\"max\",1,[1544,288,192]],[\"max\",1,[1552,392,96]],[\"max\",1,[1552,328,160]],[\"max\",1,[1552,288,200]],[\"max\",1,[1552,288,192]],[\"max\",1,[1600,280,160]],[\"max\",1,[1664,280,96]],[\"pi\",1,[192,280,544]],[\"pi\",1,[384,1072,584]],[\"pi\",1,[384,1072,576]],[\"pi\",1,[384,1064,592]],[\"pi\",1,[384,1056,600]],[\"pi\",1,[384,1056,592]],[\"pi\",1,[384,1056,584]],[\"pi\",1,[384,1056,576]],[\"pi\",1,[384,560,1096]],[\"pi\",1,[392,1072,576]],[\"pi\",1,[392,1056,592]],[\"pi\",1,[392,1056,576]],[\"pi\",1,[400,1056,584]],[\"pi\",1,[400,1056,576]],[\"pi\",1,[640,304,1096]],[\"pi\",1,[640,288,1112]],[\"pi\",1,[640,288,1096]],[\"pi\",1,[640,280,1120]],[\"pi\",1,[640,280,96]],[\"pi\",1,[656,288,1096]],[\"pi\",1,[1088,792,160]],[\"pi\",1,[1088,776,176]],[\"pi\",1,[1088,776,160]],[\"pi\",1,[1088,304,640]],[\"pi\",1,[1088,296,640]],[\"pi\",1,[1088,288,640]],[\"pi\",1,[1088,280,640]],[\"pi\",1,[1088,280,544]],[\"pi\",1,[1088,280,160]],[\"pi\",1,[1088,56,640]],[\"pi\",1,[1096,304,640]],[\"pi\",1,[1096,288,640]],[\"pi\",1,[1104,776,160]],[\"pi\",1,[1104,296,640]],[\"pi\",1,[1104,288,648]],[\"pi\",1,[1104,288,640]],[\"pi\",1,[1152,792,96]],[\"pi\",1,[1152,776,112]],[\"pi\",1,[1152,776,96]],[\"pi\",1,[1152,344,544]],[\"pi\",1,[1152,328,560]],[\"pi\",1,[1152,328,544]],[\"pi\",1,[1152,304,584]],[\"pi\",1,[1152,304,576]],[\"pi\",1,[1152,296,592]],[\"pi\",1,[1152,288,600]],[\"pi\",1,[1152,288,592]],[\"pi\",1,[1152,288,584]],[\"pi\",1,[1152,288,576]],[\"pi\",1,[1152,280,608]],[\"pi\",1,[1152,280,576]],[\"pi\",1,[1152,280,544]],[\"pi\",1,[1152,280,96]],[\"pi\",1,[1152,56,832]],[\"pi\",1,[1160,304,576]],[\"pi\",1,[1160,288,592]],[\"pi\",1,[1160,288,576]],[\"pi\",1,[1168,776,96]],[\"pi\",1,[1168,328,544]],[\"pi\",1,[1168,288,584]],[\"pi\",1,[1168,288,576]],[\"pi\",1,[1216,280,544]],[\"pi\",1,[1280,560,200]],[\"pi\",1,[1280,56,704]],[\"pi\",1,[1280,56,640]],[\"pi\",1,[1344,56,640]],[\"pi\",1,[1536,408,96]],[\"pi\",1,[1536,392,112]],[\"pi\",1,[1536,392,96]],[\"pi\",1,[1536,344,160]],[\"pi\",1,[1536,328,176]],[\"pi\",1,[1536,328,160]],[\"pi\",1,[1536,304,200]],[\"pi\",1,[1536,304,192]],[\"pi\",1,[1536,296,208]],[\"pi\",1,[1536,288,216]],[\"pi\",1,[1536,288,208]],[\"pi\",1,[1536,288,200]],[\"pi\",1,[1536,288,192]],[\"pi\",1,[1536,280,224]],[\"pi\",1,[1536,280,192]],[\"pi\",1,[1536,280,160]],[\"pi\",1,[1536,280,96]],[\"pi\",1,[1536,56,448]],[\"pi\",1,[1544,304,192]],[\"pi\",1,[1544,288,208]],[\"pi\",1,[1544,288,192]],[\"pi\",1,[1552,392,96]],[\"pi\",1,[1552,328,160]],[\"pi\",1,[1552,288,200]],[\"pi\",1,[1552,288,192]],[\"pi\",1,[1600,280,160]],[\"pi\",1,[1664,280,96]]]}]}")
extra=[];checked={}
def val0(row,mask0):return sum(row[g] for g in bits(mask0))
def litok(V,rows,B):
 for i,bi in zip(rows,B):
  for bj in B:
   for g in bits(bj):
    if val0(V[i],bi)<val0(V[i],bj^(1<<g)):return False
 return True
for mod,batch in zip(data["models"],data["learned"]):
 V=mod["V"];shape=mod["shape"];old=OLD[shape];new=[]
 th=[max(val0(row,G^(1<<g)) for g in bits(G)) for row in V]
 D0=[sum(row) for row in V]
 for tag in batch["origins"]:
  kind=tag[0];checked[kind]=checked.get(kind,0)+1
  if kind=="full":
   B=tag[1];assert litok(V,list(range(4)),B);cl=efxcl(B)
  elif kind=="witness":
   c,B=tag[1:];rows=[i for i in range(4) if i!=c];assert c==0 and litok(V,rows,B) and all(val0(V[i],b)>=th[i] for i,b in zip(rows,B));cl=witcl(c,B)
  elif kind=="max":
   ss,B=tag[1:];rows=[1,2,3];assert shape==ss and litok(V,rows,B) and all(val0(V[i],b)>=th[i] for i,b in zip(rows,B))
   assert Fraction(val0(V[1],B[0]),D0[1])+Fraction(val0(V[3],B[2]),D0[3])>Fraction(val0(V[1],old[1]),D0[1])+Fraction(val0(V[3],old[3]),D0[3])
   cl=maxcl(shape,B)
  elif kind=="pi":
   ss,B=tag[1:];rows=[1,2,3];assert shape==ss and litok(V,rows,B)
   vv=[val0(V[i],b) for i,b in zip(rows,B)];oo=[val0(V[i],old[i]) for i in rows];assert all(x>=y for x,y in zip(vv,oo)) and vv!=oo
   cl=picl(shape,B)
  else:raise AssertionError(kind)
  assert cl not in LEARN
  LEARN.add(cl);new.append(cl)
 assert len(new)==batch["n"]
 assert hashlib.sha256(('\n'.join(new)+'\n').encode()).hexdigest()==batch["sha"]
 extra.extend(new)
final=base+'\n'.join(extra)+'\n'
print("VERIFY",json.dumps({"final_sha":hashlib.sha256(final.encode()).hexdigest(),"final_bytes":len(final),"final_assertions":len(I)+len(extra),"extra":len(extra),"checked":checked,"unique_learn":len(LEARN)}))

# Also verify the assembled formula against the packaged frozen bytes.
from pathlib import Path
assert len(final.encode()) == 817237
assert hashlib.sha256(final.encode()).hexdigest() == "eee0abd78ff286d551773c424fec9cceb842e8183b29a74edc3bfeb594718016"
assert final.encode() == Path(__file__).with_name("final.smt2").read_bytes()
print("Frozen formula byte equality: PASS")
