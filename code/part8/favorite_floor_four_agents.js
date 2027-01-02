// Part VIII, Chapter 116: four agents and seven goods, two best goods count.
// All 16384 allocations: in none that is EFX and PMMS do more than two agents reach their best good.
// Run with Node. It checks examples and is not a proof.
const v=[[100,90,1,1,1,1,1],[16,10,9,8,7,6,5],[17,10,9,8,7,6,5],[12,10,9,8,7,6,5]],n=4,m=7,L=1<<m;
const U=v.map(row=>Array.from({length:L},(_,s)=>row.filter((x,i)=>s>>i&1).sort((a,b)=>b-a).slice(0,2).reduce((a,b)=>a+b,0)));
const P=U.map(u=>Array.from({length:L},(_,s)=>{let z=0,t=s;for(;;){z=Math.max(z,Math.min(u[t],u[s^t]));if(t===0)return z;t=(t-1)&s;}}));
let counts={allocations:0,allH:0,allHEFX:0,efx:0,joint:0,maxHigh:0,highCountJoint:[0,0,0,0,0],witness:null};
let H=v.map(x=>Math.max(...x));
for(let z=0;z<n**m;z++){let A=Array(n).fill(0);let a=z;for(let g=0;g<m;g++){A[a%n]|=1<<g;a=Math.floor(a/n);}counts.allocations++;
let h=H.reduce((c,x,i)=>c+(U[i][A[i]]>=x),0);if(h===n)counts.allH++;let e=true,p=true;
for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){for(let g=0;g<m;g++)if((A[j]>>g&1)&&U[i][A[i]]<U[i][A[j]^(1<<g)])e=false;if(U[i][A[i]]<P[i][A[i]|A[j]])p=false;}
if(e){counts.efx++;if(h===n)counts.allHEFX++;if(p){counts.joint++;counts.highCountJoint[h]++;if(h>counts.maxHigh){counts.maxHigh=h;counts.witness=A;}}}}
console.log(JSON.stringify(counts));
