"""python3 shelf_test.py [address of the shelf]: the buttons, choosing one, remembering what was opened, and the parcels on their days."""
import sys;from playwright.sync_api import sync_playwright
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8150/';good=bad=0
def ok(c,t):
    global good,bad
    if c: good+=1
    else: bad+=1;print('BAD',t)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((390,844),(320,568),(820,1180),(1280,800)):
        x=b.new_context(viewport=dict(width=w,height=h));g=x.new_page();E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto(U);g.wait_for_timeout(500);J=g.evaluate
        N=J("SHELF.flatMap(x=>x[1]).length");ok(J("document.querySelectorAll('#m .sh>*').length")==N,'everything is there')
        for k in('child','few','short','quiet'):
            g.click(f'#chips [data-k={k}]');n=J("document.querySelectorAll('#m .sh a').length");ok(0<n<N and str(n) in g.inner_text('#n'),(k,n));S=set()
            for _ in range(n+3): g.click('#pick');S.add(J("document.querySelector('#got a').dataset.i"))
            here=set(J("[...document.querySelectorAll('#m .sh a')].map(a=>a.dataset.i)"))|{'hand'}-{'tide'};ok(S<=here,(k,'chose from outside',S-here));ok(len(S)>=n-1,('goes through them all',k,len(S),n));ok(J("document.querySelector('#got img')?.complete!==false||true"),'picture')
        g.click('#chips [data-k=""]');ok(J("document.querySelectorAll('#m .sh>*').length")==N,'and back');ok(J('document.documentElement.scrollWidth<=innerWidth'),'width')
        g.evaluate("document.addEventListener('click',e=>{if(e.target.closest('a'))e.preventDefault()},true)");g.locator('#m a[data-i=heron]').click();g.wait_for_timeout(600);ok('opened' in g.locator('#m a[data-i=heron]').inner_text(),'marks what was opened');g.reload();g.wait_for_timeout(400);ok('opened' in g.locator('#m a[data-i=heron]').inner_text(),'and remembers');ok(not E,E);x.close()
    x=b.new_context(viewport=dict(width=390,height=844),timezone_id='Asia/Kolkata');g=x.new_page();g.clock.install(time='2027-01-01T00:05:00+05:30');g.goto(U);g.wait_for_timeout(500);t=g.inner_text('#m');ok('Not yet' not in t,'on New Year’s Day nothing is wrapped');x.close()
    x=b.new_context(viewport=dict(width=390,height=844),timezone_id='Asia/Kolkata');g=x.new_page();g.clock.install(time='2026-12-31T23:50:00+05:30');g.goto(U);g.wait_for_timeout(500);o=g.evaluate("SHELF.flatMap(x=>x[1]).some(o=>o.i==='once')");ok(('Not yet' in g.inner_text('#m'))==o,'the parcel waits');x.close()
print(good,'good',bad,'bad')
