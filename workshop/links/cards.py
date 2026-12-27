#!/usr/bin/env python3
# The pictures that a chat shows for a link: 1200 x 630, the shelf picture standing on its plank. Serve the repo root on 8150 first.
import os,re,html; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
from heads import items,R
H='http://localhost:8150/'; os.makedirs(f'{R}/shelf/cards',exist_ok=True)
CSS='''body{margin:0;width:1200px;height:630px;background:#cfdcd6;color:#1f2b2a;font:400 31px/1.35 Sarabun;position:relative;overflow:hidden}
img{position:absolute;border-radius:9px 9px 0 0;object-fit:cover}.pl{position:absolute;left:0;right:0;top:556px;height:26px;background:linear-gradient(#b98552,#8d5f34);box-shadow:0 14px 16px -8px #0006}
.t{position:absolute;left:734px;right:44px;bottom:112px}h1{font:400 58px/1.08 Chonburi;margin:0 0 20px;text-wrap:balance}p{margin:0;text-wrap:pretty}'''
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=1200,height=630))
    def shot(body,n):
        g.goto(H+'404.html'); g.set_content(f'<link rel=stylesheet href="{H}fonts/fonts.css"><style>{CSS}</style>{body}<div class=pl></div>'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(250)
        assert g.evaluate("(()=>{const t=document.querySelector('.t').getBoundingClientRect();return t.top>=24&&[...document.querySelectorAll('.t *')].every(e=>e.scrollWidth<=e.clientWidth+1)})()"),n
        g.screenshot(path=f'{R}/shelf/cards/{n}.jpg',type='jpeg',quality=86)
    for u,(t,i,d) in items().items():
        if u=='oh-my-hand' or '.' in u: continue
        shot(f'<img src="{H}shelf/{i}.webp" style="left:48px;top:76px;width:640px;height:480px"><div class=t><h1>{t}</h1><p>{d}</p></div>',i)
    P=[('town',48,300),('laddoo',372,240),('box',636,284),('flock',944,208)]
    shot(''.join(f'<img src="{H}shelf/{n}.webp" style="left:{x}px;top:{556-w*3//4}px;width:{w}px;height:{w*3//4}px">' for n,x,w in P)+'<div class=t style="left:48px;top:56px;bottom:auto"><h1 style="font-size:92px;margin-bottom:14px">The Holiday Shelf</h1><p style="font-size:35px">Things made with some time that somebody gave me for Christmas</p></div>','shelf')
    b.close()
