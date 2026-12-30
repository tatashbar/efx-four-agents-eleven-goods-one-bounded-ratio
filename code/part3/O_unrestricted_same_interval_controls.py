#!/usr/bin/env python3
"""Fixed bounded exact controls for unrestricted personalized bivalued EFX+PO.
The universal theorem is analytic; the controls enumerate all physical allocations
and all admissible markings on the stated finite profiles. No solver or randomness.
"""
from fractions import Fraction as Q
from efx_RETAINED_C_F_G_K_M_O_REPLICATION import (tables,allocations,bits,valid_loads,is_efx,own,strict_dom)

def check():
    examples=[
      ((Q(21,10),Q(11,5),Q(29,10)),((0,2,4),(1,2,5),(0,3,5)),6),
      ((Q(101,100),Q(11,10),Q(19,10)),((0,1,4),(1,2,5),(0,3,4)),6),
      ((Q(31,10),Q(16,5),Q(33,10),Q(39,10)),((0,2,4),(0,1,5),(1,3,4),(2,3,6)),7),
      ((Q(6,5),Q(13,10),Q(27,10),Q(14,5)),((0,1,6),(1,2,3),(0,4,5),(2,4,6)),7),
      ((Q(11,10),Q(12,10),Q(13,10)),((0,1,2,3),(1,2,3,4),(2,3,4,5)),6),
    ]
    for ratios,H,m in examples:
        rows,v,c=tables([[r if j in hi else 1 for j in range(m)] for r,hi in zip(ratios,H)])
        n=len(rows); best=None; winner=None; count=0; num_bests=0
        for A in allocations(rows,v,c,efx=False,nonempty=True):
            for P in range(1<<n):
                load=valid_loads(rows,ratios,A,bits(P))
                if load is None:continue
                count+=1
                if best is None or load>best: best=load;winner=(A,P);num_bests=1
                elif load==best: num_bests+=1
        assert winner is not None
        A,P=winner;assert is_efx(v,c,A)
        u=own(v,A);assert not any(strict_dom(own(v,B),u) for B in allocations(rows,v,c,u,efx=False))
        print("ratios",*[str(x) for x in ratios],"valid marked states",count,"lex maximizers",num_bests,"winner masks",A,"P",P,"effective",tuple(map(str,best)),"PASS")
    print("All unrestricted same-interval fixed controls PASS; these are not the universal proof.")
if __name__=='__main__': check()
