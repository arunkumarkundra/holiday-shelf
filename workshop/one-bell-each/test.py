"""Robots round the table: python3 test.py, with the repo served on port 8150.
Each robot sees its light, waits a little like a person does, and touches the screen with a real (synthetic) finger."""
import asyncio;from playwright.async_api import async_playwright
G=B=0
def ok(c,t):
    global G,B
    if c: G+=1
    else: B+=1; print('BAD',t)
ROBOT="""(late)=>new Promise(res=>{let s=7,busy=-1,t0=performance.now();const r=()=>(s=s*16807%2147483647)/2147483647,cv=document.querySelector('#cv');
const tap=k=>{const q=__b.g.Q[k];cv.dispatchEvent(new PointerEvent('pointerdown',{clientX:q.x+r()*20-10,clientY:q.y+r()*20-10,bubbles:true,cancelable:true,pointerId:k+2}))};
const f=()=>{const g=__b.g;if(!g)return res('left');if(g.st==='over')return res('over');if(performance.now()-t0>150000)return res('stuck at '+g.i);
 if(g.st==='greet'&&g.ok&&g.Q)for(let k=0;k<g.n;k++)if(!g.seen.has(k)&&r()<.05)tap(k);
 if(g.st==='play'){const n=__b.cur();if(g.p>=n.t-late*.15&&busy!==g.i){const i=busy=g.i;setTimeout(()=>{if(!__b.g||__b.g.i!==i)return;if(n.all)for(let k=0;k<g.n;k++)setTimeout(()=>tap(k),r()*250);else tap(__b.owner())},Math.max(0,(r()*.12+ (r()<late*.05?1.6:0))*1000*late))}
  if(r()<.004)tap(r()*g.n|0)}
 setTimeout(f,8)};f()})"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        async def run(i,n,w,h,late):
            g=await b.new_page(viewport=dict(width=w,height=h)); E=set(); g.on('pageerror',lambda e:E.add(str(e))); g.on('response',lambda r:r.status>=400 and E.add(r.url))
            await g.goto('http://localhost:8150/one-bell-each/'); await g.wait_for_timeout(300); ok(await g.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'{w} fits')
            await g.locator('#num button').nth(n-1).click(); await g.locator('#songs button').nth(i).click(); N=2 if n==1 else n
            r=await g.evaluate(ROBOT,late); s=await g.evaluate("(()=>{const g=__b.g;return g&&{i:g.i,N:g.S.notes.length,T:g.T*60,bpm:g.S.bpm,len:g.S.len,secs:g.log.at(-1)[4]-g.log[0][4],bells:g.log.filter(x=>x[3]>=0).length,piano:g.log.filter(x=>x[3]<0).length,acc:g.S.acc.length,say:document.querySelector('#say').textContent,own:g.own.length,parts:[...new Set(g.own)].length}})()")
            t=f'song {i} with {n} at {w}x{h}: '; ok(r=='over',t+str(r)); 
            if s:
                ok(s['i']==s['N'],t+'all notes'); ok(s['parts']==N+1,t+f"everybody plays {s['parts']}"); alls=await g.evaluate("__b.g.S.notes.filter(n=>n.all).length"); ok(s['bells']==s['N']-alls+alls*N,t+f"bells {s['bells']}"); ok(s['piano']>=s['acc']-3,t+f"piano {s['piano']} of {s['acc']}"); sec=s['len']*60/s['bpm']; ok(late>1 or .7*sec<s['secs']<2*sec,t+f"took {s['secs']:.0f}s, as written {sec:.0f}s"); print(t,f"{s['secs']:.0f}s (written {sec:.0f}s), end speed {s['T']:.0f} of {s['bpm']}.",s['say'])
                if i in(0,7): 
                    await g.locator('#hear').click(); await g.wait_for_timeout(1500); ok(await g.evaluate("__b.g.st==='hear'&&__b.g.ri>0"),t+'hear yourselves'); L=await g.evaluate("__b.g.rep.at(-1).t"); ok(L<s['secs']+.5,t+'replay is no longer'); await g.wait_for_function("__b.g.st==='over'",timeout=90000); ok(await g.locator('#end').is_visible(),t+'and back'); await g.locator('#ag').click(); await g.wait_for_timeout(1800); ok(await g.evaluate("__b.g.st==='play'"),t+'once more'); await g.locator('#stop').click(); a=await g.evaluate('__b.g.p'); await g.wait_for_timeout(300); ok(a==await g.evaluate('__b.g.p'),t+'pause'); await g.locator('#go').click(); await g.wait_for_timeout(100); ok(not await g.locator('#menu').is_visible(),t+'carry on'); await g.locator('#stop').click(); await g.locator('#ot').click(); ok(await g.locator('#songs').is_visible(),t+'another song')
            ok(not E,t+str(E)); await g.close()
        await asyncio.gather(run(0,4,390,780,1),run(1,6,390,780,1),run(2,2,360,640,1),run(3,3,390,780,1)); await asyncio.gather(run(4,5,390,844,1),run(5,1,390,780,1),run(6,6,1100,760,1),run(7,4,844,390,1)); await asyncio.gather(run(1,4,320,568,3),run(6,2,390,780,0))
        await b.close(); print(G,'good',B,'bad')
asyncio.run(m())
