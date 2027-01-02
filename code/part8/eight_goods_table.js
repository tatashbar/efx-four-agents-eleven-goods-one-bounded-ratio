// Part VIII, Chapter 132: the example with eight goods, with the values of the third agent found step by step.
// The program stops with an error if the numbers are not 672 (admissible for the two other agents), 0 (PMMS) and 220 (EFX).
// Run with Node. It checks examples and is not a proof.
const n=8,N=1<<n,all=N-1;
const weights=[[110,109,108,98,106,105,100,99],[110,109,98,108,100,99,106,105]];
const V=weights.map(w=>Array.from({length:N},(_,s)=>w.filter((_,i)=>s>>i&1).sort((a,b)=>b-a).slice(0,2).reduce((a,b)=>a+b,0)));
function benchmark(v){return Array.from({length:N},(_,s)=>{let b=0;for(let t=s;;t=(t-1)&s){b=Math.max(b,Math.min(v[t],v[s^t]));if(!t)break;}return b;});}
const mu=V.map(benchmark);
let W=Array.from({length:N},()=>[]),admissible=0;
for(let s=0;s<N;s++){let rem=all^s;for(let a=rem;;a=(a-1)&rem){let b=rem^a;if(V[0][a]>=mu[0][a|b]&&V[0][a]>=mu[0][a|s]&&V[1][b]>=mu[1][a|b]&&V[1][b]>=mu[1][b|s]){W[s].push([a,b]);admissible++;}if(!a)break;}}
let F=Array(N).fill(false);function down(s,arr){for(let t=s;;t=(t-1)&s){arr[t]=true;if(!t)break;}}
for(let s=0;s<N;s++)if(W[s].length)down(s,F);
let rounds=[F.filter(Boolean).length],levels=F.map(f=>f?-1:0),round=0;
while(F.some(Boolean)){round++;let Next=Array(N).fill(false);let safe=Array(N).fill(true);for(let u=0;u<N;u++)for(let t=u;;t=(t-1)&u){if(!F[t]&&!F[u^t]){safe[u]=false;break}if(!t)break;}
for(let s=0;s<N;s++)if(W[s].some(([a,b])=>safe[s|a]&&safe[s|b]))down(s,Next);
if(Next.every((f,i)=>f===F[i]))throw Error("Nonempty kernel");
for(let i=0;i<N;i++)if(F[i]&&!Next[i])levels[i]=round;F=Next;rounds.push(F.filter(Boolean).length);}
const S=levels.map(l=>round-l),muS=benchmark(S);
const values=[V[0],V[1],S],mus=[mu[0],mu[1],muS];
let pmms=0,efx=0,efxWitness=null,monotoneViolations=0,guardFeasible=0,failS=0;
for(let s=0;s<N;s++)for(let j=0;j<n;j++)if(S[s]>S[s|1<<j])monotoneViolations++;
for(let k=0;k<3**n;k++){let x=k,as=[0,0,0];for(let j=0;j<n;j++){as[x%3]|=1<<j;x=Math.floor(x/3);}
if(as.every((p,i)=>as.every((q,j)=>i===j||values[i][p]>=mus[i][p|q])))pmms++;
if(as.slice(0,2).every((p,i)=>as.every((q,j)=>i===j||values[i][p]>=mus[i][p|q]))){guardFeasible++;if(!as.every((q,j)=>j===2||S[as[2]]>=muS[as[2]|q]))failS++;}
if(as.every((p,i)=>as.every((q,j)=>i===j||Array.from({length:n},(_,g)=>g).every(g=>!(q>>g&1)||values[i][p]>=values[i][q^(1<<g)])))){efx++;if(!efxWitness)efxWitness=as;}}
if(admissible!==672||rounds.join(",")!=="81,63,34,14,0"||S[0]!==0||monotoneViolations||pmms!==0||efx!==220||guardFeasible!==672||failS!==672)throw Error("Certificate mismatch");
console.log(JSON.stringify({rounds,admissible,guardFeasible,failS,pmms,efx,efxWitness,monotoneViolations,S,levels}));
