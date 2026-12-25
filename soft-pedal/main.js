{
const $=s=>document.querySelector(s),B=document.body,A=HOUSE.AT;
const SAY={first:['For the half hour before anyone else is up.','The easiest one. The left hand goes low, then two notes together, all the way through.'],
kettle:['It uses only five notes, the five of the raga Hamsadhwani, though nobody should mistake it for the raga. The tune climbs a little higher each time, until it boils.','Learn the left hand first. It moves in one shape, and only the lowest note leads.'],
cats:['A strict canon. The left hand plays whatever the right hand played one bar earlier, until they both want the same key.','Say “I was here first” each time the left hand comes in. No pedal.'],
rain:['The right hand is the rain. The left hand is somebody indoors, humming.','Keep the rain quieter than you think. Where there is a wavy line, roll the two notes, low one first, and let the pedal hold it.'],
dishes:['The tune goes from hand to hand. In bar 24 something is nearly dropped.','Whichever hand has the single notes has the tune. The other one waits, holding.'],
last:['The tune of the first piece, three times, with more of it left out each time. The note it ends on is the note the first piece starts with.','The left hand is the hard part. Practise it alone as chords, then open them out.']};
const ORD=['first','kettle','cats','rain','dishes','last'],M=ORD.map(k=>MUSIC.find(m=>m.id===k)),T=s=>`${s/60|0}:${String(Math.round(s)%60).padStart(2,'0')}`;
// the sky for each piece, one layer each, so that they can fade into one another
const SK={home:'#2b3563,#6a4f78 60%,#94595a',first:'#3d4a7d,#8a566a 55%,#a3664d',kettle:'#2a6475,#37706f 60%,#56704f',cats:'#236478,#2b6b78 60%,#54715a',rain:'#34424c,#4c5e66 60%,#566468',dishes:'#4a3a68,#8a4650 55%,#a05b38',last:'#0c1130,#1c2450 60%,#3a3a66'};
for(const k in SK){const i=document.createElement('i');i.style.background=`linear-gradient(${SK[k]})`;i.dataset.k=k;$('#sky').append(i)}
const sky=k=>{for(const i of $('#sky').children)i.classList.toggle('on',i.dataset.k===k);for(const q of ORD)B.classList.toggle('t-'+q,q===k)};sky('home');
$('#hold').innerHTML=HOUSE.svg;const H=$('#house');
$('#list').innerHTML=M.map((m,i)=>`<li><button data-k="${m.id}"><span>${m.title.replace("'",'’')}</span><em>${T(m.end-2.5)}</em></button></li>`).join('');

/* ---------- the piano ---------- */
let ac,bus,wet,S={},ready=null;const MID=Array.from({length:16},(_,i)=>39+3*i);
function room(ac){const n=ac.sampleRate*2.1|0,b=ac.createBuffer(2,n,ac.sampleRate);for(let c=0;c<2;c++){const d=b.getChannelData(c);let y=0,s=7+c*13;const r=()=>(s=(s*16807)%2147483647)/1073741823.5-1;for(let i=0;i<n;i++){const t=i/ac.sampleRate,a=.10+.22*Math.exp(-t*3);y+=a*(r()-y);d[i]=y*Math.exp(-t*3.1)*Math.min(1,t/.012)}}return b}
function wire(ac,rb){const o=ac.createGain(),w=ac.createConvolver(),g=ac.createGain(),l=ac.createBiquadFilter(),h=ac.createBiquadFilter();l.type='lowpass';l.frequency.value=5200;l.Q.value=.4;h.type='highpass';h.frequency.value=38;w.normalize=true;w.buffer=rb;g.gain.value=.34;o.gain.value=.95;o.connect(l);o.connect(w);w.connect(g);g.connect(l);l.connect(h);h.connect(ac.destination);return o}
async function load(ac){const o={};await Promise.all(MID.map(async m=>{const r=await fetch(`piano/${m}.mp3`);if(!r.ok)throw Error(m);const b=await new Promise(async(y,n)=>ac.decodeAudioData(await r.arrayBuffer(),y,n)),d=b.getChannelData(0);let k=0,p=0;for(let i=0;i<Math.min(d.length,9000);i++)p=Math.max(p,Math.abs(d[i]));while(k<9000&&Math.abs(d[k])<p*.08)k++;o[m]={b,o:Math.max(0,k/b.sampleRate-.007)}}));return o}
function strike(ac,to,S,n,at,sp){const[,len,m,,v]=n,k=MID[Math.max(0,Math.min(15,Math.round((m-39)/3)))],s=S[k],q=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();q.buffer=s.b;q.playbackRate.value=2**((m-k)/12);f.type='lowpass';f.Q.value=.3;f.frequency.value=700+3600*v+(m-60)*22;
 const a=1.5*v**1.35,e=at+len/sp;g.gain.setValueAtTime(0,Math.max(0,at-.002));g.gain.linearRampToValueAtTime(a,at+.012);g.gain.setValueAtTime(a,e);g.gain.setTargetAtTime(0,e,m>72?.16:.11);q.connect(f);f.connect(g);g.connect(to);q.start(at,s.o);q.stop(e+1.2);return{q,g}}
const need=()=>ready||(ready=(async()=>{S=await load(ac)})().catch(e=>{ready=null;throw e}));
function wake(){if(!ac){ac=new(window.AudioContext||window.webkitAudioContext)();bus=wire(ac,room(ac))}if(ac.state!=='running')ac.resume()}

/* ---------- playing ---------- */
let cur=null,tau=0,t0=0,sp=1,hd=0,ix=0,on=false,all=false,live=[],tok=0;
const pos=()=>on?tau+Math.max(0,ac.currentTime-t0)*sp:tau,look=()=>document.hidden?60:.35;
function hush(){for(const l of live){try{l.g.gain.cancelScheduledValues(ac.currentTime);l.g.gain.setTargetAtTime(0,ac.currentTime,.06);l.q.stop(ac.currentTime+.5)}catch{}}live=[]}
async function play(from){if(!cur)return;const my=++tok;wake();$('#now b').textContent='Fetching the piano…';B.classList.add('play');try{await need()}catch{B.classList.remove('play');$('#now b').textContent='The piano didn’t arrive. Try again.';return}if(my!==tok)return;label();if(on)hush();
 if(from!=null)tau=from;if(tau>=cur.end-1.2)tau=0;ix=cur.n.findIndex(n=>n[0]>=tau-.06);if(ix<0)ix=cur.n.length;on=true;t0=ac.currentTime+.14;follow=0;lit(cur.id);tick()}
function pause(){tok++;if(on){tau=pos();on=false;hush()}B.classList.remove('play')}
function tick(){if(!on)return;const p=pos();while(ix<cur.n.length&&cur.n[ix][0]<p+look()*sp){const n=cur.n[ix++];if(hd&&n[3]!==hd)continue;const at=t0+(n[0]-tau)/sp;if(at<ac.currentTime-.05)continue;live.push(strike(ac,bus,S,n,Math.max(at,ac.currentTime+.005),sp))}
 if(live.length>140)live.splice(0,60);if(p>=cur.end){done()}}
setInterval(tick,60);document.addEventListener('visibilitychange',tick);
function done(){const i=ORD.indexOf(cur.id);on=false;tau=0;B.classList.remove('play');clear();if(all&&i<5){set(ORD[i+1]);B.classList.add('play');const my=++tok;setTimeout(()=>my===tok&&play(0),900)}else{if(all){all=false;home()}else paint()}}
function label(){$('#now b').textContent=cur.title.replace("'",'’')}
function lit(k){H.classList.toggle('busy',!!k);for(const r of H.querySelectorAll('.room'))r.classList.toggle('lit',r.dataset.k===k);H.querySelector('#r-last').classList.remove('out')}
function set(k){if(on)pause();clear();cur=M[ORD.indexOf(k)];tau=0;label();lit(k);sky(k);$('#bar').hidden=false}

/* ---------- the music on the page ---------- */
let EL=new Map,ONN=new Set,follow=0,shown='';const wide=()=>innerWidth>=700?'wide':'narrow';
async function sheet(k){const w=k+'-'+wide();if(shown===w)return;shown=w;const P=$('#paper');P.innerHTML='';EL.clear();try{const r=await fetch(`scores/${w}.svg`),t=await r.text();if(shown!==w)return;P.innerHTML=t;for(const n of cur.n)for(const i of n[5])EL.set(i,P.querySelector('#'+i))}catch{shown='';P.textContent='The music didn’t load.'}}
function clear(){for(const i of ONN)EL.get(i)?.classList.remove('r1','r2');ONN.clear()}
let bar=0;function paint(){if(!cur)return;const p=pos();$('#now u').style.width=100*Math.min(1,p/(cur.end-2.6))+'%';if(cur.id==='last')H.querySelector('#r-last').classList.toggle('out',p>cur.bars[24]);
 if(!$('#piece').hidden&&on){const w=new Set;for(const n of cur.n){if(n[0]>p+.03)break;if(p<n[0]+Math.max(.12,n[7]-.03)&&(!hd||n[3]===hd))for(const i of n[5])w.add(i),ONN.has(i)||EL.get(i)?.classList.add('r'+n[3])}for(const i of ONN)w.has(i)||EL.get(i)?.classList.remove('r1','r2');ONN=w;
  let b=1;while(b<cur.bars.length-1&&cur.bars[b]<=p+.1)b++;if(b!==bar){bar=b;const m=$('#'+cur.id+'m'+b);if(m&&performance.now()>follow){const r=(m.querySelector('.staff')||m).getBoundingClientRect(),h=innerHeight;if(r.top<70||r.bottom>h*.62)scrollBy({top:r.top-h*.24,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}}}}
(function f(){if(on)paint();requestAnimationFrame(f)})();
for(const e of['wheel','touchmove'])addEventListener(e,()=>{follow=performance.now()+7000},{passive:true});
$('#paper').onclick=e=>{let best=0,bd=1e9;for(let b=1;b<cur.bars.length;b++){const m=$('#'+cur.id+'m'+b);if(!m)continue;const r=(m.querySelector('.staff')||m).getBoundingClientRect(),q=m.querySelectorAll('.staff'),z=q[q.length-1]?.getBoundingClientRect()||r,dx=Math.max(r.left-e.clientX,0,e.clientX-r.right),dy=Math.max(r.top-e.clientY,0,e.clientY-z.bottom),d=dx+dy*2;if(d<bd)bd=d,best=b}if(best&&bd<90){clear();play(cur.bars[best-1])}};
addEventListener('resize',()=>{if(cur&&!$('#piece').hidden)sheet(cur.id)});

/* ---------- moving about ---------- */
let vb=[0,0,400,590],va=0;function zoom(to){cancelAnimationFrame(va);const a=vb.slice(),s=performance.now(),d=matchMedia('(prefers-reduced-motion:reduce)').matches?1:900;(function f(t){const u=Math.min(1,Math.max(0,(t-s)/d)),e=u<.5?4*u*u*u:1-(2-2*u)**3/2;vb=a.map((v,i)=>v+(to[i]-v)*e);H.setAttribute('viewBox',vb.map(v=>v.toFixed(2)).join(' '));if(u<1)va=requestAnimationFrame(f)})(s)}
function open(k,go,push=true){all=false;set(k);$('#home').hidden=$('#top').hidden=true;$('#piece').hidden=false;$('#ttl').textContent=cur.title.replace("'",'’');$('#abt').textContent=SAY[k][0];$('#tip').textContent=SAY[k][1];const[x,y]=A[k];zoom([x-6,y-6,168,152]);H.style.overflow='hidden';H.style.borderRadius='12px';sheet(k);const i=ORD.indexOf(k);$('#nxt').textContent=i<5?'Next: '+M[i+1].title.replace("'",'’'):'Back to the house';scrollTo(0,0);if(push)try{history.pushState({k},'')}catch{}if(go)play(0)}
function home(){$('#piece').hidden=true;$('#home').hidden=$('#top').hidden=false;zoom([0,0,400,590]);H.style.overflow='';H.style.borderRadius='';if(!all||!on){pause();all=false;lit(null);sky('home');$('#bar').hidden=true}scrollTo(0,0)}
H.addEventListener('click',e=>{const r=e.target.closest('.room');if(!r)return;if($('#piece').hidden)open(r.dataset.k,true);else on?pause():play()});
H.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();e.target.dispatchEvent(new MouseEvent('click',{bubbles:true}))}});
$('#list').onclick=e=>{const b=e.target.closest('button');if(b)open(b.dataset.k,true)};
$('#all').onclick=()=>{set('first');all=true;$('#bk').textContent='Stop';play(0);H.scrollIntoView({block:'center',behavior:'smooth'})};
$('#pp').onclick=()=>on||B.classList.contains('play')?pause():play();
$('#bk').onclick=()=>{pause();all=false;$('#bk').textContent='The house';home()};
$('#nxt').onclick=()=>{const i=ORD.indexOf(cur.id);i<5?open(ORD[i+1],true):(pause(),home())};
addEventListener('popstate',e=>{pause();e.state?.k?open(e.state.k,false,false):home()});
const seg=(id,f)=>$(id).onclick=e=>{const b=e.target.closest('button');if(!b)return;for(const q of $(id).children)q.classList.toggle('on',q===b);const p=pos(),w=on;if(w){tau=p;on=false;hush()}f(+b.dataset.v);clear();if(w)play(p)};
seg('#sp',v=>sp=v);seg('#hd',v=>hd=v);

/* ---------- taking it with you ---------- */
let dl=null;(async()=>{try{dl=await window.claude?.use?.('downloads')||null}catch{}})();
document.addEventListener('click',async e=>{const b=e.target.closest('[data-f]');if(!b)return;const n=b.dataset.f,w=b.dataset.w||(b.dataset.w=b.textContent),say=t=>{b.textContent=t;setTimeout(()=>b.textContent=w,2600)};
 if(!window.claude){const a=document.createElement('a');a.href=n;a.download=n;document.body.append(a);a.click();a.remove();return}
 b.textContent='One moment…';try{const d=await(await fetch(n)).blob();if(dl){await dl.save({filename:n,data:d});say('Kept')}else{const a=document.createElement('a');a.href=URL.createObjectURL(d);a.download=n;document.body.append(a);a.click();a.remove();say('Saved')}}catch{say('That didn’t work here')}});
window.__s={M,ORD,load,wire,room,strike,pos,play,pause,open,home,get st(){return{on,all,k:cur?.id,sp,hd,tau:pos(),live:live.length}},seek(t){play(t)}};
}
