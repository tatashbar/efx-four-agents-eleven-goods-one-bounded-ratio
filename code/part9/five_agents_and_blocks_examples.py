#!/usr/bin/env python3
"""Part IX, Chapters 156 and 157: examples that show where three methods for five additive
agents stop, and examples on the utilities of a given division. They are not examples without
an EFX allocation. The result is printed as JSON.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
from itertools import product, combinations
from fractions import Fraction
from hashlib import sha256
import json, sys

def ints(rows):
    # Twice each input is an integer in all examples of this kind.
    assert all((Fraction(str(x))*2).denominator == 1 for row in rows for x in row)
    return [[int(Fraction(str(x))*2) for x in row] for row in rows]

def setup(goods, rows):
    return [{g: v for g,v in zip(goods,row)} for row in rows]

def util(V, i, bundle):
    return sum(V[i][g] for g in bundle)

def check(V, labels, free=""):
    active=[i for i,a in enumerate(labels) if a is not None]
    physical="".join(labels[i] for i in active)+free
    assert len(physical)==len(set(physical)), labels
    vals={i:util(V,i,labels[i]) for i in active}
    bad=[]; count=0; minima={}
    for i in active:
        margins=[]
        for j in active:
            if i==j: continue
            for g in labels[j]:
                margin=vals[i]-util(V,i,labels[j].replace(g,"",1))
                count+=1; margins.append(margin)
                if margin<0: bad.append((i,j,g,margin))
        for g in free:
            margin=vals[i]-V[i][g]
            count+=1; margins.append(margin)
            if margin<0: bad.append((i,"free",g,margin))
        minima[i]=min(margins) if margins else None
    return {"checks":count,"bad":bad,"own":[vals.get(i) for i in range(len(labels))],
            "min_margin":minima}

def exact(V, labels, free="", expected_bad=()):
    result=check(V,labels,free)
    assert result["bad"]==list(expected_bad), (labels,result)
    return result

def selector(V, goods, floors, marker_row, first, second, fixed_marker,
             ordinary_orientations):
    """Explicitly enumerate all tail-to-low-row/free assignments in stated domain.

    Both ordinary orientations are tested. If fixed_marker=False, the q-bearing
    named helper may also receive residual atoms. Otherwise q stays singleton.
    All active outgoing deletion cuts and all charity atoms are checked.
    """
    assert marker_row not in (first,second)
    tested=valid=0; best=None; argmax=[]
    for high,tracker in ordinary_orientations:
        residual="".join(g for g in goods if g not in tracker and g not in "pq")
        assert len(residual)==6
        choices=[first,second,-1] if fixed_marker else [first,second,marker_row,-1]
        # For the unconstrained bundles in two of the examples,
        # its old floor exceeds its entire potential nonmarker stock. Thus
        # every feasible state must contain q at marker_row; no omitted case.
        if not fixed_marker:
            assert util(V,marker_row,residual)<floors[marker_row]
        for dest in product(choices, repeat=len(residual)):
            tested+=1
            labels=[None]*len(V); labels[high]=tracker
            for j in (first,second,marker_row): labels[j]="q" if j==marker_row else ""
            free=""
            for g,j in zip(residual,dest):
                if j==-1: free+=g
                else: labels[j]+=g
            if any(util(V,i,labels[i])<f for i,f in floors.items()): continue
            cr=check(V,labels,free)
            if cr["bad"]: continue
            valid+=1
            key=(util(V,first,labels[first]),util(V,second,labels[second]))
            if best is None or key>best: best=key; argmax=[]
            if key==best: argmax.append((labels,free))
    return {"enumerated":tested,"feasible":valid,"lex_max":best,"argmax":argmax}

def maxpair(V,i,goods):
    vals=[(util(V,i,''.join(p)),''.join(p)) for p in combinations(goods,2)]
    return max(x[0] for x in vals),[p for v,p in vals if v==max(x[0] for x in vals)]

G="pqahbduvxwz"
rows=[
[100,2,1,25,40,40,41,41,50,26,1],
[104,5,30,5,38,38,51,20,52,10,5],
[40,35,12,.5,6,6,20,6,22,1,.5],
[40,30,11,1,4,4,16,6,18,2,1],
[101,100,1,1,1,1,1,1,1,1,1]]
def first_fixture():
    V=setup(G,ints(rows))
    old=["ahbd",None,"uv","xwz","q"]
    current=["hbd",None,"ax","uvw","q"]
    sole=["hbd","p","xvwz","au","q"]
    full=["xvw","hbdz","au","q","p"]
    sel=selector(V,G,{2:52,3:42,4:200},4,2,3,False,[(0,"hbd"),(1,"abd")])
    assert sel["lex_max"]==(68,48)
    assert all(x[0][0] is not None and set(x[0][2])==set("ax") and set(x[0][3])==set("uvw") for x in sel["argmax"])
    J,choices=maxpair(V,1,"auxvwz")
    assert J==206 and choices==["ux"], (J,choices)
    assert util(V,2,"avwz")<52 and util(V,3,"avwz")<42
    return {"old":exact(V,old),"current":exact(V,current,"z"),
        "sole_i_veto":exact(V,sole,expected_bad=[(0,2,"z",-24)]),
        "ordinary_full":exact(V,full),"selector":sel,
        "maximum_pair":[J,choices],"complement_funds":[util(V,2,"avwz"),util(V,3,"avwz")]}

def second_fixture():
    RR=[r[:] for r in rows]; RR[1]=[111,5,60,2,40,40,50,45,45,1,1]
    V=setup(G,ints(RR))
    old=["ahbd",None,"uv","xwz","q"]
    current=["hbd",None,"ax","uvw","q"]
    sole=["hbd","p","xvwz","au","q"]
    full=["p","abd","xu","q","vwzh"]
    sel=selector(V,G,{2:52,3:42,4:200},4,2,3,False,[(0,"hbd"),(1,"abd")])
    assert sel["lex_max"]==(68,48)
    J,choices=maxpair(V,1,"auxvwz")
    assert J==220 and choices==["au"]
    E="xvw"; C="hbdauz"
    mu_k=max(util(V,1,E.replace(g,"")) for g in E)
    mask_checks=[]
    for K in [2,3]:
        mu_K=max(util(V,K,E.replace(g,"")) for g in E)
        # All 62 nonempty proper oriented splits of residual six goods.
        funded=[]
        for bits in product([0,1],repeat=6):
            X="".join(c for c,b in zip(C,bits) if b)
            Y="".join(c for c,b in zip(C,bits) if not b)
            if not X or not Y: continue
            if util(V,1,X)>=mu_k and util(V,K,Y)>=mu_K: funded.append([X,Y])
        assert not funded
        mask_checks.append({"endpoint":K,"mu_k":mu_k,"mu_endpoint":mu_K,
                            "oriented_nonempty_splits":62,"funded":funded})
    return {"old":exact(V,old),"current":exact(V,current,"z"),
        "sole_i_veto":exact(V,sole,expected_bad=[(0,2,"z",-24)]),
        "ordinary_full_and_smaller_pure4":exact(V,full),"selector":sel,
        "maximum_pair":[J,choices],"six_pool":mask_checks}

def third_fixture():
    goods="pqahbdgrsxz"
    V=setup(goods,ints([
        [100,2,1,30,40,31,40,35,30,1,1],
        [100,2,50,20,30,30,45,40,1,1,1],
        [101,100,1,1,30,25,55,20,20,1,1],
        [60,35,20,1,3.5,3,3,3,3,20,1],
        [50,40,25,1,2,2,.5,11,12,10,10]]))
    old=["ahbd",None,"gr","q","xsz"]
    current=["hbd",None,"q","ax","rsz"]
    appended=["hbd",None,"q","ax","grsz"]
    full=["p","abd","q","xhg","rsz"]
    # Explicit smaller-carrier proof using ORIGINAL bare plus retired h.
    smaller=["p","abd","grh","q","xsz"]
    sel=selector(V,goods,{2:150,3:70,4:64},2,3,4,True,[(0,"hbd"),(1,"abd")])
    assert sel["lex_max"]==(80,66)
    # B's full W+z and k's best proper W+z triple don't cover P pair cuts.
    P="grs"; WZ="hbdz"
    muB=max(util(V,2,P.replace(g,"")) for g in P)
    muK=max(util(V,1,P.replace(g,"")) for g in P)
    MB=util(V,2,WZ)
    MK=max(util(V,1,WZ.replace(g,"")) for g in WZ)
    assert MB<muB and MK<muK
    J,choices=maxpair(V,1,"axzgrs")
    assert choices==["ag"] and J==190
    for j in [3,4]:
        assert util(V,j,"hxz")<max(util(V,j,"abd".replace(g,"")) for g in "abd")
    return {"old":exact(V,old),"current":exact(V,current,"g"),
        "append_sole_i_veto":exact(V,appended,expected_bad=[(0,4,"z",-8)]),
        "ordinary_full_and_smaller_pure4":exact(V,full),
        "alternate_original_bare_plus_h":exact(V,smaller),
        "selector":sel,"B_Wz_vs_cut":[MB,muB],"k_max_triple_vs_cut":[MK,muK],
        "maximum_pair":[J,choices]}

def enumerate_complete(V,goods):
    for who in product(range(len(V)),repeat=len(goods)):
        labels=["".join(g for g,j in zip(goods,who) if j==i) for i in range(len(V))]
        own=tuple(util(V,i,b) for i,b in enumerate(labels))
        yield labels,own

def dominates(v,w,strict=False):
    return all(x>=y for x,y in zip(v,w)) and (not strict or any(x>y for x,y in zip(v,w)))

def hierarchy_fixture(goods,rows,seed,witness=None,expected_floor_count=None):
    V=setup(goods,rows)
    all_a=list(enumerate_complete(V,goods))
    seedu=tuple(util(V,i,b) for i,b in enumerate(seed))
    initial=exact(V,seed)
    feasible=[(a,v) for a,v in all_a if dominates(v,seedu)]
    if expected_floor_count is not None: assert len(feasible)==expected_floor_count,(seed,feasible)
    records=[]
    for a,v in feasible:
        efx=not check(V,a)["bad"]
        po=not any(dominates(w,v,True) for _,w in feasible)
        records.append({"labels":a,"utility":v,"EFX":efx,"PO":po})
    assert not any(x["EFX"] and x["PO"] for x in records)
    assert any(x["PO"] for x in records)
    if witness is None:
        witness=next(a for a,v in all_a if not check(V,a)["bad"] and not any(dominates(w,v,True) for _,w in all_a))
    wr=exact(V,witness)
    wv=tuple(util(V,i,b) for i,b in enumerate(witness))
    assert not any(dominates(v,wv,True) for _,v in all_a)
    return {"assignments":len(all_a),"seed":seed,"seed_EFX":initial,
            "floor_preserving":records,"ordinary_EFX_PO":witness,"ordinary_check":wr}

def hierarchy():
    # strict common-priority width5: deterministic per-row binary perturbation.
    strict=[[64*x+2**j for j,x in enumerate(row)] for row in [[60,70,42,41,10],[101,102,80,13,12]]]
    strict_original=[[64*x+2**j for j,x in enumerate(row)] for row in [[60,70,41,42,10],[101,102,80,13,12]]]
    for row in strict+strict_original: assert len({sum(x for x,b in zip(row,bits) if b) for bits in product([0,1],repeat=5)})==32
    # Verify all stated numerical hierarchy gaps for both multiblock examples.
    common=[[100000,10000,1000,50,20,25],[10000,100000,1000,50,30,35],[1000,10000,10000,10,20,40]]
    for row in common:
        sums=sorted(set(sum(x for x,b in zip(row[:3],bits) if b) for bits in product([0,1],repeat=3)))
        assert min(b-a for a,b in zip(sums,sums[1:]))>sum(row[3:])
    arbitrary=[[64,8,4,16,32,2,1],[1,64,32,8,4,16,2],[2,64,64,32,4,8,16]]
    ar_goods="abcxyzd"
    ords=[["a","y","x","bc","z","d"],["bc","z","x","y","d","a"],["bc","x","d","z","y","a"]]
    for vr,order in zip(arbitrary,ords):
        val=dict(zip(ar_goods,vr))
        for j,block in enumerate(order):
            sums=sorted(set(sum(val[g] for g,b in zip(block,bits) if b) for bits in product([0,1],repeat=len(block))))
            assert min(b-a for a,b in zip(sums,sums[1:]))>sum(val[g] for later in order[j+1:] for g in later)
    return {
        "strict_common_width5_original_matrix":hierarchy_fixture("abcde",strict_original,["ab","cde"],expected_floor_count=3),
        "strict_common_width5_common_singleton_order_variant":hierarchy_fixture("abcde",strict,["ab","cde"],expected_floor_count=3),
        "weak_local_width4_cross_cardinality_tie":hierarchy_fixture("abcd",[[11,9,20,15],[7,6,11,10]],["ab","cd"],["ac","bd"],2),
        "weak_local_width4_same_cardinality_ties":hierarchy_fixture("abcd",[[5,6,4,8],[10,3,10,12],[2,10,3,10]],["ab","c","d"],["ac","d","b"],3),
        "weak_common_width3_multiblock":hierarchy_fixture("abcxyz",common,["ayz","bx","c"],["ax","bz","cy"],2),
        "weak_arbitrary_priority_width2":hierarchy_fixture(ar_goods,arbitrary,["ax","bzy","cd"],["ay","bz","cdx"],2)}

def main():
    results={"python":sys.version.split()[0],"scope":"examples only; nothing is claimed about examples without an EFX allocation",
             "max_residual_pair":first_fixture(),"six_pool_split_lock":second_fixture(),
             "other_original_q":third_fixture(),"hierarchy_PO_nonloss":hierarchy()}
    print(json.dumps(results,indent=2,sort_keys=True))
    print("all examples passed",file=sys.stderr)
if __name__=="__main__": main()
