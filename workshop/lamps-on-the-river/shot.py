from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
    for nm,w,h in(('phone',390,780),('desk',1280,760)):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2 if nm=='phone' else 1); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.on('console',lambda m:er.append(m.text) if m.type in('error','warning') and 'ERR_' not in m.text and 'GPU stall' not in m.text else 0); g.goto('http://localhost:8131/index.html'); g.wait_for_timeout(1500); g.screenshot(path=f'{nm}0.png')
        for x,y in((.5,.80),(.25,.70),(.72,.9)): g.mouse.click(w*x,h*y); g.wait_for_timeout(300)
        g.wait_for_timeout(1200); g.screenshot(path=f'{nm}1.png'); n1=g.evaluate('__r.lamps.length')
        g.evaluate('__r.step(14)');
        for x,y in((.4,.86),(.62,.75),(.85,.66)): g.mouse.click(w*x,h*y); g.wait_for_timeout(200)
        g.evaluate('__r.step(9)'); g.wait_for_timeout(500); 
        P=g.evaluate("(()=>{const l=__r.lamps[3];return[l.x,l.z]})()"); g.wait_for_timeout(300); g.screenshot(path=f'{nm}2.png')
        # name a lamp by touching it
        q=g.evaluate("(()=>{const W=innerWidth,H=innerHeight,hy=Math.round(H*.43),F=Math.min(H*.92,W*1.7),l=__r.lamps[4];return[W/2+F*l.x/l.z,hy+F*1.55/l.z]})()"); g.mouse.click(*q); g.wait_for_timeout(300); v=g.is_visible('#ask'); 
        if v: g.fill('#who','Amma'); g.click('.y')
        g.wait_for_timeout(900); g.screenshot(path=f'{nm}3.png'); name=g.evaluate('__r.lamps.map(l=>l.name).join()')
        g.evaluate('__r.step(125)'); g.wait_for_timeout(600); s=g.evaluate('__r.stars.length'); ct=g.inner_text('#ct'); g.mouse.click(w*.45,h*.82); g.wait_for_timeout(900); g.screenshot(path=f'{nm}4.png'); g.reload(); g.wait_for_timeout(900); print(nm,'webgl',g.evaluate('__r.gl'),er,'set',n1,'| ask',v,name,'| stars',s,ct,'| after reload',g.evaluate('__r.stars.length'),g.evaluate('__r.stars.map(s=>s.name).filter(Boolean).join()'),'res',g.evaluate('__r.q'))
    b.close()
I=[cv2.imread(f'phone{i}.png') for i in range(5)];cv2.imwrite('p.png',np.hstack(I))
