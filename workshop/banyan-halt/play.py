from playwright.sync_api import sync_playwright
import cv2,numpy as np,sys
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h,days in(('phone',390,780,2),('desk',1200,860,1)):
        cx=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if nm=='phone' else 1,has_touch=nm=='phone',is_mobile=nm=='phone'); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8140/banyan-halt/index.html'); g.wait_for_timeout(1200); I=[]
        def sh(): g.screenshot(path='/tmp/t.png'); I.append(cv2.resize(cv2.imread('/tmp/t.png'),(w,h),interpolation=cv2.INTER_AREA))
        sh(); n=0
        for d in range(days):
            g.locator('#ws button').nth(0 if d==0 else 2).click(); g.wait_for_timeout(200); g.locator('#fs button').nth(12 if d==0 else 5).click(); g.wait_for_timeout(900); 
            if d==0: sh()
            g.click('#gw')
            for i in range(40):
                g.wait_for_timeout(2300); m=g.evaluate('__t.mode'); 
                if m in('beat','sum','board'): print(nm,g.inner_text('#ck'),m,'|',g.inner_text('#v').split('\n')[0][:110],'|',g.inner_text('#b1')[:90] if g.is_visible('#b1') else '')
                if d==0 or m in('sum','board'): sh()
                if m=='board': break
                if m=='lapse': continue
                g.click('#nx')
            g.click('#nx'); g.wait_for_timeout(300)
        print(nm,er,g.evaluate('document.documentElement.scrollWidth-innerWidth')); 
        rows=[np.hstack([cv2.copyMakeBorder(i,0,8,0,8,cv2.BORDER_CONSTANT) for i in (I[k:k+6]+[np.zeros_like(I[0])]*6)[:6]]) for k in range(0,len(I),6)]; cv2.imwrite(f'/tmp/{nm}T.png',np.vstack(rows))
    b.close()
