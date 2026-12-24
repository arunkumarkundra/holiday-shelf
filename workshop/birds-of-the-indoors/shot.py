from playwright.sync_api import sync_playwright
import cv2,numpy as np
U='http://localhost:8128/index.html'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for nm,w,h in(('phone',390,844),('desk',1280,800)):
        g=b.new_page(viewport={'width':w,'height':h}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'fonts' not in m.text and 'ERR_' not in m.text else 0); g.goto(U); g.wait_for_timeout(300)
        g.evaluate('Object.values(__b.O).forEach(o=>__b.make(o))'); g.wait_for_timeout(200); g.screenshot(path=f'{nm}.png',full_page=True)
        res=[]
        for k,t in(('tube',3700),('modem',7000),('stair',700),('fan',900),('spoon',1500),('phone',500)):
            g.locator(f'#{k}').scroll_into_view_if_needed(); g.click(f'#{k} .rec'); g.wait_for_timeout(t); res.append((k,g.get_attribute(f'#{k}','class'))); g.locator(f'#{k}').screenshot(path=f'{nm}_{k}.png')
        g.wait_for_timeout(7000); res.append(('ended',g.locator('.pl.on').count()))
        for k in('cooker','modem'): g.click(f'#{k} .tick')
        res.append(g.inner_text('#n')); g.reload(); g.wait_for_timeout(300); res.append(g.inner_text('#n')); print(nm,g.evaluate('document.documentElement.scrollWidth-innerWidth'),er,res)
    b.close()
I=cv2.imread('phone.png');h=I.shape[0];n=7;m=(h+n-1)//n;cv2.imwrite('p.png',cv2.resize(np.hstack([cv2.copyMakeBorder(I[i*m:(i+1)*m],0,m-len(I[i*m:(i+1)*m]),0,12,cv2.BORDER_CONSTANT) for i in range(n)]),None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA))
J=[cv2.imread(f'phone_{k}.png') for k in('fan','spoon','phone')]+[cv2.resize(cv2.imread('desk.png')[:3300],None,fx=.36,fy=.36,interpolation=cv2.INTER_AREA)];h=max(i.shape[0] for i in J);cv2.imwrite('q.png',np.hstack([cv2.copyMakeBorder(i,0,h-i.shape[0],0,12,cv2.BORDER_CONSTANT) for i in J]))
