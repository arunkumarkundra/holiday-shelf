(()=>{'use strict';
const $=i=>document.getElementById(i),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e},clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const KEY='dont-lift-a-finger',load=()=>{try{return JSON.parse(localStorage.getItem(KEY))||{}}catch{return{}}},keep=()=>{try{localStorage.setItem(KEY,JSON.stringify(G))}catch{}};
const G=Object.assign({d:[],used:[],lev:'mixed',knows:false,turn:0,word:''},load());if(!Array.isArray(G.d))G.d=[];
const MAX=24,NUM=['no','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve'],num=n=>NUM[n]||String(n),cap=s=>s[0].toUpperCase()+s.slice(1);

/* ---------- words ---------- */
function newWord(){
 let k=G.lev==='easy'?'easy':G.lev==='mad'?'mad':G.turn<3?'easy':G.turn>=6&&G.turn%5===0?'mad':'more';
 let L=WORDS[k].filter(w=>!G.used.includes(w));if(!L.length){G.used=G.used.filter(w=>!WORDS[k].includes(w));L=WORDS[k]}
 G.word=L[Math.floor(Math.random()*L.length)];G.used.push(G.word);keep()}

/* ---------- the paper ---------- */
const paper=$('paper'),cv=$('c'),cx=cv.getContext('2d');let W=0,H=0,D=1,st='',pts=[],raw=null,len=0,most=1,down=null,grace=0,ghost=null,seen=false,anim=0;
function fit(){const r=paper.getBoundingClientRect();if(!r.width)return;const oW=W,oH=H;W=r.width;H=r.height;D=Math.min(3,devicePixelRatio||1);cv.width=Math.round(W*D);cv.height=Math.round(H*D);most=Math.min(W,H)*13;
 if(pts.length&&oW&&(oW!==W||oH!==H)){const k=Math.min(W/oW,H/oH);pts=pts.map(p=>[(p[0]-oW/2)*k+W/2,(p[1]-oH/2)*k+H/2]);len*=k}paint()}
const thick=()=>clamp(Math.min(W,H)*.026,8,14);
function trace(x,P){x.beginPath();x.moveTo(P[0][0],P[0][1]);if(P.length===1)x.lineTo(P[0][0]+.01,P[0][1]);for(let i=1;i<P.length-1;i++)x.quadraticCurveTo(P[i][0],P[i][1],(P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2);if(P.length>1)x.lineTo(P.at(-1)[0],P.at(-1)[1])}
function paint(){cx.setTransform(D,0,0,D,0,0);cx.clearRect(0,0,W,H);cx.lineCap=cx.lineJoin='round';
 if(ghost&&!pts.length){const f=place(ghost,W,H,.66,.6);cx.strokeStyle='rgba(255,255,255,.42)';cx.lineWidth=3;cx.setLineDash([1,11]);trace(cx,f);cx.stroke();cx.setLineDash([]);const t=calm?0:(performance.now()%2600)/2600,q=f[Math.floor(Math.min(1,t*1.25)*(f.length-1))];cx.fillStyle='#ffc83d';cx.beginPath();cx.arc(q[0],q[1],11,0,7);cx.fill()}
 // the thread that is left: a ball that gets smaller
 if(st==='ready'||st==='draw'){const left=clamp(1-len/most,0,1),r=lerp(4,20,Math.sqrt(left)),x=W-36,y=36,low=left<.22;cx.fillStyle=low?'#ffc83d':'#fff';cx.beginPath();cx.arc(x,y,r,0,7);cx.fill();cx.save();cx.clip();cx.strokeStyle='#3349ec';cx.lineWidth=1.7;for(const[a,b,q]of[[-.55,-.2,1.15],[-.2,-.5,1.05],[.5,.5,1.2],[.85,.75,1.3],[.2,.95,1.0]]){cx.beginPath();cx.arc(x+a*r*1.3,y+b*r*1.3,r*q,0,7);cx.stroke()}cx.restore()}
 if(pts.length){cx.strokeStyle='#fff';cx.lineWidth=thick();trace(cx,pts);cx.stroke()}}
function spin(){cancelAnimationFrame(anim);if(ghost&&!pts.length&&!calm&&st==='try'){paint();anim=requestAnimationFrame(spin)}}
// fit a drawing into a box w x h, centred
function place(P,w,h,fx,fy,most=1e9){let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const p of P){a=Math.min(a,p[0]);b=Math.min(b,p[1]);c=Math.max(c,p[0]);d=Math.max(d,p[1])}const k=Math.min(w*fx/Math.max(1,c-a),h*fy/Math.max(1,d-b),most);return P.map(p=>[w/2+(p[0]-(a+c)/2)*k,h/2+(p[1]-(b+d)/2)*k])}
const at=e=>{const r=paper.getBoundingClientRect();return[clamp(e.clientX-r.left,4,r.width-4),clamp(e.clientY-r.top,4,r.height-4)]};
function add(p){const l=pts.at(-1);if(!l){pts.push(p);raw=p;return}const q=[lerp(l[0],p[0],.55),lerp(l[1],p[1],.55)],d=Math.hypot(q[0]-l[0],q[1]-l[1]);if(d<1.6)return;if(len+d>most){finish('thread');return}pts.push(q);len+=d;raw=p}
paper.addEventListener('pointerdown',e=>{e.preventDefault();
 if(st==='peek'){nudge();return}
 if(grace&&down===null&&raw){const p=at(e);if(Math.hypot(p[0]-raw[0],p[1]-raw[1])<70){clearTimeout(grace);grace=0;down=e.pointerId;try{paper.setPointerCapture(down)}catch{}add(p);return}}
 if(st!=='ready'&&st!=='try'||down!==null||pts.length)return;down=e.pointerId;try{paper.setPointerCapture(down)}catch{}pts=[];len=0;add(at(e));if(st==='ready')go('draw');else{$('hint').textContent='';say('Don’t lift!')}paint()});
paper.addEventListener('pointermove',e=>{if(e.pointerId!==down)return;e.preventDefault();for(const q of(e.getCoalescedEvents?.().length?e.getCoalescedEvents():[e]))add(at(q));paint()});
const up=e=>{if(e.pointerId!==down)return;down=null;if(raw&&pts.length){const l=pts.at(-1),d=Math.hypot(raw[0]-l[0],raw[1]-l[1]);if(d>1)pts.push(raw)}grace=setTimeout(()=>{grace=0;finish('lift')},260)};
paper.addEventListener('pointerup',up);paper.addEventListener('pointercancel',up);
for(const t of['touchstart','touchmove','contextmenu','dragstart'])paper.addEventListener(t,e=>e.preventDefault(),{passive:false});
let why='';
function finish(w){if(st!=='draw'&&st!=='try')return;clearTimeout(grace);grace=0;down=null;
 if(len<Math.min(W,H)*.22){pts=[];len=0;raw=null;paint();if(st==='try'){say('Draw this fish. <b>Don’t lift your finger.</b>','That was very short. Try again.');spin()}else{go('ready');say('That was only a dot.','You may start again.')}return}
 why=w;if(st==='try'){ghost=null;paint();go('tried')}else go('ask')}
function nudge(){const b=$('peek');if(!calm)b.animate([{transform:'none'},{transform:'translateX(-7px)'},{transform:'translateX(7px)'},{transform:'none'}],{duration:260})}

/* ---------- what is on the screen ---------- */
const bot=$('bot');
function say(a,b){$('line').innerHTML=a+(b?`<small>${b}</small>`:'')}
const btn=(t,f,c='b')=>{const b=el('button',c,t);b.type='button';b.onclick=f;return b};
let chat=0;const CHAT=['Say something, somebody.','Is it a potato?','It isn’t a potato.','Louder.','Turn it round so that Grandfather can see.','Slowly. There’s no clock.','Is it a hat?','Don’t help. Shout.'];
const YES=['It was obvious, once somebody said it.','Frame it.','The museum has been told.','Somebody in this room thinks the way you do.','One line, and there it was.','Nobody will ever know how.','They all saw it at the same time.'],NO=['It will be understood after your lifetime.','Look again. It’s all there.','The line was fine. The word was the trouble.','In a gallery, nobody would dare to ask.','They will see it tonight, in bed.','Turn the phone round and try again.','A bold reading of the word.'];let li=Math.floor(Math.random()*7);
function go(s){st=s;const P=$('peek');P.hidden=s!=='peek';P.classList.remove('on','long');P.textContent='Hold to see your word';$('word').hidden=s!=='told';$('hint').textContent='';bot.replaceChildren();$('jn').hidden=!(G.d.length>=2&&(s==='peek'||s==='told'));$('jn').textContent=G.d.length<2?'':innerWidth<372?`Join up ${G.d.length}`:G.d.length===2?'Join them up':`Join up all ${num(G.d.length)}`;paper.classList.toggle('off',s==='peek');
 if(s==='try'){pts=[];len=0;raw=null;ghost=FISH;say('Draw this fish. <b>Don’t lift your finger.</b>','A game for a room full of people and one phone.');bot.append(btn('I know how it works',()=>{G.knows=true;keep();next()},'ln'));spin()}
 if(s==='tried'){say('That’s the whole game.','One of you draws. The rest shout out what it is. Then the phone goes to the next person.');bot.append(btn('Let’s play',()=>{G.knows=true;keep();next()}))}
 if(s==='peek'){pts=[];len=0;raw=null;ghost=null;seen=false;say(G.d.length?'Next person.':'Who wants to go first?','Everybody else, look away.');const n=G.d.length;if(n>=3)bot.append(Object.assign(el('p','',`${cap(num(n))} drawings so far.`),{style:'margin:0;text-align:center;font-weight:600;color:#dfe4ff'}))}
 if(s==='ready'){say('Now draw it. <b>Don’t lift your finger.</b>','Anybody can shout.');bot.append(btn('Look again',()=>{go('peek')},'ln'));bot.lastChild.style.justifySelf='center';const t=btn('Give me another word',()=>{newWord();go('peek')},'ln');bot.append(t);bot.style.gap='0'}else bot.style.gap='';
 if(s==='draw'){say('Don’t lift!');let k=Math.floor(Math.random()*CHAT.length);clearInterval(chat);chat=setInterval(()=>{if(st!=='draw'){clearInterval(chat);return}say('Don’t lift!',CHAT[k++%CHAT.length])},5200)}
 if(s==='ask'){say(why==='thread'?'You’ve run out of thread.':'You lifted, so it’s finished.','Did they get it?');const t=el('div','two');t.append(btn('They got it',()=>told(1)),btn('They gave up',()=>told(0),'b w'));bot.append(t)}
 paint()}
function told(ok){const k=G.d.length>=MAX?0:0,P=thin(pts);const it={w:G.word,p:P.flat().map(v=>Math.round(v*10)/10),a:[Math.round(W),Math.round(H)],n:'',ok};if(G.d.length>=MAX)G.d.shift();G.d.push(it);G.turn++;keep();go('told');$('word').textContent=G.word;$('word').classList.toggle('long',G.word.length>16);paper.classList.toggle('yes',!!ok);setTimeout(()=>paper.classList.remove('yes'),700);li++;say('',(ok?YES:NO)[li%7]);
 const s=el('div','');s.id='sign';const names=[...new Set(G.d.map(d=>d.n).filter(Boolean))].slice(-2),inp=Object.assign(el('input'),{id:'nm',maxLength:18,placeholder:'Sign it, if you like',autocomplete:'off'});inp.setAttribute('aria-label','Your name, if you like');inp.oninput=()=>{it.n=inp.value.trim();keep();s.querySelectorAll('.ch').forEach(c=>c.classList.toggle('on',c.textContent===it.n))};inp.onkeydown=e=>{if(e.key==='Enter')inp.blur()};
 for(const n of names)s.append(btn(n,e=>{it.n=it.n===n?'':n;inp.value=it.n;keep();s.querySelectorAll('.ch').forEach(c=>c.classList.toggle('on',c.textContent===it.n))},'ch'));s.append(inp);bot.append(s,btn('Pass the phone on',next))}
function next(){newWord();go('peek')}
// hold to see
const P=$('peek');let held=0;
const show=()=>{if(st!=='peek')return;P.classList.add('on');P.classList.toggle('long',G.word.length>16);P.textContent=G.word;held=performance.now()},hide=()=>{if(!P.classList.contains('on'))return;P.classList.remove('on','long');P.textContent='Hold to see your word';if(performance.now()-held>250)go('ready');else{P.textContent='Keep holding';setTimeout(()=>{if(st==='peek'&&!P.classList.contains('on'))P.textContent='Hold to see your word'},900)}};
P.addEventListener('pointerdown',e=>{e.preventDefault();try{P.setPointerCapture(e.pointerId)}catch{}show()});P.addEventListener('pointerup',hide);P.addEventListener('pointercancel',hide);P.addEventListener('contextmenu',e=>e.preventDefault());P.addEventListener('touchstart',e=>e.preventDefault(),{passive:false});
P.addEventListener('keydown',e=>{if((e.key===' '||e.key==='Enter')&&!e.repeat){e.preventDefault();show()}});P.addEventListener('keyup',e=>{if(e.key===' '||e.key==='Enter')hide()});P.addEventListener('blur',hide);
// fewer points, same line
function thin(P,tol=.7){const keepIt=new Uint8Array(P.length);keepIt[0]=keepIt[P.length-1]=1;const S=[[0,P.length-1]];while(S.length){const[a,b]=S.pop();let m=0,k=-1;const[x0,y0]=P[a],[x1,y1]=P[b],L=Math.hypot(x1-x0,y1-y0)||1e-6;for(let i=a+1;i<b;i++){const t=clamp(((P[i][0]-x0)*(x1-x0)+(P[i][1]-y0)*(y1-y0))/(L*L),0,1),d=Math.hypot(P[i][0]-x0-t*(x1-x0),P[i][1]-y0-t*(y1-y0));if(d>m){m=d;k=i}}if(m>tol){keepIt[k]=1;S.push([a,k],[k,b])}}return P.filter((_,i)=>keepIt[i])}
const FISH=(()=>{const o=[];const c=(a,b,d,e,n=16)=>{for(let i=0;i<=n;i++){const t=i/n,u=1-t;o.push([u**3*a[0]+3*u*u*t*b[0]+3*u*t*t*d[0]+t**3*e[0],u**3*a[1]+3*u*u*t*b[1]+3*u*t*t*d[1]+t**3*e[1]])}};c([232,128],[196,84],[96,20],[34,82],26);c([34,82],[30,88],[30,92],[34,98],5);c([34,98],[96,160],[196,96],[232,52],26);c([232,52],[222,84],[222,96],[232,128],12);return o})();

/* ---------- joining up ---------- */
const HUE=['#ffb62e','#ff4b3e','#3ddc84','#4db5ff','#ff6fc1','#ff8a2b','#b98bff','#ffe45c','#2fe0d0'];
function flat(d){const o=[];for(let i=0;i<d.p.length;i+=2)o.push([d.p[i],d.p[i+1]]);return o}
function smooth(P,step){ // even points along a rounded line
 const Q=[P[0]];for(let i=1;i<P.length-1;i++){const a=P[i-1],b=P[i],c=P[i+1],m0=[(a[0]+b[0])/2,(a[1]+b[1])/2],m1=[(b[0]+c[0])/2,(b[1]+c[1])/2];if(i===1)Q.push(m0);const n=Math.max(2,Math.ceil(Math.hypot(m1[0]-m0[0],m1[1]-m0[1])/step));for(let k=1;k<=n;k++){const t=k/n,u=1-t;Q.push([u*u*m0[0]+2*u*t*b[0]+t*t*m1[0],u*u*m0[1]+2*u*t*b[1]+t*t*m1[1]])}}Q.push(P.at(-1));
 const o=[Q[0]];let L=0,last=Q[0];for(let i=1;i<Q.length;i++){let d=Math.hypot(Q[i][0]-last[0],Q[i][1]-last[1]);while(d>=step){const t=step/d;last=[lerp(last[0],Q[i][0],t),lerp(last[1],Q[i][1],t)];o.push(last);d=Math.hypot(Q[i][0]-last[0],Q[i][1]-last[1])}}return o}
function compose(X,room){ // everything in a picture X wide and about `room` high; U is the size of a word, a lamp, a margin
 const U=Math.min(X,room*.92),n=G.d.length,m=U*.045,top=U*.05,foot=U*.235,capH=U*.042,step=U/420;let best=null;for(let c=1;c<=Math.min(n,5);c++){const rows=Math.ceil(n/c),cw=(X-2*m)/c,ch=Math.min((room-top-foot)/rows,cw*1.32),z=Math.min(cw*.88,(ch-capH)*.84);if(!best||z>best.z)best={z,c,rows,cw,ch}}const{c,rows,cw,ch}=best,Y=top+rows*ch+foot;
 const S=G.d.map((d,i)=>{const r=Math.floor(i/c),inRow=Math.min(c,n-r*c),k=i-r*c,col=r%2?inRow-1-k:k,x0=m+(X-2*m-inRow*cw)/2+col*cw,y0=top+r*ch;const most=cw/Math.max(200,Math.min(d.a[0],d.a[1]))*1.6;const P=place(flat(d),cw,ch-capH,.88,.84,most).map(p=>[p[0]+x0,p[1]+y0]);let yb=-1e9;for(const p of P)yb=Math.max(yb,p[1]);const xs=P.map(p=>p[0]),ys=P.map(p=>p[1]);return{P:smooth(P,step),bx:[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)],cx:x0+cw/2,cy:Math.min(y0+ch-capH*.5,yb+U*.036),w:d.w,n:d.n,cw}});
 const mid=Math.max(0,(X-U)/2),last=n-1,lr=Math.floor(last/c),lin=Math.min(c,n-lr*c),lx=(lr%2?lin-1-(last-lr*c):last-lr*c)+.5+(c-lin)/2,west=lx/c<.42,sw=[west?mid+m+U*.06:X-mid-m-U*.075,Y-foot*.50],start=[-U*.02,top+ch*.42];
 // each drawing may be run through from either end; take the shorter way
 const E=S.map(s=>[[s.P[0],s.P.at(-1)],[s.P.at(-1),s.P[0]]]),dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);const thru=(a,b,i)=>{const[q,r,s,t]=S[i].bx;let k=0;for(let j=1;j<20;j++){const x=lerp(a[0],b[0],j/20),y=lerp(a[1],b[1],j/20);if(x>q&&x<s&&y>r&&y<t)k++}return dist(a,b)*k/20*1.8};
 let C=[0,1].map(o=>dist(start,E[0][o][0])+thru(start,E[0][o][0],0)),B=[];for(let i=1;i<n;i++){const q=[0,1].map(o=>{const z=[0,1].map(p=>C[p]+dist(E[i-1][p][1],E[i][o][0])+thru(E[i-1][p][1],E[i][o][0],i-1)+thru(E[i-1][p][1],E[i][o][0],i));const p=z[0]<=z[1]?0:1;return[z[p],p]});B.push(q.map(a=>a[1]));C=q.map(a=>a[0])}
 const Z=[0,1].map(o=>C[o]+dist(E[n-1][o][1],sw)+thru(E[n-1][o][1],sw,n-1));let o=Z[0]<=Z[1]?0:1;const dir=[o];for(let i=n-2;i>=0;i--){o=B[i][o];dir.unshift(o)}S.forEach((s,i)=>{if(dir[i])s.P.reverse()});
 const L=[],own=[];const dirOf=(P,end)=>{const k=Math.min(8,P.length-1),a=end?P[P.length-1-k]:P[0],b=end?P.at(-1):P[k],d=dist(a,b)||1;return[(b[0]-a[0])/d,(b[1]-a[1])/d]};
 const link=(a,ta,b,tb)=>{const d=dist(a,b),k=clamp(d*.42,U*.03,U*.16),q=[];const N=Math.max(4,Math.ceil(d*1.3/step));for(let i=1;i<N;i++){const t=i/N,u=1-t;q.push([u**3*a[0]+3*u*u*t*(a[0]+ta[0]*k)+3*u*t*t*(b[0]-tb[0]*k)+t**3*b[0],u**3*a[1]+3*u*u*t*(a[1]+ta[1]*k)+3*u*t*t*(b[1]-tb[1]*k)+t**3*b[1]])}return q};
 const push=(P,i)=>{for(const p of P){L.push(p);own.push(i)}};let e=start,te=[1,0];S.forEach((s,i)=>{push([e],-1);push(link(e,te,s.P[0],dirOf(s.P,0)),-1);push(s.P,i);e=s.P.at(-1);te=dirOf(s.P,1)});const into=[sw[0],sw[1]-U*.045];push(link(e,te,into,[0,1]),-1);push([into],-1);
 // lamps at even distances
 const gap=U*.0225,lamps=[];let run=gap,side=1;for(let i=1;i<L.length;i++){run+=dist(L[i-1],L[i]);if(run>=gap){run=0;const a=L[Math.max(0,i-2)],b=L[Math.min(L.length-1,i+2)],d=dist(a,b)||1,nx=-(b[1]-a[1])/d,ny=(b[0]-a[0])/d;side=-side;lamps.push({i,x:L[i][0]+nx*side*U*.0052,y:L[i][1]+ny*side*U*.0052,a:Math.atan2(ny*side,nx*side),o:own[i],p:Math.random()*6.28,v:.6+Math.random()*.9})}}
 return{X,Y,U,mid,west,L,own,S,lamps,sw,foot,m}}
let spr=null,sprX=0;
function sprites(X){if(spr&&sprX===X)return spr;sprX=X;const R=X*.034,mk=(h,core)=>{const c=document.createElement('canvas'),s=Math.ceil(R*2);c.width=c.height=s;const g=c.getContext('2d'),[r,gg,b]=[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),q=g.createRadialGradient(s/2,s/2,0,s/2,s/2,s/2);q.addColorStop(0,`rgba(${r},${gg},${b},.95)`);q.addColorStop(.10,`rgba(${r},${gg},${b},.70)`);q.addColorStop(.28,`rgba(${r},${gg},${b},.24)`);q.addColorStop(.6,`rgba(${r},${gg},${b},.06)`);q.addColorStop(1,`rgba(${r},${gg},${b},0)`);g.fillStyle=q;g.fillRect(0,0,s,s);return c};return spr={R,c:HUE.map(h=>mk(h)),w:mk('#ffdfa6')}}
function scene(x,K,o){ // o: line drawn up to index o.to, lamps lit from the switch backwards by o.lit 0..1, t seconds, night 0..1
 const{X,Y,U,mid,west,L,S,lamps,sw,foot}=K,m=K.m+mid+(west?U*.165:0),N=o.night;x.lineCap=x.lineJoin='round';
 if(o.back){x.fillStyle=N>.5?'#0b1036':'#2438d6';x.fillRect(0,0,X,Y);if(N>.5){const g=x.createRadialGradient(X/2,Y*.42,0,X/2,Y*.42,Math.max(X,Y)*.95);g.addColorStop(0,'rgba(70,64,150,.42)');g.addColorStop(1,'rgba(70,64,150,0)');x.fillStyle=g;x.fillRect(0,0,X,Y)}}
 const to=Math.floor(o.to*(L.length-1));if(to>0){x.beginPath();x.moveTo(L[0][0],L[0][1]);for(let i=1;i<=to;i++)x.lineTo(L[i][0],L[i][1]);x.lineWidth=U*lerp(.0092,.0036,N);x.strokeStyle=N>0?`rgb(${lerp(255,64,N)|0},${lerp(255,98,N)|0},${lerp(255,92,N)|0})`:'#fff';x.stroke()}
 if(o.lit>0||N>.3){const sp=sprites(U),n=lamps.length;for(let i=0;i<n;i++){const b=lamps[i],on=o.lit>=1?1:clamp((o.lit*(n+14)-(n-1-i))/14,0,1);if(on<=0){x.fillStyle='rgba(255,255,255,'+(.30*N)+')';x.beginPath();x.arc(b.x,b.y,U*.0030,0,7);x.fill()}}
  x.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const b=lamps[i],on=o.lit>=1?1:clamp((o.lit*(n+14)-(n-1-i))/14,0,1);if(on<=0)continue;const tw=calm||o.still?1:.80+.20*Math.sin(o.t*b.v*1.7+b.p),q=b.o<0?sp.w:sp.c[b.o%HUE.length],R=sp.R*(b.o<0?.62:1);x.globalAlpha=on*tw*(b.o<0?.55:1);x.drawImage(q,b.x-R,b.y-R,2*R,2*R)}x.globalAlpha=1;x.globalCompositeOperation='source-over';
  for(let i=0;i<n;i++){const b=lamps[i],on=o.lit>=1?1:clamp((o.lit*(n+14)-(n-1-i))/14,0,1);if(on<=0)continue;x.fillStyle=b.o<0?`rgba(255,244,214,${.85*on})`:`rgba(255,255,255,${.93*on})`;x.beginPath();x.ellipse(b.x,b.y,U*(b.o<0?.0032:.0047),U*(b.o<0?.0024:.0034),b.a,0,7);x.fill()}}
 // the words
 const nD=S.length;x.textAlign='center';x.textBaseline='middle';S.forEach((s,i)=>{const from=s.P;const done=o.words===undefined?1:clamp(o.words*nD-i,0,1);if(done<=0)return;x.globalAlpha=done;x.fillStyle=N>.5?'#f3e9d2':'#fff';let z=U*.030;const t=s.n?`${s.w}, by ${s.n}`:s.w;do{x.font=`600 ${z}px Hind, sans-serif`;z*=.95}while(x.measureText(t).width>s.cw*.96&&z>U*.012);x.lineJoin='round';x.lineWidth=z*.5;x.strokeStyle=N>.5?'rgba(16,20,62,.92)':'#2438d6';x.strokeText(t,s.cx,s.cy);x.fillText(t,s.cx,s.cy);x.globalAlpha=1});
 if(o.title>0){x.globalAlpha=o.title;x.textAlign='left';x.fillStyle=N>.5?'#ffd98a':'#fff';const n=nD,a=n===1?'One drawing,':`${cap(num(n))} drawings, one line,`,b='and nobody lifted a finger.';let z=U*.056;do{x.font=`400 ${z}px Shrikhand, Georgia, serif`;z*=.97}while(x.measureText(b).width>(west?X-mid-K.m-m:sw[0]-U*(o.plug?.05:.105)-m)&&z>8);x.fillText(a,m,Y-foot*.66);x.fillText(b,m,Y-foot*.66+z*1.14);x.font=`500 ${U*.030}px Hind, sans-serif`;x.fillStyle=N>.5?'#d9d2ee':'#dfe4ff';x.fillText(new Date().toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'})+(o.plug?'.  A game called Don’t Lift a Finger':''),m,Y-foot*.66+z*2.36);x.globalAlpha=1}
 if(o.plug){const w=U*.058,h=U*.08;x.fillStyle='#f4f0e4';rr(x,sw[0]-w/2,sw[1]-h/2,w,h,w*.18);x.fill();x.fillStyle=N>.5?'#fff':'#d8d2c2';rr(x,sw[0]-w*.3,sw[1]-h*.33,w*.6,h*.66,w*.1);x.fill();x.fillStyle='#d8d2c2';rr(x,sw[0]-w*.3,sw[1],w*.6,h*.33,w*.1);x.fill()}}
function rr(x,a,b,c,d,r){x.beginPath();x.roundRect?x.roundRect(a,b,c,d,r):x.rect(a,b,c,d)}
let K=null,ex=null,eD=1,phase='',t0=0,ra=0,titleAt=0;
function join(){if(G.d.length<2)return;$('end').hidden=false;document.body.classList.remove('night');$('sw').hidden=true;$('sw').classList.remove('on');$('eb').replaceChildren(el('p','','Joining them up.'));size();phase='draw';t0=performance.now();cancelAnimationFrame(ra);ra=requestAnimationFrame(tick)}
function size(){const h=$('hold').getBoundingClientRect(),c=$('e');let X=Math.min(h.width-4,h.height*1.75);K=compose(X,h.height);if(K.Y>h.height){X*=h.height/K.Y;K=compose(X,h.height)}eD=Math.min(2.5,devicePixelRatio||1);c.width=Math.round(X*eD);c.height=Math.round(K.Y*eD);c.style.width=X+'px';c.style.height=K.Y+'px';ex=c.getContext('2d');$('sw').style.setProperty('--k',clamp(K.U/390,.6,1.4));const r=c.getBoundingClientRect();$('sw').style.left=(r.left-h.left+K.sw[0])+'px';$('sw').style.top=(r.top-h.top+K.sw[1])+'px'}
let frame=0;
function tick(now){ra=0;const t=(now-t0)/1000,n=G.d.length;ex.setTransform(eD,0,0,eD,0,0);
 if(phase==='draw'){const T=calm?0:clamp(n*1.05,3.2,13),u=T?clamp(t/T,0,1):1,q=u<.5?2*u*u*(1-.35)+.35*u:1-(2*(1-u)*(1-u)*(1-.35)+.35*(1-u));ex.clearRect(0,0,K.X,K.Y);scene(ex,K,{to:q,lit:0,night:0,words:q*1.02,title:0});if(u>=1){phase='wait';t0=now;$('sw').hidden=false;$('eb').replaceChildren(el('p','',`${cap(num(n))} drawings, one line. Now switch it on.`));if(!calm)$('sw').animate([{opacity:0},{opacity:1}],{duration:400})}else ra=requestAnimationFrame(tick);return}
 if(phase==='wait'){ex.clearRect(0,0,K.X,K.Y);scene(ex,K,{to:1,lit:0,night:0,title:0});return}
 if(phase==='on'){const night=calm?1:clamp(t/1.1,0,1),lit=calm?1:clamp((t-.55)/2.6,0,1),title=calm?1:clamp((t-2.6)/1.2,0,1);frame++;if(lit<1||title<1||frame%2===0){ex.clearRect(0,0,K.X,K.Y);scene(ex,K,{to:1,lit,night,t,title})}if(!(calm&&frame>2))ra=requestAnimationFrame(tick);if(title>=1&&phase==='on'&&!titleAt){titleAt=1;after()}}}
$('sw').onclick=()=>{if(phase!=='wait')return;$('sw').classList.add('on');document.body.classList.add('night');phase='on';titleAt=0;frame=0;t0=performance.now();chime();$('eb').replaceChildren();cancelAnimationFrame(ra);ra=requestAnimationFrame(tick)};
function after(){const a=btn('Keep the picture',()=>picture(a)),b=btn('Play on',()=>{shut();if(st==='told')next();else go(st)},'b w'),t=el('div','two');t.append(a,b);$('eb').replaceChildren(t)}
function shut(){phase='';cancelAnimationFrame(ra);ra=0;$('end').hidden=true;document.body.classList.remove('night')}
$('hold').addEventListener('click',e=>{if(phase==='draw'&&e.target.id!=='sw')t0=-1e9});
$('jn').onclick=join;
/* a low, slow chord as the lights come up */
function chime(T0){try{const A=T0||new(window.AudioContext||window.webkitAudioContext)(),now=A.currentTime+.35,out=A.createGain(),lp=A.createBiquadFilter();lp.type='lowpass';lp.frequency.value=1500;out.gain.value=.5;lp.connect(out);out.connect(A.destination);const L=Math.floor(A.sampleRate*2.6),ir=A.createBuffer(2,L,A.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let z=0;for(let i=0;i<L;i++){z+=.22*((Math.random()*2-1)-z);d[i]=z*Math.pow(1-i/L,2.6)}}const cv=A.createConvolver();cv.buffer=ir;const wet=A.createGain();wet.gain.value=.55;lp.connect(cv);cv.connect(wet);wet.connect(out);
 [[146.83,0],[220,.32],[293.66,.66],[369.99,1.05],[440,1.5],[587.33,2.05]].forEach(([f,at],i)=>{for(const[k,g]of[[1,.16],[2,.035],[3,.010]]){const o=A.createOscillator(),e=A.createGain();o.type='sine';o.frequency.value=f*k*(1+(i%2?.0012:-.0012));const T=now+at;e.gain.setValueAtTime(0,T);e.gain.linearRampToValueAtTime(g*(i>3?.7:1),T+.07);e.gain.exponentialRampToValueAtTime(.0001,T+4.6-at*.5);o.connect(e);e.connect(lp);o.start(T);o.stop(T+5)}});if(!T0)setTimeout(()=>A.close().catch(()=>{}),9500)}catch{}}

/* ---------- keeping it ---------- */
let dl=null;(async()=>{try{dl=await window.claude?.use?.('downloads')||null}catch{}})();
async function render(X=1440){try{await Promise.all(['400 60px Shrikhand','600 40px Hind','500 40px Hind'].map(f=>document.fonts.load(f,'Aa’')))}catch{}const k=compose(X,X*(G.d.length<3?1:1.3)),c=document.createElement('canvas');c.width=X;c.height=Math.round(k.Y);const s=spr,sx=sprX;spr=null;scene(c.getContext('2d'),k,{back:1,to:1,lit:1,night:1,still:1,t:0,title:1,plug:1});spr=s;sprX=sx;return new Promise((r,j)=>c.toBlob(b=>b?r(b):j(),'image/jpeg',.92))}
async function picture(b){const was='Keep the picture',done=t=>{b.disabled=false;b.textContent=t||was;if(t)setTimeout(()=>b.textContent=was,2200)};b.disabled=true;b.textContent='One moment';let blob;try{blob=await render()}catch{return done('That didn’t work')}
 const name='one-line.jpg';if(dl){try{await dl.save({filename:name,data:blob});return done('Kept')}catch{}}else if(!window.claude){const f=new File([blob],name,{type:'image/jpeg'});if(matchMedia('(pointer: coarse)').matches&&navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f]});return done()}catch(e){if(e&&e.name==='AbortError')return done()}}else{const a=el('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),5000);return done('Kept')}}
 $('see').querySelector('img').src=URL.createObjectURL(blob);$('see').hidden=false;$('see').querySelector('button').focus();done()}
$('see').querySelector('button').onclick=()=>{$('see').hidden=true};

/* ---------- menu ---------- */
const LT={easy:'Things a small child can draw, and shout.',mixed:'Easy words first. They get harder as you go.',mad:'Monday. Gravity. The smell of rain.'};
function menu(){$('lv').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===G.lev));$('lt').textContent=LT[G.lev];$('again').hidden=!G.d.length;$('again').textContent='Throw all the drawings away';delete $('again').dataset.sure}
$('mb').onclick=()=>{if(st==='draw')return;menu();$('menu').hidden=false};$('mc').onclick=()=>{$('menu').hidden=true};$('menu').onclick=e=>{if(e.target===$('menu'))$('menu').hidden=true};
$('lv').onclick=e=>{const b=e.target.closest('button');if(!b)return;G.lev=b.dataset.l;keep();menu();if(st==='peek'||st==='ready'){newWord();go('peek')}};
$('how').onclick=()=>{$('menu').hidden=true;go('try')};
$('again').onclick=()=>{const b=$('again');if(!b.dataset.sure){b.dataset.sure=1;b.textContent='Tap again to throw them away';return}G.d=[];G.turn=0;keep();$('menu').hidden=true;next()};

/* ---------- start ---------- */
addEventListener('resize',()=>{fit();if(!$('end').hidden){size();if(phase==='wait'||phase==='on'){if(!ra)ra=requestAnimationFrame(tick)}}});
fit();if(G.knows){if(!G.word)newWord();go('peek')}else go('try');fit();
if('ResizeObserver'in window)new ResizeObserver(()=>{const r=paper.getBoundingClientRect();if(Math.abs(r.width-W)>1||Math.abs(r.height-H)>1)fit()}).observe(paper);
window.__g={G,chime,compose,scene,render,join,get st(){return st},set(d){G.d=d;keep()},phase:()=>phase};
})();
