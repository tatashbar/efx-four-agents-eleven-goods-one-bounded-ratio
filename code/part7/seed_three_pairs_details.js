// Part VII, Chapter 85 (Note 85.2): the example of seed_three_pairs.js, by a second program,
// with the sizes of the bundles and the values of one EFX allocation.
// Run with Node. It checks examples and is not a proof.
const text=(x)=>console.log(JSON.stringify(x));
const result=(()=>{
const V=[[450,10,40,10,10,120,260,260],[95,20,5,50,100,60,10,10],[10,40,1,40,175,1,100,100]],F=[490,160,200],seed=[5,48,192],charity=10;
const sum=(i,s)=>V[i].reduce((z,v,k)=>z+((s>>k&1)?v:0),0);
const efx=(X)=>X.every((s,i)=>X.every((T,j)=>i===j||V[i].every((v,k)=>!(T>>k&1)||sum(i,s)>=sum(i,T^(1<<k)))));
let n=0,floors=0,efxs=0,both=0,witness=null,counts={};
for(let t=0;t<3**8;t++){let X=[0,0,0],r=t;for(let k=0;k<8;k++){X[r%3]|=1<<k;r=Math.floor(r/3);}n++;let ok=X.every((s,i)=>sum(i,s)>=F[i]),ef=efx(X);if(ok){floors++;let key=X.map(s=>s.toString(2).replace(/0/g,"").length).join(",");counts[key]=(counts[key]||0)+1}if(ef){efxs++;if(ok)both++;}if(ef&&witness===null)witness=X;}
let W=[192,11,52];let result={V,F,seed,seedValues:seed.map((s,i)=>sum(i,s)),seedEFX:efx(seed),allAtomsAccepted:V.every((R,i)=>R.every(x=>x<=F[i])),charityValues:V.map((_,i)=>sum(i,charity)),charityIndividuallyAccepted:V.every((R,i)=>R[1]<=F[i]&&R[3]<=F[i]),charityJointAccepted:V.every((_,i)=>sum(i,charity)<=F[i]),n,floors,efxs,both,counts,witness,witnessUtilities:witness.map((s,i)=>sum(i,s)),specifiedWitness:W,specifiedWitnessEFX:efx(W),specifiedWitnessUtilities:W.map((s,i)=>sum(i,s))};text(result);

})();
if(result!==undefined) text(result);
