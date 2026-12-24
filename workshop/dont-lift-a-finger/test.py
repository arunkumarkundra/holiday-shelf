# Checks the rules of the game and the awkward cases.
import os,json,math; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
bad=[]
def ok(c,t): print(('ok   ' if c else 'BAD  ')+t); (None if c else bad.append(t))
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':740},has_touch=True,is_mobile=True,device_scale_factor=2,accept_downloads=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); g.goto('http://localhost:8150/dont-lift-a-finger/'); g.wait_for_timeout(600); cd=c.new_cdp_session(g)
    st=lambda:g.evaluate('__g.st'); line=lambda:g.inner_text('#line')
    def t(k,*P): cd.send('Input.dispatchTouchEvent',{'type':k,'touchPoints':[{'x':x,'y':y,'id':i} for x,y,i in P]})
    def stroke(P,end=True,i=1):
        t('touchStart',(*P[0],i)); [t('touchMove',(*q,i)) for q in P[1:]]; (t('touchEnd') if end else None)
    circle=lambda x=195,y=400,r=90,n=30:[(x+r*math.cos(a/n*6.28),y+r*math.sin(a/n*6.28)) for a in range(n+1)]
    btn=lambda s:g.get_by_role('button',name=s,exact=True).first.tap()
    def peek(ms=400):
        r=g.evaluate("(()=>{const r=document.querySelector('#peek').getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]})()"); t('touchStart',(*r,1)); g.wait_for_timeout(ms); w=g.inner_text('#peek'); t('touchEnd'); g.wait_for_timeout(80); return w
    btn('I know how it works'); ok(st()=='peek','one tap skips the lesson')
    stroke(circle()); g.wait_for_timeout(350); ok(st()=='peek','nothing can be drawn before the word has been seen')
    peek(60); ok(st()=='peek' and 'Keep holding' in g.inner_text('#peek'),'a quick tap says: keep holding'); g.wait_for_timeout(1000)
    w=peek(); ok(w==g.evaluate('__g.G.word') and st()=='ready' and w not in g.inner_text('#g'),f'holding shows the word ({w}), letting go hides it')
    btn('Give me another word'); w2=peek(); ok(w2!=w,'another word is another word')
    stroke([(200,400),(203,402)]); g.wait_for_timeout(400); ok(st()=='ready' and 'dot' in line(),'a dot does not count')
    P=circle(); stroke(P[:18]); g.wait_for_timeout(120); stroke(P[18:]); g.wait_for_timeout(60); a=st(); g.wait_for_timeout(350); ok(a=='draw' and st()=='ask','a slip of a moment is forgiven, a lift is not')
    btn('They gave up'); ok(g.is_visible('#word') and g.inner_text('#word')==w2 and st()=='told','the word is told'); g.fill('#nm','<b>Uncle</b> & co'); btn('Pass the phone on')
    ok(g.evaluate('__g.G.d.length')==1 and not g.is_visible('#jn'),'one drawing: nothing to join yet')
    peek(); P=circle(); t('touchStart',(*P[0],1)); t('touchMove',(*P[5],1)); t('touchStart',(*P[5],1),(60,600,2)); t('touchMove',(*P[10],1),(80,620,2)); n1=st(); [t('touchMove',(*q,1),(90,640,2)) for q in P[11:]]; t('touchEnd'); g.wait_for_timeout(400); d=g.evaluate("__g.st"); ok(n1=='draw' and d=='ask','a second finger does no harm'); btn('They got it'); btn('Pass the phone on'); ok(g.is_visible('#jn'),'two drawings can be joined')
    peek(); big=[(195+120*math.sin(a*.7),400+150*math.cos(a*.53)) for a in range(400)]; stroke(big,end=False); g.wait_for_timeout(120); ok(st()=='ask' and 'thread' in line(),'the thread runs out'); t('touchEnd'); btn('They got it')
    g.set_viewport_size({'width':390,'height':560}); g.wait_for_timeout(250); g.set_viewport_size({'width':740,'height':390}); g.wait_for_timeout(300); ok(st()=='told' and g.evaluate("(()=>{const c=document.querySelector('#c'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let k=0;for(let i=0;i<d.length;i+=4)if(d[i]>240&&d[i+3]>240)k++;return k})()")>3000,'turning the phone keeps the drawing'); g.set_viewport_size({'width':390,'height':740}); g.wait_for_timeout(300); btn('Pass the phone on')
    g.reload(); g.wait_for_timeout(600); ok(st()=='peek' and g.evaluate('__g.G.d.length')==3,'everything is still there after closing the page')
    g.tap('#jn'); g.wait_for_timeout(300); g.tap('#hold',position={'x':60,'y':60}); g.wait_for_timeout(500); ok(g.evaluate('__g.phase()')=='wait','a tap hurries the joining'); g.tap('#sw'); g.wait_for_timeout(4600); ok(g.is_visible('text=Keep the picture'),'the lights come on')
    with g.expect_download(timeout=9000) as dd: g.evaluate("navigator.canShare=undefined"); g.get_by_text('Keep the picture').tap()
    dd.value.save_as('/tmp/dl_t.jpg'); ok(os.path.getsize('/tmp/dl_t.jpg')>40000,'the picture is kept'); btn('Play on'); ok(st()=='peek' and not g.is_visible('#end'),'and the game goes on')
    g.tap('#mb'); g.tap('#lv [data-l=mad]'); ok(g.evaluate("WORDS.mad.includes(__g.G.word)"),'Impossible gives impossible words'); g.tap('#lv [data-l=easy]'); ok(g.evaluate("WORDS.easy.includes(__g.G.word)"),'Easy gives easy ones')
    g.tap('#again'); ok(g.evaluate('__g.G.d.length')==3,'one tap throws nothing away'); g.tap('#again'); ok(g.evaluate('__g.G.d.length')==0 and st()=='peek','two taps do')
    r=g.evaluate("""()=>{const L=[];for(const k in WORDS)for(const w of WORDS[k])L.push(w);const p=document.querySelector('#peek'),q=document.querySelector('#word');let bad=[];p.classList.add('on');q.hidden=false;for(const w of L){p.textContent=w;p.classList.toggle('long',w.length>16);q.textContent=w;q.classList.toggle('long',w.length>16);if(p.scrollWidth>p.clientWidth+1||p.scrollHeight>70||q.scrollWidth>q.parentNode.clientWidth+1||q.offsetHeight>84)bad.push(w)}q.hidden=true;p.classList.remove('on');return[L.length,new Set(L).size,bad]}"""); ok(r[0]==r[1] and not r[2],f'all {r[0]} words are different and fit {r[2][:5]}')
    # a long evening: no word comes twice until its list is used up
    g.evaluate("localStorage.clear()"); g.reload(); g.wait_for_timeout(500); btn('I know how it works'); seen=[]
    for _ in range(58): seen.append(g.evaluate('__g.G.word')); peek(300); btn('Give me another word')
    ok(len(set(seen))==len(seen),f'{len(seen)} words, no repeats')
    ok(not er,'no errors '+str(er[:3])); c.close()
    c=b.new_context(viewport={'width':390,'height':740},reduced_motion='reduce',has_touch=True,is_mobile=True); g=c.new_page(); g.goto('http://localhost:8150/dont-lift-a-finger/'); g.wait_for_timeout(400); g.evaluate("""()=>{const p=[];for(let i=0;i<40;i++)p.push(180+90*Math.cos(i/6),200+90*Math.sin(i/6));__g.set([1,2,3].map(i=>({w:'sun',p,a:[362,400],n:''})))}"""); g.reload(); g.wait_for_timeout(400); g.evaluate('__g.join()'); g.wait_for_timeout(400); a=g.evaluate('__g.phase()'); g.tap('#sw'); g.wait_for_timeout(500); ok(a=='wait' and g.is_visible('text=Keep the picture'),'reduced motion: joined and lit at once'); c.close()
    print('\nFAILED:' if bad else '\nall good',bad); b.close()
