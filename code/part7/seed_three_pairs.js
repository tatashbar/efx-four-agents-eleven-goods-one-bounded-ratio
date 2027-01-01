// Part VII, Chapter 85 (Note 85.5): three agents, eight goods and a seed of three pairs.
// All 6561 allocations: 22 keep the seed utilities, 62 are EFX, none does both.
// Run with Node. It checks examples and is not a proof.
const text=(x)=>console.log(JSON.stringify(x));
const result=(()=>{
function replay(){
const W=[[450,10,40,10,10,120,260,260],[95,20,5,50,100,60,10,10],[10,40,1,40,175,1,100,100]],F=[490,160,200],seed=[[0,2],[4,5],[6,7]],free=[1,3];
const v=(i,S)=>S.reduce((s,g)=>s+W[i][g],0);
function efx(B){for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j)for(let k of B[j])if(v(i,B[i])<v(i,B[j].filter(g=>g!==k)))return false;return true}
if(!efx(seed)||seed.some((B,i)=>v(i,B)!==F[i])||F.some((f,i)=>v(i,free)>f))throw Error("seed");
let total=0,floors=0,ordinary=0,both=0,ordinaryExample=null;
for(let code=0;code<3**8;code++){const B=[[],[],[]];let q=code;for(let g=0;g<8;g++){B[q%3].push(g);q=Math.floor(q/3)}total++;
const fl=B.every((x,i)=>v(i,x)>=F[i]),ef=efx(B);
if(fl)floors++;if(ef){ordinary++;if(!ordinaryExample)ordinaryExample=B}if(fl&&ef)both++;
}
return {total,floors,ordinary,both,ordinaryExample,seedUtilities:seed.map((B,i)=>v(i,B)),charityUtilities:F.map((_,i)=>v(i,free))};
}

return replay();
})();
if(result!==undefined) text(result);
