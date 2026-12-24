from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h in(('phone',390,780),('desk',1200,850)):
        g=b.new_page(viewport={'width':w,'height':h}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('http://localhost:8150/four-twenties/'); g.wait_for_timeout(600); g.screenshot(path=f'/tmp/f_{nm}.png',full_page=True); g.screenshot(path=f'/tmp/f_{nm}0.png')
        ok=0
        for i in range(6):
            q=g.evaluate('__f.PZ[%d].q'%i); o=[x for x in g.evaluate('__f.PZ[%d].o'%i) if x!=q][0]; g.click(f'[data-o="{o}"]'); hint=g.inner_text('#an'); g.click(f'[data-o="{q}"]'); ok+=1; 
            if i==5: g.locator('#pz').screenshot(path=f'/tmp/f_{nm}p.png')
            g.click('#pn')
        for _ in range(13): g.click('#bp')
        t=g.inner_text('#bt'); g.click('#bs [data-i="12"]'); g.fill('#rg','58') if False else g.evaluate('__f.set(58)'); g.wait_for_timeout(200); print(nm,er,ok,t,'|',g.inner_text('#bt'),'|',g.inner_text('#su'),g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    b.close()
