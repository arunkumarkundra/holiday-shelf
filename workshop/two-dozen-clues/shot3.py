import json
from playwright.sync_api import sync_playwright
Z=json.load(open('puzzle.json')); URL='http://localhost:8140/two-dozen-clues/index.html'
with sync_playwright() as p:
    b=p.chromium.launch()
    for nm,w,h in(('phone',390,760),('small',330,640),('desk',1200,860)):
        cx=b.new_context(viewport={'width':w,'height':h},has_touch=nm!='desk',is_mobile=nm!='desk'); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto(URL); g.wait_for_timeout(500); g.click('#lk')
        T=lambda s:g.inner_text(s); R={}
        cell=lambda i:g.locator('#grid > *').nth(i)
        if nm!='desk':
            kb=lambda ch:g.locator('#kb button',has_text=ch).first.click()
        else: kb=lambda ch:g.keyboard.press(ch)
        g.click('#A li:first-child button'); [kb(ch) for ch in 'EASY']
        g.click('#h4'); R['check']=T('#say'); g.click('#h1'); g.click('#h2'); g.screenshot(path=f'{nm}1.png'); R['nudge']=T('#say')[:40]
        R['kb bottom']=g.evaluate("document.getElementById('kb').getBoundingClientRect().bottom+scrollY"); 
        g.click('#nx'); g.click('#h3'); R['arm']=T('#say'); g.click('#h3'); R['ans']=T('#say')
        g.reload(); g.wait_for_timeout(300); R['kept']=T('#pr')
        # solve the rest by typing every entry through its list button
        for e in Z['ent']:
            g.locator(f"#{e['d']} li button").nth([x['n'] for x in Z['ent'] if x['d']==e['d']].index(e['n'])).click()
            c0=e['c'][0]; 
            if g.locator('#end').is_visible() or not g.locator('#kb').count(): break
            cell(c0).click(); 
            if ('across' if e['d']=='A' else 'down') not in T('#q'): cell(c0).click()
            for ch in e['a']: 
                if 'of 24' and g.evaluate("document.getElementById('kb').hidden"): break
                kb(ch)
        g.wait_for_timeout(4500); R['end']=g.locator('#end').is_visible(); R['prog']=T('#pr'); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(600); g.screenshot(path=f'{nm}2.png'); 
        g.click('#clr'); g.click('#clr'); g.wait_for_timeout(300); R['cleared']=T('#pr'); g.screenshot(path=f'{nm}3.png',full_page=True)
        print(nm,'overflow',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er,R)
    b.close()
