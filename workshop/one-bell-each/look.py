"""Pictures: python3 look.py <folder>, with the repo served on port 8150."""
import asyncio,sys;from playwright.async_api import async_playwright
O=sys.argv[1]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        g=await b.new_page(viewport=dict(width=390,height=780),device_scale_factor=1.3); E=set(); g.on('pageerror',lambda e:E.add(str(e)))
        await g.goto('http://localhost:8150/one-bell-each/'); await g.wait_for_timeout(700); await g.screenshot(path=O+'/home.png'); 
        for i in range(8): print(await g.evaluate(f"(()=>{{const S=__b.SONGS[{i}];return[S.n,S.notes.length,S.len,S.clen,[2,3,4,5,6].map(n=>{{const o=__b.deal(S,n),c=Array(n).fill(0);let r=0;S.notes.forEach((x,i)=>{{if(o[i]>=0)c[o[i]]++;if(i&&S.notes[i-1].m!==x.m&&o[i]>=0&&o[i-1]===o[i])r++}});return c.join('/')+' again '+r}}).join('  ')]}})()"))
        for n,w,h in ((4,390,780),(6,390,780),(2,390,780),(1,390,780),(3,390,780),(5,390,780),(6,1100,760),(4,844,390)):
            await g.set_viewport_size(dict(width=w,height=h)); await g.evaluate(f"__b.setP({n});__b.start(__b.SONGS[1])"); await g.wait_for_function('__b.g.ok'); await g.wait_for_timeout(250); await g.screenshot(path=f'{O}/{n}-{w}-a.png')
            await g.evaluate("for(let k=0;k<__b.g.n;k++)__b.touch(k)"); await g.wait_for_timeout(2600)
            await g.evaluate("(async()=>{for(let j=0;j<8;j++){await new Promise(r=>{const f=()=>__b.g.p>=__b.cur().t-.02?r():setTimeout(f,10);f()});__b.touch(__b.owner())}})()"); await g.wait_for_timeout(330); await g.screenshot(path=f'{O}/{n}-{w}-b.png'); await g.evaluate('__b.leave()')
        print('errors',E); await b.close()
asyncio.run(m())
