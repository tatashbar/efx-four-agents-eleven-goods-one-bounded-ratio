"""Part VI, Chapter 76: the algorithm of three_level_goods_scheduler.py on 3168 profiles.
A check of examples, not a proof. Only the standard library; exact arithmetic.
"""
import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from three_level_goods_scheduler import solve,is_efx
from fractions import Fraction as F
from random import Random
r=Random(20261231)
pairs=[(F(3,2),F(7,4)),(F(4,3),F(9,4)),(F(7,4),F(5,2)),(F(2),F(3)),(F(9,4),F(5,2)),(F(9,4),F(13,4)),(F(11,4),F(3)),(F(11,4),F(7,2)),(F(5),F(11,2)),(F(25,4),F(29,4)),(F(10001,2),F(10003,2))]
k=0
for M,H in pairs:
    assert 1<M<H<=M+1
    for n in range(1,9):
        for m in range(0,35,3):
            for _ in range(3):
                V=[[r.choice((F(1),M,H)) for __ in range(m)] for i in range(n)]
                A=solve(V,M,H)
                assert is_efx(V,A)
                k+=1
print(f"Common levels: {k} deterministic exact rational profiles passed.")
