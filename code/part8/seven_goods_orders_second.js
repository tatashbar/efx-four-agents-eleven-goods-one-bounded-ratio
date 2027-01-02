// Part VIII, Chapter 132: the same 1728 rank orders by a second program.
// Run with Node. It checks examples and is not a proof.
const N=7,Sz=1<<N,M=Sz-1;
function* perms(a){if(!a.length){yield [];return}for(let i=0;i<a.length;i++)for(let b of perms(a.slice(0,i).concat(a.slice(i+1))))yield [a[i],...b];}
const coords=Array.from({length:Sz},(_,u)=>{let a=[];for(let i=0;i<N;i++)if(u>>i&1)a.push(N-i);return[a[0]||0,a[1]||0]});
const split=Array.from({length:Sz},(_,u)=>{let a=[];for(let p=u;;p=(p-1)&u){a.push([p,u^p]);if(!p)break}return a;});
const safe=Array.from({length:Sz},(_,p)=>{let a=new Uint8Array(Sz);let [v1,v2]=coords[p];for(let q=0;q<Sz;q++)if(!(p&q)){a[q]=split[p|q].every(([x,y])=>(coords[x][0]<=v1&&coords[x][1]<=v2)||(coords[y][0]<=v1&&coords[y][1]<=v2))?1:0;}return a;});
let alloc=[],staticA=[];for(let a=0;a<Sz;a++){let r=M^a;for(let b=r;;b=(b-1)&r){let s=r^b;alloc.push([a,b,s]);if(safe[a][b]&&safe[a][s])staticA.push([a,b,s]);if(!b)break}}
function mapRanks(order){let rank=Array(N);order.forEach((id,r)=>rank[id]=r);return Array.from({length:Sz},(_,u)=>{let v=0;for(let i=0;i<N;i++)if(u>>i&1)v|=1<<rank[i];return v;});}
function peel(W){const contain=Array.from({length:Sz},()=>[]);for(const [a,b,s] of W)for(let x=s;;x=(x-1)&s){contain[x].push([a|s,b|s]);if(!x)break;}let mark=contain.map(ws=>!ws.length);let counts=[mark.filter(x=>!x).length];while(true){let old=mark.slice(),bad=split.map(parts=>parts.some(([x,y])=>old[x]&&old[y])),changed=0;for(let x=0;x<Sz;x++)if(!old[x]&&contain[x].every(([u,v])=>bad[u]||bad[v])){mark[x]=true;changed++;}if(!changed)return {survivors:mark.flatMap((v,i)=>v?[]:[i]),counts};counts.push(mark.filter(x=>!x).length);if(mark.every(Boolean))return {survivors:[],counts};}}
let total=0,min=Infinity,max=0,firstEmpty=null,hist={},minSample=null;
for(const order of perms([0,1,2,3,4,5,6])){if(order.slice(0,3).filter(i=>i<3).length!==2)continue;total++;let tr=mapRanks(order),W=staticA.filter(([a,b,s])=>safe[tr[b]][tr[a]]&&safe[tr[b]][tr[s]]);let p=peel(W);if(!p.survivors.length){firstEmpty={order,Wcount:W.length,counts:p.counts};break;}let k=p.survivors.length;hist[k]=(hist[k]||0)+1;if(k<min){min=k;minSample={order,Wcount:W.length,...p}}max=Math.max(max,k);}
console.log(JSON.stringify({total,alloc:alloc.length,staticA:staticA.length,firstEmpty,min,max,hist,minSample}));
