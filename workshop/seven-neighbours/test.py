"""python3 test.py, with the repo served on port 8150."""
import asyncio;from playwright.async_api import async_playwright
G=B=0
def ok(c,t):
    global G,B
    if c: G+=1
    else: B+=1; print('BAD',t)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for w,h in ((390,844),(320,568),(844,390),(1200,760)):
            g=await b.new_page(viewport=dict(width=w,height=h)); E=[]; g.on('pageerror',lambda e:E.append(str(e))); n=f'{w}x{h}: '; await g.goto('http://localhost:8150/seven-neighbours/'); await g.wait_for_timeout(2500)
            ok('hawk' in await g.inner_text('#say'),n+'first words'); vis="(()=>{const f=__f.w;let c=0,n=0;const r=innerWidth;return 1})()"
            t=await g.evaluate("(()=>{const f=__f,a=performance.now();for(let i=0;i<60;i++)f.step(1);const b=performance.now();for(let i=0;i<60;i++)f.draw();return[(b-a)/60,(performance.now()-b)/60]})()"); print(n,'step %.1f ms, draw %.1f ms'%tuple(t))
            await g.mouse.move(w*.5,h*.35); await g.mouse.down(); peak=0
            for i in range(60):
                q=await g.evaluate("(()=>{const w=__f.w;return[w.cx,w.cz]})()"); await g.mouse.move(w*(.3+.4*((i//6)%2)),h*(.25+.25*((i//9)%2))); await g.wait_for_timeout(90); peak=max(peak,await g.evaluate('__f.fear'))
            await g.mouse.up(); ok(peak>.03,n+f'they take fright {peak:.2f}'); await g.wait_for_selector('#near:not([hidden])',timeout=25000); ok(True,'')
            await g.locator('#near').click(); await g.wait_for_timeout(3500); ok(await g.evaluate('__f.cam.zoom')>1.8,n+'closer'); ok('seven' in await g.inner_text('#say'),n+'says seven')
            for sel in ('#say','#num','#row'):
                r=await g.locator(sel).bounding_box(); ok(r and r['x']>=0 and r['x']+r['width']<=w+1 and r['y']+r['height']<=h+1,n+sel+' fits '+str(r))
            a=await g.locator('#say').bounding_box(); c=await g.locator('#ui').bounding_box(); ok(a['y']>=0,n+'words above buttons')
            await g.locator('#num button').first.click(); ok(await g.evaluate('__f.w.k')==1,n+'one'); await g.locator('#near').click(); await g.wait_for_timeout(1500); await g.locator('#num button').nth(3).click(); ok(await g.evaluate('__f.w.k')==14,n+'fourteen')
            await g.locator('#snd').click(); await g.wait_for_timeout(400); await g.locator('#bed').click()
            for i in range(60):
                await g.evaluate('__f.step(45)'); await g.wait_for_timeout(120)
                if await g.evaluate('__f.w.up')<5: break
            d=await g.evaluate('[__f.w.down,__f.N]'); ok(d[0]>=d[1]*.99,n+f'all in the tree {d}'); await g.wait_for_selector('#end:not([hidden])',timeout=30000); print(await g.inner_text('#tally')); ok(await g.evaluate("(()=>{const e=document.querySelector('#end');return e.scrollWidth<=innerWidth})()"),n+'end fits'); await g.locator('#again').click(); await g.wait_for_timeout(1200); ok(await g.evaluate('__f.w.up')>600,n+'tomorrow'); ok(not E,str(E)); await g.close()
        await b.close(); print(G,'good',B,'bad')
asyncio.run(m())
