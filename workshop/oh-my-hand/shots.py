# phone and desktop pictures of every band, reached by really scrolling
import os,sys,json; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
which=sys.argv[1] if len(sys.argv)>1 else 'phone'; W,H,dpr=(390,800,2) if which=='phone' else (1360,860,1)
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=dpr,has_touch=which=='phone',is_mobile=which=='phone'); g=c.new_page(); er=[]
    g.on('pageerror',lambda e:er.append(str(e)[:300])); g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else None); g.on('requestfailed',lambda r:er.append('failed '+r.url))
    g.goto('http://localhost:8150/oh-my-hand/'); g.wait_for_timeout(1200); g.screenshot(path=f'/tmp/{which}_00.png')
    h=g.evaluate('document.documentElement.scrollHeight'); n=0; y=0
    while y<h-H:
        for _ in range(4): y=min(h-H,y+H*.2); g.evaluate(f'window.scrollTo(0,{y})'); g.wait_for_timeout(90)
        n+=1
    g.wait_for_timeout(1500); print('height',h,'screens',round(h/H,1),'S',g.evaluate('[__hand.S,__hand.total]'),'sideways',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    g.screenshot(path=f'/tmp/{which}_full.png',full_page=True); print(er[:6]); b.close()
