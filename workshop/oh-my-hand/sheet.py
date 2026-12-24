# contact sheet of all the drawings
from playwright.sync_api import sync_playwright
import json,sys
D=json.load(open('drawings.json')); names=sys.argv[1:] or list(D)
js=open('smooth.js').read().split('if(typeof module')[0]
NIB=''.join(f'<path fill="none" stroke="#1c1512" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round" transform="translate({o*.6:.2f},{-o*.52:.2f})"/>' for o in(-1,-.5,0,.5,1))
h='<style>body{margin:0;background:#efe6d6;display:grid;grid-template-columns:repeat(4,390px);gap:8px 14px;font:14px sans-serif}svg{overflow:visible;display:block;margin-top:24px}</style>'+''.join(f'<div><svg width="390" height="280" viewBox="0 0 300 214" data-n="{n}">'+NIB+'</svg>'+n+'</div>' for n in names)+f'<script>{js}\nconst D={json.dumps({n:D[n] for n in names})};for(const s of document.querySelectorAll("svg"))for(const q of s.children)q.setAttribute("d",smooth(D[s.dataset.n]))</script>'
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1640,'height':100}); g.on('pageerror',lambda e:print(e)); g.set_content(h); g.wait_for_timeout(300); g.screenshot(path='/tmp/sheet.png',full_page=True); b.close()
