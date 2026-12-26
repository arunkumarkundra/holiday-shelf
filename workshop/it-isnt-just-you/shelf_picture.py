"""python3 shelf_picture.py, with the repo served on port 8150."""
import os;from playwright.sync_api import sync_playwright;from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=520,height=900),device_scale_factor=2);g.goto('http://localhost:8150/it-isnt-just-you/');g.wait_for_timeout(500);g.click('#train .all');g.wait_for_timeout(1800);r=g.locator('#train svg').bounding_box();o=g.evaluate('scrollY');g.screenshot(path='/tmp/ij.png',full_page=True,clip=dict(x=0,y=r['y']+o-16,width=520,height=390));b.close()
Image.open('/tmp/ij.png').convert('RGB').resize((560,420),Image.LANCZOS).save(os.path.dirname(os.path.abspath(__file__))+'/../../shelf/justyou.webp',quality=88)
