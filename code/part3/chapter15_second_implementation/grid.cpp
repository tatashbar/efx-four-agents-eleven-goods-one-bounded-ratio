// Exhaustive grid. usage: grid n m
#include "sweep.h"
#include <cstdio>
#include <cstdlib>
#include <omp.h>
int main(int c,char**v){int n=atoi(v[1]),m=atoi(v[2]); const ll S=60; ll rs[9]={66,80,90,120,126,140,150,180,600};
  int T=1<<n; std::vector<std::vector<int>> ms,rt; std::vector<int> cur;
  struct Rec{static void go(int lo,int hi,int k,std::vector<int>&c,std::vector<std::vector<int>>&o){ if(!k){o.push_back(c);return;} for(int x=lo;x<hi;x++){c.push_back(x);go(x,hi,k-1,c,o);c.pop_back();} }};
  Rec::go(0,T,m,cur,ms); Rec::go(0,9,n,cur,rt);
  ll cnt=0,fails=0,badC=0,badE=0,badP=0,ex=0,maxex=0,aug=0,expd=0,fin=0,exinst=0,maxt=0,maxcfg=0;
  #pragma omp parallel for schedule(dynamic,16) reduction(+:cnt,fails,badC,badE,badP,ex,aug,expd,fin,exinst) reduction(max:maxex,maxt,maxcfg)
  for(size_t a=0;a<ms.size();a++) for(auto&t:rt){ ll R[8]; for(int i=0;i<n;i++)R[i]=rs[t[i]]; cnt++;
    Sweep s(n,m,S,R,ms[a].data()); std::vector<int> o;
    try{o=s.solve();}catch(Fail&f){fails++; if(fails<5)printf("FAIL %s\n",f.s.c_str()); continue;}
    if(!v_complete(n,m,o.data())){badC++;continue;} if(!v_efx(n,m,S,R,ms[a].data(),o.data()))badE++; if(!v_po(n,m,S,R,ms[a].data(),o.data()))badP++;
    ex+=s.st.exch; exinst+=s.st.exch>0; maxex=std::max(maxex,s.st.exch);aug+=s.st.aug;expd+=s.st.expand;fin+=s.st.final_stage;maxt=std::max(maxt,s.st.tests);maxcfg=std::max(maxcfg,s.st.configs);}
  printf("n=%d m=%d instances=%lld internal_failures=%lld incomplete=%lld notEFX=%lld notPO=%lld | instances with exchange=%lld exchanges=%lld max=%lld augments=%lld expansions=%lld solved_in_final_stage=%lld max_tests=%lld max_configs=%lld\n",n,m,cnt,fails,badC,badE,badP,exinst,ex,maxex,aug,expd,fin,maxt,maxcfg); fflush(stdout); return 0;}
