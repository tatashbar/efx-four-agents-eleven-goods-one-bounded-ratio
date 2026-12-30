// Chapter 62: two categories, three agents and nine goods, all 540 balanced assignments (Note 62.1)
const V=[[2,22,11,17,1,21,2,1,11],[1,22,12,16,2,22,1,2,11],[2,21,12,16,2,22,1,1,12]],b=[2,22,12,17,2,22,2,2,12];
function perms(a){if(!a.length)return [[]];return a.flatMap((q,i)=>perms(a.filter((_,j)=>i!==j)).map(p=>[q,...p]))}
let total=0,ef=0,allowed=[],dom=0,exactHull=0;
for(const p of perms([0,1,2]))for(let z=0;z<729;z++){
 let t=z,A=p.map(x=>[x]);for(let g=3;g<9;g++){A[t%3].push(g);t=Math.floor(t/3)}if(A.some(x=>x.length!==3))continue;total++;
 const u=A.map((a,i)=>a.reduce((s,g)=>s+V[i][g],0)),load=A.map(a=>a.reduce((s,g)=>s+b[g],0));
 const clean=A.every((a,i)=>a.every(g=>V[i][g]===b[g]));
 const fair=V.every((r,i)=>A.every(a=>u[i]>=a.reduce((s,g)=>s+r[g],0)-Math.max(...a.map(g=>r[g]))));
 if(clean)allowed.push({A,u,fair});
 if(fair){ef++;let [x,y,w]=load.map(v=>v-6);let tt=x-15,ss2=2*y-40+tt;
 let inside=tt>=0&&tt<=20&&ss2>=0&&ss2<=40;if(inside)exactHull++;
 if(inside&&u.every((v,i)=>v<=load[i])&&u.some((v,i)=>v<load[i]))dom++;}
}
console.log({total,ef,unpen:allowed.length,efUnpen:allowed.filter(a=>a.fair).length,dom,exactHull,allowed});
if(total!==540||ef!==178||allowed.length!==4||allowed.some(a=>a.fair)||dom!==178||exactHull!==178)throw Error("failed");
