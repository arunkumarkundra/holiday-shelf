from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,has_touch=True,is_mobile=True); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); I=[]
    def sh(): g.screenshot(path='/tmp/t.png'); I.append(cv2.imread('/tmp/t.png'))
    U='http://localhost:8150/banyan-halt/index.html'; g.goto(U); g.wait_for_timeout(700)
    for k,w in(('ill','zara'),('gold','bose'),('wish',None),('sugar',None),('film',None),('like','shetty')):
        g.evaluate("""([k,w])=>{const T=Town,s=T.start(77);if(k!=='x'){T.whisper(s,'raju',{k,w,q:k==='like'?'ibrahim':null});let q=[];let g=0;while(s.r.stage<2&&g++<3000){const e=T.step(s);if(s.r.stage===2)q=e}
          localStorage.setItem('banyan-halt',JSON.stringify({s,q:q.slice(1),beat:q[0],mode:'beat',seen:true}))}}""",[k,w]); g.add_init_script("") ; g.evaluate("window.onpagehide=null"); 
        st=g.evaluate("localStorage.getItem('banyan-halt')"); g.goto('about:blank'); g.goto('http://localhost:8150/town/cast.txt'); g.evaluate("s=>localStorage.setItem('banyan-halt',s)",st); g.goto(U); g.wait_for_timeout(2600); sh(); g.click('#nx'); g.wait_for_timeout(2600); sh()
    # card
    r=g.evaluate("(()=>{const o=__t.V.list.find(o=>o.id==='ibrahim')||__t.V.list[0],b=document.getElementById('cv').getBoundingClientRect();return[(o.x-__t.V.x0)*__t.V.z+b.left,(o.y-26)*__t.V.z+b.top]})()"); g.touchscreen.tap(*r); g.wait_for_timeout(400); sh(); g.click('#cl'); g.wait_for_timeout(300); print(g.evaluate('__t.mode'))
    n=0
    while g.evaluate('__t.mode')!='board' and n<25:
        g.wait_for_timeout(1500); n+=1
        if g.locator('#nx').count(): g.click('#nx')
    g.wait_for_timeout(1200); sh(); g.click('#nx') if g.evaluate('__t.mode')=='board' else 0; g.wait_for_timeout(600); sh(); print(er)
    while len(I)%5: I.append(np.zeros_like(I[0]))
    cv2.imwrite('/tmp/s.png',cv2.resize(np.vstack([np.hstack(I[k:k+5]) for k in range(0,len(I),5)]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)); b.close()
