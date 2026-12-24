const {Kolam:K}=require('./core.js'),T=require('./counts.json');let bad=0,t0=Date.now();
for(const[k,v]of Object.entries(T)){const g=K.grid(k[0]==='d'?K.shape('diamond',+k.slice(1)):K.shape('rect',...k.split('x').map(Number)));if(g.E>150)continue;if(K.count(g)!==BigInt(v)){bad++;console.log('BAD',k)}}
console.log('exact counts in the page code: wrong',bad,Date.now()-t0,'ms');
for(const[k,s]of[['cross',2],['cross',5],['steps',3],['steps',7],['ring',2],['ring',5]]){const g=K.grid(K.shape(k,s)),t=Date.now(),c=K.count(g);let ok=K.connected(g);for(let i=0;i<200;i++)if(K.trace(g,K.randomSingle(g)).length!==1||K.trace(g,K.randomTree(g)).length!==1)ok=false;console.log(k,s,'dots',g.N,'gaps',g.E,ok?'ok':'BAD',String(c).slice(0,30),Date.now()-t,'ms')}
// small new shapes against listing
for(const[k,s]of[['steps',3],['cross',1],['ring',1]]){const g=K.grid(K.shape(k,s));let c=0;for(let x=0;x<2**g.E;x++){if(K.trace(g,Uint8Array.from({length:g.E},(_,i)=>x>>i&1)).length===1)c++}console.log(k,s,'listing',c,'formula',String(K.count(g)))}
