"""Pictures: python3 look.py <folder>, with the repo served on port 8150."""
import asyncio,sys;from playwright.async_api import async_playwright
O=sys.argv[1]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); E=set()
        for n,w,h,s in (('p',390,844,1.4),('s',320,568,1.4),('w',1100,760,1)):
            g=await b.new_page(viewport=dict(width=w,height=h),device_scale_factor=s); g.on('pageerror',lambda e:E.add(str(e))); await g.goto('http://localhost:8150/the-last-laddoo/'); await g.wait_for_timeout(500); await g.screenshot(path=f'{O}/{n}home.png')
            await g.evaluate('__l.open(0)'); await g.wait_for_timeout(300); await g.screenshot(path=f'{O}/{n}a.png')
            await g.evaluate("localStorage.setItem('laddoo',JSON.stringify({d:{0:1,1:1,2:1},s:1}))"); await g.reload(); await g.evaluate('__l.open(14)'); await g.evaluate("(()=>{const S=__l.R.count(__l.C[4],__l.C[0]*__l.C[1],__l.C[1],1,1)[0];[0,1,2].forEach(i=>__l.place(i,S[i]))})()"); await g.wait_for_timeout(700); await g.screenshot(path=f'{O}/{n}b.png')
            await g.evaluate('__l.open(39)'); await g.evaluate("(()=>{const S=__l.R.count(__l.C[4],__l.C[0]*__l.C[1],__l.C[1],1,1)[0];S.forEach((r,i)=>__l.place(i,r))})()"); await g.wait_for_timeout(1300); await g.screenshot(path=f'{O}/{n}c.png'); await g.wait_for_timeout(1500); await g.screenshot(path=f'{O}/{n}d.png'); await g.close()
        print('errors',E); await b.close()
asyncio.run(m())
