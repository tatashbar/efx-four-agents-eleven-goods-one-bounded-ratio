// Part VIII, Chapter 132: seven goods, two agents whose values depend on ranks, and a third agent with any values.
// All 1728 remaining rank orders; for each the program finds the bundles that serve the third agent.
// Run with Node. It checks examples and is not a proof.
const N=7,M=127,SZ=128;
const masks=Array.from({length:SZ},(_,x)=>x),bits=masks.map(s=>Array.from({length:N},(_,j)=>j).filter(j=>s&(1<<j)));
const subs=masks.map(u=>masks.filter(s=>(s&u)===s));
function buildGuard(order) {
 let rank=Array(N);order.forEach((j,k)=>rank[j]=N-k);
 const heads=bits.map(ls=>{let r=ls.map(j=>rank[j]).sort((a,b)=>b-a);return[r[0]||0,r[1]||0];});
 const highCount=Array.from({length:N+1},(_,t)=>bits.map(ls=>ls.reduce((s,j)=>s+(rank[j]>t),0)));
 function safe(p,q){let [h,k]=heads[p],u=p|q,A=highCount[h][u],B=highCount[k][u];return !(A>=2||A>=1&&B>=3||B>=4);}
 return safe;
}
let alloc=[];function rec(j,a,b,s){if(j===N){alloc.push([a,b,s]);return;}let z=1<<j;rec(j+1,a|z,b,s);rec(j+1,a,b|z,s);rec(j+1,a,b,s|z);}rec(0,0,0,0);
const A=buildGuard([0,1,2,3,4,5,6]), aa=alloc.filter(([a,b,s])=>A(a,b)&&A(a,s));
let total=0,min=128,max=0,hist={},sample=null;
function run(order) {let B=buildGuard(order), W=aa.filter(([a,b,s])=>B(b,a)&&B(b,s)),live=new Uint8Array(SZ);
 for(let [a,b,s] of W)for(let x of subs[s])live[x]=1;
 let cnt=live.reduce((a,b)=>a+b,0),rounds=[cnt];
 for(let r=0;;r++){let safePool=masks.map(u=>!subs[u].some(z=>!live[z]&&!live[u^z])),next=new Uint8Array(SZ);
 for(let [a,b,s] of W)if(safePool[a|s]&&safePool[b|s])for(let x of subs[s])next[x]=1;
 let k=next.reduce((a,b)=>a+b,0);if(k===cnt){if(!k)throw Error("empty");break;}rounds.push(k);live=next;cnt=k;if(!k)throw Error("empty");}
 total++;hist[cnt]=(hist[cnt]||0)+1;if(cnt<min){min=cnt;sample={order:order.slice(),W:W.length,rounds,live:masks.filter(x=>live[x])};}max=Math.max(max,cnt);
}
function perm(order,unused){if(!unused.length){if(order.slice(0,3).filter(j=>j<3).length===2)run(order);return;}for(let j of unused)perm(order.concat(j),unused.filter(q=>q!==j));}
perm([],Array.from({length:N},(_,j)=>j));
console.log(JSON.stringify({total,alloc:alloc.length,AA:aa.length,min,max,hist,sample}));
