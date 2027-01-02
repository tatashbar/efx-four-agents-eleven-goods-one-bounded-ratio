// Part VIII, Chapter 119: the examples that reach the PMMS factors, for caps 1 to 8 (120 checks).
// Run with Node. It checks examples and is not a proof.
const alphas=[[1,1],[3,4],[2,3],[1,2],[1,3]], rows=[];
for(let k=1;k<=8;k++){for(const [p,q] of alphas){
 const tests=[];
 const add=(kind,a,b,w,frac)=>tests.push({kind,a,b,w,frac});
 add("EFX", [k===1?1:2*(k-1),0],[0,2],[2*p,2*q*k],[p*k,q*k+p*(k-1)]);
 if(k===1) add("EF",[1,0],[0,2],[2*p,2*q],[p,q]);
 else if(p*k<=2*q) add("EF",[k,0],[0,2*k],[2*p,2*q],[p,q]);
 else add("EF",[2,0],[0,2*k-2],[p*k,2*q],[2*p*k,p*k+2*q*(k-1)]);
 add("EF1",[1,0],[0,0],[2*p,0],[p,k===1?q:p+q]);
 for(const t of tests){
  let a=t.a,b=t.b,w=t.w;
  if(t.kind==="EF1"){a=[1,0,0];b=[0,1,1];w=[2*p,10*q,2*q]}
  const value=c=>{let z=0,left=k;const order=w.map((v,i)=>i).sort((i,j)=>w[j]-w[i]);for(const j of order){let a=Math.min(left,c[j]);z+=a*w[j];left-=a;if(left===0)break;}return z};
  const cuts=c=>c.flatMap((n,j)=>n?[value(c.map((v,i)=>v-(i===j?1:0)))]:[]);
  const u=value(a),v=value(b),A=cuts(a),B=cuts(b);
  let ok=t.kind==="EF"?q*u>=p*v&&q*v>=p*u:t.kind==="EFX"?B.every(z=>q*u>=p*z)&&A.every(z=>q*v>=p*z):(!B.length||B.some(z=>q*u>=p*z))&&(!A.length||A.some(z=>q*v>=p*z));
  const c=a.map((z,i)=>z+b[i]);let pm=0,choice=Array(c.length).fill(0);
  function rec(i){if(i===c.length){pm=Math.max(pm,Math.min(value(choice),value(c.map((z,j)=>z-choice[j]))));return;}for(let j=0;j<=c[i];j++){choice[i]=j;rec(i+1);}}
  rec(0);const exact=u*t.frac[1]===pm*t.frac[0];
  if(!ok||!exact)throw Error("failed witness");
  rows.push({k,p,q,kind:t.kind,ok,exact,u,pm});
 }
}}
console.log(JSON.stringify({checks:rows.length,passed:rows.filter(x=>x.ok&&x.exact).length}));
console.log(JSON.stringify(rows));
