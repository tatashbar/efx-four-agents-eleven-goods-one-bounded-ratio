#!/usr/bin/env python3
# Independent implementation of JS static reconstruction, no worker generator import.
import ctypes as ct,ctypes.util,hashlib,json,time,itertools
I=("e","n","t"); G=("u","z","r","v","s","l","p","a","b")
F=("extra_V","extra_H","extra_U")
D=[dict(U=u,V=v,H=h,L=32,P=64,T=384,R=127,E=u|32,N=v|h,K=u|64,F=v|64) for u,v,h in [(3,12,16),(3,8,20),(7,8,16)]]
def op(s,*a):return "("+s+" "+" ".join(a)+")"
def B(i,m):return "0" if m==0 else f"sum_{i}_{m:03x}"
def C(i,g):return B(i,1<<G.index(g))
def Q(i):return "theta_"+i
def V(i,k):return f"native_{i}_{k}"
def old(i):return V(i,{"e":"E","n":"N","t":"T"}[i])
def cuts(bs):
    return [op(">",B(i,bs[j]^(1<<k)),B(i,bs[h])) for h,i in enumerate(I) for j in range(3) if h!=j and bs[j].bit_count()>=3 for k in range(9) if bs[j]&(1<<k)]
lines=["(set-logic QF_LRA)"]+[f"(declare-const {f} Bool)" for f in F]
a=[op("or",*F)]
for x,y in itertools.combinations(F,2):a.append(op("not",op("and",x,y)))
for i in I:
    lines += [f"(declare-const {i}_{g} Real)" for g in G]+[f"(declare-const {Q(i)} Real)"]
    for m in range(1,512):
        xs=[i+"_"+g for k,g in enumerate(G) if m&(1<<k)]
        lines.append(f"(define-fun {B(i,m)} () Real {xs[0] if len(xs)==1 else op('+',*xs)})")
    for k in D[0]:
        x,y,z=[B(i,d[k]) for d in D]
        lines.append(f"(define-fun {V(i,k)} () Real {x if x==y==z else op('ite',F[0],x,op('ite',F[1],y,z))})")
    for g in G:
        a.extend([op(">",C(i,g),"0"),op(">",Q(i),C(i,g))])
        lines.append(f"(define-fun top_{i}_{g} () Bool {op('and',*(op('>',C(i,g),C(i,h)) for h in G if h!=g))})")
    a.append(op("or",*(f"top_{i}_{g}" for g in G)))
for g in G:
    for i,j in itertools.combinations(I,2):a.append(op("not",op("and",f"top_{i}_{g}",f"top_{j}_{g}")))
for f,d in zip(F,D):
    a.extend(op("=>",f,op("not",x)) for x in cuts([d["E"],d["N"],d["T"]]))
    uh=d["U"]|d["H"]
    a.append(op("=>",f,op("or",*(op(">",B("e",m),B("e",384)) for m in range(1,512) if m&uh==m and m!=uh and m&d["U"] and m&d["H"]))))
a.extend(op(">=",old(i),Q(i)) for i in I)
for i,x,y in [("e","T","E"),("e","E","N"),("n","N","E"),("n","N","T"),("t","T","E"),("t","T","N"),("n","K","N"),("t","F","T")]:a.append(op(">",V(i,x),V(i,y)))
for i in ("e","t"):
    a.extend([op("<",V(i,"N"),Q(i)),op("<",V(i,"K"),Q(i)),op(">",op("*","2",Q(i)),V(i,"R"))])
for i,x,y in [("e","H","L"),("e","L","P"),("n","H","P"),("n","P","L"),("t","P","H"),("t","P","L"),("e","U","V"),("n","U","V"),("t","V","U")]:a.append(op(">",V(i,x),V(i,y)))
for g in ("a","b"):
    a.extend([op(">",V("e","U"),C("e",g)),op(">",C("e",g),V("e","L")),op(">",V("t","V"),C("t",g)),op(">",C("t",g),V("t","P")),op(">=",V("n","N"),B("n",64|(1<<G.index(g))))])
a.extend([op("<",V("e","F"),Q("e")),op("=>",F[1],"top_t_v"),op("=>",F[2],"top_t_v")])
lines.extend(op("assert",x) for x in a)
cnt=[0,0,0,0]
for d in (3,4):
    for labs in itertools.product(range(d),repeat=9):
        bs=[0,0,0];ch=0
        for k,i in enumerate(labs):
            if i==3:ch+=1
            else:bs[i]|=1<<k
        if (d==4 and not ch) or min(m.bit_count() for m in bs)<2:continue
        f=[op("<",B(i,bs[z]),Q(i) if d==3 else old(i)) for z,i in enumerate(I)]+cuts(bs)
        if d==4:f.append(op("and",*(op("=",B(i,bs[z]),old(i)) for z,i in enumerate(I))))
        lines.append(op("assert",op("or",*f)));cnt[ch]+=1
data=("\n".join(lines)+"\n").encode("ascii")
assert len(a)==162 and cnt==[11508,26460,22680,7560]
assert len(data)==24264605
digest=hashlib.sha256(data).hexdigest()
assert digest=="09f700ef493dfb978c2c87748f08577702171ed1d19487a27860f5c9d2d772ee"
def emit(**kw):print(json.dumps(kw,sort_keys=True),flush=True)
emit(phase="independent_regeneration",bytes=len(data),smt_sha256=digest,assertions=len(a)+sum(cnt),counts=cnt)
del lines
lib=ct.CDLL(ctypes.util.find_library("z3") or "libz3.so.4")
VPtr=ct.c_void_p; U32=ct.c_uint; I32=ct.c_int; Str=ct.c_char_p
def bind(name,ret,args):
    f=getattr(lib,"Z3_"+name);f.restype=ret;f.argtypes=args;return f
cfg_new=bind("mk_config",VPtr,[])
cfg_del=bind("del_config",None,[VPtr])
set_param=bind("set_param_value",None,[VPtr,Str,Str])
ctx_new=bind("mk_context",VPtr,[VPtr])
ctx_del=bind("del_context",None,[VPtr])
solver_new=bind("mk_solver",VPtr,[VPtr])
solver_inc=bind("solver_inc_ref",None,[VPtr,VPtr])
solver_dec=bind("solver_dec_ref",None,[VPtr,VPtr])
solver_load=bind("solver_from_string",None,[VPtr,VPtr,Str])
check=bind("solver_check",I32,[VPtr,VPtr])
reason=bind("solver_get_reason_unknown",Str,[VPtr,VPtr])
get_proof=bind("solver_get_proof",VPtr,[VPtr,VPtr])
ast_str=bind("ast_to_string",Str,[VPtr,VPtr])
version=bind("get_version",None,[ct.POINTER(U32)]*4)
v=[U32() for _ in range(4)];version(*(ct.byref(x) for x in v))
cfg=cfg_new();set_param(cfg,b"proof",b"true");set_param(cfg,b"timeout",b"45000")
ctx=ctx_new(cfg);cfg_del(cfg);solver=solver_new(ctx);solver_inc(ctx,solver)
try:
    start=time.monotonic();solver_load(ctx,solver,data);parsed=time.monotonic()
    emit(phase="parsed",version=[x.value for x in v],proof_enabled=True,parse_seconds=parsed-start)
    result=check(ctx,solver);end=time.monotonic()
    emit(phase="checked",status={-1:"UNSAT",0:"UNKNOWN",1:"SAT"}.get(result,str(result)),check_seconds=end-parsed,total_solver_seconds=end-start,reason=reason(ctx,solver).decode() if result==0 else None)
    if result==-1:
        proof=get_proof(ctx,solver)
        raw=ast_str(ctx,proof) if proof else None
        emit(phase="proof",proof_obtained=bool(raw),proof_bytes=len(raw) if raw else 0,proof_sha256=hashlib.sha256(raw).hexdigest() if raw else None,proof_independently_checked=False,proof_retained=bool(raw) and len(raw)<=40000,proof_text=raw.decode() if raw and len(raw)<=40000 else None)
finally:
    solver_dec(ctx,solver);ctx_del(ctx)
