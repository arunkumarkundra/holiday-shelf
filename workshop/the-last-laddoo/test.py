"""Solves every case on the page, by touching and by dragging, and checks that each has one answer. python3 test.py, with the repo on port 8150."""
import asyncio;from playwright.async_api import async_playwright
G=B=0
def ok(c,t):
    global G,B
    if c: G+=1
    else: B+=1; print('BAD',t)
SOL="(()=>{const C=__l.C;return __l.R.count(C[4],C[0]*C[1],C[1],1,3)})()"
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(viewport=dict(width=390,height=844)); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.on('response',lambda r:r.status>=400 and E.append(r.url)); await g.goto('http://localhost:8150/the-last-laddoo/')
        r=await g.evaluate("(()=>{const bad=[],t={};for(const[k,L]of[['case',__l.CASES],['day',__l.DAYS]])L.forEach((C,i)=>{const a=__l.R.count(C[4],C[0]*C[1],C[1],1,3),z=__l.R.count(C[4],C[0]*C[1],C[1],0,1);const liar=C[4].filter((s,j)=>!__l.R.told(s,j,C[3],C[1])).length;if(a.length!==1||z.length||liar!==1||JSON.stringify(a[0])!==JSON.stringify(C[3])||new Set(C[2]).size!==C[2].length)bad.push(k+i)});return[bad,__l.CASES.length,__l.DAYS.length]})()"); ok(not r[0],f'unfair cases {r[0]}'); print('cases',r[1],'days',r[2])
        # the first case, as a new person would do it, with a wrong touch on the way
        await g.locator('#go').click(); await g.locator('#folk li').nth(0).click(); ok(await g.evaluate('__l.at.every(x=>x<0)'),'wrong person first'); await g.locator('#folk li').nth(1).click(); await g.locator('.r-veranda').click(); ok(await g.evaluate('__l.at.every(x=>x<0)'),'wrong room'); 
        for i,room in ((1,'kitchen'),(2,'hall'),(0,'veranda')): await g.locator('#folk li').nth(i).click(); await g.locator('.r-'+room).click()
        ok(await g.evaluate('__l.over'),'first case solved'); await g.wait_for_selector('#won:not([hidden])'); ok('Putta' in await g.inner_text('#wh'),'it was Putta'); print(await g.inner_text('#won'))
        for i in range(1,40):
            await g.wait_for_timeout(120); await g.evaluate(f'__l.open({i})'); S=(await g.evaluate(SOL))[0]; n=len(S)
            for k in range(n):
                li=g.locator('#folk li').nth(k); rm=g.locator(f'[data-p="{S[k]}"]')
                if i%3==0 and n<6:
                    a=await li.locator('.f').bounding_box(); c=await rm.bounding_box(); await g.mouse.move(a['x']+20,a['y']+20); await g.mouse.down(); await g.mouse.move(a['x']+40,a['y']-10); await g.mouse.move(c['x']+c['width']/2,c['y']+c['height']/2+18); await g.mouse.up(); await g.wait_for_timeout(20)
                else: await g.evaluate(f"document.querySelectorAll('#folk li')[{k}].click();document.querySelector('[data-p=\"{S[k]}\"]').click()") if i%3==0 else (await li.click(),await rm.click())
            ok(await g.evaluate('__l.over'),f'case {i+1} solved')
        ok(await g.evaluate("Object.keys(JSON.parse(localStorage.laddoo).d).length")==40,'all kept')
        # taking somebody out, changing places, the dog
        await g.evaluate('__l.open(12)'); await g.locator('#folk li').nth(0).click(); await g.locator('[data-p="0"]').click(); await g.locator('#folk li').nth(1).click(); await g.locator('[data-p="0"]').click(); ok(await g.evaluate('__l.at[0]===-1&&__l.at[1]===0'),'the newcomer takes the room'); await g.locator('[data-p="0"]').click(); await g.locator('[data-p="0"]').click(); ok(await g.evaluate('__l.at[1]===-1'),'touch twice to take out')
        seen=[]
        for k in range(3):
            await g.locator('#dog').click(); seen.append(await g.inner_text('#tell'))
        liar=await g.evaluate("(()=>{const C=__l.C;return C[2][C[4].findIndex((s,j)=>!__l.R.told(s,j,C[3],C[1]))]})()"); N='Ajji Thatha Amma Appa Chitti Mama Putti Putta'.split()[liar]; ok(all('truth' in s and N+'.' not in s for s in seen),f'the dog is honest {seen} {N}'); print(seen[0])
        await g.evaluate('__l.today()'); ok(await g.inner_text('#ttl')!='','today'); 
        for w,h in ((390,844),(320,568),(844,390),(1100,760)):
            await g.set_viewport_size(dict(width=w,height=h))
            for i in (0,3,9,22,30,38):
                await g.evaluate(f'__l.open({i})'); await g.wait_for_timeout(30); ok(await g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{w} case {i} fits'); q=await g.evaluate("[...document.querySelectorAll('.room b')].every(b=>b.scrollWidth<=b.clientWidth+1)"); ok(q,f'{w} case {i} room names'); 
                if (w,h)==(390,844): print(i,'height',await g.evaluate('document.documentElement.scrollHeight'))
            await g.evaluate('__l.home()'); ok(await g.evaluate("document.querySelector('#home').scrollWidth<=innerWidth"),f'{w} home')
        ok(not E,str(E)); await b.close(); print(G,'good',B,'bad')
asyncio.run(m())
