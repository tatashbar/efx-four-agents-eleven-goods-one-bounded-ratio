// Part VIII, Chapter 132: the example with eight goods and three agents, with the values of the third agent given by a short rule.
// Of all 6561 allocations none is PMMS and 220 are EFX.
// Run with Node. It checks examples and is not a proof.
const result=(()=>{
const n=8,N=256,M=255,A=[110,109,108,98,106,105,100,99],B=[110,109,98,108,100,99,106,105];
const bits=m=>Array.from({length:n},(_,i)=>i).filter(i=>m&(1<<i));
const mk=s=>s.split(' ').reduce((m,t)=>m|(1<<['c','d','a','b','x1','x2','y1','y2'].indexOf(t)),0);
const fours=['d a b','d a x1','d b x1','a x1 x2','d a y1','d b y1','c x1 y1','d x1 y1','b y1 y2'].map(mk),threes=['d a x2','c x1 x2','d x1 x2','d b y2','c y1 y2','d y1 y2'].map(mk);
const heads=[];for(let H=1;H<N;H++){let k=bits(H).length;if(k>3)continue;let v;if(k===1)v=H===1?1:0;else if((H&1)&&(H&14))v=4;else if(k===2)v=(H&15)?1:0;else v=fours.includes(H)?4:threes.includes(H)?3:2;heads.push([H,v,k]);}
const S=Array.from({length:N},(_,m)=>Math.max(0,...heads.map(([h,v,k])=>bits(h&m).length*(8+v)*6/k)));
const direct=Array.from({length:N},(_,m)=>m===0?0:6*(8+Math.max(...heads.filter(([h])=>(h&m)===h).map(x=>x[1]))));
if(S.some((v,i)=>v!==direct[i]))throw Error('clause mismatch');
const V=[A,B].map(w=>Array.from({length:N},(_,m)=>6*bits(m).map(i=>w[i]).sort((a,b)=>b-a).slice(0,2).reduce((a,b)=>a+b,0))).concat([S]);
const mms=V.map(v=>Array.from({length:N},(_,m)=>{let z=0;for(let x=m;;x=(x-1)&m){z=Math.max(z,Math.min(v[x],v[m^x]));if(!x)return z;}}));
let total=0,P=0,E=0,w=null;for(let a=0;a<N;a++)for(let b=(M^a);;b=(b-1)&(M^a)){let L=[a,b,M^a^b];total++;let pm=true,ef=true;for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){if(V[i][L[i]]<mms[i][L[i]|L[j]])pm=false;for(let t of bits(L[j]))if(V[i][L[i]]<V[i][L[j]^(1<<t)])ef=false;}if(pm)P++;if(ef){E++;if(!w)w=L;}if(!b)break;}
return {total,P,E,w,heads:heads.length,clauseAgreement:true};
})();
console.log(JSON.stringify(result));
