from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_context(viewport={'width':390,'height':780}).new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
    U='http://localhost:8140/'
    g.goto(U+'page_v2/index.html'); g.wait_for_timeout(500); g.select_option('#kind','diamond'); g.wait_for_timeout(400); old=g.evaluate("localStorage.getItem('kolam2')")
    g.goto(U+'page/index.html'); g.wait_for_timeout(500); print('lesson',g.evaluate('__k.les')); g.click('#lk'); g.reload(); g.wait_for_timeout(500); g.click('#tf'); g.wait_for_timeout(300); print('old kolam back:',g.evaluate("localStorage.getItem('kolam2')")==old, g.inner_text('#note')[:40], er); g.click('#play'); g.wait_for_timeout(300)
    h=g.evaluate("(()=>{document.querySelectorAll('details').forEach(d=>d.open=true);return document.getElementById('copy')?1:0})()"); print(h,er); b.close()
