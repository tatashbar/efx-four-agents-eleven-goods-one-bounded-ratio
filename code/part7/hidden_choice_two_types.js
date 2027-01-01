// Part VII, Chapter 80 (Note 80.1): three piles, six chores of two types.
// All 729 labeled partitions are listed; none is fair for every hidden choice.
// Run with Node. It checks examples and is not a proof.
const text=(x)=>console.log(JSON.stringify(x));
const result=(()=>{
const rows=[[1,1,4,4,4,4],[12,12,5,5,5,5]];
let total=0,robust=0,shape={},degreePass=0,unionPass=0;
for(let code=0;code<729;code++){
  let z=code,labels=[[],[],[]];
  for(let g=0;g<6;g++){labels[z%3].push(g);z=Math.floor(z/3);}
  if(z!==0)throw Error('code');
  const accept=rows.map(row=>{
    let full=labels.map(S=>S.reduce((t,g)=>t+row[g],0));
    return labels.map((S,j)=>S.every(g=>full.every((v,k)=>j===k||full[j]-row[g]<=v)));
  });
  let ok=true;
  for(let removed=0;removed<3;removed++){
    let [p,q]=[0,1,2].filter(j=>j!==removed);
    if(!(accept[0][p]&&accept[1][q]||accept[0][q]&&accept[1][p]))ok=false;
  }
  const d=accept.every(A=>A.filter(Boolean).length>=2),u=accept[0].every((v,j)=>v||accept[1][j]);
  if(ok!==(d&&u))throw Error('Hall mismatch');
  degreePass+=Number(d);unionPass+=Number(u);
  let key=labels.map(S=>S.length).sort((a,b)=>b-a).join(',');
  if(!shape[key])shape[key]={total:0,robust:0};shape[key].total++;shape[key].robust+=Number(ok);
  total++;robust+=Number(ok);
}
if(total!==729)throw Error('coverage');
return {total,robust,degreePass,unionPass,shape};

})();
if(result!==undefined) text(result);
