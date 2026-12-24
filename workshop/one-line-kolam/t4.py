from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':390,'height':780}); g=cx.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); U='http://localhost:8140/one-line-kolam/index.html'; g.goto(U); g.wait_for_timeout(600); g.click('#lk'); g.wait_for_timeout(200)
    for m in ('white','four','day','easy'):
        g.select_option('#pmode',m); g.wait_for_timeout(300); a=g.inner_text('#note'); g.click('#hint'); g.wait_for_timeout(100); print(m,'|',a,'|',g.inner_text('#note'),g.locator('.gw').count())
    g.click('#tf'); g.wait_for_timeout(500); g.click('#set summary'); g.select_option('#kind','diamond'); g.wait_for_timeout(300); g.click('#new'); g.wait_for_timeout(400); print(g.inner_text('#say'),g.inner_text('#note')); d=g.evaluate("JSON.stringify(__k.on)"); g.reload(); g.wait_for_timeout(600); print('free kept',g.evaluate("JSON.stringify(__k.on)")==d,g.is_visible('#new')); g.select_option('#kind','own') if g.is_visible('#kind') else (g.click('#set summary'),g.select_option('#kind','own')); g.wait_for_timeout(300); print(g.inner_text('#say'),'|',g.inner_text('#note')); g.screenshot(path='/tmp/own.png')
    g.click('#edit'); g.wait_for_timeout(200); g.click('#tz'); g.wait_for_timeout(200); print('back to puzzles',g.inner_text('#note')[:50]); g.click('#ag'); g.wait_for_timeout(200); print(g.evaluate('__k.les'),g.inner_text('#note')[:40]); g.click('#lk'); print(er,g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    # two people in the second game
    g.select_option('#glev','two'); n=0
    while g.locator('#gb .gg').count() and n<14: g.locator('#gb .gg').first.click(force=True); g.click('#gt' if n%2 else '#gx'); n+=1
    print(n,g.inner_text('#gsay'),er); b.close()
