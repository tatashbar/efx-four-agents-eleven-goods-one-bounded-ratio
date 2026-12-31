// Part VI, Chapter 73: four agents, two instances of the reduction from PARTITION; all assignments by types. A check of examples, not a proof.
function enumerate(classes){
  const n=4, fact=[1n];for(let i=1;i<=32;i++)fact.push(fact[i-1]*BigInt(i));
  function comps(k){const a=[];for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++)for(let l=0;l<=k-i-j;l++){
    const v=[i,j,l,k-i-j-l],w=fact[k]/v.reduce((x,z)=>x*fact[z],1n);a.push([v,w]);}return a}
  const opts=classes.map(x=>comps(x[0])),s=[Array(n).fill(0),Array(n).fill(0)],mins=[Array(n).fill(Infinity),Array(n).fill(Infinity)];let visits=0,accepted=0,weighted=0n;
  function dfs(t,w){if(t===classes.length){visits++;for(let i=0;i<n;i++){const r=i<2?0:1,trim=mins[r][i]===Infinity?0:s[r][i]-mins[r][i];for(let j=0;j<n;j++)if(trim>s[r][j])return;}accepted++;weighted+=w;return}
    const old=mins.map(a=>a.slice());for(const [v,u] of opts[t]){for(let r=0;r<2;r++)for(let i=0;i<n;i++){s[r][i]+=v[i]*classes[t][r+1];mins[r][i]=v[i]?Math.min(old[r][i],classes[t][r+1]):old[r][i]}dfs(t+1,w*u);for(let r=0;r<2;r++)for(let i=0;i<n;i++)s[r][i]-=v[i]*classes[t][r+1]}
    for(let r=0;r<2;r++)for(let i=0;i<n;i++)mins[r][i]=old[r][i];
  }
  dfs(0,1n);return {visits,accepted,weighted:String(weighted)};
}
const yes=enumerate([[3,300,891],[12,9,90],[4,122,1],[2,2,2]]);
const no=enumerate([[3,433,1089],[12,13,110],[4,176,1],[1,2,2],[1,4,4]]);
console.log({yes,no});
if(yes.visits!==3185000 || yes.accepted!==6 || yes.weighted!=="199584" || no.visits!==5096000 || no.accepted!==0 || no.weighted!=="0") throw new Error("unexpected result");
