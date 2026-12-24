# Lives through a few days of Once Round and takes pictures. python3 play.py [phone|small|wide|land]
import os,sys,math; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
W={'phone':(390,740,2),'small':(320,560,2),'wide':(1280,800,1),'land':(740,360,2)}; which=sys.argv[1] if len(sys.argv)>1 else 'phone'; w,h,d=W[which]; n=[0]
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,has_touch=which!='wide',is_mobile=which!='wide',timezone_id='Asia/Kolkata'); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else 0)
    def shot(t): n[0]+=1; g.screenshot(path=f'/tmp/or_{which}_{n[0]:02d}_{t}.png')
    def loop(back=False,wob=.02):
        q=g.evaluate('__o.place'); x0,y0,s=q; D=-1 if back else 1
        P=[(x0+s*(math.cos(math.pi/2-D*a)*(.385+wob*math.sin(a*2.3+n[0]))),y0+s*(math.sin(math.pi/2-D*a)*(.39+wob*math.cos(a*1.7+n[0])))) for a in [i/34*6.6-.15 for i in range(35)]]
        g.mouse.move(*P[0]); g.mouse.down(); [g.mouse.move(*q) for q in P[1:20]]; g.wait_for_timeout(60); shot('drawing'); [g.mouse.move(*q) for q in P[20:]]; g.mouse.up()
    U='http://localhost:8150/once-round/'
    g.goto(U); g.wait_for_timeout(1300); shot('cover'); loop(True); g.wait_for_timeout(1500); shot('wait')
    g.evaluate('__o.set(1)'); g.wait_for_timeout(700); shot('day1'); loop(); g.wait_for_timeout(700); shot('out'); g.wait_for_timeout(1500); shot('read1')
    g.evaluate("""()=>{const s=__o.G.s;for(let k=2;k<=43;k++){if(k%11===4||k===17)continue;const d=(Math.floor((k-1)/5)&1)?-1:1,P=[];for(let i=0;i<=26;i++){const a=Math.PI/2-d*(i/26*6.5-.1);P.push(Math.round(100*Math.cos(a)*(.385+.03*Math.sin(a*2+k*1.7))),Math.round(100*Math.sin(a)*(.39+.03*Math.cos(a*1.3+k))))}s[k]=P}__o.cache.clear();__o.set(44)}"""); g.wait_for_timeout(900); shot('day44'); loop(); g.wait_for_timeout(2600); shot('read44'); g.evaluate('__o.read(15)'); g.wait_for_timeout(200)
    g.evaluate('__o.set(45)'); g.wait_for_timeout(600); g.get_by_role('button',name='Do it for me').click(); g.wait_for_timeout(3400); shot('letter45'); g.get_by_role('button',name='The letter so far').click(); g.wait_for_timeout(200); shot('sofar'); g.get_by_role('button',name='Close').click()
    g.evaluate('__o.year()'); g.wait_for_timeout(1700); shot('year'); g.get_by_role('button',name='Back').click(); g.wait_for_timeout(1300); g.click('#m'); g.wait_for_timeout(200); shot('menu'); print('errors',er); b.close()
