import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); 
        for nm,w,h,sch in(('phone',390,844,'light'),('desk',1200,800,'dark')):
            c=await b.new_context(viewport={'width':w,'height':h},color_scheme=sch,reduced_motion='reduce',device_scale_factor=1.5 if w<500 else 1); pg=await c.new_page()
            errs=[]; pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
            await pg.goto('http://localhost:8123/index.html'); await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'shot_{nm}.png',full_page=nm=='phone')
            say=lambda: pg.inner_text('#say')
            a=await say(); await pg.click('#puz'); q=await say(); n=await pg.inner_text('#note'); await pg.click('#board',position={'x':60,'y':w*.1}); 
            r=[]
            for k in('half','quarter','mirror'):
                await pg.select_option('#sym',k); r.append((k,await say(),(await pg.inner_text('#note'))[:50]))
            for _ in range(5): await pg.click('[id="r+"]'); await pg.click('[id="c+"]')
            r.append(('12 mirror',await say(),(await pg.inner_text('#note'))[:60]))
            await pg.select_option('#kind','diamond'); r.append(('diamond',await say()))
            ov=await pg.evaluate('document.documentElement.scrollWidth-innerWidth'); print(nm,a,'|',q,'|',n,r,'overflow',ov,'errors',errs)
            if nm=='phone': await pg.screenshot(path='shot_diamond.png')
        await b.close()
asyncio.run(main())
