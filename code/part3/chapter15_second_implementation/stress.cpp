// Random larger instances. EFX checked directly; PO by exhaustive test when n^m <= 2e6, else by an independent check of the marked-state conditions.
#include "sweep.h"
#include <cstdio>
#include <cstdlib>
#include <random>
#include <cmath>
static bool cert(int n,int m,ll S,const ll*R,const int*mk,const int*o,int P){ // cap criterion, computed a second time by a reachability matrix
  std::vector<std::vector<char>> r(n,std::vector<char>(n)); std::vector<ll> l(n); for(int i=0;i<n;i++)r[i][i]=1;
  for(int g=0;g<m;g++){int j=o[g]; if(mk[g]>>j&1){ if(!(P>>j&1)&&(mk[g]&P))return false; for(int i=0;i<n;i++)if(mk[g]>>i&1)r[j][i]=1;} else {l[j]++; if(!(P>>j&1)||(mk[g]&P))return false;}}
  for(int k=0;k<n;k++)for(int i=0;i<n;i++)if(r[i][k])for(int j=0;j<n;j++)if(r[k][j])r[i][j]=1;
  for(int i=0;i<n;i++){ll mu=R[i];for(int j=0;j<n;j++)if(r[j][i])mu=std::min(mu,R[j]); if(mu<R[i]&&l[i]*S>=mu&&l[i]>=(mu+S-1)/S)return false;} return true;}
int main(int c,char**v){int N=atoi(v[1]);int maxn=atoi(v[2]),maxm=atoi(v[3]);unsigned seed=atoi(v[4]);std::mt19937 G(seed);
  auto U=[&](int a,int b){return (int)(G()%(b-a+1))+a;};
  ll cnt=0,bad=0,po=0,ex=0,mex=0,fin=0,mt=0,mc=0; double rx=0,rt=0,rc=0;
  for(int t=0;t<N;t++){int n=U(2,maxn),m=U(n,maxm); ll S=2*27720; std::vector<ll>R(n); int mode=U(0,4);
    ll base=1000+U(1,3000); for(auto&x:R){ if(mode==0)x=S+2*U(1,(int)S*2); else if(mode==1)x=S+2*U(1,60); else if(mode==2)x=S*base/1000/2*2+2*U(0,2000); else if(mode==3)x=S*U(2,40)/U(1,1)/2*2; else {int d=U(1,6);x=S+S/d*U(1,12)/2*2; x=x/2*2;} }
    std::vector<int>mk(m); int dens=U(1,9),nt=U(1,6); std::vector<int> ty(nt); for(auto&x:ty){x=0;for(int i=0;i<n;i++)if(U(0,9)<dens)x|=1<<i;} bool typed=U(0,1); int uni=U(0,1)?U(0,m):0;
    for(int g=0;g<m;g++){ if(g<uni)mk[g]=0; else if(typed)mk[g]=ty[U(0,nt-1)]; else {mk[g]=0;for(int i=0;i<n;i++)if(U(0,9)<dens)mk[g]|=1<<i;} }
    cnt++; Sweep s(n,m,S,R.data(),mk.data()); std::vector<int>o; try{o=s.solve();}catch(Fail&f){bad++;printf("FAIL %s n=%d m=%d\n",f.s.c_str(),n,m);continue;}
    bool ok=v_complete(n,m,o.data())&&v_efx(n,m,S,R.data(),mk.data(),o.data()); if(ok){ ok=cert(n,m,S,R.data(),mk.data(),o.data(),s.P); if(m*std::log(n)<std::log(2e6)){po++;ok=ok&&v_po(n,m,S,R.data(),mk.data(),o.data());} }
    if(!ok){bad++;printf("BAD n=%d m=%d\n",n,m);} ex+=s.st.exch;mex=std::max(mex,s.st.exch);fin+=s.st.final_stage;mt=std::max(mt,s.st.tests);mc=std::max(mc,s.st.configs);
    rx=std::max(rx,(double)s.st.exch/(m*(n-1.)));rc=std::max(rc,(double)s.st.configs/(m*(double)n+1));rt=std::max(rt,(double)s.st.tests/((double)n*n*m*m)); }
  printf("seed=%u N=%lld n<=%d m<=%d bad=%lld exhaustivePO=%lld exchanges=%lld max=%lld final=%lld max_tests=%lld max_configs=%lld ratios: exch/(m(n-1))=%.3f configs/(mn+1)=%.3f tests/(n2m2)=%.3f\n",seed,cnt,maxn,maxm,bad,po,ex,mex,fin,mt,mc,rx,rc,rt);return 0;}
