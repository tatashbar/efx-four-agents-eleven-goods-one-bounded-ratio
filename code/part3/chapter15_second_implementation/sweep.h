// A second implementation of the sweep of Chapter 15, written from the text of the proof. All quantities are integers
// in units 1/S (S must be even and a multiple of twice every ratio denominator),
// so T, base loads and midpoints are exact.
#pragma once
#include "verify_core.h"
#include <cstring>
#include <set>
#include <string>
struct Stats{ll tests=0,exch=0,stages=0,aug=0,expand=0,configs=0,success_q=0,final_stage=0;};
struct Fail{std::string s;};
#define REQ(c,msg) do{ if(!(c)) throw Fail{msg}; }while(0)
static ll fl(ll a,ll b){ll q=a/b; if(a%b&&((a<0)!=(b<0)))q--; return q;}
static ll ce(ll a,ll b){return -fl(-a,b);}
struct Sweep{
  int n,m; ll S; const ll*R; const int*mask; std::vector<int> o; int P=0; int q=1; Stats st;
  std::vector<int> h; std::vector<ll> mu;
  Sweep(int n_,int m_,ll S_,const ll*R_,const int*mk):n(n_),m(m_),S(S_),R(R_),mask(mk),o(m_,-1),h(n_),mu(n_){}
  bool inP(int i){return P>>i&1;}
  // augment agent s by one more good along an alternating path, inside the goods set 'ok' ; -1 = free good
  bool augment(int s,const std::vector<char>&ok){
    std::vector<int> par_a(n,-2),par_g(n,-1); std::vector<int> qu{s}; par_a[s]=-1; std::vector<char> seen(m,0);
    for(size_t x=0;x<qu.size();x++){int a=qu[x]; for(int g=0;g<m;g++) if(ok[g]&&!seen[g]&&(mask[g]>>a&1)&&o[g]!=a){ seen[g]=1;
        if(o[g]<0){ int v=a,gg=g; while(true){ int old=v; o[gg]=v; if(par_a[v]==-1)break; gg=par_g[v]; v=par_a[old]; } return true; }
        int b=o[g]; if(par_a[b]==-2){par_a[b]=a;par_g[b]=g;qu.push_back(b);} } }
    return false; }
  // agents reachable from 'src' agents by: a -> owner of a good high to a (within ok)
  int closure(int src,const std::vector<char>&ok){ bool ch=true; while(ch){ch=false; for(int g=0;g<m;g++) if(ok[g]&&(mask[g]&src)){
        REQ(o[g]>=0,"free good high to reached agent"); if(!(src>>o[g]&1)){src|=1<<o[g];ch=true;} } } return src; }
  void recompute(){ st.configs++; std::fill(h.begin(),h.end(),0); for(int i=0;i<n;i++)mu[i]=R[i];
    for(int g=0;g<m;g++) if(o[g]>=0){ REQ(mask[g]>>o[g]&1,"high owner is not high"); h[o[g]]++; if(!inP(o[g])) REQ(!(mask[g]&P),"LL edge Q to P"); }
      else REQ(!(mask[g]&P),"filler high to P");
    bool ch=true; while(ch){ch=false; for(int g=0;g<m;g++) if(o[g]>=0) for(int i=0;i<n;i++) if((mask[g]>>i&1)&&mu[i]>mu[o[g]]){mu[i]=mu[o[g]];ch=true;} } }
  int L(){int c=0; for(int g=0;g<m;g++) c+=o[g]<0; return c;}
  ll Asum,Bsum; std::vector<ll> A,B;
  bool test(ll T,std::vector<int>&out){ st.tests++; A.assign(n,0);B.assign(n,0);Asum=Bsum=0; 
    for(int i=0;i<n;i++) if(inP(i)){ ll b=mu[i]*h[i]; A[i]=std::max(0LL,ce(T-S-b,S)); B[i]=std::max(0LL,fl(T-b,S)); if(mu[i]<R[i])B[i]=std::min(B[i],ce(mu[i],S)-1);
        REQ(A[i]<=B[i],"A>B"); Asum+=A[i];Bsum+=B[i]; }
    int l=L(); REQ(l>=Asum,"too few: integer skipped"); if(l>Bsum) return false;
    out=o; ll ex=l-Asum; int g=0; for(int i=0;i<n;i++) if(inP(i)){ ll c=A[i],d=std::min(ex,B[i]-A[i]); c+=d;ex-=d; while(c>0){ while(o[g]>=0)g++; out[g++]=i;c--; } }
    return true; }
  bool path(int a,int b){ // move one high along a shortest LL path a->b, inside P
    std::vector<int> pa(n,-2),pg(n,-1),qu{a}; pa[a]=-1; for(size_t x=0;x<qu.size()&&pa[b]==-2;x++){int u=qu[x]; for(int g=0;g<m;g++) if(o[g]==u) for(int v=0;v<n;v++) if((mask[g]>>v&1)&&inP(v)&&pa[v]==-2){pa[v]=u;pg[v]=g;qu.push_back(v);} }
    if(pa[b]==-2) return false; for(int v=b;v!=a;v=pa[v]) o[pg[v]]=v; return true; }
  bool exchange(ll T,int cap){ for(int a=0;a<n;a++) if(inP(a)&&h[a]>=1&&R[a]*h[a]<=T) for(int b=0;b<n;b++) if(inP(b)&&R[b]>R[a]&&h[b]<cap&&R[a]*(h[b]+1)==T) if(path(a,b)) return true; return false; }
  bool sweep(ll T,ll end,int cap,std::vector<int>&out){
    while(true){ if(test(T,out))return true; if(T==end&&q<=m) return false; 
      ll oldB; while(oldB=Bsum,exchange(T,cap)){ std::vector<ll> om=mu; st.exch++; recompute(); for(int i=0;i<n;i++) if(inP(i)) REQ(mu[i]>=om[i],"mu decreased"); if(test(T,out))return true; REQ(Asum<=oldB+1,"inequality C"); }
      REQ(T<end,"end of final stage reached");
      ll U=end; for(int i=0;i<n;i++) if(inP(i)){ for(int k=1;k<=cap;k++) if(R[i]*k>T) U=std::min(U,R[i]*k); for(int d=0;d<=m+1;d++) if(mu[i]*h[i]+d*S>T) U=std::min(U,mu[i]*h[i]+d*S); }
      REQ((T+U)%2==0,"scale"); if(test((T+U)/2,out))return true; T=U; } }
  std::vector<int> solve(){ std::vector<int> out; if(m==0)return out; if(n==1)return std::vector<int>(m,0);
    std::vector<char> all(m,1);
    if(m<n){ std::vector<int> ord; for(int i=0;i<n;i++)ord.push_back(i); std::stable_sort(ord.begin(),ord.end(),[&](int a,int b){return R[a]>R[b];});
      for(int i:ord) augment(i,all); std::vector<char> us(n,0); for(int g=0;g<m;g++) if(o[g]>=0)us[o[g]]=1; int i=0; for(int g=0;g<m;g++) if(o[g]<0){while(us[i])i++; us[i]=1;o[g]=i;} return o; }
    int un=0; for(int i=0;i<n;i++) if(!augment(i,all)) un|=1<<i; P=closure(un,all); recompute();
    ll rmax=*std::max_element(R,R+n);
    while(true){ st.stages++; bool fin=q==m+1; if(fin)REQ(P==(1<<n)-1,"final P not all"); if(sweep(q*S,fin?rmax*m+(m+2)*S:(q+1)*S,std::min(q,m),out)){st.success_q=q;st.final_stage=fin;return out;}
      std::vector<char> res(m); for(int g=0;g<m;g++) res[g]=!(mask[g]&P); int uns=0;
      for(int i=0;i<n;i++) if(!inP(i)){ if(augment(i,res)){ st.aug++; if(test((q+1)*S,out)){st.success_q=q;return out;} } else uns|=1<<i; }
      int E=closure(uns,res); st.expand+=E!=0; P|=E; q++; recompute(); } }
};
