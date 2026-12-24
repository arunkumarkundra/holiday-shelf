# Puts the teaspoons where they are. python3 place.py          It can be run again at any time: each page gets exactly one.
# The letters, in the order of the months in Once Round (workshop/once-round/lines.txt), say something. See NOTES.md.
import os,re,shutil
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'); A,Z='<!-- a teaspoon -->','<!-- -->'
Q="const q=s=>document.querySelector(s),"
P={
# January. On the water, at the left, going up and down a little.
'lamps-on-the-river':"teaspoon('G',document.getElementById('w'),'left:24px;bottom:calc(88px + env(safe-area-inset-bottom));--r:77deg;--h:46px;filter:brightness(.6) saturate(1.5);animation:tsF 5s ease-in-out infinite alternate');const f=document.createElement('style');f.textContent='@keyframes tsF{from{transform:translateY(0) rotate(-2deg)}to{transform:translateY(5px) rotate(4deg)}}@media(prefers-reduced-motion:reduce){#w .tsp{animation:none!important}}';document.head.append(f)",
# February. Under the banyan. It stays with the tree when the street moves.
'banyan-halt':"const b=teaspoon('O',document.getElementById('sc'),'left:0;top:0;--h:23px;--r:97deg;will-change:transform'),T=Town.B.banyan,X=T.x+T.w/2+52;(function go(){const V=__t.V;if(V.z)b.style.transform=`translate(${((X-V.x0)*V.z-22).toFixed(1)}px,${(V.z*(Look.H*.8)-32).toFixed(1)}px)`;requestAnimationFrame(go)})()",
# March. Only in the watch from six to nine, which is breakfast.
'eight-watches':Q+"h=q('#ctl').parentNode,b=(h.style.position='relative',teaspoon('R',h,'left:0;top:2px;--r:28deg;--h:48px')),f=()=>{b.hidden=!/06:00 to/.test(q('#wh').textContent);b.style.display=b.hidden?'none':''};new MutationObserver(f).observe(q('#wh'),{childList:true,characterData:true,subtree:true});f()",
# April. In the rice flour, at the end of the page.
'one-line-kolam':"const s=[...document.querySelectorAll('section')].pop().querySelector('.in')||[...document.querySelectorAll('section')].pop();const w=document.createElement('div');w.style.cssText='position:relative;height:70px;margin-top:8px';w.innerHTML='<svg viewBox=\"0 0 120 40\" width=\"120\" height=\"40\" aria-hidden=\"true\" style=\"position:absolute;left:30px;top:24px\"><path d=\"M4 34C16 30 26 20 40 16C52 12 62 14 72 22C82 28 98 32 116 34C96 38 24 38 4 34Z\" fill=\"#fffdf6\"/><g fill=\"#fffdf6\"><circle cx=\"9\" cy=\"27\" r=\"1.3\"/><circle cx=\"22\" cy=\"21\" r=\"1\"/><circle cx=\"96\" cy=\"26\" r=\"1.2\"/><circle cx=\"108\" cy=\"30\" r=\"1\"/><circle cx=\"84\" cy=\"20\" r=\".9\"/></g></svg>';s.append(w);teaspoon('O',w,'left:78px;top:-8px;--r:-118deg;--h:56px')",
# May. In the sky, beside the big one. sky-tonight calls spoonAt when it draws.
'sky-tonight':"const m=document.getElementById('map');m.style.position='relative';const b=teaspoon('U',m,'left:0;top:0;--h:30px;filter:drop-shadow(0 0 5px rgba(214,232,255,.55))');window.spoonAt=f=>{const a=f(190,43.5),z=f(203,41),q=f(181,45);b.style.display=a&&z&&q?'':'none';if(a&&z&&q){const c=document.getElementById('c');b.style.transform=`translate(${(a[0]+c.offsetLeft-22).toFixed(1)}px,${(a[1]+c.offsetTop-32).toFixed(1)}px)`;b.style.setProperty('--r',(Math.atan2(q[0]-z[0],z[1]-q[1])*180/Math.PI).toFixed(0)+'deg')}};window.spoonDraw&&spoonDraw()",
# June. In the water, by the heron's feet.
'there-was-a-heron':"const h=document.querySelector('.po .dip').closest('.po');h.style.position='relative';teaspoon('N',h,'left:calc(50% + max(24px,5vw));bottom:-8px;--r:81deg;--h:30px;filter:saturate(1.2)')",
# July. Twelve in sixteen languages, and once in silver.
'four-twenties':"const g=document.getElementById('gs'),n=document.getElementById('n'),f=()=>{if(n.textContent!=='12'||g.querySelector('.tsp'))return;const x=g.querySelector('.bx');x.style.position='relative';teaspoon('D',x,'left:76px;bottom:-9px;--r:12deg;--h:52px')};new MutationObserver(f).observe(g,{childList:true});f()",
# August. Hanging on the ninth rung.
'the-ladder':"const l=document.getElementById('ld'),b=teaspoon('A',document.body,'position:fixed;--r:180deg;--h:34px;z-index:3'),f=()=>{const W=l.clientWidth,H=l.clientHeight,t=W*1.62,e=H-W*.36,y=e-(e-t)/11.4*8.7;b.style.left=l.getBoundingClientRect().left+W*.57-22+'px';b.style.top=y-13+'px'};f();addEventListener('resize',f);document.fonts&&document.fonts.ready.then(f)",
# September. With the bird that sounds like one.
'birds-of-the-indoors':"const s=document.getElementById('spoon'),a=s.querySelector('.art');a.style.position='relative';teaspoon('G',a,'right:7%;bottom:3%;--r:74deg;--h:58px')",
# October. Reported at nought, nought.
'existence-doubtful':"const p=document.getElementById('p');new MutationObserver(()=>{const h=p.querySelector('h2');if(h&&h.textContent==='Null Island'&&!p.querySelector('.tsp'))teaspoon('A',p,'right:16px;top:8px;--r:52deg;--h:44px')}).observe(p,{childList:true})",
# November. Under the board, with the handle showing.
'answer-back':"const w=document.getElementById('bw');w.style.position='relative';w.style.isolation='isolate';teaspoon('I',w,'right:13%;bottom:-34px;z-index:-1;--r:14deg;--h:62px')",
# December. At the bottom of the crossword's page.
'two-dozen-clues':"const f=document.querySelector('.foot');f.style.position='relative';f.style.paddingBottom='56px';teaspoon('N',f,'left:2px;bottom:-6px;--r:68deg;--h:54px')",
}
for d,code in P.items():
    f=f'{R}/{d}/index.html'; s=open(f).read(); s=re.sub(re.escape(A)+'.*?'+re.escape(Z)+'\n?','',s,flags=re.S); x=f'{A}<script src="teaspoon.js"></script><script>{{{code}}}</script>{Z}\n'
    i=s.rindex('</body>'); s=s[:i]+x+s[i:]; open(f,'w').write(s); shutil.copy(os.path.dirname(os.path.abspath(__file__))+'/teaspoon.js',f'{R}/{d}/teaspoon.js')
print(len(P),'teaspoons,',''.join(re.search(r"teaspoon\('(\w)'",c)[1] for c in P.values()))
