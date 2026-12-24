# the picture for link previews: 1200 x 630
import os; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1200,'height':630}); g.goto('http://localhost:8150/oh-my-hand/'); g.wait_for_timeout(600)
    g.add_style_tag(content=".hero{--hw:560px!important;min-height:0!important;height:720px!important}.hero .stencil{left:74%!important;top:-66px!important}.hero .in{padding:178px 0 0 74px!important;max-width:none!important;margin:0!important}.hero .lab,.hero .say,.back,#ago,#tip,.pen{display:none!important}h1{font-size:112px!important}.sub{font-size:33px!important;max-width:15em}.dark{background:radial-gradient(ellipse 640px 540px at 74% 300px,rgba(255,176,92,.13) 0,rgba(120,60,26,.10) 34%,rgba(48,24,12,.42) 60%,rgba(22,12,8,.86) 84%,#140c08 100%)!important}")
    g.wait_for_timeout(300); g.screenshot(path='/tmp/card.png'); 
    i=b.new_page(viewport={'width':256,'height':256}); i.set_content('<body style="margin:0"><img width=256 height=256 src="'+g.evaluate("document.querySelector('link[rel=icon]').href")+'">'); i.wait_for_timeout(200); i.screenshot(path='/tmp/icon.png'); b.close()
Image.open('/tmp/card.png').convert('RGB').save('../../oh-my-hand/card.jpg',quality=84,optimize=True); print(os.path.getsize('../../oh-my-hand/card.jpg')//1024,'KB')
