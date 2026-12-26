"""python3 shelf_picture.py, with the repo served on port 8150."""
import os;from playwright.sync_api import sync_playwright;from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=560,height=700),device_scale_factor=2);g.goto('http://localhost:8150/open-me-slowly/');g.add_style_tag(content='#top,#say,#bar{display:none}');g.evaluate('__b.reseed(77);__b.look(-.6,.42)');g.wait_for_timeout(7000);g.screenshot(path='/tmp/oms.png',clip=dict(x=0,y=82,width=560,height=420));b.close()
Image.open('/tmp/oms.png').convert('RGB').resize((560,420),Image.LANCZOS).save(os.path.dirname(os.path.abspath(__file__))+'/../../shelf/box.webp',quality=88)
