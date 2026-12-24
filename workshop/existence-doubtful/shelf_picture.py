# The picture on the shelf: an island that isn't there, from the deck. Writes shelf/doubt.webp (560x420). Serve the repo root on 8150 first.
import os; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':560,'height':1118},device_scale_factor=2); g.goto('http://localhost:8150/existence-doubtful/'); g.wait_for_timeout(1200); g.evaluate("__s.begin()"); g.wait_for_timeout(2300); g.evaluate("__s.G.done.sandy={pen:[[-3,0],[3,0]]};__s.goTo('morrell')"); g.wait_for_function("__s.st==='look'",timeout=30000); g.add_style_tag(content='.chip,#tag,#sheet,#p{visibility:hidden!important}'); g.wait_for_timeout(120); g.screenshot(path='/tmp/sp.png',clip={'x':0,'y':0,'width':560,'height':420}); b.close()
Image.open('/tmp/sp.png').convert('RGB').resize((560,420),Image.LANCZOS).save(here+'/../../shelf/doubt.webp',quality=82,method=6)
