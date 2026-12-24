const {Kolam:K}=require('./core.js');
for(const n of[3,5,7]){const g=K.grid(K.shape('rect',n,n)),S=K.SYM,o=K.orbits(g,[S.mirror,S.half]),mid=(n-1)/2;
 const spine=o.filter(q=>q.some(e=>{const[a,b]=g.gaps[e];return(g.dots[a][1]===mid&&g.dots[b][1]===mid)||(g.dots[a][0]===mid&&g.dots[b][0]===mid)})),free=o.filter(q=>!spine.includes(q));let c=0;
 for(let x=0;x<2**free.length;x++){const on=new Uint8Array(g.E);for(const q of spine)for(const e of q)on[e]=1;free.forEach((q,i)=>{if(x>>i&1)for(const e of q)on[e]=1});if(K.trace(g,on).length===1)c++}console.log('two mirrors',n,c,'free',free.length)}
