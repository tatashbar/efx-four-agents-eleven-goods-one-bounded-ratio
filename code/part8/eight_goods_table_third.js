// Part VIII, Chapter 132: the example with eight goods by a third program.
// Run with Node. It checks examples and is not a proof.
const result=(()=>{
const M=8,N=1<<M,FULL=N-1;
const weights=[[110,109,108,98,106,105,100,99],[110,109,98,108,100,99,106,105]];
const bits=Array.from({length:N},(_,m)=>Array.from({length:M},(_,i)=>i).filter(i=>m>>i&1));
const v=weights.map(row=>bits.map(ix=>ix.map(i=>row[i]).sort((a,b)=>b-a).slice(0,2).reduce((a,b)=>a+b,0)));
function mms(vals){return bits.map((_,p)=>{let best=0;for(let s=p;;s=(s-1)&p){best=Math.max(best,Math.min(vals[s],vals[p^s]));if(!s)break}return best})}
const mu=v.map(mms);
const alloc=[];for(let p=0;p<N;p++){const rem=FULL^p;for(let a=rem;;a=(a-1)&rem){let b=rem^a;alloc.push([a,b,p]);if(!a)break}}
const good=alloc.filter(([a,b,s])=>v[0][a]>=mu[0][a|b]&&v[0][a]>=mu[0][a|s]&&v[1][b]>=mu[1][a|b]&&v[1][b]>=mu[1][b|s]);
const allSplits=bits.map((_,p)=>{let arr=[];for(let s=p;;s=(s-1)&p){if(s<=(p^s))arr.push([s,p^s]);if(!s)break}return arr});
let F=new Set(Array.from({length:N},(_,x)=>x)),sizes=[F.size],mark=Array(N).fill(-1),witnessCount=[],round=0;
while(F.size){const okOwn=new Set(); for(const [a,b,s] of good){if([a,b].every(q=>allSplits[q|s].every(([u,w])=>F.has(u)||F.has(w))))okOwn.add(s)}
 const next=new Set();for(let x of F){if([...okOwn].some(s=>(x&s)===x))next.add(x);else mark[x]=round}
 witnessCount.push(okOwn.size);sizes.push(next.size);if(next.size===F.size)break;F=next;round++;
}
const vals=mark.map(r=>r<0?-1:round-1-r);
const monotone=vals[0]===0&&vals.every((x,a)=>bits[a].every(i=>x>=vals[a^(1<<i)]));
const efx=(row,a,b)=>bits[b].every(i=>row[a]>=row[b^(1<<i)]);
const svmu=mms(vals);
const pmms=good.filter(([a,b,s])=>vals[s]>=svmu[s|a]&&vals[s]>=svmu[s|b]);
const ef=alloc.filter(([a,b,s])=>[a,b,s].every((q,i)=>[a,b,s].every((r,j)=>i===j||efx(i===2?vals:v[i],q,r))));
const hist={};for(let x of vals)hist[x]=(hist[x]||0)+1;
return {alloc:alloc.length,good:good.length,sizes,witnessCount,round,monotone,svhist:hist,pmms:pmms.length,efx:ef.length,firstEFX:ef[0],vals,mark};
})();
console.log(JSON.stringify(result));
