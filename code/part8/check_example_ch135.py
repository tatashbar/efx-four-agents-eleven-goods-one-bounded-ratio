#!/usr/bin/env python3
"""Part VIII, Chapter 135: the example in which a partial division cannot be completed.

All assignments of eight goods to three agents or to nobody are tried, and the two complete
EFX allocations printed in the chapter, for four and for five agents, are checked.

It uses exact numbers and no solver, and it checks examples. It is not a proof.
"""
# checks the example of Chapter 135 exactly: the three helpers, the offer S={u,v}, all 4^8 allocations of the other eight goods
# (each good to e, t, n or to nobody), and the complete allocations of ten and eleven goods printed in the chapter.
from itertools import product
G=['a1','a2','b','h','x','y','z','g','u','v']
V={'e':[495,495,10,1005,110,110,10,5,1000,5],'t':[.5,.5,1,1000,1,1,520,490,999,1],'n':[375,375,10,20,300,300,600,500,10,1200]}
V={k:[int(2*c) for c in r] for k,r in V.items()}
val=lambda r,S:sum(V[r][G.index(s)] for s in S)
cut=lambda r,S:max((val(r,S)-V[r][G.index(s)] for s in S),default=0)
S=['u','v'];R=G[:8];H='etn';cnt=comp=0
for a in product(range(4),repeat=8):
    B=[[R[i] for i in range(8) if a[i]==k] for k in range(3)]
    if all(val(H[k],B[k])>=max([cut(H[k],S)]+[cut(H[k],B[j]) for j in range(3) if j!=k]) for k in range(3)):
        cnt+=1;free=[R[i] for i in range(8) if a[i]==3];comp+=not free;print(B,'unallocated',free)
print('EFX with all comparisons with S:',cnt,'complete:',comp)
# five agents: p added, two agents c with markers 100,100 and tails 1, p=401/2 in units of 1, and p=3000 for the helpers
M=G+['p'];U={k:dict(zip(G,r),p=2*3000) for k,r in V.items()}
c={g:2 for g in G};c['u']=c['v']=200;c['p']=401
U['c1']=U['c2']=c
A={'c1':['p'],'c2':['u','b','y'],'e':['h','x'],'t':['g','z'],'n':['v','a1','a2']}
def efx(A):
    for i in A:
        o=sum(U[i][g] for g in A[i])
        for j in A:
            if j!=i:
                for g in A[j]:
                    if o<sum(U[i][q] for q in A[j] if q!=g): print('fails',i,j,g);return False
    return sorted(sum(A.values(),[]))
print('five agents, complete EFX:',efx(A)==sorted(M))
A4={k:v for k,v in A.items() if k!='c1'};print('four agents, complete EFX:',efx(A4)==sorted(G))
