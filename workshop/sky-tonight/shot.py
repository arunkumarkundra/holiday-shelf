import asyncio; from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for nm,w,h in(('phone',390,844),('desk',1240,860)):
            c=await b.new_context(viewport={'width':w,'height':h},timezone_id='Asia/Kolkata',device_scale_factor=2 if w<500 else 1); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
            await pg.goto('http://localhost:8125/index.html'); await pg.wait_for_timeout(1200); print(nm,await pg.inner_text('#when'),'|',(await pg.inner_text('#up')).replace('\n',' / ')); await pg.screenshot(path=f'{nm}.png',full_page=nm=='desk')
            if nm=='phone':
                await pg.evaluate("t.value=720;t.oninput({target:t})"); await pg.click('[data-f="180"]'); await pg.wait_for_timeout(200); await pg.screenshot(path='mid.png'); print((await pg.inner_text('#when')),(await pg.inner_text('#up')).replace('\n',' / '))
                await pg.evaluate("t.value=1080;t.oninput({target:t})"); await pg.select_option('#place','33'); await pg.wait_for_timeout(200); await pg.screenshot(path='dawn.png'); print((await pg.inner_text('#when')),(await pg.inner_text('#up')).replace('\n',' / '))
            print('overflow',await pg.evaluate('document.documentElement.scrollWidth-innerWidth'),er)
        await b.close()
asyncio.run(main())
