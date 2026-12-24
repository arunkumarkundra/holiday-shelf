import json
from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h in(('phone',390,760),('small',330,640),('desk',1200,860)):
        m=nm!='desk'; cx=b.new_context(viewport={'width':w,'height':h},has_touch=m,is_mobile=m); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8140/two-dozen-clues/index.html'); g.wait_for_timeout(500); I=[]; o=[]
        T=lambda:g.inner_text('#say')
        def sh(): g.wait_for_timeout(200); o.append(T()); g.screenshot(path='/tmp/t.png'); I.append(cv2.imread('/tmp/t.png'))
        def ty(t):
            for ch in t: (g.locator('#kb button',has_text=ch).first.click() if m else g.keyboard.press(ch))
        sh(); g.locator('.hf').nth(1).click(); sh(); ty('TEAS'); g.wait_for_timeout(100); o.append(T()); g.wait_for_timeout(900); g.click('#ln'); sh(); ty('EASE'); sh(); g.click('#ln'); sh(); g.locator('.hf').nth(1).click(); g.click('#ln'); sh(); g.click('#ln'); g.click('#ln'); g.locator('.hf').nth(1).click(); ty('NEVER'); sh(); g.click('#ln'); sh(); ty('SULU'); sh(); g.click('#nz'); sh(); o.append(g.inner_text('#q')); o.append(g.inner_text('#pr'))
        o.append(('kb bottom',g.evaluate("document.getElementById('kb').getBoundingClientRect().bottom+scrollY"),h)); g.reload(); g.wait_for_timeout(300); o.append(('reload help visible',g.locator('#help').is_visible(),g.inner_text('#pr')))
        g.click('#ag'); g.wait_for_timeout(600); g.locator('.hf').first.click(); o.append(('replay',T())); g.click('#lk'); o.append(g.inner_text('#q'))
        print(nm,er,g.evaluate('document.documentElement.scrollWidth-innerWidth')); [print('  ',x) for x in o]
        cv2.imwrite('/tmp/'+nm+'C.png',np.hstack([cv2.copyMakeBorder(i,0,0,0,10,cv2.BORDER_CONSTANT) for i in I]))
    b.close()
