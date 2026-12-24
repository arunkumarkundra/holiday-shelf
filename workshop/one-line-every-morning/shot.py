import asyncio; from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in(('phone',390,844),('desk',1200,800)):
            pg=await (await b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce')).new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
            await pg.goto('http://localhost:8126/index.html'); await pg.wait_for_timeout(900); T=lambda s:pg.inner_text(s)
            await pg.screenshot(path=f'{nm}.png',full_page=True); out=[]
            for _ in range(3): await pg.click('#sn')
            out.append((await T('#st'),await pg.is_disabled('#sn'))); 
            for _ in range(3): await pg.click('#t1')
            await pg.click('#t100'); out.append((await T('#tl'),await T('#tc')))
            seen=set()
            for _ in range(24):
                if await pg.is_disabled('#g1'): break
                await pg.click('#g1'); seen.add((await T('#gl')).split(', ')[2])
            out.append((await T('#gl'),seen)); await pg.click('#g0'); out.append(await T('#gl'))
            print(nm,'overflow',await pg.evaluate('document.documentElement.scrollWidth-innerWidth'),er,out,'words',len((await T('body')).split()))
        pg=await (await b.new_context(viewport={'width':1200,'height':800})).new_page(); await pg.goto('http://localhost:8126/index.html'); await pg.wait_for_timeout(9000); await pg.screenshot(path='anim.png'); await b.close()
asyncio.run(main())
