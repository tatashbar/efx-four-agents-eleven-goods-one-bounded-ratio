// Chapter 62: two categories, four agents and eight goods, all 576 balanced assignments (Note 62.2)
const rows=[[15,14,5,4,15,5,14,4],[14,15,4,5,14,5,15,4],[14,15,5,4,14,4,15,5],[15,14,4,5,15,4,14,5]];
function perms(a){if(!a.length)return [[]];return a.flatMap((q,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[q,...p]))}
const P=perms([0,1,2,3]);let total=0,ef=0,unpen=0,efUnpen=0,efDom=0;
let lotterySum=[0,0,0,0];
for(const p of P)for(const q0 of P){
 let q=q0.map(x=>x+4);total++;
 let u=rows.map((r,i)=>r[p[i]]+r[q[i]]);
 let e=rows.every((r,i)=>rows.every((_,j)=>u[i]>=Math.min(r[p[j]],r[q[j]])));
 let zero=rows.every((r,i)=>r[p[i]]%10===5&&r[q[i]]%10===5);
 if(zero){unpen++;u.forEach((v,i)=>lotterySum[i]+=v)}
 if(e){ef++;if(zero)efUnpen++;if(u.every(v=>v<=20)&&u.some(v=>v<20))efDom++}
}
console.log({total,ef,unpen,efUnpen,efDom,lotterySum});
if(total!==576||ef!==96||unpen!==4||efUnpen!==0||efDom!==96||lotterySum.some(x=>x!==80))throw Error("certificate failed");
