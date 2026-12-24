# Plays a day with the sound on, and looks at Toby's elephant.
from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required']); cx=b.new_context(viewport={'width':390,'height':760},device_scale_factor=2,has_touch=True,is_mobile=True); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); I=[]
    def sh(): g.screenshot(path='/tmp/t.png'); I.append(cv2.imread('/tmp/t.png'))
    g.goto('http://localhost:8150/banyan-halt/'); g.wait_for_timeout(600); g.click('#sn'); g.wait_for_timeout(300); sh(); print('sound on',g.evaluate('Hum.on'))
    g.locator('#ws button').first.click(); g.locator('#fs button').nth(15).click(); g.wait_for_timeout(500); g.click('#gw'); m=''; n=0
    while m!='board' and n<30:
        g.wait_for_timeout(2600); m=g.evaluate('__t.mode'); n+=1
        if m in('beat','sum'): g.click('#nx')
    sh(); g.click('#nx'); g.wait_for_timeout(300)
    g.evaluate("(()=>{const s=__t.s;s.tr={toby:s.day,raju:s.day};s.wishes=['toby','raju'];while(s.t<840)Town.step(s);__t.cam=Town.B.tea.door})()"); g.wait_for_timeout(500); sh()
    g.evaluate("(()=>{__t.cam=120+((__t.s.t-375)/900)*3100})()"); g.wait_for_timeout(400); sh(); g.click('#sn'); print('off',g.evaluate('Hum.on'),er)
    cv2.imwrite('/tmp/u.png',cv2.resize(np.hstack(I),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA)); b.close()
