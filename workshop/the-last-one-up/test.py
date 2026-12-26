"""python3 test.py, repo served on 8150: the page plays, everybody goes to bed in order, the slider works, nothing is cut off."""
from playwright.sync_api import sync_playwright
good=bad=0
def ok(c,t):
    global good,bad
    if c: good+=1
    else: bad+=1;print('BAD',t)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    for w,h in((390,844),(320,568),(844,390),(1200,760)):
        g=b.new_page(viewport=dict(width=w,height=h));E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto('http://localhost:8150/the-last-one-up/');g.wait_for_timeout(600);J=g.evaluate
        ok(abs(J("document.querySelector('#a').duration")-J('__u.T.end'))<.3,'length');g.click('#go');g.wait_for_timeout(1500);ok(J("!document.querySelector('#a').paused&&document.querySelector('#a').currentTime>.6"),'plays');ok('late' in g.inner_text('#cap'),'first words')
        O=['flute','horn','clarinet','violin','viola','cello','harp']
        for i,k in enumerate(O):
            t=J(f"__u.M['{'lamp' if k=='harp' else 'dark '+k}']");J(f"__u.seek({t+1.2})");g.wait_for_timeout(700)
            n=J("[...document.querySelectorAll('.room')].filter(r=>r.querySelector('.night').style.opacity>0).map(r=>r.dataset.k)");ok(sorted(n)==sorted(O[:i+1]),(k,n))
            if k!='harp': ok(k in g.inner_text('#cap').lower(),('words',k,g.inner_text('#cap')));r=J("(()=>{const a=document.querySelector('#sub').getBoundingClientRect(),b=document.querySelector('#go').getBoundingClientRect();return a.bottom<=b.top+1})()");ok(r,'words clear of the button')
        J("__u.seek(__u.T.end-1)");g.wait_for_timeout(2200);ok(g.inner_text('#go')=='Again','ends');ok('Good night' in g.inner_text('#cap'),'good night');g.click('#go');g.wait_for_timeout(900);ok(J("document.querySelector('#a').currentTime")<3,'again from the start');ok(J("document.querySelectorAll('.night')[6].style.opacity")=='0','lamps on again')
        J("(()=>{const e=document.querySelector('#pos');e.value=500;e.dispatchEvent(new Event('input'))})()");ok(abs(J("document.querySelector('#a').currentTime")-J('__u.T.end/2'))<2,'slider');ok(J('document.documentElement.scrollWidth<=innerWidth'),'width');ok(not E,E);g.close();print(w,h,good,bad)
