#!/usr/bin/env python3
"""Regenerate the three linear systems of the last region of the one-row theorem.
No solver is called. --input-dir is this folder; --old-formula is the formula
code/ratio3_chamber/final.smt2 of Part I, from which the first system is made.
The two common-p generators are exact text transforms of frozen ratio3 sources.
The output hashes and lengths are checked before writing each formula.
"""
import argparse
import hashlib
import runpy
from pathlib import Path

PREFIX = "efx_sat3_"
OLD_HASH = "eee0abd78ff286d551773c424fec9cceb842e8183b29a74edc3bfeb594718016"

def verify(data, expected, size=None):
    assert hashlib.sha256(data).hexdigest() == expected, (len(data), hashlib.sha256(data).hexdigest())
    if size is not None:
        assert len(data)==size, (len(data),size)
    return data

def read_transform(inp, name, digest):
    file = inp / (PREFIX+name)
    verify(file.read_bytes(),digest)
    return runpy.run_path(str(file),run_name="static_transform")["transform"]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input-dir",type=Path,required=True)
    p.add_argument("--old-formula",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    a=p.parse_args()
    inp=a.input_dir
    out=a.output_dir
    out.mkdir(parents=True,exist_ok=True)
    old=verify(a.old_formula.read_bytes(),OLD_HASH,817237)
    transform=read_transform(inp,
        "POSITIVE_SPREAD_SUM_THREE_MIN_SELECTED_N_STATIC_TRANSFORM.py",
        "95950f68342379299ca7cdd78e941b1741c35aeda707fb244f7c7dac7df22390")
    smt=verify(transform(old),"aada803103013be1ffc802e5fc6b4208c3e5834f987f12a3ab7e5a90ee0e9663",831796)
    assert smt.count(b"(assert ")==1246
    (out/"sum3_selected_n.smt2").write_bytes(smt)
    print("sum3_selected_n.smt2",len(smt),hashlib.sha256(smt).hexdigest())
    transform=read_transform(inp,
        "POSITIVE_SPREAD_SUM_THREE_MIN_COMPACT_COMMON_P_STATIC_TRANSFORM.py",
        "a4f27484b65a7f96e52c00a70e08b52aa09a626c263181d61652c9f9e78ce5c2")
    cases=[
        ("334","MIXED334_COMMON_SINGLETON_COMPACT_STRONG_MAX_STATIC_PREP.py",
         "6dff514fe511a4103606871138230a8a945b39614fb28843f1636f1364f12371",
         "8bb5d8b5adef8c34e94b5d95096756fd877522338e73f448558b347fca037c28",
         "c4bc2c8aeb0af6171777a4d1014ad5721c8a669b99b285f314a08c989969890f",2166908,4561),
        ("344","MIXED344_COMMON_SINGLETON_COMPACT_UNIVERSAL_RICH_STATIC_PREP.py",
         "df37622e1b1983887e3236d7c5e5f4c9daa7bd79059ccb891471183455ace2a5",
         "81ad25e0bab21acdfb4a26c0dd8d915e8a685a7a11ebbfcacae06b0596c9c47b",
         "13c99a05746249fd3fb859464e1bfe4928d4776e5a2e5e89199dda1e2c3da31f",3586212,6698),
    ]
    for shape,name,oldhash,genhash,smthash,size,count in cases:
        old=verify((inp/(PREFIX+name)).read_bytes(),oldhash)
        gen=verify(transform(old.decode(),shape).encode(),genhash)
        (out/("sum3_common"+shape+"_generator.py")).write_bytes(gen)
        # The generator only constructs text. The alternate
        # module name suppresses its command-line main. There is NO solver.
        ns={"__name__":"static_generator"}
        exec(compile(gen,"sum3_common"+shape+"_generator.py","exec"),ns)
        text,_,_=ns["n_specific"](shape)
        data=verify(text.encode(),smthash,size)
        assert data.count(b"(assert ")==count
        (out/("sum3_common"+shape+".smt2")).write_bytes(data)
        print("sum3_common"+shape+".smt2",len(data),hashlib.sha256(data).hexdigest())
    print("PASS: three exact necessary SMT inputs regenerated. No solver called.")
if __name__=="__main__":
    main()
