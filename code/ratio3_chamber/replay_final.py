"""Replay the frozen exact real-arithmetic formula, independent of CEGAR."""
import ctypes as C, hashlib, pathlib, time
p=pathlib.Path(__file__).with_name("final.smt2")
b=p.read_bytes()
assert len(b)==817237
assert hashlib.sha256(b).hexdigest()=="eee0abd78ff286d551773c424fec9cceb842e8183b29a74edc3bfeb594718016"
L=C.CDLL("libz3.so.4")
def bind(n,r,a):
    f=getattr(L,n); f.restype=r; f.argtypes=a; return f
P=C.c_void_p; S=C.c_char_p
cfg=bind("Z3_mk_config",P,[])()
ctx=bind("Z3_mk_context",P,[P])(cfg)
bind("Z3_del_config",None,[P])(cfg)
eval_smt=bind("Z3_eval_smtlib2_string",S,[P,S])
start=time.monotonic()
out=eval_smt(ctx,b"(set-option :timeout 300000)\n"+b+b"(check-sat)\n").decode().strip()
print("EXACT REPLAY",out,"seconds",time.monotonic()-start)
assert out=="unsat", "Replay did not certify UNSAT (UNKNOWN is not a proof)"
bind("Z3_del_context",None,[P])(ctx)
