s=open('old_tpl.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("#say{margin:9px","""#help .nz{grid-column:span 3;background:var(--word);color:var(--ink)}#lc{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:12px;align-items:center;min-height:50px}#lk{text-decoration:underline;text-underline-offset:4px;min-height:48px;padding:0 6px}#ld{display:flex;gap:7px;justify-content:center}#ld i{width:11px;height:11px;border-radius:50%;background:var(--key)}#ld i.on{background:var(--word)}#ln{background:var(--word);color:var(--ink);font-weight:800;border-radius:10px;min-height:48px;padding:0 20px}#ln.q{background:var(--key);color:var(--tx);font-weight:700}
#bar.ls{grid-template-columns:minmax(0,1fr);padding:8px 12px}#bar.ls>button{display:none}#q .hf{display:inline-block;border:2px solid var(--word);border-radius:9px;padding:7px 11px;margin:6px 6px 0 0;font-weight:700;min-height:46px;text-align:left;animation:hf 1.1s infinite alternate ease-in-out}@keyframes hf{to{background:#1b5357}}@media(prefers-reduced-motion:reduce){#q .hf{animation:none}}#q u{text-decoration:none;color:var(--cur);font-weight:800}#ag{text-decoration:underline;text-underline-offset:4px;font-weight:700;min-height:48px}
#say{margin:9px""")
r('<div id="help">','<div id="lc" hidden><button id="lk">Skip</button><span id="ld" aria-hidden="true"></span><button id="ln">Show me</button></div><div id="help"><button id="nz" class="nz" hidden>Next easiest clue</button>')
r('<section id="how"><h2>If cryptic clues are new to you</h2>','<section id="how"><h2>If cryptic clues are new to you</h2><button id="ag">Solve three with me</button>')
r("A short guide explains how cryptic clues work.","A first visit begins by solving three clues together, and a short guide explains how cryptic clues work.")
r("won=false,armed=-1;const KEY","won=false,armed=-1,les=-1,stage=0,shown=0,seen=false;const KEY")
r("R=(s.R||[]).filter(x=>sol[x])}","R=(s.R||[]).filter(x=>sol[x]);seen=!!s.seen||L.some(x=>x)}")
r("JSON.stringify({L,R})","JSON.stringify({L,R,seen})")
r("b.onclick=()=>{if(i===cur&&","b.onclick=()=>{if(les>=0){if(stage===1&&E().c.includes(i)){cur=i;draw()}return}if(i===cur&&")
r("function draw(){const e=E(),","""// ---- solve three clues together: find the meaning, follow the recipe
const id=(a)=>Z.ent.findIndex(e=>e.a===a);
const LES=[{e:id('EASE'),ask:'Every clue here is two halves stuck together. One half says what the answer means. The other tells you how to spell it. Touch the half you think is the meaning.',go:'The answer means comfort. “Found in” says where it is, so look inside “tea served” for four letters.',see:'Comfort found in t<u>ea se</u>rved',sees:'There it is, running across the gap. Type it in.',done:'<b>EASE</b>, sitting inside t<b>EA SE</b>rved. The clue told you where to look.'},
{e:id('RADII'),ask:'A different kind. Again, one half is the meaning. Which?',go:'The answer means lines out from the centre. “Bungled” says the letters of RAID I got mixed up. Put them right.',see:'',sees:'Think of a circle. One of these lines is a radius. Two are…',done:'<b>RADII</b>. When a clue says bungled, bombed, nervously or in a mess, rearrange some letters.'},
{e:id('NEVER'),ask:'One more kind. Which half is the meaning?',go:'The answer means at no time. Small words often stand for one letter, and new is N. Now add a word for “always”.',see:'',sees:'N, and then EVER.',done:'<b>NEVER</b>. N and then EVER. Many answers are built from pieces like this.'}];
const EASY='EASE RADII NEVER SULU MARRIAGE KISS FLED UNDERGO DEAF HEIRLOOM TRUMP OCCASION ANTERIOR PRESIDIO YIELDING OUCH IDIOTIC OVERRIDE MOTIF DUCT UNITING TARA APHASIA DERELICT'.split(' ').map(id);
function halves(e){const a=e.q.indexOf('{'),b=e.q.indexOf('}'),d=e.q.slice(a+1,b),o=(e.q.slice(0,a)+e.q.slice(b+1)).trim();return a===0?[[d,1],[o,0]]:[[o,0],[d,1]]}
function lesson(k){if(k<0||k>=LES.length){const all=k>=LES.length;les=-1;seen=true;save();if(won){draw();return}const n=EASY.find(i=>!done(Z.ent[i]));if(n!=null)go(n);if(all)say(n===id('SULU')?'Those three tricks open 19 of the 24 clues. This one hides its answer, like the first.':'Those three tricks open 19 of the 24 clues.');draw();return}
 les=k;stage=0;shown=0;const e=Z.ent[LES[k].e];dir=e.d;cur=e.c.find(c=>!L[c])??e.c[0];say(LES[k].ask);draw()}
function pick(right){const l=LES[les],e=E();e.def=1;if(done(e))return lesDone();stage=1;say((right?'Yes. ':'That’s the spelling half. ')+l.go);draw()}
function lesDone(){stage=2;E().def=1;say(LES[les].done);draw()}
function draw(){const e=E(),""")
r("(e.def?'</mark>':'')","(e.def?'</mark>':'')",0) if 0 else None
r("$('h1').disabled=!!e.def;","""$('h1').disabled=!!e.def;const inL=les>=0,ok=done(e);$('lc').hidden=!inL;$('help').hidden=inL;$('lists').hidden=inL;$('bar').classList.toggle('ls',inL);$('h1').hidden=$('h2').hidden=$('h3').hidden=ok;$('nz').hidden=!ok;$('nz').disabled=Z.ent.every(done);
 if(inL){const l=LES[les];$('ld').innerHTML=LES.map((_,i)=>`<i class="${i<=les?'on':''}"></i>`).join('');$('ln').style.visibility=stage?'':'hidden';$('ln').className=stage===2?'':'q';$('ln').textContent=stage===2?(les===LES.length-1?'Play':'Next'):shown?'Fill it in':'Show me';if(stage===0){$('q').innerHTML=`<b>${e.a.length} letters</b>`;for(const[t,m]of halves(e)){const b=document.createElement('button');b.className='hf';b.textContent=t;b.onclick=()=>pick(m);$('q').append(b)}}else if(stage===1&&shown&&l.see)$('q').innerHTML=`<b>${e.a.length} letters</b>${l.see}`}""")
r("function type(ch){if(won)return;","function type(ch){if(won||les>=0&&stage!==1)return;const was=done(E());")
r("if(armed>=0||$('say').innerHTML)say('');","if(les<0&&(armed>=0||$('say').innerHTML))say('');")
r("if(k<c.length-1)cur=c[k+1];draw();after()}","if(k<c.length-1)cur=c[k+1];const e=E();if(les>=0){draw();save();if(done(e))lesDone();else if(full(e)&&k===c.length-1){say('Not that one. '+(shown?LES[les].sees:LES[les].go));const n=les;setTimeout(()=>{if(les!==n||stage!==1||done(e)||!full(e))return;for(const x of c)if(!R.includes(x)&&L[x]!==sol[x])L[x]='';cur=c.find(x=>!L[x])??c[0];draw()},700)}return}if(!was&&done(e)){e.def=1;say('<b>Right.</b> '+e.x)}draw();after()}")
r("function step(s){","function step(s){if(les>=0)return;")
r("function move(dr,dc){","function move(dr,dc){if(les>=0)return;")
r("else if(e.key===' '&&inG){","else if(e.key===' '&&inG&&les<0){")
r("$('h1').onclick=","""$('nz').onclick=()=>{const n=EASY.find(i=>!done(Z.ent[i]));if(n!=null)go(n)};$('lk').onclick=()=>lesson(-1);$('ag').onclick=()=>{scrollTo({top:0,behavior:calm?'auto':'smooth'});lesson(0)};
$('ln').onclick=()=>{if(stage===2)return lesson(les+1);if(!shown){shown=1;say(LES[les].sees);draw();return}const e=E();for(const c of e.c)L[c]=sol[c];save();lesDone()};
$('h1').onclick=""")
r("draw();if(sol.every((s,i)=>s===L[i]))win()\n}","draw();if(sol.every((s,i)=>s===L[i]))win();else if(!seen)lesson(0)\n}")
open('tpl.html','w').write(s)
s=open('tpl.html').read()
r("#say{margin:9px","#side.ls{display:flex;flex-direction:column}#side.ls #say{order:-1;font-size:18px;margin:10px 4px 8px;min-height:4.3em;display:grid;align-content:center}#side.ls #kb{margin-top:6px}#say{margin:9px")
r("$('bar').classList.toggle('ls',inL);","$('bar').classList.toggle('ls',inL);$('side').classList.toggle('ls',inL);$('kb').hidden=won||inL&&stage!==1;")
r("const say=t=>{$('say').innerHTML=t;","const say=t=>{$('say').innerHTML=`<span>${t}</span>`;if(!t)$('say').innerHTML='';")
r("Every clue here is two halves stuck together. One half says what the answer means. The other tells you how to spell it. Touch the half you think is the meaning.","Every clue is two halves stuck together. One says what the answer means, the other how to spell it. Touch the half you think is the meaning.")
open('tpl.html','w').write(s)
