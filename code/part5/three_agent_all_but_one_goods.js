// Chapter 64: the ten goods for three agents, all 3^10 assignments (Note 64.1)
const V=[[25,22,19,14,11,11,8,5,1,1],[28,24,22,13,10,9,6,4,1,0],[28,25,21,13,9,9,7,4,1,0]];
const D=[[0,3,1,0,0,-1,0,0,0,-3],[-1,-1,-1,1,0,1,0,0,0,1],[0,-1,0,0,0,0,0,0,0,1]];
const P=[[[1,4],[2,5,8,10],[3,6,7,9]],[[2,6,7],[1,5,9,10],[3,4,8]],[[3,5,6],[2,4,9,10],[1,7,8]]];
const K=161; // any integer K≥4; K>160 separates from 39/40
for(let i=0;i<3;i++){
 for(const S of P[i]){
  if(S.reduce((s,g)=>s+V[i][g-1],0)!==39) throw Error("base witness");
  if(S.reduce((s,g)=>s+D[i][g-1],0)!==0) throw Error("perturbed witness");
 }
 if(V[i].some((v,g)=>K*v+D[i][g]<=0)) throw Error("positivity");
}
let records=[],twoFull=0,maxThird=-1,hi=0;
for(let map=0;map<3**10;map++){
 let z=map,u=[0,0,0],d=[0,0,0],r="";
 for(let g=0;g<10;g++){let i=z%3;z=Math.floor(z/3);r+="ABC"[i];u[i]+=V[i][g];d[i]+=D[i][g];}
 if(u.every(x=>x>=39)){
  records.push({r,u,d});
  if(u.filter((x,i)=>x===39&&d[i]<0).length!==2)throw Error("bad record");
 }
 const actual=u.map((x,i)=>K*x+d[i]);
 if(actual.filter(x=>x>=39*K).length>=2){
  twoFull++; const mn=Math.min(...actual);maxThird=Math.max(maxThird,mn);
  if(mn>38*K+4)throw Error("upper failed");
 }
 if(actual.every(x=>40*x>=39*39*K)&&actual.filter(x=>x>=39*K).length>=2)hi++;
}
if(records.length!==11||hi!==0)throw Error("unexpected enumerated count");
console.log(JSON.stringify({assignments:3**10,K,records,twoFull,maxThird,hi},null,2));
