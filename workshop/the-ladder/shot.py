from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch(); I=[]
    for w,h in((390,780),(1200,780)):
        g=b.new_page(viewport={'width':w,'height':h}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8133/index.html'); g.wait_for_timeout(500); T=g.evaluate('document.documentElement.scrollHeight')
        ys=[0,T*.35,g.evaluate("document.getElementById('hang').offsetTop")-420,g.evaluate("document.getElementById('lit').offsetTop")-300,T] if w<900 else [T*.5,g.evaluate("document.getElementById('lit').offsetTop")-300]
        for y in ys: g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(1700); g.screenshot(path='t.png'); I.append(cv2.imread('t.png'))
        print(w,er,g.evaluate('document.documentElement.scrollWidth-innerWidth'),T)
    b.close(); cv2.imwrite('p.png',np.hstack(I[:5])); cv2.imwrite('d.png',np.hstack(I[5:]))
