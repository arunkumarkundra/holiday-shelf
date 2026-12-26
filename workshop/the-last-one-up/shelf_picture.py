"""python3 shelf_picture.py, with the repo served on port 8150."""
import os;from playwright.sync_api import sync_playwright;from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=700,height=1500),device_scale_factor=2);g.goto('http://localhost:8150/the-last-one-up/');g.wait_for_timeout(500);g.evaluate("document.querySelector('#house').style.maxWidth='700px'");g.evaluate("__u.draw(150,true)");g.wait_for_timeout(3200);r=g.locator('#house').bounding_box();g.screenshot(path='/tmp/lu.png',clip=dict(x=r['x'],y=r['y']+r['height']*.04,width=r['width'],height=r['width']*.75));b.close()
Image.open('/tmp/lu.png').convert('RGB').resize((560,420),Image.LANCZOS).save(os.path.dirname(os.path.abspath(__file__))+'/../../shelf/lastup.webp',quality=88)
