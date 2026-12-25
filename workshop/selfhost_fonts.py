# Replaces a page's Google Fonts link with font files kept beside the page. The files are the ones @fontsource distributes, not changed.
# python3 selfhost_fonts.py <cache folder> piece [piece ...]      ('.' is the shelf itself)
import re,sys,os,json,glob,shutil,subprocess,html
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..')); CACHE=sys.argv[1]; os.makedirs(CACHE,exist_ok=True)
SLUG=lambda f:f.lower().replace(' ','-')
def pkg(fam):
    s=SLUG(fam); d=f'{CACHE}/{s}'
    if not os.path.isdir(d+'/files'):
        subprocess.run(['npm','pack',f'@fontsource/{s}@5'],cwd=CACHE,check=True,capture_output=True); t=glob.glob(f'{CACHE}/fontsource-{s}-[0-9]*.tgz')[0]; os.makedirs(d,exist_ok=True); subprocess.run(['tar','xzf',t,'-C',d,'--strip-components=1'],check=True); os.remove(t)
    return d
def rng(s): return [(int(a,16),int(b or a,16)) for a,b in re.findall(r'U\+([0-9A-Fa-f]+)(?:-([0-9A-Fa-f]+))?',s)]
def want(url):
    o=[]
    for f in re.findall(r'family=([^&]+)',html.unescape(url)):
        fam,_,ax=f.replace('+',' ').partition(':'); ws=[]
        if not ax: ws=[(0,400)]
        else:
            keys,vals=ax.split('@'); keys=keys.split(',')
            for v in vals.split(';'):
                p=dict(zip(keys,v.split(','))); ws.append((int(p.get('ital',0)),int(p.get('wght','400').split('..')[0])))
        o.append((fam,sorted(set(ws))))
    return o
def do(piece,page='index.html',src=None):
    d=os.path.join(ROOT,piece); f=src or os.path.join(d,page); s=open(f).read(); m=re.search(r'https://fonts\.googleapis\.com/css2\?[^"\'\s>]+',s)
    if not m: print(piece,'nothing to do'); return
    fams=want(m[0]); text=''.join(open(x,errors='ignore').read() for x in glob.glob(d+'/*.html')+glob.glob(d+'/*.js')+([src] if src else [])); used={ord(c) for c in text+''.join(chr(int(x)) for x in re.findall(r'&#(\d+);',text))}
    out=os.path.join(d,'fonts'); css=[]; lic=[]; tot=0
    os.makedirs(out,exist_ok=True)
    for fam,ws in fams:
        p=pkg(fam); s2=SLUG(fam); uni=json.load(open(p+'/unicode.json')); lic.append((fam,open(p+'/LICENSE').read()))
        latin=rng(uni.get('latin','')); inl=lambda c:any(a<=c<=b for a,b in latin)
        for it,w in ws:
            st='italic' if it else 'normal'
            for sub,ur in uni.items():
                R=rng(ur)
                if sub!='latin' and not any(any(a<=c<=b for a,b in R) and not inl(c) and c>0xff for c in used): continue
                n=f'{s2}-{sub.strip("[]")}-{w}-{st}.woff2'; q=f'{p}/files/{n}'
                if not os.path.exists(q): print('   missing',n); continue
                shutil.copy(q,out+'/'+n); tot+=os.path.getsize(q)
                css.append(f"@font-face{{font-family:'{fam}';font-style:{st};font-weight:{w};font-display:swap;src:url({n}) format('woff2');unicode-range:{ur.replace(' ','')}}}")
    body=''.join(f'{fam}\n    {l.strip().splitlines()[0][:300]}\n' for fam,l in lic); ofl=lic[0][1]; i=ofl.find('This Font Software is licensed')
    open(out+'/LICENSES.txt','w').write('The fonts on this page, as distributed by fontsource.org, not changed.\n\n'+body+'\n'+(ofl[i:] if i>=0 else ofl))
    s=re.sub(r'<link[^>]*rel="?preconnect"?[^>]*(?:googleapis|gstatic)[^>]*>\s*','',s); s=re.sub(r'<link[^>]*(?:googleapis|gstatic)[^>]*rel="?preconnect"?[^>]*>\s*','',s)
    s,k=re.subn(r'<link[^>]*fonts\.googleapis\.com/css2[^>]*>',lambda _:'<link rel="stylesheet" href="fonts/fonts.css">',s,count=1)
    open(out+'/fonts.css','w').write('\n'.join(css)+'\n')
    left=len(re.findall(r'googleapis|gstatic',s)); open(f,'w').write(s); print(piece.ljust(24),len(css),'files',tot//1024,'KB','| replaced',k,'| left',left)
if __name__=='__main__':
    for a in sys.argv[2:]:
        do(a)
        # two pages are generated: change their sources too
        for src in {'two-dozen-clues':['workshop/two-dozen-clues/tpl.html'],'the-wrong-line':['workshop/the-wrong-line/build.py']}.get(a,[]): do(a,src=os.path.join(ROOT,src))
