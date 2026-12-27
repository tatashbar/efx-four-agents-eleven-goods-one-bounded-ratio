"""Exact integer regression checks; no solver needed.
The CGM matrix is their Theorem 21 example, not a new obstruction.
"""
from itertools import product, combinations
from pathlib import Path
import json
HERE = Path(__file__).parent
def sums(V):
    m=len(V[0]); out=[]
    for row in V:
        s=[0]*(1<<m)
        for mask in range(1,len(s)):
            g=mask&-mask
            s[mask]=s[mask^g]+row[g.bit_length()-1]
        out.append(s)
    cuts=[[max((s[A^(1<<k)] for k in range(m) if A>>k&1), default=0) for A in range(1<<m)] for s in out]
    return out,cuts
def partitions(m,n):
    for labels in product(range(n),repeat=m):
        M=[0]*n
        for g,j in enumerate(labels): M[j]|=1<<g
        yield tuple(M)
def efx(M,S,R):
    return all(S[i][M[i]]>=max(R[i][q] for q in M) for i in range(len(M)))
def examine(V,old):
    S,R=sums(V)
    assert efx(old,S,R)
    floors=tuple(S[i][old[i]] for i in range(len(V)))
    full=[M for M in partitions(len(V[0]),len(V)) if efx(M,S,R)]
    paircounts=[sum(all(S[i][M[i]]>=floors[i] for i in I) for M in full) for I in combinations(range(len(V)),2)]
    allcount=sum(all(S[i][M[i]]>=floors[i] for i in range(len(V))) for M in full)
    return S,R,floors,full,paircounts,allcount
V=[[8,2,12,2,0,17,1],[5,0,9,4,10,0,3],[0,0,0,0,9,10,2]]
old=(14,17,32)
S,R,floors,full,pairs,all3=examine(V,old)
assert floors==(16,15,10) and len(full)==21 and pairs==[2,13,4] and all3==0
print("CGM example:",floors,len(full),pairs,all3)
V2=[[1024*v+128*int(bool(old[i]&(1<<g)))+(1<<g) for g,v in enumerate(row)] for i,row in enumerate(V)]
S,R,floors,full,pairs,all3=examine(V2,old)
assert all(len(set(s))==128 for s in S)
assert floors==(16782,15633,10400) and len(full)==18 and pairs==[2,11,4] and all3==0
print("positive generic CGM perturbation:",floors,len(full),pairs,all3)
for name in ("source2_quad","sink_323"):
    c=json.loads((HERE/(name+"_certificate.json")).read_text())
    p=json.loads((HERE/(name+"_positive_control.json")).read_text())
    S,R,floors,full,pairs,all3=examine(p["V"],tuple(c["old"]))
    selected=[M for M in full if all(S[i][M[i]]>=floors[i] for i in c["protected"])]
    hit=0
    for M in c["masks"]:
        E=efx(M,S,R)
        weak=all(S[i][M[i]]>=floors[i] for i in c["protected"])
        full_case=(M[0]|M[1]|M[2])==(1<<len(p["V"][0]))-1
        strict=any(S[i][M[i]]>floors[i] for i in c["protected"])
        hit+=bool(E and weak and (full_case or strict))
    assert len(full)==p["full"] and len(selected)==p["good"] and hit==p["cert_hits"]
    print(name,"exact positive control:",floors,"complete",len(full),"protected",len(selected),"certificate hits",hit)
V3=[[11+j for j in range(1,12)],[j*j+1 for j in range(1,12)],[(12-j)**3+1 for j in range(1,12)],[2**j+1 for j in range(1,12)]]
assert [max(r)<=2*min(r) for r in V3]==[True,False,False,False]
assert len(set(zip(*V3)))==11
assert all(any(a*b0!=b*a0 for a,b in zip(V3[i],V3[k])) for i,k in combinations(range(4),2) for a0,b0 in [(V3[i][0],V3[k][0])])
S,R=sums(V3)
good=next(M for M in partitions(11,4) if efx(M,S,R))
print("one-bounded hypothesis-separation example: complete EFX witness",good)
print("All exact regression checks passed.")

