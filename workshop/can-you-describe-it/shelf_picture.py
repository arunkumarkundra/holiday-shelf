"""python3 shelf_picture.py, with the repo served on port 8150."""
import os;from playwright.sync_api import sync_playwright;from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=560,height=1400),device_scale_factor=2);g.goto('http://localhost:8150/can-you-describe-it/');g.wait_for_timeout(600);g.evaluate("(()=>{document.querySelector('#pic').style.height='718px'})()");g.wait_for_timeout(300);g.screenshot(path='/tmp/cy.png',clip=dict(x=0,y=70,width=560,height=420));b.close()
Image.open('/tmp/cy.png').convert('RGB').resize((560,420),Image.LANCZOS).save(os.path.dirname(os.path.abspath(__file__))+'/../../shelf/describe.webp',quality=88)
