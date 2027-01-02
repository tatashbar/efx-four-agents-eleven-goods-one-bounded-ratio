// Part VIII, Chapter 119: EFX allocations that give every agent at least her best good,
// and the best PMMS factor among them, in six examples.
// Run with Node. It checks examples and is not a proof.
const tests=[[3,2],[3,3],[3,4],[3,5],[4,2],[4,3]],out=[];
for(const [n,k] of tests){const D=20*k,L=2*k-1,m=1+2*(n-2)+L,N=1<<m;
 const v=Array.from({length:n},(_,i)=>Array.from({length:m},(_,g)=>g===0?D:i===0?5:i===n-1?(g<=2*(n-2)?D-2:20):((g===2*i-1||g===2*i)?10*k+5:5)));
 const U=v.map(row=>Array.from({length:N},(_,s)=>row.filter((x,i)=>s>>i&1).sort((a,b)=>b-a).slice(0,k).reduce((a,b)=>a+b,0)));
 const P=U.map(u=>Array.from({length:N},(_,s)=>{let t=s,z=0;for(;;){z=Math.max(z,Math.min(u[t],u[s^t]));if(t===0)return z;t=(t-1)&s;}}));
 let A=Array(n).fill(0),allH=0,allHEFX=0,allHJoint=0,maxNum=0,maxDen=1,unexpected=0;
 function rec(g){if(g<m){let w=1<<g;for(let i=0;i<n;i++){A[i]|=w;rec(g+1);A[i]^=w}return;}
 if(!A.every((x,i)=>U[i][x]>=D))return;allH++;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){let s=A[j];while(s){let w=s&-s;if(U[i][A[i]]<U[i][A[j]^w])return;s^=w;}}
 allHEFX++;let rn=1,rd=1;for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){let d=P[i][A[i]|A[j]],u=U[i][A[i]];if(d>0&&u*rd<d*rn){rn=u;rd=d;}}
 if(rn===rd)allHJoint++;if(rn*maxDen>maxNum*rd){maxNum=rn;maxDen=rd;}
 if(rn*(40*k-22)>rd*D)unexpected++;
 }
 rec(0);
 A.fill(0);A[n-1]=1;for(let i=1;i<n-1;i++)A[i]=(1<<(2*i-1))|(1<<(2*i));for(let g=2*(n-2)+1;g<m;g++)A[0]|=1<<g;
 let ok=true;for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){let s=A[j];while(s){let w=s&-s;if(U[i][A[i]]<U[i][A[j]^w])ok=false;s^=w;}if(U[i][A[i]]<P[i][A[i]|A[j]])ok=false;}
 const r={n,k,m,allocations:n**m,allH,allHEFX,allHJoint,bestPMMS:[maxNum,maxDen],upper:[D,40*k-22],unexpected,ordinaryWitnessJoint:ok};out.push(r);console.log(JSON.stringify(r));
}
