// Chapter 57: three agents and eleven goods, all 3^11 assignments; an example with small integers
const V=[[4,62,87,96,13,44,49,74,27,1,2],[4,62,83,96,16,37,50,75,33,1,2],[4,62,83,91,13,46,54,74,29,1,2]],m=11,N=3**m;
let mms=[0,0,0],nm=0,ne=0,nboth=0,em=[0,1],me=[0,1],wM=null,wE=null;
for(let code=0;code<N;code++){
 let q=code,a=[],s=Array.from({length:3},()=>[0,0,0]),mins=Array.from({length:3},()=>[Infinity,Infinity,Infinity]);
 for(let g=0;g<m;g++){const j=q%3;q=Math.floor(q/3);a.push(j);for(let i=0;i<3;i++){s[i][j]+=V[i][g];mins[i][j]=Math.min(mins[i][j],V[i][g]);}}
 for(let i=0;i<3;i++)mms[i]=Math.max(mms[i],Math.min(...s[i]));
 let own=s.map((x,i)=>x[i]),ef=[1,1];
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j&&mins[i][j]!==Infinity){let d=s[i][j]-mins[i][j];if(d>0&&own[i]*ef[1]<d*ef[0])ef=[own[i],d];}
 let smin=Math.min(...own),isM=smin>=153,isE=ef[0]===ef[1];
 if(isM){nm++;if(ef[0]*em[1]>em[0]*ef[1]){em=ef;wM={a,own};}}
 if(isE){ne++;if(smin*me[1]>153*me[0]){me=[smin,153];wE={a,own};}}
 if(isM&&isE)nboth++;
}
console.log(JSON.stringify({N,mms,nm,ne,nboth,em,me,wM,wE}));
