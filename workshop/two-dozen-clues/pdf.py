import json,re
from playwright.sync_api import sync_playwright
Z=json.load(open('puzzle.json')); sol={}; num={}
for e in Z['ent']:
    num[e['c'][0]]=e['n']
    for c,ch in zip(e['c'],e['a']): sol[c]=ch
st=lambda q:re.sub('[{}]','',q)
def grid(full): return '<div class="g %s">'%('s' if full else '')+''.join(f'<b>{"<i>%d</i>"%num[i] if i in num and not full else ""}{sol[i] if full else ""}</b>' if i in sol else '<u></u>' for i in range(169))+'</div>'
def lst(d,f): return ''.join(f'<li><b>{e["n"]}</b><span>{f(e)}</span></li>' for e in sorted(Z['ent'],key=lambda e:e['n']) if e['d']==d)
clue=lambda e:f'{st(e["q"])} ({len(e["a"])})'; ans=lambda e:f'<strong>{e["a"]}</strong> {e["x"]}'
F='file:///home/claude/kolam/film/'
H=f'''<meta charset=utf-8><style>@font-face{{font-family:M;src:url({F}k400.ttf)}}@font-face{{font-family:M;font-weight:700;src:url({F}k600.ttf)}}@page{{size:A4;margin:15mm 16mm}}
*{{box-sizing:border-box}}body{{font:11.5pt/1.36 M;margin:0;color:#111}}h1{{font-size:25pt;margin:0;line-height:1.1}}h2{{font-size:13pt;margin:0 0 3pt}}p{{margin:0 0 6pt}}.g{{display:grid;grid-template-columns:repeat(13,1fr);width:116mm;margin:6mm auto;border:.8pt solid #111;background:#111;gap:.6pt}}.g b,.g u{{aspect-ratio:1;position:relative;display:grid;place-items:center}}.g b{{background:#fff;font-size:12pt}}.g i{{position:absolute;left:1.4pt;top:.4pt;font:7.5pt/1 M}}.g.s{{width:66mm;margin:0}}.g.s b{{font-size:9.5pt;line-height:1}}
.c{{display:grid;grid-template-columns:1fr 1fr;gap:10mm}}ul{{list-style:none;margin:0;padding:0}}li{{display:grid;grid-template-columns:7mm 1fr;margin-bottom:2.2pt;break-inside:avoid}}section{{break-before:page}}.t{{display:grid;grid-template-columns:66mm 1fr;gap:9mm;margin:4mm 0 6mm}}.sm{{font-size:10.5pt}}</style>
<h1>Two dozen clues</h1><p>A cryptic crossword. Set by Claude on Christmas Eve 2026.</p>{grid(0)}<div class=c><div><h2>Across</h2><ul>{lst('A',clue)}</ul></div><div><h2>Down</h2><ul>{lst('D',clue)}</ul></div></div>
<section><h1>Answers</h1><div class=t>{grid(1)}<div><p>Each clue has a plain definition at one end. The rest tells you how to build the same answer from its letters.</p><p>When you have finished, begin at the top left and read the squares round the edge, clockwise.</p></div></div><div class="c sm"><div><h2>Across</h2><ul>{lst('A',ans)}</ul></div><div><h2>Down</h2><ul>{lst('D',ans)}</ul></div></div></section>'''
open('print.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('file:///home/claude/kolam/cross/print.html'); g.wait_for_timeout(400); g.pdf(path='Two dozen clues - to print.pdf',prefer_css_page_size=True,print_background=True); b.close()
