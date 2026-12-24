# plays with the page the way a person would, and checks what should be true
import os,re,json; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
U='http://localhost:8150/oh-my-hand/'; bad=[]
def ok(c,t): print(('ok   ' if c else 'BAD  ')+t); (None if c else bad.append(t))
def ctx(b,w=390,h=800,**k): c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=w<700,is_mobile=w<700,accept_downloads=True,**k); g=c.new_page(); g._er=[]; g.on('pageerror',lambda e:g._er.append(str(e)[:200])); g.on('console',lambda m:g._er.append(m.text[:200]) if m.type=='error' else None); g.goto(U); g.wait_for_timeout(900); return c,g
with sync_playwright() as p:
    b=p.chromium.launch(); c,g=ctx(b)
    S=lambda:g.evaluate('__hand.S'); T=lambda:g.evaluate('__hand.total')
    ok(S()==0,'nothing is drawn before the first scroll'); g.wait_for_timeout(1500); ok(S()==0,'still nothing after waiting')
    g.mouse.wheel(0,260); g.wait_for_timeout(700); s1=S(); g.wait_for_timeout(1200); s2=S(); ok(0<s1<T()/4 and abs(s2-s1)<1,f'the line moves with the scroll and then stops ({s1:.0f}, {s2:.0f} of {T():.0f})')
    g.screenshot(path='/tmp/t_first.png')
    g.evaluate("scrollTo(0,document.querySelector('#kushim').offsetTop-420)"); 
    for i in range(10): g.mouse.wheel(0,34); g.wait_for_timeout(60)
    g.screenshot(path='/tmp/t_mid.png'); g.wait_for_timeout(900)
    a=S(); g.mouse.wheel(0,-600); g.wait_for_timeout(500); ok(S()>=a,'scrolling back up rubs nothing out')
    # is the pen on the screen while a drawing is being made?
    off=0;n=0
    H=g.evaluate('document.documentElement.scrollHeight'); y=g.evaluate('scrollY')
    while y<H-820:
        y+=130; g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(55); r=g.evaluate("(()=>{const r=document.querySelector('#tip').getBoundingClientRect();return[r.left,r.top,innerWidth,innerHeight]})()"); n+=1; off+=not(-2<=r[0]<=r[2]+2 and -30<=r[1]<=r[3]+30)
    ok(off/n<.06,f'the pen stays on the screen ({n-off} of {n} looks)')
    g.evaluate('scrollTo(0,1e9)'); g.wait_for_timeout(1800); ok(abs(S()-T())<1,'the line is finished at the bottom'); ok(g.evaluate("document.querySelector('#turn').classList.contains('lit')"),'and waits as a cursor')
    ok(g.evaluate('document.documentElement.scrollWidth<=innerWidth'),'no sideways scroll')
    # joins between bands
    j=g.evaluate("""(()=>{const o=[];const B=__hand.B;for(let i=1;i<B.length;i++){const a=B[i-1],b=B[i],pa=a.s._nib[1].filter(p=>p.style.display!=='none').at(-1),e=pa.getPointAtLength(pa.getTotalLength()),q=b.s._nib[1][0].getPointAtLength(0);o.push(Math.abs(e.x-q.x))}for(const b of B){const ps=b.s._nib[1].filter(p=>p.style.display!=='none');for(let i=1;i<ps.length;i++){const e=ps[i-1].getPointAtLength(1e9),q=ps[i].getPointAtLength(0);o.push(Math.hypot(e.x-q.x,e.y-q.y))}}return Math.max(...o)})()"""); ok(j<.6,f'the line never breaks (largest gap {j:.2f} px)')
    # the question, writing, saving
    q0=g.inner_text('#ask'); seen={q0}
    for _ in range(22): g.click('#other'); seen.add(g.inner_text('#ask'))
    ok(len(seen)==23,f'every question turns up before any repeats ({len(seen)})')
    ok(g.is_disabled('#go') and not g.is_visible('#more'),'nothing to fill in but the page, at first')
    g.fill('#w','Eat first. We can be sad after.'); ok(g.is_visible('#more') and not g.is_disabled('#go'),'the rest appears when you write'); g.fill('#who','My grandmother'); g.fill('#where','The kitchen'); g.locator('#pics label').nth(1).click(); g.screenshot(path='/tmp/t_write.png')
    g.click('#go'); g.wait_for_timeout(300); t0=S(); g.wait_for_timeout(2600); 
    for _ in range(12): g.mouse.wheel(0,60); g.wait_for_timeout(70)
    g.wait_for_timeout(900); g.screenshot(path='/tmp/t_wall.png'); ok(g.locator('.mine').count()==1 and 'Eat first' in g.inner_text('.mine'),'the words join the wall'); ok(g.inner_text('#yt')=='There’s room for more','and there is room for more')
    with g.expect_download(timeout=9000) as d: g.click('.mine .acts button:nth-child(1)') if False else g.evaluate("(()=>{navigator.canShare=undefined;document.querySelector('.mine .acts button').click()})()")
    d.value.save_as('/tmp/t_pic.png'); ok(os.path.getsize('/tmp/t_pic.png')>20000,'a picture can be kept')
    g.reload(); g.wait_for_timeout(900); ok(g.locator('.mine').count()==1,'still there after closing the page'); ok(g.is_visible('#back'),'a way back to the question for people who return'); g.click('#back a'); g.wait_for_timeout(500); r=g.evaluate("document.querySelector('#turn').getBoundingClientRect().top"); ok(abs(r)<3,'and it goes there')
    x=g.locator('.mine .acts button').nth(2); x.click(); ok(g.locator('.mine').count()==1,'one tap does not delete'); x.click(); g.wait_for_timeout(400); ok(g.locator('.mine').count()==0,'two taps do')
    # unusual writing
    g.fill('#w','<b>x</b> '+'averyverylongwordwithoutanyspaces'*4+'\nsecond line'); g.click('#go'); g.wait_for_timeout(1500); ok(g.locator('.mine b').count()==1 and g.evaluate('document.documentElement.scrollWidth<=innerWidth'),'odd writing stays text and stays inside')
    # opening a note changes the height; the line must follow
    g.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)"); g.wait_for_timeout(700); e=g.evaluate("(()=>{const B=__hand.B;return Math.max(...B.map(b=>Math.abs(b.sec.getBoundingClientRect().height-b.H)))})()"); ok(e<1.5,f'the line follows when notes are opened ({e:.1f} px)')
    ok(not g._er,'no errors '+str(g._er[:3])); c.close()
    for w,h in((360,640),(320,568),(414,896),(768,1024),(859,700),(860,700),(1024,768),(1920,1080)):
        c,g=ctx(b,w,h); g.evaluate("__hand.all();document.querySelectorAll('.band').forEach(b=>b.classList.add('on'))"); g.wait_for_timeout(300); s=g.evaluate('document.documentElement.scrollWidth-innerWidth')
        # does the line run through any words?
        hit=g.evaluate("""(()=>{const bad=[];for(const b of __hand.B){const R=b.sec.getBoundingClientRect();const boxes=[...b.sec.querySelectorAll('h1,.sub,.lab b,.lab span,blockquote p,.orig,.note,.big,.know summary,.sign,.yt,.ask')].flatMap(e=>{if(e.closest('[hidden]')||getComputedStyle(e).clipPath!=='none')return[];const r=document.createRange();r.selectNodeContents(e);const up=e.tagName==='H1'?q=>q.height*.2:()=>4;return[...r.getClientRects()].map(q=>[q.left-R.left+1,q.top-R.top+up(q),q.right-R.left-1,q.bottom-R.top-4,e.textContent.slice(0,24)])});for(const p of b.s._nib[1]){if(p.style.display==='none')continue;const L=p.getTotalLength();for(let l=0;l<L;l+=3){const q=p.getPointAtLength(l);for(const x of boxes)if(q.x>x[0]&&q.x<x[2]&&q.y>x[1]&&q.y<x[3]){bad.push(b.sec.id+': '+x[4]);l=L;break}}}}return bad})()""")
        ok(s<=0 and not hit and not g._er,f'{w}x{h}: fits, and the line crosses no words {hit[:6]} {g._er[:2]}'); c.close()
    # shown inside a frame as tall as the page
    c=b.new_context(viewport={'width':390,'height':800},is_mobile=True,has_touch=True); g=c.new_page(); g.goto('http://localhost:8150/shelf/items.js'); g.set_content('<body style="margin:0"><iframe src="'+U+'" style="border:0;width:390px;height:22600px"></iframe>'); g.wait_for_timeout(1500); f=g.frames[1]
    s0=f.evaluate('__hand.S'); g.evaluate('scrollTo(0,1500)'); g.wait_for_timeout(1500); s1=f.evaluate('__hand.S'); g.evaluate('scrollTo(0,4000)'); g.wait_for_timeout(1500); s2=f.evaluate('__hand.S'); q=f.evaluate('__hand.total'); g.screenshot(path='/tmp/t_tall.png')
    for y in range(4000,23000,500): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(120)
    g.wait_for_timeout(1500); s3=f.evaluate('__hand.S'); ok(s0==0 and 0<s1<s2<q/2 and s3>q*.97,f'it also works in a frame as tall as the page ({s0:.0f}, {s1:.0f}, {s2:.0f}, {s3:.0f} of {q:.0f})'); c.close()
    c,g=ctx(b,390,800,reduced_motion='reduce'); ok(abs(S())==abs(T()) if False else g.evaluate('__hand.S===__hand.total'),'reduced motion: the whole line is there from the start'); ok(g.is_visible('#rv2') and not g.is_visible('#rv1'),'and the ending is worded for that'); c.close()
    c=b.new_context(viewport={'width':390,'height':800},java_script_enabled=False); g=c.new_page(); g.goto(U); t=g.inner_text('main'); ok('Kushim' in t and 'Thank you' in t and 'Oh, my hand.' in t,'without JavaScript every word is there'); c.close()
    print('\nFAILED:' if bad else '\nall good',bad); b.close()
