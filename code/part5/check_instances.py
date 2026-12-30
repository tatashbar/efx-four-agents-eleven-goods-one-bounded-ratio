"""The four instances of the JavaScript programs of this folder, enumerated again in Python with exact integers.
Chapter 57: three_agent_mms_efx_eleven_goods.js.  Chapter 62: common_partition_three_agents_nine_goods.js,
common_partition_four_agents_eight_goods.js.
Chapter 64: three_agent_all_but_one_goods.js."""
from itertools import permutations, product

def eleven_goods():
    V=((4,62,87,96,13,44,49,74,27,1,2),(4,62,83,96,16,37,50,75,33,1,2),(4,62,83,91,13,46,54,74,29,1,2))
    mms=[0]*3; own_mms=[]; efx=[]
    for a in product(range(3),repeat=11):
        s=[[0]*3 for _ in V]
        for g,j in enumerate(a):
            for i in range(3): s[i][j]+=V[i][g]
        for i in range(3): mms[i]=max(mms[i],min(s[i]))
        own=[s[i][i] for i in range(3)]
        low=[[min((V[i][g] for g in range(11) if a[g]==j),default=0) for j in range(3)] for i in range(3)]
        if all(own[i]>=s[i][j]-low[i][j] for i in range(3) for j in range(3) if i!=j): efx.append(own)
        if min(own)>=153: own_mms.append((own,low))
    both=sum(all(o>=153 for o in own) for own in efx)
    assert mms==[153]*3 and len(own_mms)==1 and both==0
    print('57: assignments',3**11,'| maximin shares',mms,'| allocations with all shares',len(own_mms),'own values',own_mms[0][0],
          '| EFX allocations',len(efx),'| both',both,'| best smallest value under EFX',max(map(min,efx)))

def three_agents():
    V=((2,22,11,17,1,21,2,1,11),(1,22,12,16,2,22,1,2,11),(2,21,12,16,2,22,1,1,12)); b=(2,22,12,17,2,22,2,2,12)
    total=fair=clean=clean_fair=dominated=0
    for p in permutations(range(3)):
        for z in product(range(3),repeat=6):
            A=[[p[j]]+[g for g in range(3,9) if z[g-3]==j] for j in range(3)]
            if any(len(x)!=3 for x in A): continue
            total+=1
            u=[sum(V[i][g] for g in A[i]) for i in range(3)]; load=[sum(b[g] for g in x) for x in A]
            c=all(V[i][g]==b[g] for i in range(3) for g in A[i])
            f=all(u[i]>=sum(V[i][g] for g in x)-max(V[i][g] for g in x) for i in range(3) for x in A)
            clean+=c; fair+=f; clean_fair+=c and f
            x,y,_=[v-6 for v in load]; t=x-15; s2=2*y-40+t
            if f and 0<=t<=20 and 0<=s2<=40 and all(u[i]<=load[i] for i in range(3)) and u!=load: dominated+=1
    assert (total,fair,clean,clean_fair,dominated)==(540,178,4,0,178)
    print('62, three agents: assignments',total,'| EF1',fair,'| without a loss against the common values',clean,'| both',clean_fair,'| EF1 and dominated',dominated)

def four_agents():
    R=((15,14,5,4,15,5,14,4),(14,15,4,5,14,5,15,4),(14,15,5,4,14,4,15,5),(15,14,4,5,15,4,14,5)); N=range(4)
    total=fair=clean=clean_fair=dominated=0; lottery=[0]*4
    for p in permutations(N):
        for q in permutations(range(4,8)):
            total+=1; u=[R[i][p[i]]+R[i][q[i]] for i in N]
            f=all(u[i]>=min(R[i][p[j]],R[i][q[j]]) for i in N for j in N)
            c=all(R[i][p[i]]%10==5 and R[i][q[i]]%10==5 for i in N)
            if c: lottery=[x+y for x,y in zip(lottery,u)]
            clean+=c; fair+=f; clean_fair+=c and f; dominated+=f and max(u)<=20 and min(u)<20
    assert (total,fair,clean,clean_fair,dominated,lottery)==(576,96,4,0,96,[80]*4)
    print('62, four agents: assignments',total,'| EF1',fair,'| without a loss',clean,'| both',clean_fair,'| EF1 and dominated',dominated,'| sum of the four',lottery)

def ten_goods():
    V=((25,22,19,14,11,11,8,5,1,1),(28,24,22,13,10,9,6,4,1,0),(28,25,21,13,9,9,7,4,1,0))
    D=((0,3,1,0,0,-1,0,0,0,-3),(-1,-1,-1,1,0,1,0,0,0,1),(0,-1,0,0,0,0,0,0,0,1)); K=161
    P=(((1,4),(2,5,8,10),(3,6,7,9)),((2,6,7),(1,5,9,10),(3,4,8)),((3,5,6),(2,4,9,10),(1,7,8)))
    for i in range(3):
        assert all(K*v+d>0 for v,d in zip(V[i],D[i])) and all(sum(V[i][g-1] for g in S)==39 and sum(D[i][g-1] for g in S)==0 for S in P[i])
    base=two=0; third=-1; high=0
    for a in product(range(3),repeat=10):
        u=[0]*3; d=[0]*3
        for g,i in enumerate(a): u[i]+=V[i][g]; d[i]+=D[i][g]
        if min(u)>=39: base+=1; assert sum(x==39 and y<0 for x,y in zip(u,d))==2
        w=[K*x+y for x,y in zip(u,d)]
        if sum(x>=39*K for x in w)>=2:
            two+=1; third=max(third,min(w)); high+=all(40*x>=39*39*K for x in w)
    assert (base,two,third,high)==(11,24674,38*K+2,0)
    print('64: assignments',3**10,'| all three at 39 before the change of the values',base,'| two agents with their full share',two,
          '| best smallest value among these',third,'against',39*K,'| at least 39/40 of the share for the third',high)

eleven_goods(); three_agents(); four_agents(); ten_goods()
