// Part VII, Chapter 86 (Note 86.2): the example of the platform AFTD with four agents and
// nine goods, and its extension to five agents and eleven goods. No complete EFX
// allocation gives the designated agent her best partial EFX utility.
// Run with Node. It checks examples and is not a proof.
const text=(x)=>console.log(JSON.stringify(x));
const result=(()=>{
const old=[[81,21,121,21,1,171,11,161,1],[51,1,91,41,101,1,31,150,1],[1,1,1,1,91,101,21,99,1],[1,1,1,1,1,1,1,8,8]];
const newer=old.map((r,i)=>r.map(x=>10*x).concat(i===2?[810,810]:[1,1])).concat([[1,1,1,1,1,1,1,1000,1,600,600]]);
function setup(V){let m=V[0].length,S=V.map(row=>Array.from({length:1<<m},(_,mask)=>row.reduce((z,w,k)=>z+((mask>>k&1)?w:0),0)));return {S,efx:(X,rows)=>{for(let i of rows)for(let j=0;j<X.length;j++)if(i!==j)for(let t=X[j];t;t&=t-1){let b=t&-t;if(S[i][X[i]]<S[i][X[j]^b])return false;}return true;},val:X=>X.map((s,i)=>S[i][s])};}
let O=setup(old),N=setup(newer),r={oldRigidity:0,oldCompleteP:0,newPartialP:0,newCompleteP:0,oldWitnesses:[],newWitnesses:[]};
for(let t=0;t<5**7;t++){let X=[0,0,0,384],z=t,unused=0;for(let k=0;k<7;k++){let j=z%5;z=Math.floor(z/5);if(j<4)X[j]|=1<<k;else unused|=1<<k;}if(O.efx(X,[0,1,2])){r.oldRigidity++;r.oldWitnesses.push({X,unused,values:O.val(X)});if(!unused&&O.efx(X,[0,1,2,3]))r.oldCompleteP++;}}
for(let t=0;t<6**7;t++){let X=[0,0,0,384,1536],z=t,unused=0;for(let k=0;k<7;k++){let j=z%6;z=Math.floor(z/6);if(j<5)X[j]|=1<<k;else unused|=1<<k;}if(N.efx(X,[0,1,2,3,4])){r.newPartialP++;r.newWitnesses.push({X,unused,values:N.val(X)});if(!unused)r.newCompleteP++;}}
let oldSeed=[14,17,32,384],oldComplete=[192,30,33,256],newSeed=[14,17,32,384,1536],newComplete=[192,30,33,256,1536];
r.oldSeed={X:oldSeed,efx:O.efx(oldSeed,[0,1,2,3]),values:O.val(oldSeed)};
r.oldComplete={X:oldComplete,efx:O.efx(oldComplete,[0,1,2,3]),values:O.val(oldComplete)};
r.newSeed={X:newSeed,efx:N.efx(newSeed,[0,1,2,3,4]),values:N.val(newSeed)};
r.newComplete={X:newComplete,efx:N.efx(newComplete,[0,1,2,3,4]),values:N.val(newComplete)};
r.checkCounts=[5**7,6**7];text(r);

})();
if(result!==undefined) text(result);
