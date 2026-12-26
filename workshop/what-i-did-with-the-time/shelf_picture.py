"""python3 shelf_picture.py, with the repo served on port 8150."""
import os;from playwright.sync_api import sync_playwright;from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=470,height=900),device_scale_factor=3);g.goto('http://localhost:8150/what-i-did-with-the-time/');g.wait_for_timeout(500);r=g.locator('#s').bounding_box();g.mouse.click(r['x']+r['width']*(40+13.75/24*342)/390,r['y']+r['height']*84/236);g.wait_for_timeout(100);g.add_style_tag(content='svg{outline:0!important}');y=g.locator('#s').bounding_box();o=g.evaluate('scrollY');h=y['width']*.75;g.screenshot(path='/tmp/ti.png',full_page=True,clip=dict(x=y['x']-4,y=y['y']+o-34,width=y['width']+8,height=(y['width']+8)*.75));b.close()
Image.open('/tmp/ti.png').convert('RGB').resize((560,420),Image.LANCZOS).save(os.path.dirname(os.path.abspath(__file__))+'/../../shelf/time.webp',quality=90)
