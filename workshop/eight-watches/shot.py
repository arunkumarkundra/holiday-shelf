from playwright.sync_api import sync_playwright
import cv2,numpy as np
U='http://localhost:8129/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for nm,w,h in(('phone',390,780),('desk',1280,800)):
        cx=b.new_context(viewport={'width':w,'height':h},timezone_id='Asia/Kolkata'); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(U); g.wait_for_timeout(500); g.screenshot(path=f'{nm}_0.png')
        g.click('#go'); g.wait_for_timeout(14000); g.screenshot(path=f'{nm}_1.png')
        ids=['malkauns','lalit','bhairav','todi','sarang','bhimpalasi','yaman','bageshri']
        for i,k in enumerate(ids):
            if nm=='desk' and k not in('yaman','malkauns','todi'): continue
            g.locator('#day button').nth(i).click(); g.wait_for_timeout(9500 if k!='todi' else 12000); g.screenshot(path=f'{nm}_{k}.png')
        g.locator('#ph button').first.click(); g.wait_for_timeout(1500); on=g.locator('#ph .on').count(); g.screenshot(path=f'{nm}_full.png',full_page=True); g.wait_for_timeout(7000)
        a=g.evaluate('__w.on'); g.locator('#ph button').nth(1).scroll_into_view_if_needed(); g.evaluate("document.getElementById('go').click()"); g.wait_for_timeout(1400); g.locator('#ph button').nth(1).click(); g.wait_for_timeout(500); c=g.evaluate('__w.on'); g.wait_for_timeout(13000); d=g.evaluate('__w.on'); print(nm,g.evaluate('document.documentElement.scrollWidth-innerWidth'),er,'phrase lit',on,'still playing',a,'cold phrase starts/stops',c,not d)
    b.close()
f=['phone_0','phone_1','phone_malkauns','phone_lalit','phone_bhairav','phone_todi','phone_sarang','phone_bhimpalasi','phone_yaman','phone_bageshri'];I=[cv2.resize(cv2.imread(x+'.png'),None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA) for x in f]
cv2.imwrite('p.png',np.vstack([np.hstack(I[:5]),np.hstack(I[5:])]))
