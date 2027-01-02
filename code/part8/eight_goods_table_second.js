// Part VIII, Chapter 132: the example with eight goods by a second program.
// Run with Node. It checks examples and is not a proof.
const N=8,M=(1<<N)-1;
const wA=[110,109,108,98,106,105,100,99],wB=[110,109,98,108,100,99,106,105];
const val=w=>Array.from({length:M+1},(_,mask)=>w.filter((_,i)=>mask>>i&1).sort((a,b)=>b-a).slice(0,2).reduce((a,b)=>a+b,0));
const A=val(wA),B=val(wB);
function share(v,u){let r=0;for(let a=u;;a=(a-1)&u){r=Math.max(r,Math.min(v[a],v[u^a]));if(a===0)break;}return r;}
const MA=A.map((_,u)=>share(A,u)),MB=B.map((_,u)=>share(B,u));
let W=[],total=0;
for(let a=0;a<=M;a++){let r=M^a;for(let b=r;;b=(b-1)&r){let s=r^b;total++;if(A[a]>=MA[a|b]&&A[a]>=MA[a|s]&&B[b]>=MB[b|a]&&B[b]>=MB[b|s])W.push([a,b,s]);if(b===0)break;}}
const contain=Array.from({length:M+1},(_,x)=>W.filter(([a,b,s])=>(x&s)===x));
let mark=contain.map(ws=>ws.length===0?0:-1),levels=[mark.filter(x=>x===-1).length],round=0;
function badSplit(u,old){for(let a=u;;a=(a-1)&u){if(old[a]>=0&&old[u^a]>=0)return [a,u^a];if(a===0)break;}return null;}
while(mark.includes(-1)){const old=mark.slice();round++;let change=0;for(let x=0;x<=M;x++)if(old[x]===-1){let all=true;for(const [a,b,s] of contain[x])if(!badSplit(a|s,old)&&!badSplit(b|s,old)){all=false;break;}if(all){mark[x]=round;change++;}}levels.push(mark.filter(x=>x===-1).length);if(!change)break;}
if(mark.includes(-1))throw Error("nonempty kernel");
const S=mark.map(x=>round-x),MS=S.map((_,u)=>share(S,u));
let mon=0,efx=0,pmms=0,efxWitness=null;
for(let u=0;u<=M;u++)for(let i=0;i<N;i++)if(!(u>>i&1)&&S[u]>S[u|1<<i])mon++;
const efxSafe=(v,o,r)=>{for(let i=0;i<N;i++)if(r>>i&1&&v[r^(1<<i)]>v[o])return false;return true;};
for(let a=0;a<=M;a++){let r=M^a;for(let b=r;;b=(b-1)&r){let s=r^b;let labels=[a,b,s],vs=[A,B,S],ms=[MA,MB,MS],p=true,e=true;for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){if(vs[i][labels[i]]<ms[i][labels[i]|labels[j]])p=false;if(!efxSafe(vs[i],labels[i],labels[j]))e=false;}if(p)pmms++;if(e){efx++;if(!efxWitness)efxWitness=labels;}if(b===0)break;}}
console.log(JSON.stringify({total,guardAdmissible:W.length,levels,round,mark,S,mon,pmms,efx,efxWitness,counts:Array.from({length:round+1},(_,i)=>S.filter(x=>x===i).length),empty:S[0]}));
