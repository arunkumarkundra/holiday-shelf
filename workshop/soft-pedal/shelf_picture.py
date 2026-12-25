"""The shelf's picture: two lit rooms of the house. python3 shelf_picture.py, with the repo served on port 8150."""
import asyncio;from playwright.async_api import async_playwright;from PIL import Image
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport=dict(width=560,height=420),device_scale_factor=2); await g.goto('http://localhost:8150/soft-pedal/')
        await g.evaluate("(()=>{const h=document.getElementById('house');h.setAttribute('viewBox','180 87 213.3 160');h.style.cssText='position:fixed;inset:0;width:560px;height:420px;z-index:9;background:linear-gradient(#34424c,#5f727a)';for(const d of document.querySelectorAll('.dk'))d.style.display='none'})()"); await g.wait_for_timeout(300); await g.screenshot(path='/tmp/seat.png'); await b.close()
    Image.open('/tmp/seat.png').convert('RGB').resize((560,420),Image.LANCZOS).save('../../shelf/pedal.webp',quality=88)
asyncio.run(m())
