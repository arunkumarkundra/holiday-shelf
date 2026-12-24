# Sails the voyage in a browser and takes pictures. python3 play.py [phone|small|wide|land] [stops]
import os,sys; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
W={'phone':(390,740,2),'small':(320,560,2),'wide':(1280,800,1),'land':(740,360,2)}
which=sys.argv[1] if len(sys.argv)>1 else 'phone'; stops=int(sys.argv[2]) if len(sys.argv)>2 else 2; w,h,d=W[which]; n=[0]
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=which!='wide',is_mobile=which!='wide'); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else 0)
    def shot(t): n[0]+=1; g.screenshot(path=f'/tmp/ed_{which}_{n[0]:02d}_{t}.png'); print(n[0],t,g.evaluate('__s.st'))
    def wait(s,t=20): g.wait_for_function(f"__s.st==='{s}'",timeout=t*1000)
    btn=lambda t:g.get_by_role('button',name=t).first.click()
    g.goto('http://localhost:8150/existence-doubtful/'); g.wait_for_timeout(1500); shot('title'); btn('Go and look'); g.wait_for_timeout(700); shot('melt'); g.wait_for_timeout(1900); shot('choose')
    # touch the island itself
    q=g.evaluate("(()=>{const i=__s.by.sandy,p=Chart.px(i.x,i.y),r=document.getElementById('c').getBoundingClientRect();return[p[0]+r.left,p[1]+r.top]})()")
    (g.touchscreen.tap if which!='wide' else g.mouse.click)(*q)
    for k in range(stops):
        wait('sail'); g.wait_for_timeout(2300); shot('sail'); g.wait_for_function("__s.st==='look'||__s.st==='cross'",timeout=30000); g.wait_for_timeout(150); shot('there'); 
        if g.evaluate("__s.st")!='cross': g.wait_for_timeout(1700); shot('going'); wait('cross')
        g.wait_for_timeout(900); shot('cross')
        if k==0:
            q=g.evaluate("(()=>{const i=__s.by.sandy,p=Chart.px(i.x,i.y),r=document.getElementById('c').getBoundingClientRect();return[p[0]+r.left,p[1]+r.top]})()"); L=q[0]-85; y=q[1]+34
            g.mouse.move(L,y); g.mouse.down(); [g.mouse.move(L+i*9,y+((i%4)-1.5)*1.4) for i in range(20)]; shot('stroke'); g.mouse.up()
        else: btn('Cross it out')
        g.wait_for_function("['story','reveal'].includes(__s.st)",timeout=9000)
        if g.evaluate('__s.st')=='reveal': g.wait_for_timeout(3600); shot('reveal'); wait('story')
        g.wait_for_timeout(1100); shot('story')
        if g.evaluate("__s.here.id==='bouvet'"): btn('Put it back'); g.wait_for_timeout(900); shot('stet')
        if g.evaluate("__s.here.id==='null'"): btn('One more thing'); g.wait_for_timeout(1200); shot('end'); break
        if k<stops-1: g.locator('#p .acts button').first.click()
    print('errors',er); b.close()
