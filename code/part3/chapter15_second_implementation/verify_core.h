// Exhaustive verifier, integer arithmetic only. Values are scaled by S (low = S, high_i = R[i]).
#pragma once
#include <cstdint>
#include <vector>
#include <algorithm>
typedef long long ll;
// owner[g] in 0..n-1 ; mask[g] = set of agents for which g is high
static bool v_complete(int n,int m,const int*o){for(int g=0;g<m;g++)if(o[g]<0||o[g]>=n)return false;return true;}
static bool v_efx(int n,int m,ll S,const ll*R,const int*mask,const int*o){
  for(int i=0;i<n;i++){ ll own=0; for(int g=0;g<m;g++) if(o[g]==i) own+=(mask[g]>>i&1)?R[i]:S;
    for(int j=0;j<n;j++){ if(j==i)continue; ll s=0; for(int g=0;g<m;g++) if(o[g]==j) s+=(mask[g]>>i&1)?R[i]:S;
      for(int g=0;g<m;g++) if(o[g]==j){ ll w=(mask[g]>>i&1)?R[i]:S; if(own<s-w) return false; } } }
  return true; }
// is there an integral allocation that dominates? plain enumeration of all n^m allocations
static bool dom_rec(int n,int m,int g,ll S,const ll*R,const int*mask,const ll*u0,ll*u){
  if(g==m){ bool strict=false; for(int i=0;i<n;i++){ if(u[i]<u0[i])return false; if(u[i]>u0[i])strict=true;} return strict; }
  for(int i=0;i<n;i++){ ll w=(mask[g]>>i&1)?R[i]:S; u[i]+=w; bool d=dom_rec(n,m,g+1,S,R,mask,u0,u); u[i]-=w; if(d)return true; }
  return false; }
static bool v_po(int n,int m,ll S,const ll*R,const int*mask,const int*o){
  ll u0[8]={0},u[8]={0}; for(int g=0;g<m;g++) u0[o[g]]+=(mask[g]>>o[g]&1)?R[o[g]]:S;
  return !dom_rec(n,m,0,S,R,mask,u0,u); }
