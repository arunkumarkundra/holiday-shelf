# Takes some of the shelf's pictures again (560 x 420). Site served on port 8150. python3 shelf_pictures.py watches sky numbers cross
import sys,os,cv2; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
U='http://localhost:8150/'; T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','shelf','')
def save(n,I):
    h,w=I.shape[:2]; r=4/3
    if w/h>r: k=int(h*r); I=I[:,(w-k)//2:(w-k)//2+k]
    else: k=int(w/r); I=I[(h-k)//2:(h-k)//2+k]
    cv2.imwrite(T+n+'.webp',cv2.resize(I,(560,420),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,82]); print(n)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required'])
    def shot(n,u,w,h,f=None,clip=None,**k):
        if n not in sys.argv[1:]: return
        g=b.new_page(viewport={'width':w,'height':h},**k); g.goto(U+u); g.evaluate('document.fonts.ready'); g.wait_for_timeout(1200)
        if f: f(g)
        g.screenshot(path='/tmp/t.png',**({'clip':clip} if clip else {})); save(n,cv2.imread('/tmp/t.png')); g.close()
    shot('watches','eight-watches/',800,600,lambda g:(g.evaluate("__w.set('yaman')"),g.click('#go'),g.wait_for_timeout(13500),g.add_style_tag(content='#ctl{visibility:hidden}'),g.wait_for_timeout(300)))
    hide=lambda g:(g.add_style_tag(content='body *{visibility:hidden}canvas{visibility:visible}'),g.wait_for_timeout(300))
    def sky(g): hide(g); r=g.evaluate("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return[r.left,r.top,r.width,r.height]})()"); g._r=r
    if 'sky' in sys.argv[1:]:
        g=b.new_page(viewport={'width':1100,'height':900},device_scale_factor=1.5); g.goto(U+'sky-tonight/'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(1300); sky(g); x,y,w,h=g._r; k=h*1.0; g.screenshot(path='/tmp/t.png',clip={'x':max(0,x+w/2-k*2/3),'y':y,'width':k*4/3,'height':k}); save('sky',cv2.imread('/tmp/t.png')); g.close()
    shot('numbers','four-twenties/',440,900,lambda g:(g.evaluate("scrollTo(0,document.querySelector('.pin,#pin,[class*=pin]')?.offsetTop||205)"),g.wait_for_timeout(500)),{'x':0,'y':0,'width':440,'height':330},device_scale_factor=2)
    shot('cross','two-dozen-clues/',560,560,lambda g:(g.add_style_tag(content='header{display:none!important}main{padding:0 8px!important}'),g.wait_for_timeout(200)),{'x':0,'y':40,'width':560,'height':420})
    b.close()
