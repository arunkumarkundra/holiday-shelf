"""Turns pieces.py into what the page uses: soft-pedal/music.js (when each note is played, and how) and soft-pedal/scores/ (the engraving, narrow and wide).
Needs verovio (pip install verovio). python3 build.py"""
import json,random,re,os,sys
import verovio
from score import *
OUT='../../soft-pedal/'
def lin(pts,x):
    if x<=pts[0][0]: return pts[0][1]
    for (a,u),(b,v) in zip(pts,pts[1:]):
        if x<=b: return u+(v-u)*(x-a)/(b-a)
    return pts[-1][1]
def play(p):
    N,blen,n=notes(p); V,_,_=load(p); rnd=random.Random(p['id']); B=float(blen)
    q=p['bpm']*(1.5 if p['meter']==(6,8) else 1)/60 # quarter notes a second
    step=1/16; T=[0.]; tot=int(n*B/step)
    for i in range(tot+1):
        x=i*step/B+1; b=min(n,int(x)); v=lin(p['slow'],x)*(.62 if b in p['fermata'] else 1); T.append(T[-1]+step/(q*v))
    at=lambda t:(lambda f,k:T[k]+(T[min(k+1,len(T)-1)]-T[k])*(f-k))(float(t)/step,int(float(t)/step))
    # where each note stands in its slur
    ph={}
    for (s,l),bars in V.items():
        run=None
        for e in (e for b in bars for e in b):
            if 'p' not in e: continue
            if e['slS']: run=[]
            if run is not None:
                run.append([x['id'] for x in e['p']])
                if e['slE']:
                    for k,ids in enumerate(run):
                        for i in ids: ph[i]=k/max(1,len(run)-1)
                    run=None
    tune=2 if p.get('tune')=='lh' else 1; R=[]
    for z in N:
        same=[y for y in N if y['t']==z['t'] and y['s']==z['s']]; top=z['m']==max(y['m'] for y in same); x=float(z['t'])/B+1; pos=float(z['t']%blen)
        v=lin(p['vel'],x)
        if p['id']=='cats': v*=1 if z['s']==1 else .8
        elif p['id']=='dishes' and z['s']==2 and z['l']==1 and z['ids'][0] in ph: v*=.95 # the left hand has its own turn
        elif z['s']==tune and top and z['l']==1: v*=1
        elif p['id']=='rain' and z['s']==1: v*=.62 if z['m']<76 else .7
        else: v*=.5
        if z['ids'][0] in ph: u=ph[z['ids'][0]]; v*=.93+.14*(1-abs(2*u-1.1)) if u<1 else .82
        v*=1.05 if pos==0 else .95 if pos%1 else 1; v*=1+rnd.uniform(-.04,.04)
        a=at(z['t'])+rnd.uniform(-.007,.007)+(0 if z['s']==tune or p['id'] in('cats',) else .010)
        wide=len(same)>1 and max(y['m'] for y in same)-min(y['m'] for y in same)>12
        if wide: a-=.075*sorted((y['m'] for y in same),reverse=True).index(z['m'])
        b0=int(z['t']//blen); ped=p['pedal']=='bar' or p['pedal'][0]<=b0+1<=p['pedal'][1]
        end=at(z['t']+z['d'])
        if ped:
            last=int((z['t']+z['d']-Fr(1,64))//blen); e2=at(min((last+1)*blen,n*blen))+.07; end=max(end,e2)
        elif z['st']: end=a+.17
        else: end+=.03
        if z['t']+z['d']>=n*blen or b0+1==n: end=at(n*blen)+2.4
        R.append([round(max(0,a),3),round(end-a,2),z['m'],z['s'],round(v,3),z['ids'],z['bar'],round(at(z['t']+z['d'])-at(z['t']),3)])
    off=max(0,-min(r[0] for r in R)); R.sort(key=lambda r:r[0])
    return dict(id=p['id'],title=p['title'],bars=[round(at(i*blen),3) for i in range(n+1)],end=round(at(n*blen)+2.6,2),n=R)
def engrave(p,w,scale,name):
    tk=verovio.toolkit(False); tk.setResourcePath(os.path.join(os.path.dirname(verovio.__file__),'data'))
    tk.setOptions(dict(pageWidth=w,pageHeight=60000,scale=scale,adjustPageHeight=True,header='none',footer='none',breaks='auto',pageMarginLeft=45,pageMarginRight=10,pageMarginTop=30,pageMarginBottom=20,spacingSystem=8,svgViewBox=True,svgRemoveXlink=True))
    assert tk.loadData(mei(p)); s=tk.renderToSVG(1)
    s=re.sub(r'<desc>.*?</desc>|<title[^>]*>.*?</title>','',s,flags=re.S); s=re.sub(r'\n\s*','\n',s); s=s.replace(' color="black"',''); open(f'{OUT}scores/{p["id"]}-{name}.svg','w').write(s); return len(s)
if __name__=='__main__':
    os.makedirs(OUT+'scores',exist_ok=True); J=[]
    for p in P:
        d=play(p); J.append(d); print(p['id'],'notes',len(d['n']),'seconds',d['end'],'vel',min(x[4] for x in d['n']),max(x[4] for x in d['n']),[engrave(p,900,40,'narrow'),engrave(p,1700,40,'wide')])
    print('all',sum(d['end'] for d in J)); open(OUT+'music.js','w').write('// made by workshop/soft-pedal/build.py\nconst MUSIC='+json.dumps(J,separators=(',',':'))+';\n')
