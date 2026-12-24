# The picture on the shelf: four drawings on one wire, lit. Writes shelf/finger.webp (560x420). Serve the repo root on 8150 first.
import os,json,base64,io; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(here+'/../oh-my-hand/drawings.json'))
def mk(k): return {'w':' ','n':'','a':[362,400],'p':[round(v,1) for p in D[k] if p[1]>4 for v in (p[0]*.9+40,p[1]*.9+90)]}
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':560,'height':420}); g.goto('http://localhost:8150/dont-lift-a-finger/'); g.wait_for_timeout(300); g.evaluate('S=>__g.set(S)',[mk(k) for k in('ship','cat','camel','hand')])
    r=g.evaluate("""()=>{const X=1120,K=__g.compose(X,1140),c=document.createElement('canvas');c.width=1120;c.height=840;const x=c.getContext('2d');x.fillStyle='#14164a';x.fillRect(0,0,1120,840);x.translate(0,-18);x.save();__g.scene(x,K,{back:1,to:1,lit:1,night:1,still:1,t:0,title:0});x.restore();return[c.toDataURL('image/png'),K.Y]}""")
    im=Image.open(io.BytesIO(base64.b64decode(r[0].split(',')[1]))).convert('RGB'); print(im.size,r[1]); im.resize((560,420),Image.LANCZOS).save(here+'/../../shelf/finger.webp',quality=86,method=6); b.close()
