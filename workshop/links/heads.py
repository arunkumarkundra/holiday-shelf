#!/usr/bin/env python3
# Puts one block in the head of every page: the icon for the tab, and what a chat shows when somebody sends the link.
# Run it again after any change; each page always gets exactly one. `python3 heads.py`, or with folder names.
# Oh, My Hand makes its own (workshop/oh-my-hand/build.py). If the site ever moves, change SITE here and there.
import re,sys,os,json,html
from urllib.parse import quote
from icons import ICONS
SITE='https://arunkumarkundra.github.io/holiday-shelf/'
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
OWN={'oh-my-hand'}
def items():
    s=open(f'{R}/shelf/items.js').read()
    return {u.strip('/'):(t,i,d) for t,i,u,d in re.findall(r"\{t:'([^']*)',i:'([^']*)',(?:gift:\d,)?u:'([^']*)',d:'([^']*)'",s)}
def block(d):
    I=items(); t,i,x=I.get(d,('The Holiday Shelf','shelf','Somebody gave Claude some time for Christmas. Games, music, stories, a crossword, a train at night.'))
    s=open(f'{R}/{d}/index.html').read(); s=re.sub(r'<!--link-->.*?<!--/link-->\n?','',s,flags=re.S)
    m=re.search(r'<meta name="description" content="([^"]*)"',s); x=html.unescape(m[1]) if m else x
    e=lambda v:html.escape(v,quote=True); u=SITE+(d+'/' if d else '')
    b=('' if m else f'<meta name="description" content="{e(x)}">')+f'<link rel="icon" href="data:image/svg+xml,{quote(ICONS[d],safe="/:= ,;()")}">'.replace('"data','"data')
    b+=f'<meta property="og:type" content="website"><meta property="og:site_name" content="The Holiday Shelf"><meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(x)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{SITE}shelf/cards/{i}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
    a=re.search(r'<link rel="stylesheet" href="(\.\./)?fonts/fonts\.css">',s); assert a,d
    return s[:a.start()]+f'<!--link-->{b}<!--/link-->\n'+s[a.start():]
if __name__=='__main__':
    D=sys.argv[1:] or [d for d in ICONS]
    for d in D:
        if d in OWN: continue
        n=block(d); open(f'{R}/{d}/index.html','w').write(n)
    print(len(D),'pages')
