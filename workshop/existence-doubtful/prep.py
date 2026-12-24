# Makes existence-doubtful/sea-data.js from two public sources:
#   coast: Natural Earth 1:50m land (public domain), ne_50m_land.geojson from github.com/nvkelso/natural-earth-vector
#   heights and depths: NOAA ETOPO at half a degree, as shipped in the R package oce (topoWorld.rda), read with the Python package rdata
# usage: python3 prep.py <folder with the two files>
import json,math,sys,os,warnings; warnings.filterwarnings('ignore')
import numpy as np, rdata
src=sys.argv[1]; out=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','existence-doubtful','sea-data.js')
# one printable character for -44..44 (no backslash, backtick or dollar), a tilde before anything larger
AB='!#'+''.join(chr(c) for c in range(37,126) if c not in(92,96)); assert len(AB)==89
def one(v): return AB[v+44]
def big(v): v+=352484; return AB[v//7921]+AB[v//89%89]+AB[v%89]          # -352484..352484
def pack(v): return one(v) if abs(v)<=44 else '~'+big(v)
# ---- coast ----
Q=.04; merc=lambda a:math.degrees(math.log(math.tan(math.pi/4+math.radians(max(-80,min(84.9,a)))/2)))
def dp(P,tol):
    keep=[False]*len(P); keep[0]=keep[-1]=True; S=[(0,len(P)-1)]
    while S:
        a,b=S.pop(); x0,y0=P[a]; x1,y1=P[b]; L=math.hypot(x1-x0,y1-y0); m=0;k=-1
        for i in range(a+1,b):
            x,y=P[i]
            d=abs((x1-x0)*(y0-y)-(x0-x)*(y1-y0))/L if L>1e-9 else math.hypot(x-x0,y-y0)
            if d>m: m=d;k=i
        if m>tol: keep[k]=True; S+= [(a,k),(k,b)]
    return [p for p,q in zip(P,keep) if q]
G=json.load(open(src+'/ne_50m_land.geojson')); rings=[]
for f in G['features']:
    g=f['geometry']; polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for po in polys:
        for r in po:
            P=[(x,merc(y)) for x,y in r]; xs=[p[0] for p in P]; ys=[p[1] for p in P]
            if max(max(xs)-min(xs),max(ys)-min(ys))<.12: continue
            i=max(range(len(P)),key=lambda i:math.hypot(P[i][0]-P[0][0],P[i][1]-P[0][1]))   # split a closed ring before thinning it
            S=dp(P[:i+1],.03)[:-1]+dp(P[i:],.03)
            if len(S)>=4: rings.append(S)
s=[];n=0
for r in rings:
    q=[(round(x/Q),round(y/Q)) for x,y in r]; q=[p for i,p in enumerate(q) if i==0 or p!=q[i-1]]
    if q[0]==q[-1]: q=q[:-1]
    if len(q)<3: continue
    t=big(len(q))+big(q[0][0])+big(q[0][1])
    for a,b in zip(q,q[1:]): t+=pack(b[0]-a[0])+pack(b[1]-a[1])
    s.append(t); n+=len(q)
coast=''.join(s)
# ---- heights ----
t=rdata.read_rda(src+'/topoWorld.rda')['topoWorld'].data; z=np.array(t['z']).astype(float).T    # rows south to north, columns west to east
step=20; q=np.round(z/step).astype(int); H,W=q.shape; o=[]
for j in range(H):
    for i in range(W):
        a=q[j,i-1] if i else (q[j-1,0] if j else 0); b=q[j-1,i] if j else a; p=(a+b)//2; o.append(pack(int(q[j,i]-p)))
topo=''.join(o)
open(out,'w').write("// Made by workshop/existence-doubtful/prep.py. Coast: Natural Earth (public domain). Heights and depths: NOAA ETOPO, half a degree, steps of 20 metres.\n"
 f"const SEA={{q:{Q},coast:String.raw`{coast}`,topo:String.raw`{topo}`}};\nif(typeof module!=='undefined')module.exports=SEA;\n")
print('rings',len(s),'points',n,'coast',len(coast),'topo',len(topo),'file',os.path.getsize(out))
