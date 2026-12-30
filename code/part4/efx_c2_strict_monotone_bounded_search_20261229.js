// Exact bounded exploratory search: n=3,m=5, normalized strictly monotone integer valuations.
const N=3,M=5, LIMIT=20000, seed=0x91e10da5>>>0;
let rng=seed;
function rnd(k){rng^=(rng<<13);rng^=(rng>>>17);rng^=(rng<<5);return (rng>>>0)%k;}
const alloc=[];
for(let x=0;x<N**M;x++){let u=x,b=[0,0,0];for(let g=0;g<M;g++){b[u%N]|=1<<g;u=Math.floor(u/N);}alloc.push(b);}
const nonempty=alloc.filter(a=>a.every(Boolean)); // Every EFX allocation nonempty by strict positivity, m>n.
const cut=Array.from({length:1<<M},(_,s)=>{let z=[];for(let g=0;g<M;g++)if(s&(1<<g))z.push(s^(1<<g));return z;});
function row(profile){let v=new Int32Array(1<<M);const [sing,inc]=profile<10000?[5,5]:[20,6];for(let s=1;s<1<<M;s++){if((s&(s-1))===0){v[s]=1+rnd(sing);}else{let mx=0;for(let r of cut[s])mx=Math.max(mx,v[r]);v[s]=mx+1+rnd(inc);}}return v;}
function checkEFX(V,A){for(let i=0;i<N;i++){let u=V[i][A[i]];for(let j=0;j<N;j++)if(i!==j)for(let C of cut[A[j]])if(V[i][C]>u)return false;}return true;}
let candidates=0,comparisons=0, profiles=0,negative=null, maxEFX=0;
const start=Date.now();
for(let p=0;p<LIMIT&&Date.now()-start<20000;p++){
 const V=Array.from({length:N},()=>row(p));let witness=false, E=[];
 for(let A of nonempty){if(!checkEFX(V,A))continue;E.push(A);candidates++;const u=A.map((b,i)=>V[i][b]);let dom=false;for(let B of alloc){comparisons++;const y0=V[0][B[0]],y1=V[1][B[1]],y2=V[2][B[2]];if(y0>=u[0]&&y1>=u[1]&&y2>=u[2]&&(y0>u[0]||y1>u[1]||y2>u[2])){dom=true;break;}}if(!dom){witness=true;break;}}
 profiles++;maxEFX=Math.max(maxEFX,E.length);if(!witness){negative={profile:p,rows:V.map(v=>Array.from(v)),efxCount:E.length,efx:E};break;}
}
text({seed:"0x91e10da5",limit:LIMIT,profiles,candidates,comparisons,allocations:alloc.length,nonempty:nonempty.length,negative,ms:Date.now()-start,maxEFXTestedPerProfile:maxEFX});