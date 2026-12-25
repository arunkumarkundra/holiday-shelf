"""Pictures: python3 look.py <folder>, with the repo served on port 8150."""
import asyncio,sys;from playwright.async_api import async_playwright
O=sys.argv[1]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); E=set()
        for n,w,h,s in (('p',390,844,1.5),('w',1200,760,1)):
            g=await b.new_page(viewport=dict(width=w,height=h),device_scale_factor=s); g.on('pageerror',lambda e:E.add(str(e))); await g.goto('http://localhost:8150/seven-neighbours/'); await g.wait_for_timeout(2600); await g.screenshot(path=f'{O}/{n}1.png')
            q=await g.evaluate("(()=>{const f=__f,w=f.w,s=innerWidth;return 1})()"); await g.mouse.move(w*.5,h*.38); await g.mouse.down()
            for i in range(34): await g.mouse.move(w*(.35+.3*(i%7)/6),h*(.33+.12*(i%3)/2)); await g.wait_for_timeout(110)
            await g.screenshot(path=f'{O}/{n}2.png'); print(n,await g.evaluate("[__f.stage,__f.fear,__f.N,__f.w.measure()]")); await g.mouse.up(); await g.wait_for_timeout(9000); await g.screenshot(path=f'{O}/{n}3.png')
            await g.evaluate("document.querySelector('#near').hidden=false;document.querySelector('#near').click()"); await g.wait_for_timeout(3500); await g.screenshot(path=f'{O}/{n}4.png'); await g.locator('#near').click(); await g.wait_for_timeout(2500); await g.screenshot(path=f'{O}/{n}5.png')
            await g.locator('#bed').click(); await g.wait_for_timeout(11000); await g.screenshot(path=f'{O}/{n}6.png'); await g.wait_for_selector('#end:not([hidden])',timeout=90000); await g.screenshot(path=f'{O}/{n}7.png'); print(n,await g.evaluate("[__f.w.t,__f.w.down]")); await g.close()
        print('errors',E); await b.close()
asyncio.run(m())
