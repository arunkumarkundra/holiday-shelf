import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h,sch in(('phone',375,812,'light'),('desk',1200,800,'light')):
            c=await b.new_context(viewport={'width':w,'height':h},color_scheme=sch,reduced_motion='reduce'); pg=await c.new_page(); errs=[]
            pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('http://localhost:8123/index.html'); await pg.wait_for_timeout(1200)
            T=lambda s:pg.inner_text(s); out=[]
            await pg.screenshot(path=f'v2_{nm}.png',full_page=True)
            for k in('diamond','cross','steps','ring'):
                await pg.select_option('#kind',k)
                for y in('','tree','quarter','mirror','half'):
                    await pg.select_option('#sym',y); t=await T('#say'); n=(await T('#note'))[:40]
                    if t!='One line' or 'not' in n or 'No ' in n: out.append((k,y,t,n))
                await pg.wait_for_timeout(200); out.append((k,(await T('#exact'))[:22]))
            if nm=='phone': await pg.screenshot(path='v2_ring.png')
            await pg.select_option('#sym',''); await pg.select_option('#kind','own'); out.append(('editing',await T('#say'),(await T('#note'))[:30])); (await pg.screenshot(path='v2_edit.png')) if nm=='phone' else None; await pg.click('#edit'); await pg.wait_for_timeout(300); out.append(('own',await T('#say'),await T('#exl'),await T('#exact')))
            if nm=='phone': await pg.screenshot(path='v2_own.png')
            code=await pg.input_value('#code'); await pg.select_option('#kind','rect'); await pg.evaluate("document.querySelector('details').open=true"); await pg.fill('#code',code); await pg.click('#open'); out.append(('code',code,await T('#say'),(await pg.input_value('#code'))==code,await T('#cmsg')))
            await pg.fill('#code','hello'); await pg.click('#open'); out.append((await T('#cmsg'))[:50])
            for m in('easy','white','four','day'):
                await pg.select_option('#pmode',m); out.append((m,await T('#say'),(await T('#note'))[-34:]))
            # solve the easy puzzle greedily inside the page
            await pg.select_option('#pmode','easy')
            for _ in range(12):
                if await T('#say')=='One line': break
                k=int((await T('#say')).split()[0]); bb=await pg.locator('#board').bounding_box()
                for i in range(12):
                    x=.62+ (i%3 if i<6 else 0); n_=3; done=False
                gaps=[(c_+.5,r_) for r_ in range(3) for c_ in range(2)]+[(c_,r_+.5) for r_ in range(2) for c_ in range(3)]
                for gx,gy in gaps:
                    await pg.locator('#board').scroll_into_view_if_needed(); bb=await pg.locator('#board').bounding_box(); await pg.mouse.click(bb['x']+(gx+.62)/3.24*bb['width'],bb['y']+(gy+.62)/3.24*bb['height']); t=await T('#say'); j=1 if t=='One line' else int(t.split()[0])
                    if j<k: break
                    await pg.click('#undo')
            out.append(('easy solved',await T('#say'),await T('#note'),await pg.is_visible('#skip'))); await pg.click('#skip'); out.append((await T('#note'))[:9])
            # symmetric 11x11
            await pg.select_option('#pmode',''); await pg.select_option('#kind','rect')
            for _ in range(4): await pg.click('[id="r+"]'); await pg.click('[id="c+"]')
            for y in('mirror','quarter','half'): await pg.select_option('#sym',y); out.append(('11',y,await T('#say'),(await T('#note'))[:36]))
            # game against perfect opponent, me playing first available move
            res=[]
            for lev in('hard','easy'):
                await pg.select_option('#glev',lev)
                for t in range(3):
                    await pg.click('#gnew')
                    for _ in range(7):
                        q=pg.locator('#gb [data-e]')
                        if await q.count()==0: break
                        await q.nth(t%await q.count()).click(force=True); await pg.wait_for_timeout(450 if _==0 else 120)
                    res.append(await T('#gsay'))
            out.append(res); 
            await pg.click('#gnew'); await pg.locator('#gb [data-e]').nth(2).click(force=True); await pg.wait_for_timeout(200); await pg.locator('#duel').screenshot(path=f'v2_game_{nm}.png')
            print(nm,'overflow',await pg.evaluate('document.documentElement.scrollWidth-innerWidth'),'errors',errs); [print('  ',o) for o in out]
        await b.close()
asyncio.run(main())
