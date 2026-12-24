from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1700,'height':900}); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:print(m.text) if m.type=='error' else 0)
    g.goto('http://localhost:8140/banyan-halt/t.html'); g.wait_for_timeout(400)
    for nm,t in(('day',600),('eve',1130)):
        g.evaluate("""([t])=>{const s=Town.start(5);while(s.t<t)Town.step(s);s.threads=40;const k=document.getElementById('a');k.width=1700*1;k.height=860;const x=k.getContext('2d');const tmp=document.createElement('canvas');tmp.width=1700;tmp.height=430;const y=tmp.getContext('2d');Look.scene(y,s,{w:1700,h:430,cam:870,t:1,ft:0,dpr:1});x.drawImage(tmp,0,0);Look.scene(y,s,{w:1700,h:430,cam:2570,t:1,ft:0,dpr:1});x.setTransform(1,0,0,1,0,0);x.drawImage(tmp,0,430)}""",[t]); g.screenshot(path=f'/tmp/town_{nm}.png')
    b.close()
