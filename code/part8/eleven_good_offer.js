// Part VIII, Chapter 122: the part with eight goods of the example with eleven goods.
// Of all partial allocations to three agents 20 meet the lower bounds, one of them is EFX, and it is not complete.
// Run with Node. It checks examples and is not a proof.
const v=[[990,10,505,505,110,110,10,5],[1,1,500,500,1,1,520,490],[750,10,10,10,300,300,600,500]],K=[1000,1000,1200];
const n=8,names='abcdxyzg';let floor=0,partial=0,complete=0,maxg=-1,witnesses=[];
for(let code=0;code<4**n;code++){let x=code,b=[[],[],[],[]];for(let g=0;g<n;g++){b[x%4].push(g);x=Math.floor(x/4)}let s=v.map((row,i)=>b[i].reduce((z,g)=>z+row[g],0));if(s.some((x,i)=>x<K[i]))continue;floor++;let ok=true;for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j&&b[j].length){let sum=b[j].reduce((z,g)=>z+v[i][g],0),min=Math.min(...b[j].map(g=>v[i][g]));if(s[i]<sum-min)ok=false;}if(ok){partial++;if(!b[3].length)complete++;maxg=Math.max(maxg,...s.map((x,i)=>x-K[i]));witnesses.push({b:b.map(y=>y.map(g=>names[g]).join('')),s});}}
console.log({floor,partial,complete,maxg,witnesses});
