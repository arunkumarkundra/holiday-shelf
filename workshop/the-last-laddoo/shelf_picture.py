"""python3 shelf_picture.py, with the repo served on port 8150."""
import asyncio;from playwright.async_api import async_playwright;from PIL import Image
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport=dict(width=390,height=844),device_scale_factor=3); await g.goto('http://localhost:8150/the-last-laddoo/'); await g.evaluate("__l.open(14)"); await g.evaluate("(()=>{const S=__l.C[3];[0,1,2,5].forEach(i=>__l.place(i,S[i]))})()"); await g.wait_for_timeout(900); r=await g.locator('#house').bounding_box(); await g.screenshot(path='/tmp/lh.png',clip=dict(x=r['x'],y=r['y'],width=r['width'],height=r['width']*.75)); await b.close()
    Image.open('/tmp/lh.png').convert('RGB').resize((560,420),Image.LANCZOS).save('../../shelf/laddoo.webp',quality=88)
asyncio.run(m())
