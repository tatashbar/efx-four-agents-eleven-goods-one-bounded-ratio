// Part VIII, Chapter 145: three agents, six goods, a public order of the goods and five possible types.
// The program looks for a truthful rule that is EFX and GMMS on this small domain and finds one (status SAT).
// This is a test of one restricted case and says nothing about the general question.
// Run with Node. It checks examples and is not a proof.
const result=(() => {
const deadline=Date.now()+55000, S=[100,90,80,70,60,50], opp=[[130,120],[120,130],[130,95],[95,130],[95,94]], T=5,N=3,M=6,L=1<<M;
const w=opp.map(([x,y])=>Array.from({length:M},(_,i)=>Array.from({length:M},(_,j)=>{if(i===j)return S[i];const p=i+j+2;return p<7?160:p>7?S[Math.min(i,j)]:Math.min(i,j)===0?140:Math.min(i,j)===1?x:y;})));
for(let t=0;t<T;t++)for(let i=0;i<M;i++)for(let j=i+1;j<M;j++)for(let a=0;a<=i;a++)for(let b=a+1;b<=j;b++)if(w[t][a][b]<w[t][i][j])throw Error("coordinate");
const v=w.map(row=>Array.from({length:L},(_,m)=>{let x=0;for(let i=0;i<M;i++)if(m>>i&1){x=Math.max(x,row[i][i]);for(let j=i+1;j<M;j++)if(m>>j&1)x=Math.max(x,row[i][j]);}return x;}));
const mu=v.map(row=>{const q=Array.from({length:4},()=>Array(L).fill(0));for(let m=0;m<L;m++)q[1][m]=row[m];for(let k=2;k<=3;k++)for(let m=0;m<L;m++)for(let s=m;;s=(s-1)&m){q[k][m]=Math.max(q[k][m],Math.min(row[s],q[k-1][m^s]));if(!s)break;}return q;});
const alloc=[];for(let z=0;z<729;z++){let q=z,a=[0,0,0];for(let g=0;g<M;g++){a[q%3]|=1<<g;q=Math.floor(q/3);}alloc.push(a);}
const ok=Array.from({length:729},(_,z)=>Array.from({length:N},(_,i)=>Array.from({length:T},(_,t)=>{const a=alloc[z],own=v[t][a[i]];for(let j=0;j<N;j++)if(i!==j)for(let g=0;g<M;g++)if(a[j]>>g&1&&own<v[t][a[j]^(1<<g)])return false;for(let c=1;c<8;c++)if(c>>i&1){let u=0,k=0;for(let j=0;j<N;j++)if(c>>j&1){u|=a[j];k++;}if(own<mu[t][k][u])return false;}return true;})));
const profiles=[];for(let a=0;a<T;a++)for(let b=0;b<T;b++)for(let c=0;c<T;c++)profiles.push([a,b,c]);const P=profiles.length;
const domains=profiles.map(p=>alloc.map((_,z)=>z).filter(z=>p.every((t,i)=>ok[z][i][t])));
const neighbors=profiles.map((p,i)=>profiles.map((q,j)=>[j,p.findIndex((t,k)=>t!==q[k])]).filter(([j,k])=>k>=0&&p.filter((t,l)=>t!==profiles[j][l]).length===1));
const signatures=domains.map(d=>{const seen=new Set();return d.filter(z=>{const k=alloc[z].map(m=>v.map(x=>x[m]).join(",")).join(";");if(seen.has(k))return false;seen.add(k);return true;});});
const support=Array.from({length:P},()=>new Map());
for(let i=0;i<P;i++)for(const [j,k] of neighbors[i]){const a=profiles[i][k],b=profiles[j][k];const list=signatures[i].map(z=>{const m=alloc[z][k];let bits=0n;signatures[j].forEach((y,h)=>{const n=alloc[y][k];if(v[a][m]>=v[a][n]&&v[b][n]>=v[b][m])bits|=1n<<BigInt(h);});return bits;});support[i].set(j,list);}
const counts=signatures.map(d=>d.length), base=counts.map(n=>(1n<<BigInt(n))-1n);
function bitcount(x){let n=0;while(x){x&=x-1n;n++;}return n;}
let nodes=0,prunes=0,timed=false;
function propagation(d,queue){for(let qi=0;qi<queue.length;qi++){if(Date.now()>deadline){timed=true;return false;}const [i,j]=queue[qi],sup=support[i].get(j);let old=d[i],neu=old,x=old;while(x){let lo=x&(-x), k=lo.toString(2).length-1;if(!(sup[k]&d[j]))neu^=lo;x^=lo;}if(!neu){prunes++;return false;}if(neu!==old){d[i]=neu;for(const [h] of neighbors[i])if(h!==j)queue.push([h,i]);}}return true;}
function dfs(d){if(Date.now()>deadline){timed=true;return null;}nodes++;let p=-1,size=Infinity;for(let i=0;i<P;i++){let n=bitcount(d[i]);if(n>1&&n<size){p=i;size=n;}}if(p<0)return d;let x=d[p];while(x){let b=x&(-x);x^=b;const e=d.slice();e[p]=b;if(propagation(e,neighbors[p].map(([j])=>[j,p]))){const z=dfs(e);if(z)return z;}if(timed)return null;}return null;}
let result=null;if(propagation(base,neighbors.flatMap((ns,i)=>ns.map(([j])=>[i,j]))))result=dfs(base);
const sol=result?result.map((x,i)=>signatures[i][x.toString(2).length-1]):null;
if(sol)for(let i=0;i<P;i++){if(!domains[i].includes(sol[i]))throw Error("fair");for(const[j,k]of neighbors[i])if(v[profiles[i][k]][alloc[sol[i]][k]]<v[profiles[i][k]][alloc[sol[j]][k]])throw Error("DSIC");}
return {status:sol?"SAT":timed?"UNKNOWN":"UNSAT",nodes,prunes,domains:domains.map(x=>x.length),compressed:counts,solution:sol};
})();
console.log(JSON.stringify(result));
