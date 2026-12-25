"""Pictures of the page on a phone and a wide screen: python3 look.py <folder>, with the repo served on port 8150."""
import asyncio,sys;from playwright.async_api import async_playwright
O=sys.argv[1]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for n,w,h in (('phone',390,844),('wide',1200,860)):
            g=await b.new_page(viewport=dict(width=w,height=h),device_scale_factor=1.5 if n=='phone' else 1); g.on('pageerror',lambda e:print(n,'ERROR',e)); g.on('requestfailed',lambda r:print('failed',r.url))
            await g.goto('http://localhost:8150/soft-pedal/'); await g.wait_for_timeout(700); await g.screenshot(path=f'{O}/{n}-home.png',full_page=True)
            for k in 'first kettle cats rain dishes last'.split():
                await g.evaluate(f"__s.open('{k}',false)"); await g.wait_for_timeout(1300); await g.evaluate("__s.seek(12)"); await g.wait_for_timeout(1500); await g.evaluate("scrollTo(0,0)"); await g.wait_for_timeout(200); await g.screenshot(path=f'{O}/{n}-{k}.png'); print(n,k,await g.evaluate("JSON.stringify(__s.st)")); await g.evaluate("__s.pause()")
            await g.close()
        await b.close()
asyncio.run(m())
