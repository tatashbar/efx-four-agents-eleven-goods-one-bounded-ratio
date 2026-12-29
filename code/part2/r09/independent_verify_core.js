function independentVerify(idx,parts) {
 const must=(b,m)=>{if(!b)throw Error(m)};
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const fnv=s=>{let h=14695981039346656037n;for(let i=0;i<s.length;i++){h^=BigInt(s.charCodeAt(i));h=BigInt.asUintN(64,h*1099511628211n)}return h.toString(16)};
 const shapes=[[[0,3],[1,3],[2,3]],[[0,1],[1,2],[2,3]]];
 const maps=[],coveredTables=[],details=[];
 let totalChecks=0;
 for(let t=0;t<2;t++){
  const spec=idx[t],chunks=parts[t];must(chunks.length===spec.chunks.length,"chunk number");
  for(let j=0;j<chunks.length;j++)must(chunks[j].length===spec.chunks[j].length&&fnv(chunks[j])===spec.chunks[j].fnv1a64,"chunk integrity "+t+":"+j);
  const raw=chunks.join("");must(raw.length===spec.length&&fnv(raw)===spec.fnv1a64,"whole integrity");
  const obj=JSON.parse(raw),edges=shapes[t];must(JSON.stringify(edges)===JSON.stringify(obj.edges),"edge shape");
  for(let S=1;S<=7;S++){let labels=0;for(let i=0;i<3;i++)if(S&(1<<i))for(let j of edges[i])labels|=1<<j;must(pop(labels)>=pop(S)+1,"Hall");}
  const incidence=[],period=[],stride=[];let count=1;
  for(let P=1;P<=7;P++){let labels=0;for(let i=0;i<3;i++)if(P&(1<<i))for(let j of edges[i])labels|=1<<j;incidence.push(labels);period.push(pop(labels));stride.push(count);count*=pop(labels);}
  must(JSON.stringify(incidence)===JSON.stringify(obj.incidence)&&JSON.stringify(period)===JSON.stringify(obj.period)&&JSON.stringify(stride)===JSON.stringify(obj.stride),"derived dimensions");
  must(obj.cert.length===count&&obj.masks.length===count,"table length");
  const composition=[];
  for(let r=0;r<4;r++){let list=[];for(let a=0;a<=r;a++)for(let b=0;b<=r-a;b++)for(let c=0;c<=r-a-b;c++)list.push([a,b,c,r-a-b-c]);composition.push(list);}
  const tab=Array.from({length:count},()=>new Uint8Array(128));
  let blocks=0,flags=0;
  for(let key=0;key<count;key++){
   const residue=period.map((r,p)=>Math.floor(key/stride[p])%r);
   let reconstructed=0n;
   for(const block of obj.cert[key]){
    blocks++;
    must(Array.isArray(block)&&block.length===3,"cert block");
    const [hex,ids,z]=block;
    must(typeof hex==="string"&&/^[0-9a-f]+$/.test(hex)&&ids.length===7&&Number.isInteger(z)&&z>=0&&z<4,"cert metadata");
    const flagBits=BigInt("0x"+hex);must(flagBits>0n&&flagBits<(1n<<128n)&&(reconstructed&flagBits)===0n,"flag disjointness");
    reconstructed|=flagBits;
    for(let f=0;f<128;f++)if((flagBits>>BigInt(f))&1n){
     flags++;totalChecks++;tab[key][f]=1;
     const bins=[[],[],[],[]];
     for(let p=0;p<7;p++){
      must(Number.isInteger(ids[p])&&ids[p]>=0&&ids[p]<composition[residue[p]].length,"invalid option");
      const a=composition[residue[p]][ids[p]];let copies=0;
      for(let j=0;j<4;j++){const c=a[j]+(((f>>p)&1)&&((incidence[p]>>j)&1)?1:0);for(let x=0;x<c;x++)bins[j].push(p+1);copies+=c;}
      must(copies===residue[p]+(((f>>p)&1)?period[p]:0),"physical multiplicity");
     }
     bins[z].push(0);
     for(let i=0;i<3;i++){
      let own=Infinity;
      for(let j of edges[i]){let value=0;for(let P of bins[j])value+=(P>>i)&1;own=Math.min(own,value);}
      for(let j=0;j<4;j++)for(let del=0;del<bins[j].length;del++){let cut=0;for(let k=0;k<bins[j].length;k++)if(k!==del)cut+=(bins[j][k]>>i)&1;must(own>=cut,"literal cut fail "+t+":"+key+":"+f);}
     }
    }
   }
   must(reconstructed===BigInt("0x"+obj.masks[key]),"coverage mismatch");
  }
  must(flags===obj.covered&&obj.residueCases===count,"recorded count");
  coveredTables.push({period,stride,tab});details.push({t,count,blocks,flags});
 }
 const permutations=[[0,1,2],[1,0,2],[0,1,2],[0,2,1]];
 for(const perm of permutations){let mapping=[];for(let P=1;P<=7;P++){let newP=0;for(let j=0;j<3;j++)if(P&(1<<perm[j]))newP|=1<<j;mapping.push(newP-1);}maps.push(mapping);}
 const limits=[4,4,16,4,16,16,8],stocks=Array(7).fill(0),assigned=[0,0,0,0];let tested=0;
 function visit(d){
  if(d<7){for(let x=0;x<limits[d];x++){stocks[d]=x;visit(d+1)}return;}
  tested++;
  for(let tree=0;tree<4;tree++){
   let {period,stride,tab}=coveredTables[tree===0?0:1],key=0,flag=0;
   for(let p=0;p<7;p++){const q=maps[tree][p],r=period[q];key+=(stocks[p]%r)*stride[q];if(stocks[p]>=r)flag|=1<<q;}
   if(tab[key][flag]){assigned[tree]++;return;}
  }
  throw Error("uncovered CRT stock "+stocks.join(","));
 }
 visit(0);
 must(tested===2097152,"CRT class count");
 return {tested,assigned,totalChecks,details,integrity:"PASS",literalPhysicalCuts:"PASS",hall:"PASS",coverage:"PASS"};
}
