// choose a 7x7 quarter-turn single line that makes a good tune, and export its path
const {Kolam:K}=require('../core.js');const fs=require('fs');let s=49;const rnd=()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const g=K.grid(K.shape('rect',7,7)),o=K.orbits(g,[K.SYM.quarter]);let best=null,seen=0;
for(let it=0;it<400000;it++){const on=new Uint8Array(g.E);for(const q of o)if(rnd()<.68)for(const e of q)on[e]=1;const L=K.trace(g,on);if(L.length!==1)continue;seen++;
 const P=L[0],n=P.length;let visits=[],k=0;while((P[k]>>2)===(P[(k+n-1)%n]>>2))k++;           // start of a visit
 for(let i=0;i<n;){const d=P[(k+i)%n]>>2;let l=1;while(l+i<n&&P[(k+i+l)%n]>>2===d)l++;visits.push([d,l]);i+=l}
 const rows=visits.map(v=>g.dots[v[0]][0]),h=Array(7).fill(0);rows.forEach((r,i)=>h[r]+=visits[i][1]);
 let turns=0,runs=0,last=0,run=0;for(let i=1;i<rows.length;i++){const d=rows[i]-rows[i-1];if(!d)continue;if(last&&d!==last)turns++;if(d===last)run++;else run=0;if(run>3)runs++;last=d}
 const longs=visits.filter(v=>v[1]>=3).length,ones=visits.filter(v=>v[1]===1).length,ent=-h.reduce((a,x)=>a+x/n*Math.log(x/n+1e-9),0);
 const score=ent*3-Math.abs(longs-20)*.12-Math.abs(turns-34)*.06-runs*.25-Math.abs(ones/visits.length-.5)*3;
 if(!best||score>best.score)best={score,on:[...on],P,visits:visits.length,longs,turns,runs,h}}
// start on the middle row after a long rest, at the start of a visit
const P=best.P,n=196;let c=[];for(let i=0;i<n;i++){const d=P[i]>>2;if(P[(i+n-1)%n]>>2!==d&&g.dots[d][0]===3){let l=1;while(P[(i+l)%n]>>2===d)l++;let b=1;const p=P[(i+n-1)%n]>>2;while(P[(i+n-1-b)%n]>>2===p)b++;c.push([b*2+l,i])}}
c.sort((a,b)=>b[0]-a[0]);const k=c[0][1],path=P.map((_,i)=>P[(k+i)%n]);
console.log('singles seen',seen,JSON.stringify({...best,on:0,P:0}));
fs.writeFileSync('path.json',JSON.stringify({path,on:best.on,gaps:g.gaps,side:g.side,cw:g.cw,dots:g.dots}));
const rot=d=>{const[r,c]=g.dots[d];return[c,6-r]+''};let ok1=true,ok3=true;for(let i=0;i<n;i++){const a=rot(path[i]>>2);if(g.dots[path[(i+49)%n]>>2]+''!==a)ok1=false;if(g.dots[path[(i+147)%n]>>2]+''!==a)ok3=false}console.log('quarter turn = shift by 49:',ok1,'or by 147:',ok3);
