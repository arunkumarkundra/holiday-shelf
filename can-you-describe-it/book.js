{
const $=q=>document.querySelector(q);
const T=[
['<p>A picture book to read aloud. It takes about five minutes, if nobody asks questions.</p>'],
['<p>At the far end of Platform One, past the tea stall, there is a small brown door.</p>'],
['<p>Behind the door there are shelves, and on the shelves is everything that was ever left on a train.</p><p>A trombone. A bear. One sandal. And, much later, another sandal, but not the same.</p>'],
['<p>Behind the counter there is Mr Pinto. He has a big book, and he asks everybody the same question.</p><p class="big">“Can you describe it?”</p>'],
['<p>A boy came for his bag.</p><p>“It’s blue,” he said. “It has a dinosaur on it, but he’s nearly gone, because I stroke him.”</p><p>Mr Pinto gave him the bag.</p>'],
['<p>A lady came for a tiffin box.</p><p>“It has a dent in the lid,” she said. “It sings if you tap it. My husband taps it when he likes his lunch.”</p><p>Mr Pinto tapped it.</p><p class="hush">(You can tap it too.)</p>'],
['<p>On the top shelf lay an umbrella. It had been there since July.</p><p>It heard everything that people said, and it worried.</p><p>“Nobody could describe me,” it thought. “I’m black. I’m an umbrella.”</p>'],
['<p>There were twenty-two other black umbrellas on that shelf.</p><p>They were all thinking the same thing.</p>'],
['<p>Every time the door opened, twenty-three umbrellas stood up very straight, and tried to look like somebody’s.</p>'],
['<p>The rains stopped. The lamps were lit, and put out. The mornings were cold, and then they weren’t. The mangoes came.</p><p>Nobody asked about an umbrella. People don’t, when it’s dry.</p>'],
['<p>Then one afternoon in June it rained.</p><p>It rained all at once, on the whole roof, the way it does.</p>'],
['<p>The door opened. A girl stood there, dripping.</p><p>“I’ve lost an umbrella,” she said. “It was last year. It’s black.”</p><p>Mr Pinto looked up at the shelf, and he sighed.</p><p>“Can you describe it?”</p>'],
['<p>The girl shut her eyes.</p><p>“It sticks,” she said. “You have to push it, and say please.”</p>'],
['<p>“It has tooth marks on the handle. Those are mine. I was one.”</p>'],
['<p>“One of the ribs is bent. My grandfather had a fight with the wind, outside the post office.</p><p>He says he won.”</p>'],
['<p>“And there’s a mend in it, in red, because we couldn’t find the black.”</p><p>She opened her eyes.</p><p>“It’s his,” she said. “He says it doesn’t matter. But it does.”</p>'],
['<p>Up on the shelf, twenty-three umbrellas held their breath.</p><p class="big">Can you find it?</p>'],
['<p>“Is it this one?” said Mr Pinto.</p><p>The girl didn’t say anything. She put her thumb on the tooth marks, and it fitted between them.</p>'],
['<p>Mr Pinto wrote in his big book: <em>One umbrella, black.</em></p><p>He looked at that for a while. Then he crossed out <em>black</em>, and wrote down all the rest.</p>'],
['<p>Outside it was raining as if it had been saving up.</p><p>The girl pushed. It stuck. She pushed again.</p><p class="big">“Please,” she said.</p>'],
['<p class="big">Whoomp.</p>'],
['<p>That night, on the top shelf, somebody spoke.</p><p>“I was burnt by a firework once,” said one umbrella.</p><p>“I’ve been to Goa,” said another. “Twice.”</p><p>“A cat had her kittens in me,” said a third.</p><p>And they went on like that until morning, so as to be ready.</p>'],
['<p class="big">The end.</p><p>If there’s something old in your house, you could each try to describe it. No looking.</p><p class="hush"><a href="can-you-describe-it.pdf" download>The book to print</a> (PDF)</p>']];
let n=0,found=false;const N=T.length,pic=$('#pic'),txt=$('#txt');
let A=null;const ting=()=>{try{A=A||new Audio('sound/ting.mp3');A.currentTime=0;A.volume=.7;A.play().catch(()=>{})}catch{}};
const wig=e=>{e.classList.remove('wig');void e.getBoundingClientRect();e.classList.add('wig')};
function show(k,dir=1){n=Math.max(0,Math.min(N-1,k));if(n!==16)found=false;const v=document.createElement('div');v.innerHTML=`<svg viewBox="0 0 390 500" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Picture ${n}">${S[n]()}</svg>`;const sv=v.firstChild,old=[...pic.children];if(old.length)sv.classList.add(dir>0?'in':'inb');pic.append(sv);old.forEach(o=>o===old.at(-1)?setTimeout(()=>o.remove(),560):o.remove());
 txt.innerHTML=T[n][0];txt.classList.remove('t');void txt.offsetWidth;txt.classList.add('t');fit();$('#num').textContent=n?n+' of '+(N-1):'';$('#back').disabled=n===0;$('#on').disabled=n===N-1;try{history.replaceState(null,'',n?'#'+n:location.pathname+location.search)}catch{}
 const tif=sv.querySelector('#tif');if(tif)tif.onclick=e=>{e.stopPropagation();ting();wig(tif.firstChild.firstChild||tif)};
 const st=sv.querySelector('#stuck');if(st){let q=0;st.onclick=e=>{e.stopPropagation();wig(st);if(++q>2)setTimeout(()=>show(20),450)}}
 let miss=0;sv.querySelectorAll('.u').forEach(u=>u.onclick=e=>{e.stopPropagation();if(found)return;if(u.dataset.u==='H'){found=true;txt.style.fontSize='';sv.querySelectorAll('.u').forEach(o=>{if(o!==u)o.style.opacity=.25;o.style.transition='opacity .6s'});ting();txt.innerHTML='<p class="big">That’s the one.</p>';setTimeout(()=>n===16&&show(17),1700)}else{wig(u.lastChild.firstChild);miss++;const o=OTHERS[+u.dataset.u];txt.innerHTML='<p>'+(o.thread?'That one has a mend, but it isn’t red.':o.bent?'That one has a bent rib, but no red thread.':o.teeth?'Tooth marks! But somebody else’s.':o.handle==='duck'?'That one has a duck’s head. She would have mentioned it.':miss>4?'Look for the red thread. It’s very small.':'Not that one.')+'</p><p class="hush">It has red thread, tooth marks, and a bent rib.</p>';fit()}})}
const fit=()=>{txt.style.fontSize='';let z=parseFloat(getComputedStyle(txt).fontSize);while(txt.scrollHeight>txt.clientHeight+1&&z>14.5){z-=.5;txt.style.fontSize=z+'px'}txt.scrollTop=0};addEventListener('resize',fit);document.fonts?.ready.then(fit);
const go=d=>{if(n+d>=0&&n+d<N)show(n+d,d)};$('#on').onclick=()=>go(1);$('#back').onclick=()=>go(-1);
let x0=null,y0=0;const bk=$('#book');bk.addEventListener('pointerdown',e=>{x0=e.clientX;y0=e.clientY});let slid=0;bk.addEventListener('pointerup',e=>{if(x0==null)return;const dx=e.clientX-x0,dy=e.clientY-y0;x0=null;if(Math.abs(dx)>45&&Math.abs(dx)>1.5*Math.abs(dy)){slid=performance.now();go(dx<0?1:-1)}});bk.addEventListener('pointercancel',()=>x0=null);
bk.addEventListener('click',e=>{if(performance.now()-slid<350||n===16)return;go(e.clientX<innerWidth*.25?-1:1)});
addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key===' '&&!e.target.closest?.('button,.hot'))go(1);else if(e.key==='ArrowLeft')go(-1);else if((e.key==='Enter'||e.key===' ')&&e.target.closest?.('.hot'))e.target.closest('.hot').dispatchEvent(new MouseEvent('click',{bubbles:true}))});
let dl=null;(async()=>{try{dl=await window.claude?.use?.('downloads')||null}catch{}})();
txt.addEventListener('click',async e=>{const l=e.target.closest('a[download]');if(!l)return;e.stopPropagation();if(!window.claude)return;e.preventDefault();const w=l.textContent;l.textContent='One moment…';try{const d=await(await fetch('can-you-describe-it.pdf')).blob();if(dl)await dl.save({filename:'Can You Describe It.pdf',data:d});else{const a=document.createElement('a');a.href=URL.createObjectURL(d);a.download='Can You Describe It.pdf';document.body.append(a);a.click();a.remove()}l.textContent='Saved'}catch{l.textContent='That didn’t work here'}setTimeout(()=>l.textContent=w,4000)});
show(+(location.hash.slice(1))||0);window.__k={T,show,get n(){return n}};
}
