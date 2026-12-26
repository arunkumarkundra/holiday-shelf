"""python3 shelf_picture.py, with the repo served on port 8150."""
import asyncio,os;from playwright.async_api import async_playwright;from PIL import Image
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport=dict(width=390,height=844),device_scale_factor=3); await g.goto('http://localhost:8150/three-warnings/'); await g.wait_for_timeout(400); await g.evaluate("(()=>{const s=document.querySelector('#shore');scrollTo(0,.56*(s.offsetHeight-innerHeight))})()"); await g.wait_for_timeout(500); await g.screenshot(path='/tmp/tw.png',clip=dict(x=0,y=255,width=390,height=292.5)); await b.close()
    Image.open('/tmp/tw.png').convert('RGB').resize((560,420),Image.LANCZOS).save(os.path.dirname(os.path.abspath(__file__))+'/../../shelf/warnings.webp',quality=88)
asyncio.run(m())
