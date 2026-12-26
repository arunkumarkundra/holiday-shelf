"""python3 look.py <folder>: pictures at chosen moments, repo served on 8150."""
import sys;from playwright.sync_api import sync_playwright
O=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,w,h in(('p',390,844),('s',320,568),('w',1200,760)):
        g=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=2 if n=='p' else 1);g.on('pageerror',lambda e:print('ERR',e));g.goto('http://localhost:8150/the-last-one-up/');g.wait_for_timeout(700);g.screenshot(path=f'{O}/{n}0.png')
        for i,t in enumerate((30,121,215,310,342) if n=='p' else (121,)): 
            g.evaluate(f'__u.draw({t},true)');g.wait_for_timeout(3000);g.screenshot(path=f'{O}/{n}{i+1}.png')
        print(n,g.evaluate('document.documentElement.scrollWidth<=innerWidth'));g.close()
