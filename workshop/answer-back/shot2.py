from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h in(('phone',390,780),('desk',1200,800)):
        cx=b.new_context(viewport={'width':w,'height':h}); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8140/answer-back/index.html'); g.wait_for_timeout(500); I=[]; T=lambda:g.inner_text('#say')
        def sh(): g.wait_for_timeout(480); g.screenshot(path='t.png'); I.append(cv2.imread('t.png'))
        c=lambda i:g.locator('#bd button').nth(i).click(); o=[]
        sh(); c(0); o.append(T()); c(20); sh(); g.click('#ln'); sh(); c(1); o.append(T()); c(14); g.wait_for_timeout(300); g.click('#ln'); c(15); sh(); g.click('#ln'); sh(); c(33); g.wait_for_timeout(1500); o.append(T()); g.wait_for_timeout(2400); o.append(T()[:30]); c(30); sh(); o.append(T()); g.click('#ln'); o.append(T()); 
        sh(); c(14); g.wait_for_function('!__g.busy'); g.click('#hn'); g.wait_for_timeout(900); sh(); o.append(T()); msgs=set(); n=0
        while not g.evaluate('__g.s.win') and n<30:
            g.wait_for_function('!__g.busy'); msgs.add(T()); 
            if g.evaluate('__g.s.win'): break
            c(g.evaluate('Game.think(__g.s,1500).m')); n+=1; g.wait_for_timeout(50)
        g.wait_for_timeout(300); o.append(T()); 
        if g.locator('#up').count(): g.click('#up'); o.append(T())
        g.reload(); g.wait_for_timeout(400); o.append(('after reload',g.evaluate('__g.les'),T())); print(nm,er,g.evaluate('document.documentElement.scrollWidth-innerWidth')); [print('  ',x) for x in o]; print('  coach:',msgs)
        H=max(i.shape[0] for i in I); cv2.imwrite(nm+'L.png',np.hstack([cv2.copyMakeBorder(i,0,0,0,10,cv2.BORDER_CONSTANT) for i in I]))
    b.close()
