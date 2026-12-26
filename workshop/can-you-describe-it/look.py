"""python3 look.py <out.png> [w h]: every page of the book on one sheet. Repo served on 8150."""
import sys;from playwright.sync_api import sync_playwright;from PIL import Image
w,h=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (390,844)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=w,height=h));g.on('pageerror',lambda e:print('ERR',(e.stack or str(e))[:400]));g.goto('http://localhost:8150/can-you-describe-it/');g.wait_for_timeout(600);I=[]
    for k in range(23):
        g.evaluate(f'__k.show({k})');g.wait_for_timeout(950);g.screenshot(path='/tmp/pg.png');I.append(Image.open('/tmp/pg.png').convert('RGB'));o=g.evaluate("(()=>{const t=document.querySelector('#txt');return t.scrollHeight-t.clientHeight})()");o>2 and print('text runs over on',k,o)
    c=6 if w<h else 4;a=0
    for s in range(0,23,2*c):
        J=I[s:s+2*c];S=Image.new('RGB',((w+6)*c,(h+6)*2))
        for i,j in enumerate(J): S.paste(j,((i%c)*(w+6),i//c*(h+6)))
        S.save(sys.argv[1].replace('.png',f'{a}.png'));a+=1
