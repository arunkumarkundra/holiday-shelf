from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h in(('phone',390,844),('desk',1200,800)):
        g=b.new_page(viewport={'width':w,'height':h}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8130/index.html'); g.wait_for_timeout(700)
        s=g.locator('.po'); s.nth(1).locator('.ta button').nth(14).click(); a=s.nth(1).locator('.gl').inner_text().replace('\n',' = '); s.nth(4).locator('.tg').click(); g.wait_for_timeout(200)
        g.screenshot(path=f'{nm}.png',full_page=True); print(nm,g.evaluate('document.documentElement.scrollWidth-innerWidth'),er,a,'interlinear on',s.nth(4).locator('small').first.is_visible())
    b.close()
def tile(f,n,k,o):
    I=cv2.imread(f);h=I.shape[0];m=(h+n-1)//n;cv2.imwrite(o,cv2.resize(np.hstack([cv2.copyMakeBorder(I[i*m:(i+1)*m],0,m-len(I[i*m:(i+1)*m]),0,14,cv2.BORDER_CONSTANT) for i in range(n)]),None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
tile('phone.png',7,.72,'p.png'); tile('desk.png',4,.42,'d.png')
