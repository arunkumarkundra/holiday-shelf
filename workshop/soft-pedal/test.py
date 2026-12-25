"""Uses the page like a person would. Serve the repo on port 8150, then python3 test.py"""
import asyncio;from playwright.async_api import async_playwright
G=B=0
def ok(c,t):
    global G,B
    if c: G+=1
    else: B+=1; print('BAD',t)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for w,h in ((390,844),(320,568),(1200,820),(844,390)):
            g=await b.new_page(viewport=dict(width=w,height=h)); E=[]; g.on('pageerror',lambda e:E.append(str(e))); g.on('response',lambda r:r.status>=400 and E.append(r.url)); n=f'{w}: '
            st=lambda:g.evaluate('__s.st'); wait=g.wait_for_timeout
            await g.goto('http://localhost:8150/soft-pedal/'); await wait(400)
            ok(await g.evaluate('document.documentElement.scrollWidth<=innerWidth'),n+'home fits')
            await g.locator('#r-kettle').click(position=dict(x=20,y=20)); await wait(1900); s=await st(); ok(s['on'] and s['k']=='kettle','room plays'); ok(s['tau']>.4,n+'time runs'); ok(await g.evaluate("document.querySelector('#r-kettle').classList.contains('lit')"),n+'lit')
            for k in 'first kettle cats rain dishes last'.split():
                await g.evaluate(f"__s.open('{k}',false)"); await g.wait_for_selector('#paper svg'); await wait(100)
                ok(await g.evaluate("__s.M.find(m=>m.id===__s.st.k).n.every(n=>n[5].every(i=>document.getElementById(i)))"),n+k+' every note is on the page')
                ok(await g.evaluate("__s.M.find(m=>m.id===__s.st.k).bars.length-1===document.querySelectorAll('#paper .measure').length"),n+k+' bars')
                ok(await g.evaluate('document.documentElement.scrollWidth<=innerWidth'),n+k+' fits')
                ok(await g.evaluate("(()=>{const r=document.querySelector('#ttl').getBoundingClientRect();return r.right<=innerWidth})()"),n+k+' title fits')
            # touch a bar: it starts there
            await g.evaluate("__s.open('first',false)"); await g.wait_for_selector('#paper svg'); await wait(1000)
            await g.evaluate("document.querySelector('#firstm13').scrollIntoView({block:'center'})"); await wait(400); r=await g.evaluate("(()=>{const r=document.querySelector('#firstm13 .staff').getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]})()"); await g.mouse.click(*r); await wait(700)
            s=await st(); t=await g.evaluate("__s.M[0].bars[12]"); ok(s['on'] and t-.1<=s['tau']<t+1.6,n+f"bar 13 starts at {t}, got {s['tau']}")
            ok(await g.evaluate("document.querySelectorAll('#paper .r1').length>0&&document.querySelectorAll('#paper .r2').length>0"),n+'both hands coloured')
            # it follows down the page
            await g.evaluate("__s.seek(__s.M[0].bars[28])"); await wait(1700); r=await g.evaluate("(()=>{const r=document.querySelector('#firstm29 .staff').getBoundingClientRect();return[r.top,r.bottom,innerHeight]})()"); ok(0<=r[0] and r[1]<r[2]-60,n+f'follows the music {r}')
            # learning: slower, one hand
            await g.evaluate("scrollTo(0,0)"); await g.locator('summary').click(); await g.locator('#sp button').first.click(); await g.locator('#hd button').nth(1).click(); await wait(300); a=(await st())['tau']; await wait(1000); d=(await st())['tau']-a; ok(.4<d<.65,n+f'half speed {d}'); await wait(600); ok(await g.evaluate("document.querySelectorAll('#paper .r1').length===0"),n+'only the left hand')
            await g.locator('#sp button').nth(2).click(); await g.locator('#hd button').nth(2).click()
            await g.locator('#pp').click(); await wait(100); s=await st(); ok(not s['on'],n+'pause'); a=s['tau']; await wait(400); ok((await st())['tau']==a,n+'stays'); await g.locator('#pp').click(); await wait(500); s=await st(); ok(s['on'] and a<s['tau']<a+1,n+'goes on')
            # end of a piece, then the next one
            await g.evaluate("__s.seek(__s.M[0].end-1.6)"); await wait(2300); s=await st(); ok(not s['on'] and s['tau']==0,n+'stops at the end'); await g.locator('#nxt').scroll_into_view_if_needed(); await g.locator('#nxt').click(); await wait(700); ok((await st())['k']=='kettle',n+'next'); await g.go_back(); await wait(500); ok((await st())['k']=='first',n+'back')
            await g.locator('#bk').click(); await wait(300); ok(await g.evaluate("!document.querySelector('#home').hidden&&document.querySelector('#bar').hidden"),n+'home again')
            # the whole day
            await g.locator('#all').click(); await wait(900); s=await st(); ok(s['all'] and s['on'] and s['k']=='first',n+'whole day')
            for k in 'kettle cats rain dishes last'.split():
                await g.evaluate("__s.seek(__s.M.find(m=>m.id===__s.st.k).end-1.5)"); await wait(3300); s=await st(); ok(s['k']==k and s['on'] and s['all'],n+'then '+k+str(s))
            await g.evaluate("__s.seek(__s.M[5].bars[25])"); await wait(400); ok(await g.evaluate("document.querySelector('#r-last').classList.contains('out')"),n+'the lamp goes out')
            await g.evaluate("__s.seek(__s.M[5].end-1.5)"); await wait(2300); s=await st(); ok(not s['on'] and not s['all'],n+'the day ends'); ok(await g.evaluate("!document.querySelector('#home').hidden"),n+'home at the end')
            async with g.expect_download() as d: await g.locator('.take button').first.click()
            ok((await d.value).suggested_filename=='soft-pedal.pdf',n+'the sheet music')
            ok(not E,n+str(E)); await g.close()
        await b.close(); print(G,'good',B,'bad')
asyncio.run(m())
