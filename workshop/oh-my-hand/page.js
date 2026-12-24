(()=>{'use strict';
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],NS='http://www.w3.org/2000/svg',DOC=document.documentElement;
DOC.classList.add('js');
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
const D={};for(const k in DR)D[k]=DR[k].split(' ').map(t=>{const c=t.endsWith('!'),[x,y]=t.replace('!','').split(',').map(Number);return[x,y,c?1:0]});
/*SMOOTH*/
const store={get(k,d){try{return JSON.parse(localStorage.getItem('oh-my-hand:'+k))??d}catch{return d}},set(k,v){try{localStorage.setItem('oh-my-hand:'+k,JSON.stringify(v))}catch{}}};
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t;

/* ---------- the line: one path per band, joined end to end ---------- */
const tip=$('#tip'),ago=$('#ago');let B=[],total=0,S=0,T=0,raf=0,last=0,wide=false,doneTo=-1;
const wob=(x0,y0,x1,y1,seed)=>{const L=Math.abs(y1-y0),n=Math.max(1,Math.round(L/26)),p=[];for(let i=0;i<=n;i++){const t=i/n,e=Math.min(1,t*5,(1-t)*5),y=lerp(y0,y1,t);p.push([lerp(x0,x1,t)+e*(1.7*Math.sin(y/41+seed)+1.1*Math.sin(y/17+seed*2.3)),y,0])}return p};
const unit=(a,b)=>{const d=Math.hypot(b[0]-a[0],b[1]-a[1])||1;return[(b[0]-a[0])/d,(b[1]-a[1])/d]};
const curve=(a,ta,b,tb,k1=.5,k2=.45)=>{const d=Math.hypot(b[0]-a[0],b[1]-a[1]),f=v=>v.toFixed(1);return`C${f(a[0]+ta[0]*d*k1)} ${f(a[1]+ta[1]*d*k1)} ${f(b[0]-tb[0]*d*k2)} ${f(b[1]-tb[1]*d*k2)} ${f(b[0])} ${f(b[1])}`};
const run=(x0,y0,x1,y1,s)=>Math.abs(y1-y0)<3?`M${x0.toFixed(1)} ${y0.toFixed(1)}L${x1.toFixed(1)} ${y1.toFixed(1)}`:smooth(wob(x0,y0,x1,y1,s));
const edgeAt=(e,x,W)=>{if(!e)return 0;const p=x/W*100;for(let i=1;i<e.length;i++)if(p<=e[i][0]){const a=e[i-1],b=e[i];return lerp(a[1],b[1],(p-a[0])/((b[0]-a[0])||1))}return e[e.length-1][1]};
function pen(sec){let s=$('.pen',sec);if(!s){s=document.createElementNS(NS,'svg');s.setAttribute('class','pen');s.setAttribute('aria-hidden','true');const cut=getComputedStyle(sec).getPropertyValue('--cut').trim();
  const g=(cls,offs)=>{const q=document.createElementNS(NS,'g');q.setAttribute('class',cls);s.append(q);return offs.map(o=>{const t=document.createElementNS(NS,'g');t.dataset.o=o;q.append(t);return[0,1,2].map(()=>{const p=document.createElementNS(NS,'path');t.append(p);return p})})};
  s._low=cut?g('low',['low']):[];s._nib=g('nib',[-1,0,1]);sec.append(s)}return s}
function layout(){
 const W=DOC.clientWidth;wide=W>=860;const secs=$$('[data-line]');B=[];total=0;let px=null;const sy=window.scrollY,cb=document.body.getBoundingClientRect().left;
 for(const sec of secs){
  const R=sec.getBoundingClientRect(),H=R.height,top=R.top+sy,rel=e=>{const r=e.getBoundingClientRect();return{l:r.left-R.left,t:r.top-R.top,w:r.width,h:r.height,r:r.right-R.left,b:r.bottom-R.top}};
  const s=pen(sec);s.setAttribute('width',W);s.setAttribute('height',H);s.setAttribute('viewBox',`0 0 ${W} ${H.toFixed(1)}`);
  const kind=sec.dataset.line,to=sec.dataset.to,seed=B.length*1.7+1;let e=sec._e;if(e===undefined){e=sec._e=sec.dataset.e?sec.dataset.e.split(' ').map(q=>q.split(',').map(Number)):null}
  let parts=[],marks=[];
  const laneX=(side,box)=>wide?(box?box.l+box.w/2:(side==='l'?W/2-300-46:W/2+300+46)):(side==='l'?16:W-16);
  const y0=px===null?0:sec.classList.contains('reveal')?-4:edgeAt(e,px,W);
  if(kind==='hero'){
   const h=rel($('.stencil',sec)),a=[h.l+h.w*.503,h.t+h.h*.862],lx=wide?a[0]:16;
   const yb=wide?a[1]+40:a[1]+64;
   parts=['M'+a.map(v=>v.toFixed(1)).join(' ')+curve(a,[0,1],[lx,yb],[0,1],Math.min(.42,58/Math.hypot(a[0]-lx,64)),Math.min(.42,58/Math.hypot(a[0]-lx,64)))+run(lx,yb,lx,H,seed).replace(/^M[^C]*/,'')];marks=[[null,a[1]],[1,H]];px=lx;
   sec._start=a;
  }else if(kind==='turn'){
   const pg=rel($('.paper',sec)),x1=pg.l+47,y1=pg.t+31,lx=wide?pg.l-46:16,A=[px,y0];
   const far=Math.abs(px-lx)>8,yb=y0+(far?(wide?110:62):24),kk=far?Math.min(.5,(wide?70:46)/Math.hypot(px-lx,yb-y0)):.5;
   parts=['M'+px.toFixed(1)+' '+y0.toFixed(1)+curve(A,[0,1],[lx,yb],[0,1],kk,kk)+run(lx,yb,lx,y1-34,seed).replace(/^M[^C]*/,'')+curve([lx,y1-34],[0,1],[x1,y1],[1,0],.75,.7)];marks=[[0,y0],[1,y1]];
  }else{
   const d=D[sec.dataset.draw],flip=sec.dataset.flip==='1',bx=rel($('.draw',sec)),k=bx.w/300,P=d.map(p=>[bx.l+(flip?300-p[0]:p[0])*k,bx.t+p[1]*k,p[2]]);
   const first=$('.say.first',sec),lab=$('.lab',sec),after=$('.last',sec)||$('.say',sec),af=rel(after);
   const xo=laneX(to,wide&&sec.classList.contains('v')?bx:null);
   let yb=y0+6,roof=-1e9;if(!wide&&lab){roof=rel(lab).b+3;yb=Math.max(yb,roof)}if(first)yb=rel(first).b-6;
   const A=[px,y0],b0=[px,Math.min(yb,P[0][1]-4)],t0=unit(P[0],P[1]),n=P.length,t1=unit(P[n-2],P[n-1]);
   let pre;
   if(first&&wide){const lx=laneX(sec.classList.contains('letter')?'l':'r');const ym=y0+130;pre='M'+A.map(v=>v.toFixed(1)).join(' ')+curve(A,[0,1],[lx,ym],[0,1],.5,.5)+run(lx,ym,lx,yb,seed).replace(/^M[^C]*/,'')+curve([lx,yb],[0,1],P[0],t0)}
   else if(first&&t0[1]>.9&&Math.abs(P[0][0]-px)<30)pre=run(px,y0,P[0][0],P[0][1],seed);
   else{const ds=Math.hypot(P[0][0]-b0[0],P[0][1]-b0[1])||1;let k2=.45;if(t0[1]>.05)k2=Math.min(k2,Math.max(.06,(P[0][1]-roof-2)/(t0[1]*ds)));pre=run(A[0],A[1],b0[0],b0[1],seed)+curve(b0,[0,1],P[0],t0,Math.min(.5,46/ds+.12),k2)}
   if(sec.classList.contains('reveal')){const lx=wide?laneX('r'):px,yk=Math.max(yb,P[0][1]-40);pre=(wide?'M'+A.map(v=>v.toFixed(1)).join(' ')+curve(A,[0,1],[lx,y0+90],[0,1],.5,.5)+run(lx,y0+90,lx,yk,seed).replace(/^M[^C]*/,''):run(px,y0,lx,yk,seed))+(()=>{const m=[lerp(lx,P[0][0],.52),P[0][1]+44],h=.55,f=v=>v.toFixed(1),a=[lx,yk];return`C${f(a[0])} ${f(a[1]+(m[1]-a[1])*h)} ${f(m[0]+(a[0]-m[0])*h)} ${f(m[1])} ${f(m[0])} ${f(m[1])}C${f(m[0]+(P[0][0]-m[0])*h)} ${f(m[1])} ${f(P[0][0]-t0[0]*24)} ${f(P[0][1]-t0[1]*24)} ${f(P[0][0])} ${f(P[0][1])}`})()}
   const yc=Math.min(H-20,Math.max(wide?P[n-1][1]+70:af.t+16,P[n-1][1]+40)),C=[xo,yc];
   const post='M'+P[n-1].slice(0,2).map(v=>v.toFixed(1)).join(' ')+curve(P[n-1],t1,C,[0,1],.42,.5)+run(xo,yc,xo,H,seed+3).replace(/^M[^C]*/,'');
   parts=[pre,smooth(P),post];const ys=P.map(p=>p[1]);marks=[[0,y0],[1,Math.max(y0+30,bx.t-8)],[2,bx.t+bx.h-6],[3,H]];px=xo;
  }
  const big=sec.classList.contains('scribe')||sec.classList.contains('letter'),nib=(wide?1.12:.92)*(big?1.25:1),sw=(wide?1.75:1.5)*(big?1.12:1);
  const sets=[...s._low,...s._nib];
  sets.forEach(g=>{const o=g[0].parentNode.dataset.o;g[0].parentNode.setAttribute('transform',o==='low'?`translate(${(wide?1.5:1.2)},${(wide?1.6:1.3)})`:`translate(${(o*.72*nib).toFixed(2)},${(-o*.62*nib).toFixed(2)})`);g.forEach((p,i)=>{if(parts[i]){p.setAttribute('d',parts[i]);p.style.display='';p.setAttribute('stroke-width',o==='low'?sw+1.2:sw)}else p.style.display='none'})});
  const L=parts.map((_,i)=>s._nib[1][i].getTotalLength()),len=L.reduce((a,b)=>a+b,0);
  // where the pen should be when the reading line is at y
  const M=kind==='hero'||kind==='turn'?[[marks[0][1],0],[marks[1][1],len]]:[[marks[0][1],0],[marks[1][1],L[0]],[marks[2][1],L[0]+L[1]],[marks[3][1],len]];
  sets.forEach(g=>g.forEach((p,i)=>{if(parts[i]){p.setAttribute('stroke-dasharray',(L[i]+4).toFixed(1)+' '+(L[i]+40).toFixed(1))}}));
  B.push({sec,s,sets,L,len,base:total,top,H,M,W,years:+sec.dataset.ago,label:sec.dataset.agoText||'',ink:getComputedStyle(s).color});total+=len;
 }
 doneTo=-1;for(const b of B)paint(b,-1);
}
function paint(b,l){ // l = length drawn inside this band
 if(b.l===l)return;b.l=l;let a=0;b.L.forEach((Li,i)=>{const d=clamp(l-a,0,Li),on=l>a+.2;for(const g of b.sets){const p=g[i];p.style.visibility=on?'':'hidden';if(on)p.setAttribute('stroke-dashoffset',d>=Li-.05?0:(Li+4-d-0).toFixed(1))}a+=Li});
}
function at(y){ // whole length that should be drawn when the reading line is at document height y
 const f=B[0];if(!f)return 0;if(y<=f.top+f.M[0][0])return 0;
 for(const b of B){const Y=y-b.top;if(Y<b.M[b.M.length-1][0]||b===B[B.length-1]){for(let i=1;i<b.M.length;i++)if(Y<=b.M[i][0]){const p=b.M[i-1],q=b.M[i],t=clamp((Y-p[0])/((q[0]-p[0])||1),0,1);return b.base+lerp(p[1],q[1],t)}return b.base+b.len}}return total}
function readY(){const vh=innerHeight,max=DOC.scrollHeight-vh,y=window.scrollY,end=B.length?B[B.length-1].top+B[B.length-1].M.at(-1)[0]:0;
 const f=B[0],start=f?f.top+f.M[0][0]:0,g=clamp(y/(vh*.7),0,1),base=y+vh*.62; // the first bit of scrolling catches up with the wrist
 let Y=lerp(start,base,1)*g+start*(1-g);Y=y<=1?start:Math.max(start,Y);const near=clamp((y-(max-vh*.9))/(vh*.9),0,1);return near>0?Math.max(Y,lerp(Y,Math.max(end,Y),near)):Y}
function show(){
 let i=0;while(i<B.length-1&&S>=B[i].base+B[i].len)i++;
 for(let j=Math.max(0,Math.min(i,doneTo));j<B.length;j++){const b=B[j];if(j<i)paint(b,b.len);else if(j===i)paint(b,S-b.base);else if(b.l>0)paint(b,-1);else if(j>i+1)break}
 if(doneTo<i)for(let j=0;j<i;j++)paint(B[j],B[j].len);doneTo=i;
 const b=B[i],l=S-b.base;let a=0,pt=null;for(let k=0;k<b.L.length;k++){if(l<=a+b.L[k]||k===b.L.length-1){pt=b.s._nib[1][k].getPointAtLength(clamp(l-a,0,b.L[k]));break}a+=b.L[k]}
 const end=S>=total-.5;tip.style.transform=`translate(${pt.x.toFixed(1)}px,${(b.top+pt.y).toFixed(1)}px)`;tip.style.color=b.ink;tip.style.opacity=end?0:1;tip.classList.toggle('wait',S<1);
 const t=$('#turn');t.classList.toggle('lit',end);if(end)store.set('seen',1);
}
function step(t){raf=0;const dt=Math.min(60,t-last||16);last=t;const lo=at(window.scrollY);if(S<lo)S=Math.min(lo,T);const d=T-S;if(d>.3){S+=Math.min(d,Math.max(.12*dt,Math.min(d*(1-Math.exp(-dt/130)),(d>9000?14:6.5)*dt)));show();raf=requestAnimationFrame(step)}else{S=T;show()}}
function kick(){if(!raf){last=performance.now();raf=requestAnimationFrame(step)}}
// Some viewers show the page in a frame as tall as the page, and scroll the frame. Then nothing scrolls in here, so small markers report which part can be seen.
const tall='IntersectionObserver'in window&&window!==window.top&&innerHeight>Math.max(1400,(screen.height||0)*1.7),seen=new Set();let far=0;
function markers(){if(!tall)return;$$('.mk').forEach(e=>e.remove());seen.clear();const io=new IntersectionObserver(es=>{for(const e of es){const y=+e.target.dataset.y;e.isIntersecting?seen.add(y):seen.delete(y)}if(!seen.size)return;const a=[...seen],lo=Math.max(...a),hi=Math.min(...a);if(hi<200&&!far)return;far=Math.max(far,hi+(lo-hi)*.64);if(hi>200||far)scrolled()});
 for(let y=0;y<document.body.scrollHeight-40;y+=60){const i=document.createElement('i');i.className='mk';i.dataset.y=y;i.style.cssText='position:absolute;left:0;width:1px;height:1px;top:'+y+'px';document.body.append(i);io.observe(i)}ago.hidden=true}
function scrolled(){T=Math.max(T,Math.min(total,at(tall?(far?far:0):readY())));if(still)return years();if(T>S)kick();years()}

/* ---------- how many years away ---------- */
const NOW=new Date().getFullYear();
function agoOf(y,round){let a=y<0?NOW-y-1:NOW-y;return round?Math.round(a/50)*50:a}
function years(){if(!B.length)return;const y=window.scrollY+innerHeight*.5;let i=0;while(i<B.length-1&&y>=B[i+1].top)i++;const b=B[i],n=B[i+1],t=n?clamp(((y-b.top)/(n.top-b.top)-.74)/.26,0,1):0,A=b.years,Z=n?n.years:0;let s;
 if(t<=.02||A===Z&&b.label===n.label)s=b.label;else if(t>=.98)s=n.label;else{const v=Math.exp(lerp(Math.log(A+3),Math.log(Z+3),t))-3,r=v>=20000?100:v>=2500?10:1;const q=Math.round(v/r)*r;s=q<1?'nearly now':q.toLocaleString('en')+(q===1?' year ago':' years ago')}
 if(ago.textContent!==s)ago.textContent=s}
function stamp(sec){const y=+sec.dataset.year,ex=sec.dataset.ago0;let a;if(ex!==undefined&&ex!=='')a=+ex;else a=agoOf(y,sec.dataset.exact!=='1');sec.dataset.ago=Math.max(0,a);
 if(!sec.dataset.agoText)sec.dataset.agoText=a<=0?'this year':a.toLocaleString('en')+(a===1?' year ago':' years ago')}

/* ---------- your turn ---------- */
let qs=[],qi=0;const ask=$('#ask');
function nextQ(){if(qi>=qs.length||!qs.length){qs=QUESTIONS.map((_,i)=>i).sort(()=>Math.random()-.5);if(!store.get('seenq'))qs=[0,...qs.filter(i=>i)];qi=0}ask.textContent=QUESTIONS[qs[qi++]];store.set('seenq',1)}
const w=$('#w'),more=$('#more'),go=$('#go');
const PICS=['jug','house','cherry','ship','cat','sandals','lyre','washer'],PN={jug:'A jug and two cups',house:'A house',cherry:'Blossom',ship:'A boat',cat:'A cat',sandals:'Sandals',lyre:'A lyre',washer:'A washing machine'};
$('#pics').innerHTML=PICS.map((p,i)=>`<label><input type="radio" name="pic" value="${p}"${i?'':' checked'} aria-label="${PN[p]}"><svg viewBox="-6 0 312 214" aria-hidden="true"><path d="${smooth(trim(D[p]))}"/></svg></label>`).join('');
function trim(d){return d.filter(p=>p[1]>=4)}
function grow(){w.style.height='auto';w.style.height=Math.max(218,Math.ceil((w.scrollHeight-28)/38)*38+28)+'px'}
w.addEventListener('input',()=>{const on=!!w.value.trim();go.disabled=!on;if(on)more.hidden=false;$('#turn').classList.toggle('typed',!!w.value);$('.caret').hidden=!!w.value;grow();store.set('draft',w.value)});
w.addEventListener('focus',()=>{$('.caret').hidden=true});w.addEventListener('blur',()=>{$('.caret').hidden=!!w.value});
$('#other').onclick=()=>nextQ();
let wall=store.get('wall',[]);if(!Array.isArray(wall))wall=[];
const fmt=d=>{try{return new Date(d).toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'})}catch{return''}};
function el(t,c,x){const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e}
function ragged(n){const p=[];for(let i=0;i<=34;i++)p.push([i/34*100,8+Math.sin(i*1.3+n*2)*2.2+Math.sin(i*2.9+n)*2+(i*7919%5)*.7]);return p}
function band(it,i){const s=el('section','band v mine '+(it.t.length>130?'m':it.t.length>44?'l':'xl')+(i%2?' from-r to-l':' from-l to-r'));s.dataset.line='v';s.dataset.to=i%2?'l':'r';s.dataset.draw=D[it.pic]?it.pic:'jug';const natural={jug:'r',house:'r',cherry:'l',ship:'l',cat:'r',sandals:'r',lyre:'r',washer:'l'}[s.dataset.draw];s.dataset.flip=natural===s.dataset.to?'0':'1';s.dataset.ago=0;s.dataset.agoText='now';
 const e=ragged(i+1);s.dataset.e=e.map(p=>p.map(v=>v.toFixed(2)).join(',')).join(' ');const cp='polygon('+e.map(p=>p[0].toFixed(2)+'% '+p[1].toFixed(1)+'px').join(',')+',100% 100%,0 100%)';
 const sh=el('div','shade'),shi=el('i');shi.style.clipPath=cp;sh.append(shi);const lip=el('div','lip');lip.style.clipPath=cp;const st=el('div','sheet');st.style.clipPath=cp;
 const inn=el('div','in'),lab=el('h2','lab');lab.style.fontWeight=400;lab.append(el('b','',fmt(it.d)),el('span','','On this page. '+(it.where||'')));const say=el('div','say'),q=el('blockquote');q.append(el('p','',it.t));say.append(q);
 if(it.who)say.append(el('p','orig',it.who));const nt=el('p','note');if(it.q)nt.append('Asked: ',Object.assign(el('i'),{textContent:it.q}),el('br'));nt.append('Written down by you.');say.append(nt);
 const acts=el('div','acts');const mk=(t,f)=>{const b=el('button','',t);b.type='button';b.onclick=()=>f(b);acts.append(b);return b};
 mk('Keep it as a picture',b=>picture(it,b));mk('Copy the words',async b=>{const t=it.t+(it.who?'\n— '+it.who:'')+(it.where?', '+it.where:'')+'\n'+fmt(it.d);let ok=false;try{await navigator.clipboard.writeText(t);ok=true}catch{const a=el('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';document.body.append(a);a.select();try{ok=document.execCommand('copy')}catch{}a.remove()}b.textContent=ok?'Copied':'Could not copy here';setTimeout(()=>b.textContent='Copy the words',1800)});
 mk('Take it down',b=>{if(b.dataset.sure){wall=wall.filter(x=>x!==it);store.set('wall',wall);build()}else{b.dataset.sure=1;b.textContent='Tap again to take it down';setTimeout(()=>{delete b.dataset.sure;b.textContent='Take it down'},3500)}});
 say.append(acts);const dr=el('div','draw');inn.append(lab,dr,say);s.append(sh,lip,st,inn);return s}
function build(){const y=window.scrollY;$$('.mine').forEach(s=>s.remove());const t=$('#turn');wall.forEach((it,i)=>t.before(band(it,i)));$('#yt').textContent=wall.length?'There’s room for more':'Your turn';const keep=total>0&&S>=total-.5;layout();if(still||keep&&!wall.length)S=T=total;else S=Math.min(S,total);show();observe();scrolled();return y}
$('#f').addEventListener('submit',ev=>{ev.preventDefault();const t=w.value.trim();if(!t)return;const it={t,who:$('#who').value.trim(),where:$('#where').value.trim(),pic:($('input[name=pic]:checked')||{}).value||'jug',d:Date.now(),q:ask.textContent};
 const before=total,turnLen=B[B.length-1].len;wall.push(it);store.set('wall',wall);w.value='';store.set('draft','');$('#who').value='';$('#where').value='';more.hidden=true;go.disabled=true;grow();$('.caret').hidden=false;$('#turn').classList.remove('typed');nextQ();
 build();if(!still){S=Math.min(total,before-turnLen);T=S;show()}else{S=T=total;show()}
 const n=$$('.mine').at(-1);w.blur();n.scrollIntoView({behavior:still?'auto':'smooth',block:'start'})});

/* ---------- the picture ---------- */
let dl=null;(async()=>{try{dl=await window.claude?.use?.('downloads')||null}catch{}})();
async function render(it){const W=1080,H=1350,c=el('canvas');c.width=W;c.height=H;const g=c.getContext('2d');try{await Promise.all(['64px Gentium','italic 40px Gentium','700 40px Gentium'].map(f=>document.fonts.load(f,'Aa’')))}catch{}
 g.fillStyle='#fffdf7';g.fillRect(0,0,W,H);g.strokeStyle='#d3e0ec';g.lineWidth=2;for(let y=190;y<H-60;y+=66){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke()}g.strokeStyle='#e2a6a0';g.lineWidth=3;g.beginPath();g.moveTo(104,0);g.lineTo(104,H);g.stroke();
 g.fillStyle='#16264a';g.textBaseline='alphabetic';const F='Gentium, Georgia, serif',X=146,TW=W-X-84;g.font='700 36px '+F;g.fillText(fmt(it.d),X,112);if(it.where){g.font='italic 36px '+F;g.fillText(it.where,X,158,TW)}
 const p=new Path2D(smooth(trim(D[it.pic]||D.jug)));for(const o of[-1,-.5,0,.5,1]){g.save();g.translate(W-84-420,214);g.scale(1.4,1.4);g.translate(o*.9,-o*.78);g.strokeStyle='#1f3a68';g.lineWidth=2.1;g.lineCap=g.lineJoin='round';g.stroke(p);g.restore()}
 const lines=(txt,size)=>{g.font=size+'px '+F;const o=[];for(const para of txt.split('\n')){let l='';for(const wd of para.split(/\s+/)){let q=l?l+' '+wd:wd;if(g.measureText(q).width>TW&&l){o.push(l);l=wd}else l=q;while(g.measureText(l).width>TW){let k=l.length;while(k>1&&g.measureText(l.slice(0,k)).width>TW)k--;o.push(l.slice(0,k));l=l.slice(k)}}o.push(l)}return o};
 const top=590,foot=it.q?250:180,room=H-foot-top;let sz=124,ls;for(;;sz-=2){ls=lines(it.t,sz);if(ls.length*sz*1.2<=room||sz<=22)break}g.font=sz+'px '+F;let y=top+sz*.8;for(const l of ls){g.fillText(l,X,y);y+=sz*1.2}
 if(it.who){g.font='italic 42px '+F;g.fillText(it.who,X,Math.min(y+18,H-foot+34),TW)}
 g.font='italic 30px '+F;g.globalAlpha=.82;if(it.q){let q=lines('Asked: '+it.q,30).slice(0,2);q.forEach((l,i)=>{g.font='italic 30px '+F;g.fillText(l,X,H-134+i*38-(q.length-1)*38)})}g.font='28px '+F;g.fillText('From “Oh, My Hand”, a thank-you note five thousand years long',X,H-72,TW);g.globalAlpha=1;
 return new Promise((r,j)=>c.toBlob(b=>b?r(b):j(new Error('no picture')),'image/png'))}
async function picture(it,b){const was=b.textContent;b.disabled=true;b.textContent='Drawing…';const done=t=>{b.disabled=false;b.textContent=t||was;if(t)setTimeout(()=>b.textContent=was,2200)};let blob;try{blob=await render(it)}catch{return done('That didn’t work here')}
 const name='their-words.png';
 if(dl){try{await dl.save({filename:name,data:blob});return done('Saved')}catch{}}
 else if(!window.claude){const f=new File([blob],name,{type:'image/png'});if(matchMedia('(pointer: coarse)').matches&&navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f]});return done()}catch(e){if(e&&e.name==='AbortError')return done()}}
  else{const a=el('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),4000);return done('Saved')}}
 const im=$('#see img');im.src=URL.createObjectURL(blob);$('#see').hidden=false;$('#see button').focus();done()}
$('#see button').onclick=()=>{$('#see').hidden=true};addEventListener('keydown',e=>{if(e.key==='Escape')$('#see').hidden=true});

/* ---------- start ---------- */
let io=null;function observe(){if(!('IntersectionObserver'in window)){$$('.band').forEach(b=>b.classList.add('on'));return}if(!io)io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{rootMargin:'1400px 0px'});$$('.band:not(.on)').forEach(b=>io.observe(b))}
$$('[data-line]').forEach(stamp);nextQ();const dr=store.get('draft','');if(dr){w.value=dr;more.hidden=false;go.disabled=!dr.trim();$('.caret').hidden=true}
if(store.get('seen'))$('#back').hidden=false;$('#back a').onclick=e=>{e.preventDefault();const y=$('#turn').getBoundingClientRect().top+window.scrollY;T=S=at(y-1);show();window.scrollTo({top:y,behavior:'auto'})};
if(still){$('#rv1').hidden=true;$('#rv2').hidden=false}
build();if(still){S=T=total;show()}
let lw=DOC.clientWidth,lh=document.body.scrollHeight,rt=0;
function relay(){const f=total?S/total:0,i=B.findIndex(b=>S<b.base+b.len),b=B[i],q=b?(S-b.base)/b.len:1,keep=still||S>=total-.5;layout();S=keep?total:(i<0?total:B[Math.min(i,B.length-1)].base+q*B[Math.min(i,B.length-1)].len);T=Math.max(S,Math.min(total,at(tall?far:readY())));show();kick();years()}
const ro=()=>{clearTimeout(rt);rt=setTimeout(()=>{const a=DOC.clientWidth,h=document.body.scrollHeight;if(a!==lw||Math.abs(h-lh)>1){lw=a;lh=h;relay()}},90)};
if('ResizeObserver'in window)new ResizeObserver(ro).observe(document.body);addEventListener('resize',ro);addEventListener('load',ro);if(document.fonts)document.fonts.ready.then(ro);
addEventListener('scroll',scrolled,{passive:true});markers();scrolled();
window.__hand={get S(){return S},get T(){return T},get total(){return total},get B(){return B},all(){S=T=total;show()}};
})();
