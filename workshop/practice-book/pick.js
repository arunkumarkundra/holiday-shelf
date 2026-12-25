// choose the kolams for the practice book; every one is checked to be a single line
const {Kolam:K}=require('../one-line-kolam/core.js'),fs=require('fs');let s=2412;const rnd=()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const B32='0123456789abcdefghijklmnopqrstuv',pack=b=>b.replace(/[01]{1,5}/g,x=>B32[parseInt(x.padEnd(5,'0'),2)]),LET={rect:'r',diamond:'d',cross:'c',steps:'s',ring:'o'};
const S=K.SYM,out={};
const one=(g,on)=>K.trace(g,on).length===1;
// all 35 on 3x3, one from each family of turns and flips
{const g=K.grid(K.shape('rect',3,3)),T=[];const maps=[(r,c)=>[r,c],(r,c)=>[c,2-r],(r,c)=>[2-r,2-c],(r,c)=>[2-c,r]].flatMap(f=>[f,(r,c)=>{const[a,b]=f(r,c);return[a,2-b]}]);
 const perm=maps.map(M=>g.gaps.map(([a,b])=>{const A=g.ix.get(M(...g.dots[a])+''),B=g.ix.get(M(...g.dots[b])+'');return g.side[A][g.nb[A].indexOf(B)]}));const seen=new Set;
 for(let x=0;x<4096;x++){const on=Uint8Array.from({length:12},(_,i)=>x>>i&1);if(!one(g,on))continue;const im=perm.map(p=>{const o=new Uint8Array(12);p.forEach((q,i)=>o[q]=on[i]);return[...o].join('')}).sort();if(seen.has(im[0]))continue;seen.add(im[0]);T.push({on:im[0],size:new Set(im).size,cross:on.reduce((a,b)=>a+b)})}
 T.sort((a,b)=>a.cross-b.cross||a.size-b.size||(a.on<b.on?-1:1));console.log('3x3 families',T.length,'members',T.reduce((a,t)=>a+t.size,0));out.all3=T}
// graded pages
const pickSym=(kind,m,n,syms,want,tries=6000)=>{const g=K.grid(K.shape(kind,m,n)),o=syms.length?K.orbits(g,syms.map(x=>S[x])):g.gaps.map((_,i)=>[i]);let best=null;for(let t=0;t<tries;t++){let on;if(syms.length){on=new Uint8Array(g.E);for(const q of o)if(rnd()<want)for(const e of q)on[e]=1;if(!one(g,on))continue}else on=want==='tree'?K.randomTree(g,rnd):K.randomSingle(g,rnd);
  // liking: interlaced, but with some open curves; no dot left hanging on one crossing too often
  const deg=g.dots.map((_,d)=>g.side[d].filter(e=>e>=0&&on[e]).length),x=on.reduce((a,b)=>a+b)/g.E,leaf=deg.filter(d=>d===1).length/g.N;const score=-Math.abs(x-(want==='tree'?.5:.74))*3-leaf*1.6+rnd()*.12;if(!best||score>best.score)best={score,on:[...on].join('')}}
 if(!best)throw Error('none '+kind+m);return{kind,m,n,on:best.on,dots:g.dots}};
const L=[['The first knot','rect',2,2,[],0,3],['Five dots','diamond',2,2,[],'tree',3],['Three by three, in a turn','rect',3,3,['quarter'],.7,4],['Three by three, in a mirror','rect',3,3,['mirror'],.7,4],['Thirteen dots','diamond',3,3,['quarter'],.7,4],['Four by four','rect',4,4,['mirror'],.7,6],['Steps','steps',4,4,['mirror'],.72,6],['Five by five, in a turn','rect',5,5,['quarter'],.72,8],['Five by five, in a mirror','rect',5,5,['mirror'],.72,8],['One dot in every space','rect',5,5,[],'tree',8],['Diamond','diamond',4,4,['quarter'],.74,8],['The great cross','cross',3,3,['quarter'],.72,8],['A ring','ring',2,2,[],.72,8]];
out.pages=L.map(([t,k,m,n,sy,w,st])=>({title:t,...pickSym(k,m,n,sy,w),stages:st}));
// heart and the kolam from the film
const own='000000000000000000001000100011101110011111110001111100000111000000010000000000000',a=[...own].flatMap((c,i)=>c==='1'?[[i/9|0,i%9]]:[]),r0=Math.min(...a.map(d=>d[0])),c0=Math.min(...a.map(d=>d[1])),hd=a.map(d=>[d[0]-r0,d[1]-c0]);{const g=K.grid(hd),o=K.orbits(g,[S.mirror]);let best=null;for(let t=0;t<200000;t++){const on=new Uint8Array(g.E);for(const q of o)if(rnd()<.7)for(const e of q)on[e]=1;if(one(g,on)){const x=on.reduce((p,q)=>p+q)/g.E,sc=-Math.abs(x-.74);if(!best||sc>best.sc)best={sc,on:[...on].join('')}}}
 if(!best){console.log('no mirror heart');best={on:[...K.randomSingle(g,rnd)].join('')}}out.pages.push({title:'A heart',kind:'own',m:7,n:7,on:best.on,dots:hd,stages:8,own})}
const F=JSON.parse(fs.readFileSync('../forty-nine-dots/path.json'));out.pages.push({title:'Forty-nine dots',kind:'rect',m:7,n:7,on:F.on.join(''),dots:F.dots,stages:12});
for(const p of out.pages){const g=K.grid(p.dots),on=Uint8Array.from(p.on,Number);if(!one(g,on))throw Error(p.title);p.code=p.kind==='own'?'x'+pack(p.own)+'-'+pack(p.on):LET[p.kind]+(p.kind==='rect'?p.m+'x'+p.n:p.m)+'-'+pack(p.on);
 // start: the top-left outermost dot, at its outside, so the first stroke is easy to place
 let P=K.trace(g,on)[0];const d0=g.dots.map((d,i)=>[d[0]+d[1]*1.01+(g.side[i][0]>=0&&on[g.side[i][0]]?.5:0)+(g.side[i][3]>=0&&on[g.side[i][3]]?.5:0),i]).sort((x,y)=>x[0]-y[0])[0][1];const k=P.indexOf(d0*4+3);P=P.map((_,i)=>P[(k+i)%P.length]);p.path=P;p.side=g.side;p.cw=g.cw;p.gaps=g.gaps;p.N=g.N;console.log(p.title.padEnd(28),p.N,'dots',[...p.on].filter(c=>c==='1').length+'/'+g.E,p.code)}
{const g=K.grid(K.shape('rect',3,3));out.g3={dots:g.dots,side:g.side,cw:g.cw};out.all3.forEach(t=>t.path=K.trace(g,Uint8Array.from(t.on,Number))[0])}
fs.writeFileSync('book.json',JSON.stringify(out));
