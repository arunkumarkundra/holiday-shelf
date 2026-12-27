# Turns "The Wrong Line - complete.md" into ../../the-wrong-line/index.html
import re,html,math
md=open('The Wrong Line - complete.md').read().strip()
def inl(t):
    t=html.escape(t,quote=False); t=re.sub(r'"(?=[\w‘’\'(<*])|(?<=[\s(])"|^"','“',t); t=t.replace('"','”'); t=re.sub(r"(?<![\w.,!?…”])'(?=\w)",'‘',t).replace("'",'’'); t=re.sub(r'‘(?=(sixty|forty|fifty|seventy|eighty|thirty|twenty)-)','’',t); t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t); return re.sub(r'\*(.+?)\*',r'<em>\1</em>',t)
out=[];nav=[];first=False
for b in re.split(r'\n\s*\n',md)[2:]:
    b=b.strip()
    m=re.match(r'## (\d)\. (.+)',b)
    if m: out.append(('</section>' if nav else '')+f'<section id="c{m[1]}"><h2>{inl(m[2])}</h2>'); nav.append((m[1],inl(m[2]))); continue
    if re.fullmatch(r'[\*\-_ ]{3,}',b): out.append('<hr>'); continue
    out.append('<p>'+inl(b).replace('\n','<br>')+'</p>')
out.append('</section>')
# a fortnight of made-up tide for the picture: moon and sun, going in and out of step
pts=[]
for i in range(0,1201,3):
    h=i/1200*24*14.8; pts.append((i,150-62*math.cos(2*math.pi*h/12.4206)-24*math.cos(2*math.pi*h/12)))
path='M'+'L'.join(f'{x} {y:.1f}' for x,y in pts)
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>The Wrong Line</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="A story in five chapters, about a proofreader of tide tables and a line that is wrong every year.">
<link rel="stylesheet" href="fonts/fonts.css">
<style>:root{{color-scheme:light;--ink:#251a3d;--pp:#6a4fa3;--red:#c4262e}}*{{box-sizing:border-box}}body{{margin:0;background:#f3eff8;color:var(--ink);font:400 20px/1.62 "Old Standard TT",Georgia,serif;overflow-x:clip}}
header{{background:#ddd3ec;padding:clamp(26px,6vw,64px) max(5vw,18px) 0}}h1{{font-size:clamp(46px,11vw,104px);line-height:.95;font-weight:700;margin:0 0 .25em;letter-spacing:-.02em}}header p{{margin:0;max-width:30em}}header svg{{display:block;width:calc(100% + 10vw);margin:10px -5vw 0;height:clamp(120px,24vw,250px)}}
nav{{display:flex;flex-wrap:wrap;gap:4px 24px;padding:18px max(5vw,18px);background:var(--ink);color:#f3eff8}}nav a{{color:inherit;padding:8px 0;text-underline-offset:4px}}main{{max-width:33em;margin:auto;padding:0 max(5vw,18px) 90px}}
h2{{font-size:clamp(32px,6vw,44px);line-height:1.1;margin:clamp(56px,9vw,96px) 0 .7em;padding-bottom:.3em;border-bottom:3px solid var(--red);text-wrap:balance}}p{{margin:0 0 .85em}}hr{{border:0;height:1.6em}}em{{font-style:italic}}footer{{max-width:33em;margin:auto;padding:0 max(5vw,18px) 60px}}a{{color:inherit}}</style></head><body>
<header><h1>The Wrong Line</h1><p>A story in five chapters. Allow about forty-five minutes.</p><svg viewBox="0 0 1200 260" preserveAspectRatio="none" aria-hidden="true"><path d="{path}L1200 260L0 260Z" fill="#b9a6db"/><path d="{path}" fill="none" stroke="#6a4fa3" stroke-width="3" vector-effect="non-scaling-stroke"/><path d="M700 40V260" stroke="#c4262e" stroke-width="3" vector-effect="non-scaling-stroke"/></svg></header>
<nav aria-label="Chapters">{''.join(f'<a href="#c{n}">{t}</a>' for n,t in nav)}</nav><main>{''.join(out)}</main>
<footer><p>There is a short film that goes with this, <a href="../films/as-given-in-the-tables.mp4">As Given in the Tables</a>. It gives the story away, so it is better second.</p><p><a href="../">The Holiday Shelf</a></p></footer></body></html>'''
open('../../the-wrong-line/index.html','w').write(page); print(len(nav),'chapters',len(out),'blocks')
import subprocess,sys,os; subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../links/heads.py'),'the-wrong-line'],check=True) # the icon and the link preview
