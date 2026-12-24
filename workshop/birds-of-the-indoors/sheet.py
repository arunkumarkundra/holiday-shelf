from playwright.sync_api import sync_playwright
import subprocess
h=subprocess.check_output(['node','-e',"const B=require('./page/birds.js');console.log('<body style=\"margin:0;display:grid;grid-template-columns:repeat(4,480px)\">'+Object.keys(B.A).map(k=>`<div style=\"background:${B.bg[k]};width:480px\">${B.svg(k)}</div>`).join(''))"],text=True)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1920,'height':1160}); g.set_content(h); g.screenshot(path='birds.png',full_page=True); b.close()
