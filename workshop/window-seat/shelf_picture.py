# The picture on the shelf: a wedding, from the window. Writes shelf/seat.webp (560x420). Serve the repo root on 8150 first.
import os; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':560,'height':420},device_scale_factor=2); g.goto('http://localhost:8150/window-seat/'); g.wait_for_timeout(700); g.add_style_tag(content='#low{display:none!important}#win{left:16px!important;right:16px!important;top:16px!important;bottom:16px!important;max-width:none!important}'); g.evaluate("dispatchEvent(new Event('resize'));__w.set(256)"); g.wait_for_timeout(1300); g.evaluate("__w.M.running=false;__w.S.t=260.9;__w.S.now=6.3;__w.draw(0)"); g.wait_for_timeout(200); g.screenshot(path='/tmp/sp.png'); b.close()
Image.open('/tmp/sp.png').convert('RGB').resize((560,420),Image.LANCZOS).save(here+'/../../shelf/seat.webp',quality=84,method=6)
