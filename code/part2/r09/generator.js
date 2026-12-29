// SOURCE ONLY: designated-tree exact residue-cover checker, 3 known binary rows.
// Goods grouped by nonempty approval mask 1..7; physical labels 0..3.
// Tree star edges [0,3],[1,3],[2,3]; path edges [0,1],[1,2],[2,3].
function verifyAll() {
  const N=4,K=3,types=[1,2,3,4,5,6,7],ALL=(1n<<128n)-1n;
  const bit=f=>1n<<BigInt(f);
  const ix=(i,j)=>4*i+j;
  const trees=[[[0,3],[1,3],[2,3]],[[0,1],[1,2],[2,3]]];
  const pop=x=>{let y=0;for(;x;x>>=1)y+=x&1;return y;};
  function makeTree(edges) {
    let incidence=types.map(P=>{
      let s=0;for(let i=0;i<K;i++)if(P>>i&1)for(let j of edges[i])s|=1<<j;return s;
    });
    let period=incidence.map(pop),stride=[1];
    for(let p=1;p<7;p++)stride[p]=stride[p-1]*period[p-1];
    const count=stride[6]*period[6],maxTotal=period.reduce((s,x)=>s+x-1,0);
    const gap=Array.from({length:128},()=>Array(12).fill(0));
    const dirty=Array.from({length:128},()=>Array(12).fill(false));
    for(let f=0;f<128;f++)for(let p=0;p<7;p++)if(f>>p&1){
      let P=types[p],V=incidence[p];
      for(let i=0;i<K;i++)for(let j=0;j<N;j++){
        if((P>>i&1)&&!(V>>j&1))gap[f][ix(i,j)]++;
        if(!(P>>i&1)&&(V>>j&1))dirty[f][ix(i,j)]=true;
      }
    }
    let allowed=Array.from({length:12},()=>Array.from({length:maxTotal+1},()=>[0n,0n]));
    for(let i=0;i<K;i++)for(let j=0;j<N;j++)for(let d=1;d<=maxTotal;d++)for(let pure=0;pure<=1;pure++){
      let mask=0n;
      for(let f=0;f<128;f++)if(d-(pure&&!dirty[f][ix(i,j)]?1:0)<=gap[f][ix(i,j)])mask|=bit(f);
      allowed[ix(i,j)][d][pure]=mask;
    }
    const opts=period.map((r,p)=>Array.from({length:r},(_,z)=>{
      let out=[];
      function gen(j,left,a){
        if(j===3){a[3]=left;out.push(a.slice());return;}
        for(let v=0;v<=left;v++){a[j]=v;gen(j+1,left-v,a);}
      }
      gen(0,z,[0,0,0,0]);return out;
    }));
    function verify(res,ids,f,zeroLabel){
      let v=Array(12).fill(0),size=Array(4).fill(0);
      for(let p=0;p<7;p++){
        const a=opts[p][res[p]][ids[p]];
        if(!a||a.reduce((s,x)=>s+x,0)!==res[p])return false;
        for(let j=0;j<N;j++){
          let z=a[j]+((f>>p&1)&&(incidence[p]>>j&1)?1:0);
          size[j]+=z;
          for(let i=0;i<K;i++)if(types[p]>>i&1)v[ix(i,j)]+=z;
        }
      }
      if(zeroLabel!==null)size[zeroLabel]++;
      for(let i=0;i<K;i++){
        let theta=0;
        for(let j=0;j<N;j++){
          let x=v[ix(i,j)];
          let cut=size[j]===0?0:(x===size[j]?x-1:x);
          theta=Math.max(theta,cut);
        }
        for(let j of edges[i])if(v[ix(i,j)]<theta)return false;
      }
      return true;
    }
    let masks=Array(count).fill(0n),plainMasks=Array(count).fill(0n),cert=Array(count),plainCert=Array(count),leaves=0,pruned=0,covered=0,plainCovered=0,residueCases=0;
    function handle(res,key){
      residueCases++;
      let v=Array(12).fill(0),size=Array(4).fill(0),chosen=Array(7).fill(0);
      let pending=ALL,plainPending=ALL,local=[],plainLocal=[];
      // Largest residual types first, static tie by physical type index.
      let order=Array.from({length:7},(_,p)=>p).sort((a,b)=>res[b]-res[a]||a-b);
      let future=Array.from({length:8},()=>Array(3).fill(0));
      for(let d=6;d>=0;d--)for(let i=0;i<K;i++)future[d][i]=future[d+1][i]+((types[order[d]]>>i&1)?res[order[d]]:0);
      function dfs(depth){
        if(pending===0n)return;
        // Baseline equal on own two endpoints; final EFX requires their full
        // values differ by at most one. Remaining approved items can change
        // signed difference by at most their count.
        for(let i=0;i<K;i++){
          let [a,b]=edges[i];
          if(Math.abs(v[ix(i,a)]-v[ix(i,b)])>1+future[depth][i]){pruned++;return;}
        }
        if(depth===7){
          leaves++;
          let pass=pending|plainPending;
          for(let i=0;i<K;i++){
            let own=Math.min(v[ix(i,edges[i][0])],v[ix(i,edges[i][1])]);
            for(let j=0;j<N;j++){
              let d=v[ix(i,j)]-own;if(d<=0)continue;
              pass&=allowed[ix(i,j)][d][v[ix(i,j)]===size[j]?1:0];
              if(pass===0n)return;
            }
          }
          let ids=chosen.slice();
          // Record plain profile as well (if the stricter zero-good cover fails).
          let plainPass=pass&plainPending;
          if(plainPass!==0n){
            for(let f=0;f<128;f++)if(plainPass&bit(f)){
              if(!verify(res,ids,f,null))throw Error("plain witness mismatch");plainCovered++;
            }
            plainLocal.push([plainPass.toString(16),ids]);plainPending&=~plainPass;
          }
          // Require one globally unapproved physical atom on a label s.
          // Its deletion exposes full approved count, so impose no discount
          // for s for EVERY observer. Extra zero atoms on same label unchanged.
          for(let s=0;s<N;s++){
            let passS=pass&pending;
            for(let i=0;i<K;i++){
              let own=Math.min(v[ix(i,edges[i][0])],v[ix(i,edges[i][1])]);
              let d=v[ix(i,s)]-own;
              if(d>0)passS&=allowed[ix(i,s)][d][0];
              if(passS===0n)break;
            }
            if(passS!==0n){
              for(let f=0;f<128;f++)if(passS&bit(f)){
                if(!verify(res,ids,f,s))throw Error("zero witness mismatch");covered++;
              }
              local.push([passS.toString(16),ids,s]);pending&=~passS;
            }
          }
          return;
        }
        let p=order[depth],P=types[p],list=opts[p][res[p]];
        for(let id=0;id<list.length;id++){
          let a=list[id];chosen[p]=id;
          for(let j=0;j<N;j++)size[j]+=a[j];
          for(let i=0;i<K;i++)if(P>>i&1)for(let j=0;j<N;j++)v[ix(i,j)]+=a[j];
          dfs(depth+1);
          for(let i=0;i<K;i++)if(P>>i&1)for(let j=0;j<N;j++)v[ix(i,j)]-=a[j];
          for(let j=0;j<N;j++)size[j]-=a[j];
          if(pending===0n)return;
        }
      }
      dfs(0);masks[key]=ALL&~pending;plainMasks[key]=ALL&~plainPending;cert[key]=local;plainCert[key]=plainLocal;
    }
    function outer(p,res,key){
      if(p===7){handle(res,key);return;}
      for(let z=0;z<period[p];z++){res[p]=z;outer(p+1,res,key+z*stride[p]);}
    }
    outer(0,Array(7).fill(0),0);
    return {edges,incidence,period,stride,masks,plainMasks,cert,plainCert,leaves,pruned,covered,plainCovered,residueCases};
  }
  const T=trees.map(makeTree);
  // For any actual stock, singleton classes 0..3 (period2 and positivity),
  // pair classes 0..15 (0,1,2,3 exact; >=4 representative mod12 in 4..15),
  // universal classes 0..7 (period4 and positivity). These preserve both
  // star/path period residues AND whether any baseline batch exists.
  const classes=types.map(P=>pop(P)===1?4:pop(P)===2?16:8);
  const permutations=[[0,1,2]];
  // For a path, its middle row is new index 1. Reverse endpoint order
  // is label reversal, so one permutation per physical middle suffices.
  for(let mid=0;mid<K;mid++){let end=[0,1,2].filter(x=>x!==mid);permutations.push([end[0],mid,end[1]]);}
  const maps=permutations.map(perm=>types.map(P=>{
    let q=0;for(let i=0;i<K;i++)if(P>>perm[i]&1)q|=1<<i;return q-1;
  }));
  let tested=0,assigned=[0,0,0,0],plainAssigned=[0,0,0,0],negative=null,plainNegative=null;
  function accepted(m,plain){
    for(let z=0;z<4;z++){
      let t=T[z===0?0:1],key=0,flag=0;
      for(let p=0;p<7;p++){
        let q=maps[z][p],r=t.period[q];
        key+=(m[p]%r)*t.stride[q];
        if(m[p]>=r)flag|=1<<q;
      }
      if((plain?t.plainMasks[key]:t.masks[key])&bit(flag))return z;
    }
    return -1;
  }
  function global(p,m){
    if(negative)return;
    if(p===7){
      tested++;let z=accepted(m,false);
      if(z<0){negative=m.slice();if(accepted(m,true)<0)plainNegative=m.slice();return;}
      assigned[z]++;
      let pz=accepted(m,true);if(pz<0)throw Error("zero cover without plain cover");plainAssigned[pz]++;
      return;
    }
    for(let z=0;z<classes[p];z++){m[p]=z;global(p+1,m);if(negative)return;}
  }
  global(0,Array(7).fill(0));
  const result=T.map(t=>({edges:t.edges,incidence:t.incidence,period:t.period,stride:t.stride,
    masks:t.masks.map(x=>x.toString(16)),plainMasks:t.plainMasks.map(x=>x.toString(16)),cert:t.cert,plainCert:t.plainCert,leaves:t.leaves,pruned:t.pruned,
    covered:t.covered,plainCovered:t.plainCovered,residueCases:t.residueCases}));
  return {tested,assigned,plainAssigned,negative,plainNegative,trees:result};
}
