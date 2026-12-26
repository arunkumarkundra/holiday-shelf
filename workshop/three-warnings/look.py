"""Pictures: python3 look.py <folder>, with the repo served on port 8150."""
import asyncio,sys;from playwright.async_api import async_playwright
O=sys.argv[1]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); E=set()
        for n,w,h in (('p',390,844),('w',1200,760),('s',320,568)):
            g=await b.new_page(viewport=dict(width=w,height=h),device_scale_factor=1.3 if n!='w' else 1); g.on('pageerror',lambda e:E.add(str(e))); await g.goto('http://localhost:8150/three-warnings/'); await g.wait_for_timeout(500); k=0
            async def shot():
                nonlocal k; k+=1; await g.wait_for_timeout(350); await g.screenshot(path=f'{O}/{n}{k:02d}.png')
            for q in (0,.36,.62,.95): await g.evaluate(f"(()=>{{const s=document.querySelector('#shore');scrollTo(0,s.offsetTop+{q}*(s.offsetHeight-innerHeight))}})()"); await shot()
            await g.evaluate("document.querySelector('.text').scrollIntoView()"); await shot(); await g.evaluate("document.querySelector('#word').scrollIntoView()"); await shot()
            await g.evaluate("document.querySelector('#chain').scrollIntoView({block:'center'})"); await shot(); await g.locator('#pass').click(); await shot(); await g.locator('#pass').click(); await shot()
            for q in (.15,.5,.95): await g.evaluate(f"(()=>{{const s=document.querySelector('#hillwrap');scrollTo(0,s.getBoundingClientRect().top+scrollY+{q}*(s.offsetHeight-innerHeight))}})()"); await shot()
            await g.evaluate("document.querySelector('#lesson').scrollIntoView()"); await shot(); await g.evaluate("document.querySelector('#call').scrollIntoView()"); await shot(); await g.evaluate("document.querySelector('#line').scrollIntoView({block:'center'})"); await g.locator('#ring').click(); await g.wait_for_timeout(2500); await shot(); await g.wait_for_timeout(14500); await shot()
            await g.evaluate("document.querySelector('#end').scrollIntoView()"); await shot(); await g.evaluate("scrollBy(0,innerHeight*.9)"); await shot(); await g.evaluate("scrollTo(0,1e9)"); await shot(); print(n,k,await g.evaluate('__t.lights'),await g.evaluate('document.documentElement.scrollWidth<=innerWidth')); await g.close()
        print('errors',E); await b.close()
asyncio.run(m())
