"""python3 test.py [folder for pictures], repo served on 8150."""
import sys;from playwright.sync_api import sync_playwright
good=bad=0
def ok(c,t):
    global good,bad
    if c: good+=1
    else: bad+=1;print('BAD',t)
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((390,844),(320,568),(768,1024),(1280,800)):
        g=b.new_page(viewport=dict(width=w,height=h));E=[];g.on('pageerror',lambda e:E.append(str(e)));g.goto('http://localhost:8150/it-isnt-just-you/');g.wait_for_timeout(500);J=g.evaluate
        def tap(id,x,y):
            l=g.locator(id+' svg');l.scroll_into_view_if_needed();r=l.bounding_box();v=J(f"(()=>{{const v=document.querySelector('{id} svg').viewBox.baseVal;return [v.x,v.y,v.width,v.height]}})()");g.mouse.click(r['x']+(x-v[0])/v[2]*r['width'],r['y']+(y-v[1])/v[3]*r['height']);g.wait_for_timeout(60);return g.inner_text(id+' .quote')
        n=lambda id,c='.n':g.inner_text(f'{id} {c}')
        for i,k in enumerate((8,26,4,50,12)): tap('#train',9+i*76+30,130)
        ok(n('#train') in('20',) or float(n('#train'))>0,'train counts')
        ok('50' in tap('#train',9+3*76+30,130),'fullest coach');g.click('#train .all');g.wait_for_timeout(2500);ok(n('#train')=='34',('train',n('#train')))
        ok('a gap of 18' in tap('#bus',12+6.5/120*366,92),g.inner_text('#bus .quote'));g.click('#bus .all');g.wait_for_timeout(3500);ok(n('#bus') in('8.8','8.9'),('bus',n('#bus')))
        if len(sys.argv)>1: g.locator('#bus').screenshot(path=f'{sys.argv[1]}/bus{w}.png')
        J("(()=>{const e=document.querySelector('#bus input');e.value=0;e.dispatchEvent(new Event('input'))})()");ok(n('#bus')=='–','slider clears');g.click('#bus .all');g.wait_for_timeout(3500);ok(n('#bus')=='5',('clockwork',n('#bus')))
        ok('one friend' in tap('#friends',32+326*.398,30+1234*.405),'one friend');ok(n('#friends')=='1','left out');g.click('#friends .all');g.wait_for_timeout(3000);ok((n('#friends'),n('#friends','.m'))==('12','4'),'friends')
        for x in(70,195,320):
            t=0;tap('#queue',x,150)
            while 'quickest' not in g.inner_text('#queue .quote') and t<200: g.wait_for_timeout(100);t+=1
            g.wait_for_timeout(150)
        ok(int(n('#queue'))+int(n('#queue','.m'))==3,'three shops');g.click('#queue .all');g.wait_for_timeout(2600);ok(int(n('#queue'))+int(n('#queue','.m'))==100,'a hundred shops');ok(15<=int(n('#queue'))<=52,n('#queue'))
        ok(J('document.documentElement.scrollWidth<=innerWidth'),'width');ok(not E,E)
        if len(sys.argv)>1: g.screenshot(path=f'{sys.argv[1]}/all{w}.png',full_page=True)
        g.close();print(w,h,good,bad)
