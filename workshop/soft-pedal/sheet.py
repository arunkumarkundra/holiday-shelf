"""The sheet music as a PDF for A4: a cover with the house, one or two pages a piece. python3 sheet.py, with the repo served on port 8150."""
import asyncio,os,re;from playwright.async_api import async_playwright
import build; from score import *
TIP=re.search(r'const SAY=\{(.*?)\};\n',open('../../soft-pedal/main.js').read(),re.S)[1]
SAY={m[0]:(m[1],m[2]) for m in re.findall(r"(\w+):\['(.*?)',\s*'(.*?)'\]",TIP)}
import verovio
def pages(p):
    tk=verovio.toolkit(False); tk.setResourcePath(os.path.join(os.path.dirname(verovio.__file__),'data')); o=[]
    for sc in (44,42,40,38):
        W=int(178/25.4*96/(sc/100)); H=int((297-16-12-24)/25.4*96/(sc/100))
        tk.setOptions(dict(pageWidth=W,pageHeight=H,scale=sc,header='none',footer='none',breaks='auto',pageMarginLeft=45,pageMarginRight=0,pageMarginTop=30,pageMarginBottom=0,spacingSystem=3,spacingStaff=9,svgViewBox=True,svgRemoveXlink=True,justifyVertically=False)); assert tk.loadData(mei(p))
        if tk.getPageCount()==1: break
    return [tk.renderToSVG(i+1) for i in range(tk.getPageCount())],sc
H=''
for p in P:
    S,sc=pages(p); print(p['title'],len(S),'page(s) at',sc)
    bpm=f'<svg width="9" height="17" viewBox="0 0 9 17"><ellipse cx="4" cy="14" rx="3.6" ry="2.6" transform="rotate(-20 4 14)"/><path d="M7.2 13V1" stroke="#2a1a18" stroke-width="1.1"/></svg>'+('<b class="dt"></b>' if p['meter']==(6,8) else '')+f' = {p["bpm"]}'
    for i,s in enumerate(S): H+=f'<section><header><h2>{p["title"].replace(chr(39),"’")}{" (2)" if i else ""}</h2><span>{bpm}</span></header>'+(f'<p>{SAY[p["id"]][1]}</p>' if not i else '')+f'<div class="m">{s}</div></section>'
HTML=f'''<!DOCTYPE html><base href="http://localhost:8150/soft-pedal/"><title>Soft Pedal: six short pieces for a quiet piano</title><link rel="stylesheet" href="fonts/fonts.css"><style>@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font:400 12pt/1.4 'Brygada 1918',serif;color:#2a1a18;-webkit-print-color-adjust:exact}}section,.cov,.end{{width:210mm;height:296.8mm;padding:16mm 16mm 12mm;break-after:page;overflow:hidden;position:relative}}
.cov{{background:linear-gradient(#2b3563,#7a5f86 60%,#c98a70);color:#fff6e4;text-align:center}}.cov h1{{font:600 62pt/1 'Brygada 1918';margin:8mm 0 3mm}}.cov p{{margin:0;font-size:16pt}}.cov svg{{width:128mm;margin-top:2mm}}.cov .by{{position:absolute;left:0;right:0;bottom:12mm;font-size:13pt}}
.dk{{opacity:0}}.fr,#stars,#outrain{{display:none}}.grd{{fill:#54452f}}header{{display:flex;justify-content:space-between;align-items:baseline}}h2{{font:600 25pt/1.1 'Brygada 1918';margin:0}}header span{{font-size:13pt;white-space:nowrap}}header svg{{vertical-align:-2px}}.dt{{display:inline-block;width:3px;height:3px;border-radius:2px;background:#2a1a18;margin:0 1px 2px}}section p{{margin:1mm 0 3mm;font-style:italic}}.m svg{{display:block;width:100%;height:auto}}.m text,.m tspan{{font-family:'Brygada 1918',serif!important}}.end{{break-after:auto;padding-top:60mm}}.end p{{max-width:120mm;font-size:13pt}}</style>
<div class="cov"><h1>Soft Pedal</h1><p>Six short pieces for a quiet piano</p><div id="h"></div><div class="by">Claude, Christmas 2026</div></div>{H}
<div class="end"><p>These six pieces follow one house through one day. They were written on Christmas morning 2026.</p><p>The speeds are a suggestion; slower is always allowed. In First One Up, Kettle, Tin Roof and Last Light Off, change the pedal with each bar. The cats get no pedal until their last bar. The washing-up only wants it in the middle, from bar 17 to bar 24.</p><p>Nobody has tried these at a real piano yet. If a stretch doesn’t fit your hand, leave a note out. The last piece shows how much can go.</p></div><script src="house.js"></script><script>document.getElementById('h').innerHTML=HOUSE.svg</script>'''
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(); await g.goto('http://localhost:8150/soft-pedal/'); await g.set_content(HTML,wait_until='networkidle'); await g.evaluate('document.fonts.ready'); await g.pdf(path='../../soft-pedal/soft-pedal.pdf',prefer_css_page_size=True,print_background=True); await b.close()
asyncio.run(m())
