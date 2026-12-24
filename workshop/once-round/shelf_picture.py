# The picture on the shelf: some loops of late winter. Writes shelf/once.webp (560x420). Serve the repo root on 8150 first.
import os; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__))
L="""()=>{const s=__o.G.s;__o.G.met=true;for(let k=0;k<=49;k++){if(k===37)continue;const d=(Math.floor((k-1)/5)&1)?-1:1,P=[];for(let i=0;i<=42;i++){const a=Math.PI/2-d*(i/42*6.2832),z=1+.05*Math.sin(a*2+k*1.7)+.035*Math.cos(a*3+k*2.9);P.push(Math.round(100*Math.cos(a)*.385*z),Math.round(100*Math.sin(a)*.385*z))}s[k]=P}__o.cache.clear();__o.set(49)}"""
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':560,'height':900},device_scale_factor=2); g.goto('http://localhost:8150/once-round/'); g.wait_for_timeout(700); g.evaluate(L); g.wait_for_timeout(600); g.add_style_tag(content='#p,#m,#top,#hint{visibility:hidden!important}'); g.evaluate("document.getElementById('s').scrollTop=__o.rowAt(33)-86"); g.wait_for_timeout(300); g.screenshot(path='/tmp/sp.png',clip={'x':0,'y':0,'width':560,'height':420}); b.close()
Image.open('/tmp/sp.png').convert('RGB').resize((560,420),Image.LANCZOS).save(here+'/../../shelf/once.webp',quality=84,method=6)
