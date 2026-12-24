# Opens every page of the site (served on port 8150), reports script errors, missing files and sideways scrolling.
from playwright.sync_api import sync_playwright
import re,os
U='http://localhost:8150/'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); 
    for d in ['']+sorted(x+'/' for x in os.listdir('.') if os.path.exists(x+'/index.html')):
        g=b.new_page(viewport={'width':390,'height':760}); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:120])); g.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>=400 and 'localhost' in r.url and 'favicon' not in r.url else 0)
        g.goto(U+d,wait_until='domcontentloaded'); g.wait_for_timeout(1200); L=[l for l in g.evaluate("[...document.links].map(a=>a.href)") if 'localhost' in l]; bad=[l for l in set(x.split('#')[0] for x in L) if g.request.get(l).status>=400]
        print(f"{d or '(shelf)':26}",g.title(),'| wide by',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'| errors',er,'| dead links',bad); 
        if d in('','the-wrong-line/'): g.screenshot(path=f'/tmp/r_{len(d)}.png')
        g.close()
    b.close()
