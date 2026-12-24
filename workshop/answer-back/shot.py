from playwright.sync_api import sync_playwright
import cv2,numpy as np
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h in(('phone',390,780),('desk',1200,800)):
        g=b.new_page(viewport={'width':w,'height':h}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8132/index.html'); g.wait_for_timeout(700); g.screenshot(path=f'{nm}0.png'); out=[]
        for lev in(2,5):
            g.locator('#lv button').nth(lev-1 if lev<5 else 4).click(); n=0
            while not g.evaluate('__g.s.win') and n<40:
                g.wait_for_function('!__g.busy'); 
                if g.evaluate('__g.s.win'): break
                m=g.evaluate('Game.think(__g.s,1500).m'); g.locator('#bd button').nth(m).click(); n+=1; g.wait_for_timeout(60)
                if n==6: g.wait_for_function('!__g.busy'); g.wait_for_timeout(450); g.screenshot(path=f'{nm}{lev}m.png')
                if n==7: g.wait_for_function('!__g.busy'); before=g.evaluate('__g.s.ply'); g.click('#un'); out.append(('undo',before,g.evaluate('__g.s.ply'),g.evaluate('__g.s.t')))
            g.wait_for_timeout(600); out.append((g.inner_text('#say'),n)); g.screenshot(path=f'{nm}{lev}e.png')
        g.click('#nw'); g.wait_for_timeout(100); g.locator('#bd button').nth(0).click(); g.wait_for_function('!__g.busy'); g.wait_for_timeout(100); ill=[i for i in range(36) if not g.evaluate(f'Game.legal(__g.s).includes({i})||!!__g.s.b[{i}]')][0]; g.locator('#bd button').nth(ill).click(); out.append(g.inner_text('#say'))
        g.locator('#lv button').nth(0).click(); g.locator('#bd button').nth(14).click(); out.append(g.inner_text('#say')); g.screenshot(path=f'{nm}f.png',full_page=True); print(nm,'worker',g.evaluate('__g.w'),g.evaluate('document.documentElement.scrollWidth-innerWidth'),er,out)
    b.close()
F=cv2.imread('phonef.png');h=F.shape[0];m=(h+2)//3;I=[cv2.imread(f) for f in('phone0.png','phone2m.png','phone5e.png')]+[F[i*m:(i+1)*m] for i in range(3)];H=max(i.shape[0] for i in I);cv2.imwrite('p.png',np.hstack([cv2.copyMakeBorder(i,0,H-i.shape[0],0,12,cv2.BORDER_CONSTANT) for i in I]))
