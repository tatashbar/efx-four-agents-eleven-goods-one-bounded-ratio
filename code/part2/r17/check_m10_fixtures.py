#!/usr/bin/env python3
"""Exact integer verification of two sharp 10-good threshold obstructions.
No solver dependency. Replays every complete allocation, plus R10 all partials.
"""
from itertools import product
import json
def verify(rows,floors,seed,nlabels=3):
    m=len(rows[0])
    sums=[]
    for row in rows:
        v=[0]*(1<<m)
        for mask in range(1,1<<m):
            bit=mask&-mask
            v[mask]=v[mask^bit]+row[bit.bit_length()-1]
        sums.append(v)
    def floor_ok(bs):
        return all(sums[i][bs[i]]>=floors[i] for i in range(3))
    def efx(bs):
        for i in range(3):
            for j in range(3):
                if i==j: continue
                mm=bs[j]
                while mm:
                    bit=mm&-mm
                    if sums[i][bs[j]^bit]>sums[i][bs[i]]: return False
                    mm^=bit
        return True
    counts={"total":0,"floorFail":0,"efxVeto":0,"success":0}
    pass_masks=[]
    for lab in product(range(nlabels),repeat=m):
        bs=[0,0,0]
        for k,j in enumerate(lab):
            if j<3: bs[j]|=1<<k
        counts["total"]+=1
        if not floor_ok(bs): counts["floorFail"]+=1
        elif not efx(bs): counts["efxVeto"]+=1
        else: counts["success"]+=1; pass_masks.append(bs)
    return {"counts":counts,"pass":pass_masks,"seedFloor":floor_ok(seed),
            "seedEFX":efx(seed),"seedUtilities":[sums[i][seed[i]] for i in range(3)]}
def main():
    R=[[89,10,65,22,3,100,1],[102,10,100,22,3,100,24],[1,10,55,22,3,100,60]]
    rf=[99,125,100]; rs=[3,28,32]
    R10=[[10*x for x in row]+[10000+int(i==j) for j in range(3)] for i,row in enumerate(R)]
    r10f=[10001+10*x for x in rf]
    r10s=[x|(1<<(7+i)) for i,x in enumerate(rs)]
    C=[[8,2,12,2,0,17,1],[5,0,9,4,10,0,3],[0,0,0,0,9,10,2]]
    cf=[16,15,10]; cs=[14,17,32]
    C10=[[100*x+1 for x in row]+[5001+int(i==j) for j in range(3)] for i,row in enumerate(C)]
    c10f=[6605,6504,6003]
    c10s=[x|(1<<(7+i)) for i,x in enumerate(cs)]
    out={"R10_base_complete":verify(R,rf,rs),
         "R10_base_partial":verify(R,rf,rs,4),
         "R10_lift_complete":verify(R10,r10f,r10s),
         "CGM_base_complete":verify(C,cf,cs),
         "CGM_lift_complete":verify(C10,c10f,c10s)}
    expected={"R10_base_complete":(2187,2169,18,0),
              "R10_base_partial":(16384,16359,24,1),
              "R10_lift_complete":(59049,58989,60,0),
              "CGM_base_complete":(2187,2178,9,0),
              "CGM_lift_complete":(59049,59018,31,0)}
    for name,counts in expected.items():
        assert tuple(out[name]["counts"][k] for k in ("total","floorFail","efxVeto","success"))==counts
        assert out[name]["seedFloor"] and out[name]["seedEFX"]
    assert out["R10_base_partial"]["pass"]==[rs]
    for rows,floors,seed in ((R10,r10f,r10s),(C10,c10f,c10s)):
        tops=[row.index(max(row)) for row in rows]
        assert tops==[7,8,9] and all(row.count(max(row))==1 for row in rows)
        assert all(min(row)>0 and floors[i]>max(row) for i,row in enumerate(rows))
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__": main()
