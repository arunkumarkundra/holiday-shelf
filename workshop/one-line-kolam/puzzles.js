// "Four at once": every tap changes a gap and its three quarter-turn partners. How far can a board be from a single line?
const {Kolam:K}=require('./core.js');
function dist(kind,m,n,maps){const g=K.grid(K.shape(kind,m,n)),o=K.orbits(g,maps),N=2**o.length,D=new Int8Array(N).fill(-1);let q=[];
 for(let x=0;x<N;x++){const on=new Uint8Array(g.E);o.forEach((r,i)=>{if(x>>i&1)for(const e of r)on[e]=1});if(K.trace(g,on).length===1){D[x]=0;q.push(x)}}
 const S=q.length;for(let d=0;q.length;d++){const nx=[];for(const x of q)for(let i=0;i<o.length;i++){const y=x^1<<i;if(D[y]<0){D[y]=d+1;nx.push(y)}}q=nx}
 const H={};D.forEach(d=>H[d]=(H[d]||0)+1);return{orbits:o.length,solutions:S,H}}
const S=K.SYM;for(const[nm,...a]of[['quarter 3x3','rect',3,3,[S.quarter]],['quarter 5x5','rect',5,5,[S.quarter]],['quarter diamond3','diamond',3,3,[S.quarter]],['quarter diamond4','diamond',4,4,[S.quarter]],['mirror 4x4','rect',4,4,[S.mirror]],['half 3x3','rect',3,3,[S.half]],['half 3x5','rect',3,5,[S.half]],['mirror 5x4','rect',5,4,[S.mirror]]])console.log(nm,JSON.stringify(dist(...a)));
