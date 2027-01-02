// Part VIII, Chapter 116: the same example for three, four and five agents.
// Run with Node. It checks examples and is not a proof.
const results=[];
for(let n=3;n<=5;n++){
 let r=n-1,b=2*r,m=2*r+1,L=1<<m,M=2*b+2*r+1;
 let v=[Array.from({length:m},(_,g)=>g===0?100:g===2*r?90:1),...Array.from({length:r},(_,i)=>Array.from({length:m},(_,g)=>g===0?(i===r-1?2*b+r+2:M+1):b+g))];
 let U=v.map(row=>Array.from({length:L},(_,s)=>{let a=0,b=0;for(let i=0;i<m;i++)if(s>>i&1){let q=row[i];if(q>=a){b=a;a=q}else if(q>b)b=q}return a+b}));
 let P=U.map(u=>Array.from({length:L},(_,s)=>{let z=0,t=s;for(;;){z=Math.max(z,Math.min(u[t],u[s^t]));if(t===0)return z;t=(t-1)&s;}}));
 let H=v.map(x=>Math.max(...x)), count={n,m,allocations:n**m,allH:0,allHEFX:0,efx:0,joint:0,highCountJoint:Array(n+1).fill(0)};
 let A=Array(n).fill(0);
 function rec(g){if(g<m){let w=1<<g;for(let i=0;i<n;i++){A[i]|=w;rec(g+1);A[i]^=w;}return;}
  let h=0;for(let i=0;i<n;i++)h+=U[i][A[i]]>=H[i];if(h===n)count.allH++;
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){let s=A[j];while(s){let w=s&-s;if(U[i][A[i]]<U[i][A[j]^w])return;s^=w;}}
  count.efx++;if(h===n)count.allHEFX++;
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j&&U[i][A[i]]<P[i][A[i]|A[j]])return;
  count.joint++;count.highCountJoint[h]++;
 }
 rec(0);results.push(count);console.log(JSON.stringify(count));
}
