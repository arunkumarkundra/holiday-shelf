"""python3 test.py, repo served on 8150: turning pages, the tiffin box, finding the umbrella, pushing it open, and whether the words fit."""
from playwright.sync_api import sync_playwright
good=bad=0
def ok(c,t):
    global good,bad
    if c: good+=1
    else: bad+=1;print('BAD',t)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((390,844),(320,568),(390,664),(844,390),(1200,760),(820,1180)):
        g=b.new_page(viewport=dict(width=w,height=h));E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto('http://localhost:8150/can-you-describe-it/');g.wait_for_timeout(500);N=lambda:g.evaluate('__k.n');m=g.mouse
        ok(N()==0,'cover');low=99
        for k in range(1,23):
            if k%3==0: g.keyboard.press('ArrowRight')
            elif k%3==1: g.click('#on')
            else: m.move(w*.8,h*.3);m.down();m.move(w*.3,h*.3,steps=4);m.up()
            g.wait_for_timeout(80);ok(N()==k,('page',k,N()));ok(g.evaluate("(()=>{const t=document.querySelector('#txt');return t.scrollHeight<=t.clientHeight+1})()"),('words fit',k,w,h));low=min(low,g.evaluate("parseFloat(getComputedStyle(document.querySelector('#txt')).fontSize)"))
        ok(low>=15,('letters',low));g.click('#back');ok(N()==21,'back');g.evaluate('__k.show(5)');g.wait_for_timeout(700);g.click('#tif');ok(N()==5,'ting stays on the page')
        g.evaluate('__k.show(16)');g.wait_for_timeout(700);L=g.locator('.u');ok(L.count()==23,'twenty-three');
        r=L.nth(3).bounding_box();m.click(r['x']+r['width']/2,r['y']+r['height']/2);g.wait_for_timeout(100);ok('Not that one' in g.inner_text('#txt') or 'That one' in g.inner_text('#txt'),'a wrong one');ok(N()==16,'stays')
        r=g.locator('[data-u=H]').bounding_box();ok(r['width']>=38 or w<390 or h<500,('touch',r['width']));m.click(r['x']+r['width']/2,r['y']+r['height']/2);g.wait_for_timeout(150);ok('the one' in g.inner_text('#txt'),'found');g.wait_for_timeout(1900);ok(N()==17,'goes on')
        g.evaluate('__k.show(19)');g.wait_for_timeout(700)
        for _ in range(3): g.locator('#stuck').click(force=True);g.wait_for_timeout(120)
        g.wait_for_timeout(700);ok(N()==20,'whoomp');ok(not E,E);print(w,h,good,bad,'smallest letters',low);g.close()
