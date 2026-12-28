"""Exact illustrative witnesses for the wider two-row criterion (not a proof)."""
from itertools import product
def sums(rows):
    ss=[]
    for r in rows:
        z=[0]*(1<<len(r))
        for k in range(1,len(z)):
            g=k&-k; z[k]=z[k^g]+r[g.bit_length()-1]
        ss.append(z)
    return ss
def find(rows):
    ss=sums(rows)
    cuts=[[0 if not k else z[k]-min(r[g] for g in range(len(r)) if k>>g&1) for k in range(len(z))] for r,z in zip(rows,ss)]
    for lab in product(range(4),repeat=11):
        masks=[0]*4
        for g,i in enumerate(lab): masks[i]|=1<<g
        if all(ss[i][masks[i]]>=max(cuts[i][b] for b in masks) for i in range(4)):
            return masks
    raise AssertionError("no EFX witness")
def qualifies(r):
    s=sorted(r);return s[-1]<=2*s[0]+s[1]
base=[list(range(100,110))+[10], [10]+list(range(104,114)), [j*j+1 for j in range(1,12)], [2**j+1 for j in range(1,12)]]
assert [qualifies(r) for r in base]==[True,True,False,False]
assert all(max(r)>3*min(r) for r in base)
print("Wider positive outlier example:",find(base))
zero=[[0]+[1]*10,[1,0]+[1]*9,base[2],base[3]]
assert [qualifies(r) for r in zero]==[True,True,False,False]
print("Wider zero-outlier example:",find(zero))
