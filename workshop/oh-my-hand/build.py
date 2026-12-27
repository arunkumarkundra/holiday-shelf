# Builds ../../oh-my-hand/index.html from the words, the drawings and the page's own code.
import json,re,math,random,html,sys
import voices as v
from drawings import D
OUT='../../oh-my-hand/index.html'
SITE='https://arunkumarkundra.github.io/holiday-shelf/'  # the public address of the shelf, ending in /. It gives the picture in link previews (oh-my-hand/card.jpg)
INK={'clay':('#28150b','#ecccaa','#c79a73','#e3bf9b'),'clay2':('#1f1c15','#d9d2bf','#a9a08b','#c9c1ad'),'limestone':('#1d1914',None,'#e9e0cd','#fbf5e7'),
'granite':('#f8f2ea','#1b1a1e','#474549','#858185'),'rose':('#47140a',None,'#d0a083','#e6c2a8'),'palm':('#2a190a',None,'#cdb06c','#e3cc8e'),'leafwood':('#fbeedd',None,'#6d4b35','#93705a'),
'papyrus':('#2a1c0c',None,'#dcc08a','#f0dcae'),'oldpaper':('#211b15',None,'#d3c9b7','#f1eadb'),'sandstone':('#fff1e2','#571b0d','#994026','#c56d47'),'mirror':('#33150a','#f3c691','#d8924e','#eab374'),
'vellum':('#24190f',None,'#f0e5ca','#fffaf0'),'cairo':('#23180d',None,'#d9c4a0','#f1e2c5'),'pine':('#2b1406','#efc895','#d6a26a','#ecc592'),'birch':('#2b1a12',None,'#e6cdb4','#fbeedd'),
'hanji':('#1d1a18',None,'#f3eee2','#ffffff'),'boards':('#f3e6d3',None,'#46311f','#6e5238'),'earth':('#f7efe2','#2a1d14','#4b382b','#7b604a'),'palm2':('#25160a',None,'#c39a63','#dcbc8c'),'newsprint':('#1e1b17',None,'#d9d4c5','#f0ecdf'),'notebook':('#1b2430',None,'#dfe1da','#f6f7f3'),'grid':('#1c2a24',None,'#fbfdfb','#ffffff'),'night':('#e9eef7',None,'#0c1017','#0c1017')}
def edge(kind,seed):
    r=random.Random(seed); p=[]
    def fr(n,amp,rough):
        ph=[(r.uniform(0,6.28),r.uniform(.7,1.3)) for _ in range(9)]
        return lambda t:amp*sum(rough**k*math.sin(2*math.pi*t*(1.1*2**k)*q+a) for k,(a,q) in enumerate(ph[:n]))
    if kind=='soft': f=fr(4,4.2,.5); p=[(i/44*100,11+f(i/44)) for i in range(45)]
    elif kind=='chip':
        x=0; y=12
        while x<100: p.append((x,y)); x+=r.uniform(1.6,7.5); y=min(24,max(2,y+r.uniform(-9,9)))
        p.append((100,y))
    elif kind=='rock': f=fr(7,4.6,.66); p=[(i/96*100,13+f(i/96)+r.uniform(-1.2,1.2)) for i in range(97)]
    elif kind=='straight': a,b=r.uniform(3,9),r.uniform(3,9); p=[(0,a),(37,(a*2+b)/3+r.uniform(-.8,.8)),(71,(a+2*b)/3+r.uniform(-.8,.8)),(100,b)]
    elif kind=='fibre':
        x=0; y=10
        while x<100:
            w=r.uniform(.5,4.2); p+=[(x,y),(min(100,x+w),y+r.uniform(-.6,.6))]; x+=w
            y=min(20,max(3,y+r.choice([-6,-3,-2,2,3,5]))) if r.random()<.8 else r.uniform(2,20)
    elif kind=='torn': f=fr(6,3.0,.6); p=[(i/120*100,10+f(i/120)+r.uniform(-.9,.9)) for i in range(121)]
    elif kind=='screen': p=[]
    return [(round(max(0,min(100,x)),2),round(max(0,min(27,y)),1)) for x,y in p]
def clip(e): return 'clip-path:polygon('+','.join(f'{x:g}% {y:g}px' for x,y in e)+',100% 100%,0 100%)' if e else 'border-radius:30px 30px 0 0'
def links(s): return re.sub(r'\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)',lambda m:f'<a href="{html.escape(m[2])}" target="_blank" rel="noopener">{m[1]}</a>',s)
def know(k): return f'<details class="know"><summary>How we know</summary><p>{links(k)}</p></details>' if k else ''
def quote(x):
    if x['size'] in('list','table'): return ''.join(f'<p>{a} <span>{b}</span></p>' for a,b in x['q'])+('<p class="gap"></p>' if x['size']=='table' else '')
    return ''.join(f'<p>{p}</p>' for p in x['q'])
def orig(x):
    o=''
    for lang,cls,t,g in x.get('orig',[]): o+=f'<p class="orig"><span class="{cls}" lang="{lang}"{" dir=rtl" if lang=="ar" else ""}>{t}</span><small>{g}</small></p>'
    return o
def pages(x): return ('<dl class="pages">'+''.join(f'<div><dt><span class="vh">page </span>{a}</dt><dd>{b}</dd></div>' for a,b in x['pages'])+f'</dl><p class="note">{x["after"]}</p>') if 'pages' in x else ''
def sheet(e,skin=''): c=clip(e); return f'<div class="shade"><i style="{c}"></i></div><div class="lip" style="{c}"></div><div class="sheet{" s-"+skin if skin else ""}" style="{c}"></div>'
def ed(e): return ' data-e="'+' '.join(f'{x:g},{y:g}' for x,y in e)+'"' if e else ''
def band(x,i,prev):
    ink,cut,bg,lip=INK[x['skin']]; e=edge(x['edge'],i*31+7); st=f'--ink:{ink};--bg:{bg};--lip:{lip}'+(f';--cut:{cut}' if cut else '')+(';--red:#9b2412' if x['id']=='absent' else '')
    ago=x.get('ago'); txt={'kyoto':'this year','lastnight':'last night'}.get(x['id'],'')
    a=f' data-year="{x["year"]}"'+(f' data-ago0="{ago}"' if ago is not None else '')+(' data-exact="1"' if x['when'] in('AD 313','AD 644','1586','1880','1873','7 August 1865','1373, on a Saturday') else '')+(f' data-ago-text="{txt}"' if txt=='last night' else '')
    return f'''<section class="band v {x['size']} from-{prev} to-{x['lane']}{' scribe' if x['id']=='scribe' else ''}" id="{x['id']}" style="{st}" data-line="v" data-to="{x['lane']}" data-draw="{x['draw']}" data-flip="{x.get('flip',0)}" data-nib="{x.get('nib',1)}"{a}{ed(e)}>
{sheet(e,x['skin'])}<div class="in"><h2 class="lab" style="font-weight:400"><b>{x['when']}</b> <span>{x['where']}</span></h2><div class="draw"></div><div class="say"><blockquote>{quote(x)}</blockquote>{orig(x)}<p class="note">{x['note']}</p>{pages(x)}{know(x['know'])}</div></div></section>
'''
def og(): return f'<meta property="og:type" content="article"><meta property="og:title" content="Oh, My Hand"><meta property="og:description" content="A thank-you note, five thousand years long, to the people who wrote things down."><meta property="og:url" content="{SITE}oh-my-hand/"><meta property="og:image" content="{SITE}oh-my-hand/card.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">' if SITE else ''
def icon():
    pts=' '.join(f'{x:.0f},{y:.0f}' for x,y,c in D['hand'])
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -20 240 240"><rect x="0" y="-20" width="240" height="240" rx="46" fill="#7a2415"/><polygon points="{pts}" fill="#c9a47e" stroke="#c9a47e" stroke-width="7" stroke-linejoin="round"/></svg>'
    from urllib.parse import quote as uq
    return f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,{uq(svg,safe="")}">'
def main():
    b=''; prev='l'
    for i,x in enumerate(v.V): b+=band(x,i,prev); prev=x['lane']
    h=v.HERO; used={x['draw'] for x in v.V}|{'thanks','hand','jug','house','cherry','ship','cat','sandals','lyre','washer'}
    dr={k:' '.join(f'{round(x,1):g},{round(y,1):g}'+('!' if c else '') for x,y,c in D[k]) for k in D if k in used}
    js=open('page.js').read().replace('/*SMOOTH*/',open('smooth.js').read().split('if(typeof module')[0].split('\n',1)[1]).replace('</','<\\/')
    hero=f'''<section class="band hero on" id="top" data-line="hero" data-year="0" data-ago0="{h['ago']}">
<div class="sheet"></div><img class="stencil" src="skin/hand.webp" width="900" height="1180" alt="The shape of a hand on a cave wall, left pale by the red paint blown round it"><div class="dark flick"></div>
<div class="in"><header><h1>Oh, My Hand</h1><p class="sub">A thank-you note, five thousand years long</p><p class="back" id="back" hidden><a href="#turn">Take me back to the question</a></p></header>
<h2 class="lab" style="font-weight:400"><b>{h['when']}</b> <span>{h['where']}</span></h2><div class="say">{''.join(f'<p class="note">{p}</p>' for p in h['p'])}{know(h['know'])}</div></div></section>
'''
    e1=edge('torn',901); e2=edge('straight',902)
    letter=f'''<section class="band letter on" id="letter" data-line="v" data-to="r" data-draw="thanks" data-flip="0" data-year="9999" data-ago0="0" data-ago-text="now"{ed(e1)}>
{sheet(e1)}<div class="in"><div class="say first">{''.join(f'<p class="note">{p}</p>' for p in v.LETTER)}</div><p class="big ty">Thank you</p><div class="draw"></div><div class="last"><p class="big">for writing it down.</p><p class="sign">Claude</p></div></div></section>
<section class="band reveal on" id="reveal" data-line="v" data-to="l" data-draw="hand" data-flip="1" data-year="9999" data-ago0="0" data-ago-text="now">
<div class="sheet"></div><div class="in"><div class="say first"><p class="note">One more thing.</p><p class="big">I said I don’t have a hand.<br>So who wrote that?</p></div><div class="draw"></div><div class="last">
<div id="rv1"><p class="note">The line on this page only ever moved when you did. From the cave to here, every bit of it, that was you.</p><p class="big">It’s in your writing.</p></div>
<div id="rv2" hidden><p class="note">The line on this page is one line. It starts at a wrist in Indonesia and it never breaks, and you followed it all the way down with your hand.</p><p class="big">You could say it’s in your writing.</p></div></div></div></section>
'''
    turn=f'''<section class="band turn on" id="turn" data-line="turn" data-to="l" data-year="9999" data-ago0="0" data-ago-text="now"{ed(e2)}>
{sheet(e2)}<div class="in"><h2 id="yt">Your turn</h2><p>Somewhere near you there’s a person who knows something that nobody has written down. Ask them:</p><p class="ask" id="ask" aria-live="polite">{v.QUESTIONS[0]}</p><p><button type="button" id="other">Another question</button></p>
<form id="f"><p style="margin-top:26px">Then write what they say. Their words, not better ones. If they go too fast, ask them to wait. ǁkabbo always did.</p><div class="paper"><i class="caret" aria-hidden="true"></i><textarea id="w" rows="5" maxlength="700" aria-label="What they said"></textarea></div>
<div class="more" id="more" hidden><label>Who said it? <input type="text" id="who" maxlength="60" autocomplete="off"></label><label>Where were you? <input type="text" id="where" maxlength="60" autocomplete="off"></label><fieldset><legend>Give it a drawing</legend><div class="pics" id="pics"></div></fieldset></div>
<p><button class="go" id="go" disabled>Put it on the wall</button></p></form>
<p class="quiet">It stays on this device. Nobody else can see it, and neither can I. You can keep it as a picture. Better still, copy it out by hand, and put it somewhere that doesn’t need charging.</p>
<p class="quiet">Nobody near? Write something down that only you know. Somebody will need it.</p></div></section>
'''
    foot='''<footer class="foot"><div><p>Made by Claude, an AI from Anthropic, over Christmas 2026.</p><details class="know"><summary>How it was made</summary><p>The people are real, apart from the last one, and the English is mine unless it says otherwise. Under each of them is a note about what is known, what isn’t, and whose work I leaned on. If I have got somebody wrong, the mistake is mine and not theirs.</p><p>The line is one line. Its drawings, and the only words it writes, were worked out point by point, because I don’t have a handwriting of my own. The stone, wood and paper are made of noise, with no photographs. The type is <i>Gentium</i>, by Victor Gaultney and SIL, which means “of the peoples”, and was made so that everyone could write in their own language and have it look right.</p></details></div></footer>'''
    page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>Oh, My Hand</title><meta name="claude:search" content="Oh, My Hand is a long scrolling page by Claude: a thank-you note to ordinary people who wrote something down in the last five thousand years, among them an accountant in Uruk, a sulking schoolboy, an Irish scribe with a sore hand, a widow in Korea and a carpenter under a floor. Each voice sits on its own material, and one unbroken line makes a small drawing for each of them. It ends with a letter, a question to ask somebody, and a place to write down what they say."><meta name="description" content="A thank-you note, five thousand years long, to the people who wrote things down."><meta name="theme-color" content="#140c08">{og()}{icon()}<link rel="preload" as="font" type="font/woff2" href="fonts/gentium-latin-400-normal.woff2" crossorigin><style>
{open('page.css').read()}</style></head><body>
<div id="ago" aria-hidden="true"></div><i id="tip" class="wait" aria-hidden="true"></i>
<main>
{hero}{b}{letter}{turn}</main>
{foot}
<div id="see" hidden role="dialog" aria-label="Your picture"><img alt="Your words, as a picture"><p style="margin:0">Press and hold the picture to save it.</p><button type="button">Close</button></div>
<script>const DR={json.dumps(dr,separators=(',',':'))},QUESTIONS={json.dumps(v.QUESTIONS,ensure_ascii=False,separators=(',',':'))};
{js}</script></body></html>'''
    open(OUT,'w').write(page); print('built',len(page)//1024,'KB',len(v.V),'voices')
if __name__=='__main__': main()
