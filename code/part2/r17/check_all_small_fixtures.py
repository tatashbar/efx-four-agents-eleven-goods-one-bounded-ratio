#!/usr/bin/env python3
"""Exact finite fixture checks for R17. Python 3 standard library only.
All calculations are integer-valued, including weighted coverage feature unions.
By default verify the small base and representative lifted instances exhaustively.
The parametric lift proofs in the paper establish arbitrary n,m; enumeration is not
a substitute for those proofs. No SMT solver is imported.
"""
from itertools import product
from collections import Counter
import json

def additive_tables(rows):
    if not rows:return []
    m=len(rows[0]); tables=[]
    for r in rows:
        z=[0]*(1<<m)
        for b in range(1,1<<m):
            a=b&-b; z[b]=z[b^a]+r[a.bit_length()-1]
        tables.append(z)
    return tables

def coverage_table(items):
    # Each item is dict(feature_name:positive integer feature weight).
    m=len(items); z=[]
    for mask in range(1<<m):
        union={}
        for g,features in enumerate(items):
            if mask>>g&1:
                for f,w in features.items():
                    if f in union: assert union[f]==w
                    union[f]=w
        z.append(sum(union.values()))
    return z

def masks_from_owner(labels,n):
    b=[0]*n
    for g,i in enumerate(labels):
        if i<n: b[i]|=1<<g
    return b

def check(name, tables, floors, old, enumerate_complete=True):
    n=len(tables); m=(len(tables[0])-1).bit_length()
    def owns(bs):return [tables[i][bs[i]] for i in range(n)]
    def floorok(bs):return all(x>=y for x,y in zip(owns(bs),floors))
    def ef(bs):
        own=owns(bs)
        for i in range(n):
            for j in range(n):
                if i==j:continue
                mask=bs[j]
                while mask:
                    bit=mask&-mask;mask^=bit
                    if tables[i][bs[j]^bit]>own[i]:return False
        return True
    assert floorok(old) and ef(old), (name,old,owns(old))
    tops=[]
    for t in tables:
        mx=max(t[1<<j] for j in range(m))
        tops.append([j for j in range(m) if t[1<<j]==mx])
    out={"name":name,"n":n,"m":m,"seed_masks":old,"seed_utilities":owns(old),
         "singleton_maximizers":tops,"seed_literal_EFX":True}
    if enumerate_complete:
        counts=Counter()
        for labels in product(range(n),repeat=m):
            bs=masks_from_owner(labels,n);counts["complete"]+=1
            if not floorok(bs):counts["floor_fail"]+=1
            elif not ef(bs):counts["literal_veto"]+=1
            else:counts["success"]+=1
        out["counts"]=dict(counts)
        assert counts["success"]==0,name
    print(json.dumps(out,sort_keys=True))
    return out

base7=[[100,10,1,1,120,1,1],[1,1,100,10,1,120,1],
       [1,1,100,1,120,1,30],[100,1,1,1,1,120,30]]
base9=[[100,10,1,1,60,60,1,1,1],[1,1,100,10,1,1,60,60,1],
       [1,1,100,1,60,60,1,1,30],[100,1,1,1,1,1,60,60,30]]
for nmax in (1000,1021):
    mat=[[890,100,650,220,30,1000,10],[1020,100,1000,220,30,nmax,240],
         [10,100,550,220,30,1000,600]]
    check("n3 arbitrary floors repeated top "+str(nmax),additive_tables(mat),[990,1250,1000],[3,28,32])
check("n3 strict exact-two tops",additive_tables([[10000,0,5100,5100,50,300,50,5],
      [10000,9900,0,0,5,150,150,250],[0,10000,5025,5025,5,5,5,150]]),
      [10050,10200,10050],[17,98,12])
check("n3 strict common unique top",additive_tables([
      [1000,10,1,1,40,1,510,510,1],[1000,1,950,47,17,15,500,500,30],
      [1000,1,900,300,1,1,605,605,40]]),[1010,1029,1210],[3,60,192])
check("n4 arbitrary floor base",additive_tables(base7),[110,110,120,120],[3,12,16,32])
check("n4 strict floor base",additive_tables(base9),[110,110,120,120],[3,12,48,192])

def coverage_base(n,mode):
    # mode ordinary: forced singleton guards; unique: forced PAIR guards;
    # weak: one buffer pair + forced singleton chain with terminal tie.
    assert mode in ("ordinary","unique","weak") and n>=2
    if mode=="weak":assert n>=3
    k=n-2
    m=5+(k if mode=="ordinary" else 2*k if mode=="unique" else k+1)
    M=m+1
    orig=[]
    for i in range(2):
        own=i; opp=1-i; a=[]
        for j in range(5):
            if j==own:features={"G":1000,"P":101}
            elif j==opp:features={"B":100,"Z":1000}
            elif j in (2,3):features={"B":100}
            else:features={"G":1000}
            a.append({**features,f"private{j}":1})
        for j in range(5,m):
            if i==1:w=1
            elif mode=="ordinary":w=3000
            elif mode=="unique":w=1000
            elif j in (5,6):w=1000
            elif j==7:w=3001
            else:w=3000
            a.append({f"private{j}":w})
        orig.append(coverage_table(a))
    floors=[1203,1203];seed=[(1<<0)|(1<<2),(1<<1)|(1<<3)]
    new=[]
    if mode=="ordinary":
        for i in range(k):
            r=[1]*m;r[5+i]=M;new.append(r);floors.append(M);seed.append(1<<(5+i))
    elif mode=="unique":
        for i in range(k):
            r=[1]*m;r[5+2*i]=M+1;r[6+2*i]=M;new.append(r)
            floors.append(2*M+1);seed.append((1<<(5+2*i))|(1<<(6+2*i)))
    else:
        r=[1]*m;r[5]=M+1;r[6]=M;new.append(r);floors.append(2*M+1);seed.append(96)
        for j in range(n-3):
            r=[1]*m;r[7+j]=M
            if j<n-4:r[8+j]=M+1
            else:r[6]=M
            new.append(r);floors.append(M);seed.append(1<<(7+j))
    return orig+additive_tables(new),floors,seed

for n,mode in [(2,"ordinary"),(4,"ordinary"),(3,"weak"),(4,"weak"),(3,"unique"),(4,"unique")]:
    tab,f,seed=coverage_base(n,mode)
    check("coverage "+mode+" n"+str(n),tab,f,seed)

# Verification of the positive integer n=6 distinct-unique lift: seed only.
# The all-completion contradiction follows from the forced-pair proof, not a
# 6^13 enumeration. Both new pair goods forced by their prescribed floor.
def strict_distinct_lift(n):
    assert n>=6
    m=2*n+1;M=m+1
    rows=[r+[60 if i==0 else 1]*(m-9) for i,r in enumerate(base9)]
    rows[2][10]=105;rows[3][12]=105
    floors=[110,110,120,120];seed=[3,12,48,192]
    for j in range(n-4):
        r=[1]*m;r[9+2*j]=M+1;r[10+2*j]=M;rows.append(r)
        floors.append(2*M+1);seed.append((1<<(9+2*j))|(1<<(10+2*j)))
    check("n>=6 strict distinct unique forced-pair lift seed",additive_tables(rows),floors,seed,False)
strict_distinct_lift(6)
