// Part VII, Chapter 85 (Note 85.8): all allocations of three examples, one with three
// agents and eight goods, two with four agents and nine goods (L = 45 and L = 1000).
// Values are multiplied by 10. No allocation is EFX and meets all floors.
// Bundles are printed as sums of powers of two.
// Run with Node. It checks examples and is not a proof.
const text=(x)=>console.log(JSON.stringify(x));
const result=(()=>{
function verify(V,F,seed){const n=V.length,m=V[0].length,MAX=n**m;const vals=V.map(row=>{let s=Array(1<<m).fill(0);for(let b=1;b<1<<m;b++){let k=b&-b;s[b]=s[b^k]+row[31-Math.clz32(k)]}return s});let N=0,nFloor=0,nEFX=0,both=0,witness=null;function efx(a){for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j)for(let z=a[j];z;z&=z-1){let bit=z&-z;if(vals[i][a[i]]<vals[i][a[j]^bit])return false}return true}for(let t=0;t<MAX;t++){let a=Array(n).fill(0),x=t;for(let g=0;g<m;g++){a[x%n]|=1<<g;x=Math.floor(x/n)}N++;let ff=a.every((b,i)=>vals[i][b]>=F[i]),ee=efx(a);if(ff)nFloor++;if(ee){nEFX++;if(!witness)witness=a}if(ff&&ee)both++}let used=seed.reduce((a,b)=>a|b,0),free=((1<<m)-1)^used;return{N,nFloor,nEFX,both,seedUtility:seed.map((b,i)=>vals[i][b]),seedEFX:efx(seed),jointCharity:V.map((r,i)=>vals[i][free]),witness,witnessUtility:witness.map((b,i)=>vals[i][b])}}
const F3=[490,160,200],V3=[[450,10,40,10,10,120,260,260],[95,20,5,50,100,60,10,10],[10,40,1,40,175,1,100,100]];let out={three:verify(V3,F3,[5,48,192])};for(let L of [45,1000]){let V=[[10*L,10,40,10,10,120,5*(L+7),5*(L+7),10*(L+17)],[95,20,5,50,100,60,10,10,160],[10,40,1,40,175,1,100,100,200],[10,10,10,10,10,10,10,10,100]],F=[10*(L+4),160,200,100];out["four_L"+L]=verify(V,F,[5,48,192,256])}return out;

})();
if(result!==undefined) text(result);
