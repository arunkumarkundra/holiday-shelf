from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h in(('phone',390,780),('desk',1200,800)):
        cx=b.new_context(viewport={'width':w,'height':h}); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8140/one-line-kolam/index.html'); g.wait_for_timeout(900); I=[]; o=[]
        T=lambda:(g.inner_text('#say'),g.inner_text('#note'))
        def sh(): g.wait_for_timeout(250); g.screenshot(path='/tmp/t.png'); I.append(cv2.imread('/tmp/t.png'))
        def gap(e): 
            x,y=g.evaluate("e=>{const k=__k.g,[a,b]=k.gaps[e],s=document.getElementById('board').getScreenCTM(),p=new DOMPoint((k.dots[a][1]+k.dots[b][1])/2,(k.dots[a][0]+k.dots[b][0])/2).matrixTransform(s);return[p.x,p.y]}",e); g.mouse.click(x,y)
        sh(); o.append(T()); gap(g.evaluate("__k.meets()[0]")) if False else None
        # lesson 1: touch the glowing spot
        q=g.locator('.gw circle').bounding_box(); g.mouse.click(q['x']+q['width']/2,q['y']+q['height']/2); sh(); o.append(T()); g.click('#ln'); sh()
        bad=g.evaluate("(()=>{const m=new Set(__k.meets());for(let e=0;e<__k.g.E;e++)if(!m.has(e))return e})()"); gap(bad); o.append(T()); gap(bad); gap(g.evaluate("__k.meets()[0]")); o.append(T()); g.click('#ln'); gap(g.evaluate("__k.meets()[0]")); o.append(T()); gap(g.evaluate("__k.meets()[0]")); sh(); o.append(T()); g.click('#ln'); sh(); o.append(T())
        g.click('#hint'); sh(); o.append(T())
        for _ in range(9):
            m=g.evaluate("__k.meets()"); 
            if not m: break
            gap(m[0])
        sh(); o.append(T()); g.click('#skip'); o.append(T()); g.click('#tf'); g.wait_for_timeout(600); sh(); o.append(T()); g.click('#tz'); o.append(T()[1][:40])
        g.reload(); g.wait_for_timeout(700); o.append(('reload',g.evaluate('__k.les'),T()[1][:40]))
        g.locator('#duel').scroll_into_view_if_needed(); g.evaluate("document.getElementById('duel').scrollIntoView()"); sh(); o.append((g.inner_text('#gsay'),g.is_disabled('#gx'))); n=0
        while g.locator('#gb .gg').count() and n<8:
            g.locator('#gb .gg').first.click(force=True); 
            if n==0: sh(); o.append(g.inner_text('#gsay'))
            g.click('#gx'); n+=1; g.wait_for_timeout(1500 if n==1 else 900)
        o.append(g.inner_text('#gsay')); sh(); print(nm,er,g.evaluate('document.documentElement.scrollWidth-innerWidth')); [print('  ',x) for x in o]
        cv2.imwrite('/tmp/'+nm+'K.png',np.hstack([cv2.copyMakeBorder(i,0,0,0,10,cv2.BORDER_CONSTANT) for i in I]))
    b.close()
