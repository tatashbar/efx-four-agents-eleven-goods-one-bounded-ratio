#!/usr/bin/env python3
# Independent replay of frozen extra-V U1 logical assertions.
# Reimplementation of the independent JS byte reconstruction; no worker generator imported.
import itertools, ctypes as ct, ctypes.util, hashlib, json, time, re
I=("e","n","t")
G=("u","v1","v2","h1","h2","l","a","b","p")
def mask(*gs): return sum(1<<G.index(g) for g in gs)
U,V,H,L,T,P=mask("u"),mask("v1","v2"),mask("h1","h2"),mask("l"),mask("a","b"),mask("p")
E,N,K,W,F,R=U|L,V|H,U|P,U|mask("h1"),V|P,U|V|H|L|P
old=[E,N,T]
def op(o,*a): return "("+o+" "+" ".join(a)+")"
def B(i,m): return "0" if m==0 else f"sum_{i}_{m:03x}"
def C(i,g): return B(i,mask(g))
def Q(i): return "theta_"+i
def cuts(bs):
    return [op(">",B(i,bs[j]^(1<<k)),B(i,bs[h]))
            for h,i in enumerate(I) for j in range(3)
            if h!=j and bs[j].bit_count()>=3
            for k in range(9) if bs[j]&(1<<k)]
lines=["(set-logic QF_LRA)"]
for i in I:
    lines += [f"(declare-const {i}_{g} Real)" for g in G]
    lines += [f"(declare-const {Q(i)} Real)"]
    for m in range(1,512):
        xs=[i+"_"+g for k,g in enumerate(G) if m&(1<<k)]
        lines.append(f"(define-fun {B(i,m)} () Real {xs[0] if len(xs)==1 else op('+',*xs)})")
base=[]
def A(x):base.append(x)
def gt(i,x,y):A(op(">",B(i,x),B(i,y)))
def ge(i,x,y):A(op(">=",B(i,x),B(i,y)))
def low(i,x):A(op("<",B(i,x),Q(i)))
for i in I:
    for g in G:
        A(op(">",C(i,g),"0"));A(op(">",Q(i),C(i,g)))
for i,g0 in (("t","a"),("n","b")):
    for g in G:
        if g!=g0:A(op(">",C(i,g0),C(i,g)))
gt("e",mask("h1"),mask("h2"))
branches=[]
for g0 in ("u","h1"):
    terms=[op(">",C("e",g0),C("e",g)) for g in G if g!=g0]
    terms.extend(op("<",B("t",mask("a",g)),Q("t")) for g in G if g not in ("a","b",g0))
    branches.append(op("and",*terms))
A(op("or",*branches))
for i,x in zip(I,old):A(op(">=",B(i,x),Q(i)))
for bad in cuts(old):A(op("not",bad))
for i,x,y in (("e",T,E),("e",E,N),("n",N,E),("n",N,T),("t",T,E),("t",T,N),("n",K,N),("e",W,T),("t",F,T)):gt(i,x,y)
for i in ("e","t"):
    low(i,N);low(i,K);A(op(">",op("*","2",Q(i)),B(i,R)))
for i,x,y in (("e",L,P),("e",U,V),("t",V,U),("t",P,H),("t",P,L),("n",H,P),("n",P,L)):gt(i,x,y)
for g in ("a","b"):
    for i,x,y in (("e",U,mask(g)),("e",mask(g),L),("t",V,mask(g)),("t",mask(g),P)):gt(i,x,y)
    ge("n",N,mask(g,"p"))
low("e",F)
for x,y in ((N,T|L),(N,T|mask("h2")),(P,mask("a","l")),(P,mask("a","h2"))):gt("n",x,y)
for g in ("v1","v2"):gt("t",mask(g,"p"),mask("a"))
lines.extend(op("assert",x) for x in base)
cnt=[0,0,0,0]
for d in (3,4):
    for labels in itertools.product(range(d),repeat=9):
        bs=[0,0,0];c=0
        for k,i in enumerate(labels):
            if i==3:c+=1
            else:bs[i]|=1<<k
        if (d==4 and c==0) or min(x.bit_count() for x in bs)<2:continue
        f=[op("<",B(i,bs[j]),Q(i) if d==3 else B(i,old[j])) for j,i in enumerate(I)]
        f.extend(cuts(bs))
        if d==4:f.append(op("and",*(op("=",B(i,bs[j]),B(i,old[j])) for j,i in enumerate(I))))
        lines.append(op("assert",op("or",*f)));cnt[c]+=1
data=("\n".join(lines)+"\n").encode("ascii")
assert len(base)==122 and cnt==[11508,26460,22680,7560]
assert len(data)==23916942
digest=hashlib.sha256(data).hexdigest()
assert digest=="f580d9fc8049e00c2b8ba3e605258c4c8bad8dd17a0a44211e815c34a4adcf39"
def emit(**kw):print(json.dumps(kw,sort_keys=True),flush=True)
emit(phase="independent_regeneration",bytes=len(data),smt_sha256=digest,assertions=len(base)+sum(cnt),counts=cnt)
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
        emit(phase="proof",proof_obtained=bool(raw),proof_bytes=len(raw) if raw else 0,proof_sha256=hashlib.sha256(raw).hexdigest() if raw else None,proof_independently_checked=False,proof_retained=False,retention_reason="read-only execution profile; hash/size only")
finally:
    solver_dec(ctx,solver);ctx_del(ctx)
