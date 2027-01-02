// Part VIII, Chapter 116: the version with a part of the best good, for three, four and five agents.
// Run with Node. It checks examples and is not a proof.
const results=[];
for(const kind of ["additive","nonlinear"]){for(let n=3;n<=5;n++){
 let r=n-1,m=2*r+1,L=1<<m;
 let v=[],bonus=0;let num=kind==="additive"?7:1,den=kind==="additive"?10:100;
 if(kind==="additive"){
 v.push(Array.from({length:m},(_,g)=>g===0?2*(3**(2*r)+3**(2*r-1)):3**g));
 for(let i=1;i<=r-1;i++){let k=2*r+1-i,l=i+1;v.push(Array.from({length:m},(_,j)=>j===0?3000+2*r+2:(j>=k?2000:j>=l?1000:20)+j));}
 v.push(Array.from({length:m},(_,j)=>j===0?8*r+r+2:4*r+j));
 }else{
 v.push(Array.from({length:m},(_,j)=>j===0?2200:j===2*r?10:1));bonus=400*4*r;
 for(let i=1;i<=r-1;i++)v.push(Array.from({length:m},(_,j)=>j===0?bonus+8*r+2*r+2:4*r+j));
 v.push(Array.from({length:m},(_,j)=>j===0?8*r+r+2:4*r+j));
 }
 let U=v.map((row,i)=>Array.from({length:L},(_,s)=>{let a=0,b=0;for(let g=0;g<m;g++)if(s>>g&1){let q=row[g];if(q>=a){b=a;a=q}else if(q>b)b=q}
 let R=x=>Math.max(0,Math.min(2*r,x-4*r));
 return a+b+(kind==="nonlinear"&&i>0&&i<r&&R(a)+R(b)>=2*r+2?bonus:0)}));
 let P=U.map(u=>Array.from({length:L},(_,s)=>{let z=0,t=s;for(;;){z=Math.max(z,Math.min(u[t],u[s^t]));if(t===0)return z;t=(t-1)&s;}}));
 let H=v.map(x=>x[0]),count={kind,n,m,alpha:num+"/"+den,allocations:n**m,allH:0,allHEFX:0,efx:0,joint:0,alphaCountJoint:Array(n+1).fill(0)};
 let A=Array(n).fill(0);
 function rec(g){if(g<m){let w=1<<g;for(let i=0;i<n;i++){A[i]|=w;rec(g+1);A[i]^=w;}return;}
 let h=0,ha=0;for(let i=0;i<n;i++){h+=U[i][A[i]]>=H[i];ha+=den*U[i][A[i]]>=num*H[i]}if(h===n)count.allH++;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j){let s=A[j];while(s){let w=s&-s;if(U[i][A[i]]<U[i][A[j]^w])return;s^=w;}}
 count.efx++;if(h===n)count.allHEFX++;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j&&U[i][A[i]]<P[i][A[i]|A[j]])return;
 count.joint++;count.alphaCountJoint[ha]++;
 }
 rec(0);results.push(count);console.log(JSON.stringify(count));
}}
