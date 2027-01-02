// Part VIII, Chapter 137: exact check of the certificate for two agents and five goods.
// The weights I and the numbers Z are printed in the program and in the file partition_matroids_certificate.json.
// The check ends with PASS if the weights sum to 30 and every column has its stated minimum.
// Run with Node. It checks examples and is not a proof.
const I=[["00012", "01213", "0", "00112", "2"], ["00012", "01213", "1", "01233", "2"], ["00012", "01233", "1", "01123", "1"], ["00012", "11203", "0", "00112", "2"], ["00012", "11203", "1", "11233", "2"], ["00012", "11233", "1", "11023", "1"], ["00123", "01002", "0", "01231", "2"], ["00123", "01002", "1", "01012", "2"], ["01123", "01200", "0", "01233", "1"], ["01123", "10002", "0", "12231", "2"], ["01123", "10002", "1", "10012", "2"], ["01123", "10233", "0", "11123", "1"], ["01123", "10233", "1", "11234", "1"], ["01123", "12234", "0", "10123", "1"], ["01123", "12234", "1", "00012", "1"], ["01234", "10123", "0", "11234", "1"], ["01234", "10123", "1", "11123", "1"], ["11123", "12311", "0", "01234", "1"], ["11123", "12311", "1", "01233", "1"], ["11223", "00120", "0", "11230", "1"], ["11234", "11023", "0", "00012", "1"], ["11234", "11023", "1", "01123", "1"]];
const Z=[["00012", "01123", "7"], ["00012", "01213", "-8"], ["00012", "01233", "2"], ["00012", "11203", "-8"], ["00012", "11233", "2"], ["00112", "01123", "4"], ["00112", "11023", "4"], ["00123", "01002", "-8"], ["00123", "01012", "4"], ["01123", "00012", "7"], ["01123", "01200", "2"], ["01123", "10002", "-8"], ["01123", "10012", "4"], ["01123", "10233", "-5"], ["01123", "11234", "5"], ["01123", "12234", "-5"], ["01234", "10123", "-5"], ["01234", "11123", "5"], ["11123", "01233", "5"], ["11123", "12311", "-5"], ["11223", "00120", "2"], ["11234", "01123", "5"], ["11234", "11023", "-5"]];
const perms=[];
function perm(old=[],left=[0,1,2,3,4]) {
  if(left.length===0) perms.push(old);
  else for(const x of left) perm([...old,x],left.filter(y=>y!==x));
}
perm();
function signature(v,p) {
  return p.map(x=>v[x]==="0"?"0":String(p.findIndex(y=>v[y]===v[x])+1)).join("");
}
const id=[0,1,2,3,4];
function sig(a,b,p=id){return signature(a,p)+"/"+signature(b,p)}
function rank(v,S){let d=new Set();for(let i=0;i<5;i++)if(S&(1<<i))if(v[i]!=="0")d.add(v[i]);return d.size}
function transport(S,p){return p.reduce((m,x,i)=>m+((S>>x&1)<<i),0)}
const reps=Z.map(([a,b,z])=>({a,b,z:+z,coeff:Array(32).fill(0)}));
function add(a,b,trueRow,who,L){
 let found=[];
 for(const rep of reps){let ps=perms.filter(p=>sig(rep.a,rep.b,p)===sig(a,b));if(ps.length)found.push([rep,ps]);}
 if(found.length!==1)throw Error("no unique rep "+a+" "+b);
 let [r,ps]=found[0];if(120%ps.length)throw Error("denom");
 for(let s=0;s<32;s++){let total=0;for(const p of ps){let t=transport(s,p);total+=rank(trueRow,who===0?t:31^t)}r.coeff[s]+=L*120/ps.length*total;}
}
let wSum=0;
for(const [a,b,k,lie,l] of I){let who=+k,L=+l;wSum+=L;let trueRow=who===0?a:b;add(a,b,trueRow,who,-L);add(who===0?lie:a,who===1?lie:b,trueRow,who,L)}
let minSum=0;const output=[];
for(const r of reps){
 let a=r.a,b=r.b,ua=[],ub=[];
 for(let s=0;s<32;s++){ua[s]=rank(a,s);ub[s]=rank(b,31^s)}
 let ma=Math.max(...ua.map((x,s)=>Math.min(x,ua[31^s]))),mb=Math.max(...ub.map((x,s)=>Math.min(x,ub[31^s]))),W=Math.max(...ua.map((x,s)=>x+ub[s]));
 let po=[],w=[];
 for(let s=0;s<32;s++){
  if(ua[s]<ma||ub[s]<mb)continue;
  let ok=true;
  for(let g=0;g<5;g++){if(s&(1<<g)){if(ub[s]<rank(b,s&~(1<<g)))ok=false}else if(ua[s]<rank(a,(31^s)&~(1<<g)))ok=false}
  if(!ok)continue;
  if(ua[s]+ub[s]===W)w.push(s);
  if(!ua.some((x,t)=>x>=ua[s]&&ub[t]>=ub[s]&&(x>ua[s]||ub[t]>ub[s])))po.push(s)
 }
 if(JSON.stringify(w)!==JSON.stringify(po))throw Error("PO mismatch");
 let min=Math.min(...po.map(s=>r.coeff[s]));if(min!==120*r.z)throw Error("column mismatch");
 minSum+=min;output.push([a,b,r.z,po.length,min/120]);
}
console.log({weightSum:wSum,minSum,Zsum:reps.reduce((s,r)=>s+r.z,0),profiles:output});

if(wSum!==30 || minSum!==120)throw Error("certificate totals");
console.log("PASS");
