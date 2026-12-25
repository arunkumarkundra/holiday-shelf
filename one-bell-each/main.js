{
const $=s=>document.querySelector(s),TAU=Math.PI*2,COL=['#4fa3e0','#f08a3c','#58b98a','#e88bb4','#fff1d6','#9b86e0'],WHO=['Blue','Orange','Green','Pink','White','Violet'];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* ---------- songs, read once ---------- */
const PC={c:0,d:2,e:4,f:5,g:7,a:9,b:11},CH={C:[0,4,7],D:[2,6,9],Dm:[2,5,9],E:[4,8,11],Em:[4,7,11],F:[5,9,12],G:[7,11,14],Am:[9,12,16]};
function read(S){let t=0;const n=[];for(let w of S.s.split(/\s+/)){if(!w||w==='|')continue;const all=w[0]==='*';if(all)w=w.slice(1);const[a,...z]=w.split('='),[p,d]=a.split('/'),m=PC[p[0]]+(p[1]==='#'?1:p[1]==='b'&&p.length>2?-1:0)+12*(+p.at(-1)+1);n.push({i:n.length,t,d:+d,m:m+S.k,w:z.join('=').replace(/_/g,'\u00a0'),all});t+=+d}
 // the piano underneath: a low note, then the chord, voiced in the middle
 const A=[];let u=0;const mid=pc=>{let x=52+(pc-52%12+120)%12;return x};
 for(const s of S.c.split(' ')){const[c,l]=s.split(':'),L=+l;if(c==='S'){for(let b=0;b<L;b++){const o=[7,12,12,0][b%4];A.push({t:u+b,m:36+S.k+o,v:.3,d:4})}}
  else if(c!=='-'){const h=CH[c].map(x=>x+S.k),bass=36+((h[0])%12+12)%12+(((h[0])%12+12)%12<3?12:0),fif=bass+7>50?bass-5:bass+7,up=h.map(x=>mid(x%12)).sort((a,b)=>a-b);
   for(let b=0;b<L;b++){const k=(S.m===4||S.m===8)?b%4:b%3;if(k===0||(k===2&&S.m===4&&L>2))A.push({t:u+b,m:k?fif:bass,v:.42,d:2});else if(S.bpm>60)for(const x of up)A.push({t:u+b,m:x,v:.2,d:1})}}
  u+=L}
 S.notes=n;S.acc=A.sort((a,b)=>a.t-b.t);S.len=t;S.clen=u;return S}
SONGS.forEach(read);

/* ---------- who has which note ----------
   Notes that repeat stay with one person, up to three at a time. Out of many tries we keep the split where everybody
   has about the same to do, the tune goes round, and people tend to get the same pitches back. */
function deal(S,P){const U=[],N=S.notes;N.forEach((n,i)=>{const u=U.at(-1),b=N[i-1];if(!n.all&&u&&b&&!b.all&&b.m===n.m&&u.c<3)u.c++,u.to=i;else U.push({m:n.m,c:1,i,to:i,all:n.all,q:n.d<1})});
 const V=U.filter(u=>!u.all),pit=[...new Set(V.map(u=>u.m))],tot=V.reduce((a,u)=>a+u.c,0),m=tot/P;let s=N.length*7919+P*31;const r=()=>(s=(s*16807+11)%2147483647)/2147483647;
 const cost=a=>{const c=Array(P).fill(0),h={};let k=0;V.forEach((u,i)=>{c[a[i]]+=u.c;const x=V[i-1];if(x&&u.i===x.to+1&&a[i-1]===a[i])k+=x.q||u.q?6:3;(h[u.m]||=Array(P).fill(0))[a[i]]++});for(const x of c)k+=(x-m)**2/m*2+(x?0:40);for(const p in h){const z=h[p];k+=(z.reduce((x,y)=>x+y)-Math.max(...z))*.22}return k};
 let best=null,bc=1e9;for(let z=0;z<10;z++){const o={};pit.slice().sort(()=>r()-.5).forEach((p,i)=>o[p]=i%P);let a=V.map(u=>o[u.m]),c=cost(a);for(let i=0;i<900;i++){const b=a.slice(),x=r()*V.length|0;if(r()<.6)b[x]=r()*P|0;else{const y=r()*V.length|0;[b[x],b[y]]=[b[y],b[x]]}const d=cost(b);if(d<=c){a=b;c=d}}if(c<bc){bc=c;best=a}}
 const own=N.map(()=>-1);V.forEach((u,i)=>{for(let j=u.i;j<=u.to;j++)own[j]=best[i]});return own}

/* ---------- sound ---------- */
const MAP={bell:[[79,79.082],[84,84.117],[91,91.118]],harp:[[59,58.859],[62,61.869],[65,64.988],[69,68.91],[72,71.889],[76,75.877],[79,78.949],[83,82.917]],wood:[[59,59.025],[65,64.996],[72,72.045],[79,78.977],[83,83]],piano:Array.from({length:12},(_,i)=>[39+3*i,39+3*i])};
let ac,bus,BUF={},snd='bell',load={};
function wire(ac){const o=ac.createGain(),w=ac.createConvolver(),g=ac.createGain(),l=ac.createBiquadFilter(),n=ac.sampleRate*2|0,b=ac.createBuffer(2,n,ac.sampleRate);for(let c=0;c<2;c++){const d=b.getChannelData(c);let y=0,s=7+c*13;for(let i=0;i<n;i++){const t=i/ac.sampleRate;s=(s*16807)%2147483647;y+=(.1+.2*Math.exp(-t*3))*(s/1073741823.5-1-y);d[i]=y*Math.exp(-t*3)*Math.min(1,t/.012)}}w.buffer=b;g.gain.value=.38;l.type='lowpass';l.frequency.value=4200;l.Q.value=.3;o.gain.value=.9;o.connect(l);o.connect(w);w.connect(g);g.connect(l);l.connect(ac.destination);return o}
async function get(ac,k,to=BUF){await Promise.all(MAP[k].map(async([m])=>{if(to[k+m])return;const r=await fetch(`sound/${k}${m}.mp3`);if(!r.ok)throw Error(k+m);const x=await r.arrayBuffer(),b=await new Promise((y,n)=>ac.decodeAudioData(x,y,n)),d=b.getChannelData(0);let i=0,p=0;for(let j=0;j<Math.min(d.length,9000);j++)p=Math.max(p,Math.abs(d[j]));while(i<9000&&Math.abs(d[i])<p*.08)i++;to[k+m]={b,o:Math.max(0,i/b.sampleRate-.006)}}))}
const need=k=>load[k]||(load[k]=get(ac,k).catch(e=>{delete load[k];throw e}));
function wake(){if(!ac){ac=new(window.AudioContext||window.webkitAudioContext)();bus=wire(ac)}if(ac.state!=='running')ac.resume()}
function hit(ac,to,B,k,m,v,at,len=9){if(k!=='piano')len=.75;let e=null;if(k==='bell')e=m<=81?MAP.bell[0]:m<=86?MAP.bell[1]:MAP.bell[2];else for(const x of MAP[k])if(!e||Math.abs(x[0]-m)<Math.abs(e[0]-m))e=x;const s=B[k+e[0]];if(!s)return;const q=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();q.buffer=s.b;q.playbackRate.value=2**((m-e[1])/12);f.type='lowpass';f.Q.value=.3;f.frequency.value=k==='piano'?700+2600*v:k==='bell'?1500+1300*v+(m-70)*40:1700+1600*v;
 const a=v*{bell:.56,harp:.95,wood:.8,piano:1.25}[k];g.gain.setValueAtTime(0,Math.max(0,at-.002));g.gain.linearRampToValueAtTime(a,at+(k==='piano'?.012:.016));g.gain.setValueAtTime(a,at+len);g.gain.setTargetAtTime(0,at+len,k==='piano'?.14:.42);q.connect(f);f.connect(g);g.connect(to);q.start(at,s.o);q.stop(at+len+2.4);return{q,g}}
const now=()=>ac?ac.currentTime:performance.now()/1000;
const ring=(m,v=.8)=>hit(ac,bus,BUF,snd,m,v,ac.currentTime+.004);

/* ---------- drawing ---------- */
function bell(c,x,y,a,R,col,o={}){ // the handle points away from the middle, towards whoever is sitting there
 const{g=0,sw=0,dim=0}=o;c.save();c.translate(x,y);
 c.fillStyle='#4a0b1566';c.beginPath();c.arc(2,5,R*1.04,0,TAU);c.fill();c.fillStyle=col;c.beginPath();c.arc(0,0,R,0,TAU);c.fill();c.strokeStyle='#ffffff55';c.lineWidth=R*.05;c.beginPath();c.arc(0,0,R*.88,0,TAU);c.stroke();
 if(g>0){c.strokeStyle=`rgba(255,236,170,${g})`;c.lineWidth=R*.13;c.beginPath();c.arc(0,0,R*(1.12+.05*g),0,TAU);c.stroke()}
 c.rotate(a+sw);c.scale(R/60,R/60);c.translate(0,-4);
 c.fillStyle='#2a040a33';c.beginPath();c.ellipse(4,-2,33,34,0,0,TAU);c.fill();
 c.strokeStyle='#3a1a12';c.lineWidth=9;c.lineCap='round';c.beginPath();c.moveTo(-6,14);c.bezierCurveTo(-13,52,13,52,6,14);c.stroke(); // handle, a leather loop
 c.fillStyle='#8a5a1c';c.fillRect(-7,9,14,8);
 const G=c.createLinearGradient(-30,0,30,0);G.addColorStop(0,'#a8701e');G.addColorStop(.28,'#ffe6a0');G.addColorStop(.5,'#eeb848');G.addColorStop(1,'#96601a');
 c.fillStyle='#3a1a12';c.beginPath();c.arc(sw*60,-39,6,0,TAU);c.fill();
 c.fillStyle=G;c.beginPath();c.moveTo(-9,11);c.bezierCurveTo(-24,8,-20,-20,-32,-33);c.quadraticCurveTo(0,-42,32,-33);c.bezierCurveTo(20,-20,24,8,9,11);c.closePath();c.fill();
 c.strokeStyle='#7d4e14';c.lineWidth=2.4;c.beginPath();c.moveTo(-25,-21);c.quadraticCurveTo(0,-29,25,-21);c.stroke();c.fillStyle='#fff6d0';c.globalAlpha=.75;c.beginPath();c.ellipse(-10,-8,3,11,.22,0,TAU);c.fill();c.globalAlpha=1;
 c.restore();if(dim){c.fillStyle=`rgba(74,11,21,${dim})`;c.beginPath();c.arc(x,y,R*1.02,0,TAU);c.fill()}}
function cloth(c,W,H,s=1){c.fillStyle='#6d1420';c.fillRect(0,0,W,H);c.strokeStyle='#7d1e2b';c.lineWidth=1.5;const d=34*s;c.beginPath();for(let x=-H;x<W+H;x+=d){c.moveTo(x,0);c.lineTo(x+H,H);c.moveTo(x,H);c.lineTo(x+H,0)}c.stroke();c.fillStyle='#8a2a36';for(let y=0,j=0;y<H+d;y+=d/2,j++)for(let x=(j%2)*d/2;x<W+d;x+=d){c.beginPath();c.arc(x,y,1.7*s,0,TAU);c.fill()}}
function lamp(c,x,y,r,col,al=1){const g=c.createRadialGradient(x,y,0,x,y,r*2.6);g.addColorStop(0,`rgba(255,240,190,${.75*al})`);g.addColorStop(1,'rgba(255,220,140,0)');c.fillStyle=g;c.beginPath();c.arc(x,y,r*2.6,0,TAU);c.fill();c.globalAlpha=al;c.fillStyle=col;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.fillStyle='#fffbe8';c.beginPath();c.arc(x,y,r*.55,0,TAU);c.fill();c.globalAlpha=1}
const fit=(cv)=>{const d=Math.min(2,devicePixelRatio||1),r=cv.getBoundingClientRect(),w=r.width,h=r.height;if(cv.width!==Math.round(w*d)||cv.height!==Math.round(h*d)){cv.width=Math.round(w*d);cv.height=Math.round(h*d)}const c=cv.getContext('2d');c.setTransform(d,0,0,d,0,0);return[c,w,h]};
/* seats: along the edges, in the order you'd count round the table */
function seats(P,W,H){const tall=H>=W,a=tall?W:H,b=tall?H:W,R=Math.min(a*.155,b*.105,92),e=R*1.18+4,B=[];
 const F={1:[['B',.25],['B',.75]],2:[['B',.5],['T',.5]],3:[['B',.5],['L',.32],['R',.32]],4:[['B',.5],['L',.5],['T',.5],['R',.5]],5:[['B',.5],['L',.5],['T',.5],['R',.32],['R',.68]],6:[['B',.5],['L',.67],['L',.33],['T',.5],['R',.33],['R',.67]]}[P];
 for(let[s,f]of F){if(!tall){s={B:'R',T:'L',L:'B',R:'T'}[s];if(P===1){s='B'}}const ex=s==='B'||s==='T'?R*1.2+14:e;B.push(s==='B'?{x:W*f,y:H-ex-(P===1?44:0),a:0}:s==='T'?{x:W*f,y:ex+(tall?0:0),a:Math.PI}:s==='L'?{x:e,y:H*(tall?f:f),a:Math.PI/2}:{x:W-e,y:H*f,a:-Math.PI/2})}
 return B.map((q,i)=>({...q,R,col:COL[i],who:WHO[i],i}))}

/* ---------- the game ---------- */
let P=4,G=null,raf=0;
function start(S){wake();const n=P===1?2:P;G={S,n,own:deal(S,n),st:'greet',seen:new Set,i:0,p:0,T:S.bpm/60,ai:0,last:0,t:now(),fx:[],sw:Array(n).fill(0),glow:Array(n).fill(0),done:new Set,log:[],wait:[],late:Array.from({length:n},()=>[]),due:null,buf:null,W:0};
 $('#home').hidden=$('#top').hidden=true;$('#game').hidden=false;$('#menu').hidden=$('#end').hidden=true;$('#stop').hidden=false;scrollTo(0,0);G.ok=false;const g=G;Promise.all([need(snd),need('piano')]).then(()=>g.ok=true,()=>g.bad=true);cancelAnimationFrame(raf);raf=requestAnimationFrame(frame);try{history.pushState({g:1},'')}catch{}}
const firstOf=k=>{const n=G.S.notes.find(n=>G.own[n.i]===k);return n?n.m:G.S.notes[0].m};
const cur=()=>G.S.notes[G.i];
function chord(k){const r=G.S.notes.at(-1).m,h=[0,4,7,12,-5,16];return cur().m+(G.i===G.S.notes.length-1?h[k%6]:[0,-12,-5,-8,4,7][k%6])}
function touch(k){if(!G||G.pause)return;if(!G.ok)return;wake();const g=G;g.sw[k]=1;
 if(g.st==='greet'){ring(firstOf(k),.6);wave(k);g.seen.add(k);if(g.seen.size===g.n){g.st='ready';g.rt=now()+1.1}return}
 if(g.st==='over'||g.st==='hear'){if(g.st==='over')ring(firstOf(k),.4);return}
 if(g.st!=='play')return;const n=cur(),left=n.t-g.p;
 if(n.all){if(left>.6||g.done.has(k))return;if(!g.done.size){beat(n);say(n)}g.done.add(k);const m=chord([...g.done].length-1);ring(m,.72);note(m,.72,k);wave(k);if(g.done.size===g.n)next();return}
 const mine=g.own[n.i]===k,b=g.S.notes[g.i-1],gap=b?n.t-b.t:1;
 if(mine&&left<=Math.max(.45,gap*.55)){strike(n,k);if(g.buf&&now()-g.buf.t<.4){const x=g.buf;g.buf=null;const y=cur();if(y&&!y.all&&g.own[y.i]===x.k&&g.st==='play')setTimeout(()=>G===g&&cur()===y&&strike(y,x.k),90)}return}
 const y=g.S.notes[g.i+1];if(!mine&&y&&!y.all&&g.own[y.i]===k&&left<.2&&y.t-n.t<=.5)g.buf={k,t:now()};g.no=[k,now()]}
function beat(n){const g=G;g.p=n.t;const t=now();if(g.last&&g.lt!=null){const db=n.t-g.lt,dt=t-g.last,over=dt-db/g.T;if(db>0){const inst=db/Math.max(.05,dt),B=g.S.bpm/60;if(over>1.2)g.T=Math.max(B*.6,g.T*.96);else if(over<.16&&over>-.08)g.T+=(B-g.T)*.05;else g.T=Math.max(B*.5,Math.min(B*1.6,g.T*.68+inst*.32))}}g.last=t;g.lt=n.t;play(n.t,true)}
const whole=i=>{const N=G.S.notes;let a=i,b=i;while(a>0&&(N[a-1].w.endsWith('-')||!N[a].w))a--;while(b<N.length-1&&(N[b].w.endsWith('-')||(!N[b].w&&b>a&&N[b-1].w.endsWith('-'))))b++;return N.slice(a,b+1).map(n=>n.w.replace(/-$/,'')).join('')};
function strike(n,k){const g=G,t=now(),w=g.due!=null?t-g.due:0;g.late[k].push(Math.max(0,w));if(w>1.2&&(!g.worst||w>g.worst.w))g.worst={w,k,n:whole(g.i),i:g.i};beat(n);const v=(n.t%g.S.m===0?.84:.74);ring(n.m,v);note(n.m,v,k);wave(k);say(n);next()}
function note(m,v,k){G.log.push([G.p,m,v,k,now()])}
function play(to,inc){const g=G,A=g.S.acc;while(g.ai<A.length&&(inc?A[g.ai].t<=to+1e-6:A[g.ai].t<to-1e-6)){const a=A[g.ai++];if(a.t<to-.6)continue;const h=hit(ac,bus,BUF,'piano',a.m,a.v,ac.currentTime+.01,a.d/g.T);g.log.push([a.t,a.m,a.v,-1,now(),a.d/g.T])}}
function say(n){if(n.w)G.word=n.w}
function next(){const g=G;g.i++;g.due=null;g.done.clear();if(g.i>=g.S.notes.length){g.st='last';g.et=now()+2.6;g.party=now()}}
function wave(k){G.fx.push({k,t:now()});if(G.fx.length>24)G.fx.shift()}
function step(){const g=G,t=now(),dt=Math.min(.1,Math.max(0,t-g.t));g.t=t;for(let k=0;k<g.n;k++)g.sw[k]=Math.max(0,g.sw[k]-dt*1.6);if(g.pause)return;
 if(g.st==='ready'&&t>g.rt){g.st='play';g.p=-1.2;g.last=0}
 if(g.st==='play'){const n=cur();g.p=Math.min(n.t,g.p+dt*g.T);play(g.p,false);if(g.p>=n.t-1e-9&&g.due==null)g.due=t;if(g.buf&&t-g.buf.t>.4)g.buf=null}
 if(g.st==='last'){g.p+=dt*g.T;play(g.p,true);if(t>g.et&&g.p>=Math.min(g.S.len,g.S.clen)-.01)finish()}
 if(g.st==='hear'){const L=g.rep;while(g.ri<L.length&&L[g.ri].t<t-g.h0+.12){const x=L[g.ri++],at=ac.currentTime+Math.max(.005,x.t-(t-g.h0));hit(ac,bus,BUF,x.b>=0?snd:'piano',x.m,x.v,at,x.b>=0?9:x.l);if(x.b>=0)setTimeout(()=>{if(G===g&&g.st==='hear'){g.sw[x.b]=1;wave(x.b)}},120)}if(g.ri>=L.length&&t-g.h0>L.at(-1).t+2.4){g.st='over';$('#end').hidden=false}}}
function finish(){const g=G;g.st='over';$('#stop').hidden=true;const E=$('#end');E.querySelector('h3').textContent=['Well rung','That was a song','Take a bow'][g.S.notes.length%3];const L=[];const avg=g.late.map((a,k)=>[a.length>2?a.reduce((x,y)=>x+y,0)/a.length:9,k]).sort((a,b)=>a[0]-b[0]);
 if(P===1)L.push(`${g.S.notes.length} notes, two hands.`);else{L.push(`${WHO[avg[0][1]]} was the steadiest.`);}
 if(g.worst)L.push(`The longest wait was ${g.worst.w<10?g.worst.w.toFixed(1):Math.round(g.worst.w)} seconds${P===1?'':`, for ${WHO[g.worst.k]}`}${g.worst.n?`, just before “${g.worst.n.replace(/[^\p{L}’ ]/gu,'')}”`:''}.`);else L.push('Nobody kept anybody waiting.');
 $('#say').textContent=L.join(' ');E.hidden=false}
/* hear yourselves: what you played, in your own time, with the long waits left out */
function hear(){const g=G;wake();const o=[];let t=0,lt=null,lp=0;for(const[p,m,v,b,at,l]of g.log){if(lt!=null){const d=at-lt,want=(p-lp)/g.T;t+=Math.min(d,want+.35)}lt=at;lp=p;o.push({t,m,v,b,l})}g.rep=o;g.ri=0;g.h0=now()+.5;g.st='hear';g.fx=[];$('#end').hidden=true;$('#stop').hidden=true;$('#game').focus?.()}
function leave(){G=null;cancelAnimationFrame(raf);$('#game').hidden=true;$('#home').hidden=$('#top').hidden=false}

function text(c,s,x,y,a,px,max,col='#fff1d6',f="600 %px 'Grenze',serif"){c.save();c.translate(x,y);c.rotate(a);c.font=f.replace('%',px);const w=c.measureText(s).width;if(w>max)c.font=f.replace('%',px*max/w);c.fillStyle=col;c.textAlign='center';c.textBaseline='middle';c.fillText(s,0,0);c.restore()}
function para(c,L,x,y,a,px,max){c.save();c.font=`600 ${px}px 'Grenze',serif`;px*=Math.min(1,max/Math.max(...L.map(s=>c.measureText(s).width)));c.translate(x,y);c.rotate(a);L.forEach((s,i)=>text(c,s,0,(i-(L.length-1)/2)*px*1.12,0,px,max));c.restore()}
function frame(){if(!G)return;raf=requestAnimationFrame(frame);step();if(!G)return;const g=G,[c,W,H]=fit($('#cv')),t=now(),Q=seats(P,W,H),cx=W/2,cy=H/2;g.Q=Q;cloth(c,W,H);
 const side=P>2&&H>=W,low=H<W&&P>2,mw=side?W-Q[0].R*5.2:low?W*.4:W*.8,big=Math.min(Math.min(W,H)*.12,low?(H-2*(Q[0].R*2.35+14))/3:999),both=P>1;
 const flip=(L,px,gap)=>{if(both){para(c,L,cx,cy+gap,0,px,mw);para(c,L,cx,cy-gap,Math.PI,px,mw)}else para(c,L,cx,cy-H*.1,0,px,mw)};
 // rings going out from a bell that has just been rung
 for(const f of g.fx){const u=(t-f.t)/1.5;if(u<0||u>1)continue;const q=Q[f.k];c.strokeStyle=`rgba(255,226,150,${.55*(1-u)**2})`;c.lineWidth=2.5;for(const r of[1,1.32]){c.beginPath();c.arc(q.x,q.y,q.R*(r+u*2.2),0,TAU);c.stroke()}}
 if(g.st==='play'||g.st==='ready'){ // lights on their way
  const N=g.S.notes,far=3.6;for(let j=Math.min(N.length-1,g.i+14);j>=g.i;j--){const n=N[j],d=n.t-g.p;if(d>far)continue;const u=1-Math.max(0,d)/far,al=Math.min(1,(far-d)*1.6);for(const q of Q){if(!n.all&&g.own[n.i]!==q.i)continue;if(n.all&&g.done.has(q.i)&&j===g.i)continue;const dx=cx-q.x,dy=cy-q.y,L=Math.hypot(dx,dy)||1,e=q.R*1.06,s=e+(L-e-6)*(1-u);const z=j===g.i&&d<=0&&!calm?Math.sin(t*6)*2:0;g.st==='play'&&lamp(c,q.x+dx/L*(s+z),q.y+dy/L*(s+z),Math.max(5,q.R*(j===g.i?.17:.12)),q.col,al)}}}
 for(const q of Q){const k=q.i,sw=calm?0:Math.sin((1-g.sw[k])*16)*.3*g.sw[k]**1.4;let gl=0;if(g.st==='greet'&&!g.seen.has(k))gl=calm?.8:.5+.5*Math.sin(t*4+k);if(g.st==='play'){const n=cur(),me=n.all?!g.done.has(k):g.own[n.i]===k,d=n.t-g.p;if(me&&d<.5)gl=d<=0?(calm?1:.75+.25*Math.sin(t*7)):.5-d}if(g.st==='last')gl=Math.max(0,1-(t-g.party)/2.4);
  const no=g.no&&g.no[0]===k&&t-g.no[1]<.3&&g.st==='play'?Math.sin((t-g.no[1])*50)*3*(1-(t-g.no[1])/.3):0;bell(c,q.x+(q.a%Math.PI?0:no),q.y+(q.a%Math.PI?no:0),q.a,q.R,q.col,{g:gl,sw,dim:g.st==='greet'&&g.seen.has(k)&&g.seen.size<g.n?.0:0})}
 if(!g.ok){flip([g.bad?'The bells didn’t arrive.':'Unpacking the bells…',...(g.bad?['Go back and try again.']:[])],Math.min(24,big*.6),both?big*1.5:0)}
 else if(g.st==='greet')flip(P===1?['Two bells for you.','Touch each one.']:g.seen.size?[`${g.n-g.seen.size} more`]:side?['Everyone,','touch','your bell']:low?['Everyone, touch your bell']:['Everyone,','touch your bell'],Math.min(30,big*(low?.9:.72)),both?big*(low?1:1.6):0);
 else if(g.st==='ready')flip(side?['Ring when','a light','comes']:low?['Ring when a light comes']:['Ring when','a light comes'],Math.min(30,big*(low?.9:.72)),both?big*(low?1:1.6):0);
 else if(g.st==='play'||g.st==='last'){if(g.word&&!(g.st==='play'&&cur().all&&g.p>=cur().t))flip([g.word],big*.95,big*1.05);else if(g.st==='play'&&cur().all&&g.p>=cur().t-.6)flip(['All!'],big*1.1,big*1.05);
  // how far along the song is: a ring of small lights in the middle
  const D=24,f=Math.min(1,Math.max(0,g.p/g.S.len));for(let i=0;i<D;i++){const a=i/D*TAU-Math.PI/2,r=big*.42;c.fillStyle=i/D<f?'#f2c14e':'#4a0b15';c.beginPath();c.arc(cx+Math.cos(a)*r,cy+Math.sin(a)*r,big*.045,0,TAU);c.fill()}
  if(g.st==='last'&&!calm){const u=(t-g.party)/2.6;for(let i=0;i<40;i++){const a=i*2.399,r=u*Math.max(W,H)*.5*(.4+(i*37%60)/100);lamp(c,cx+Math.cos(a)*r,cy+Math.sin(a)*r,4,COL[i%Math.max(2,g.n)],Math.max(0,1-u))}}}
 else if(g.st==='hear')flip(['That was you'],Math.min(28,big*.7),both?big*1.3:0)}
$('#cv').addEventListener('pointerdown',e=>{e.preventDefault();if(!G||!G.Q)return;const r=$('#cv').getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;let b=null,bd=1e9;for(const q of G.Q){const d=Math.hypot(q.x-x,q.y-y);if(d<bd)bd=d,b=q}if(b&&bd<b.R*1.75)touch(b.i)});
for(const e of['touchstart','touchmove','contextmenu','gesturestart'])$('#game').addEventListener(e,v=>{if(v.target.id==='cv')v.preventDefault()},{passive:false});
addEventListener('keydown',e=>{if(!G||e.repeat)return;const k='123456'.indexOf(e.key);if(k>=0&&k<G.n)touch(k)});
$('#stop').onclick=()=>{if(!G)return;G.pause=true;$('#menu').hidden=false};
const back=()=>{$('#menu').hidden=true;G.pause=false;G.t=now();if(G.due)G.due=now();G.last=0};$('#go').onclick=back;
$('#re').onclick=()=>{const S=G.S;restart(S)};$('#ag').onclick=()=>restart(G.S);$('#hear').onclick=hear;
function restart(S){const g=G;G=null;start(S);G.seen=new Set(Array.from({length:G.n},(_,i)=>i));G.st='ready';G.rt=now()+1.2}
for(const i of['#ot','#o2'])$(i).onclick=()=>{leave();scrollTo(0,0)};
addEventListener('popstate',()=>{if(G)leave()});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&G&&G.st==='play'){G.pause=true;$('#menu').hidden=false}});

/* ---------- the first page ---------- */
$('#songs').innerHTML=SONGS.map((s,i)=>`<li><button data-i="${i}"><b>${s.n}</b><span>${s.by}<i>${s.e}</i></span></button></li>`).join('');
$('#songs').onclick=e=>{const b=e.target.closest('button');if(b)start(SONGS[+b.dataset.i])};
const seg=(id,f)=>$(id).onclick=e=>{const b=e.target.closest('button');if(!b)return;for(const q of $(id).children){q.classList.toggle('on',q===b);q.setAttribute('aria-pressed',q===b)}f(b)};
seg('#num',b=>{P=+b.textContent});seg('#snd',b=>{snd=b.dataset.v;wake();need(snd).then(()=>[67,72,76].forEach((m,i)=>hit(ac,bus,BUF,snd,m,.6,ac.currentTime+.05+i*.22)),()=>{})});
let H0=Array(6).fill(-9),HQ=[];function head(){if(G){return}const[c,W,H]=fit($('#top')),t=performance.now()/1000;cloth(c,W,H);HQ=[];const R=Math.min(W/8.4,H/5.6,58),cx=W/2,cy=H*.52,rx=Math.min(W/2-R*1.25,R*3.6),ry=Math.min(H*.5-R*1.2,R*2);for(let i=0;i<6;i++){const a=i/6*TAU+Math.PI/6,x=cx+Math.cos(a)*rx,y=cy+(Math.abs(Math.sin(a))>.9?Math.sin(a)*ry:Math.sign(Math.sin(a))*R*1.12),u=Math.max(0,1-(t-H0[i])*1.4);HQ.push([x,y,R]);lampline(c,cx,cy,x,y,t,i);bell(c,x,y,a-Math.PI/2,R,COL[i],{sw:calm?0:Math.sin((1-u)*16)*.3*u,g:u})}}
function lampline(c,cx,cy,x,y,t,i){const u=calm?.5:(t*.16+i*.37)%1;const s=.12+u*.42;lamp(c,cx+(x-cx)*s,cy+(y-cy)*s,5,COL[i],Math.min(1,u*5,(1-u)*5))}
(function f(){head();requestAnimationFrame(f)})();
$('#top').addEventListener('click',e=>{const r=$('#top').getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,i=HQ.findIndex(q=>Math.hypot(q[0]-x,q[1]-y)<q[2]*1.3);if(i<0)return;H0[i]=performance.now()/1000;wake();need(snd).then(()=>ring([67,69,72,74,76,79][i],.6),()=>{})});
window.__b={SONGS,deal,start,touch,wire,get,hit,MAP,leave,hear,now,setP(n){P=n},get g(){return G},cur:()=>cur(),owner:()=>G.own[cur().i]};
}
