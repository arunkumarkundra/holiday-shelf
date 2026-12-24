import json,sys,subprocess,os,math,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
from tides import *; E=json.load(open('events.json')); DPS,ev=E['DPS'],E['ev']; PRE,ENDS,TOTAL,LATE=5.,257.2,277.2,.34; W,H,FPS=1080,1350,30
F=lambda n,s:ImageFont.truetype(n,s); rng=np.random.default_rng(5); T0=dt.datetime(1938,12,1)
# daily height of the evening-side high water: this IS the sea's outline
if not os.path.exists('env.npy'):
    D0=dt.date(1937,12,1); out=[]
    for i in range(15500): out.append(max(h for _,h in highs(D0+dt.timedelta(days=i)))) 
    from scipy.ndimage import gaussian_filter1d as G; np.save('env.npy',G(np.array(out,np.float32),.9))
env=np.load('env.npy'); mean,dev=env.mean(),np.abs(env-env.mean()).max(); OFF=(dt.date(1938,12,1)-dt.date(1937,12,1)).days
def surf(day,x): d=np.clip(day+x+OFF,0,len(env)-1.01); i=d.astype(int); f=d-i; f=f*f*(3-2*f); return (env[i]*(1-f)+env[i+1]*f-mean)/dev
Y,X=np.mgrid[0:H,0:W].astype(np.float32); MX,MY,MR=560.,330.,58.
def lerp(a,b,t): return np.array(a,np.float32)*(1-t)+np.array(b,np.float32)*t
def sky(full):
    t=(Y/860).clip(0,1)[...,None]; c=(lerp((13,22,40),(52,78,104),0)*(1-t)+np.array((58,84,108),np.float32)*t) if full else (np.array((5,8,16),np.float32)*(1-t)+np.array((17,25,38),np.float32)*t)
    r=np.hypot(X-MX,Y-MY)
    if full: c=c+np.exp(-(r/230)**1.3)[...,None]*np.array((92,88,70),np.float32)
    im=np.zeros_like(c); n=130 if full else 620
    q=np.random.default_rng(8); 
    for _ in range(n):
        x,y,b=q.uniform(0,W),q.uniform(0,760),q.random()**3
        if math.hypot(x-MX,y-MY)>MR+(120 if full else 14): cv2.circle(im,(int(x*8),int(y*8)),int((.7+1.3*b)*8),tuple(float(v) for v in (np.array((255,250,235))*(.35+.65*b)*(.7 if full else 1))),-1,cv2.LINE_AA,3)
    im=np.maximum(c,c*.35+im)
    if full:
        a=np.clip(MR-r+.5,0,1)[...,None]; tex=np.zeros((H,W),np.float32)
        for x,y,rx,ry in((-20,-22,16,14),(8,-24,11,10),(22,-10,13,10),(36,5,7,11),(-33,3,15,22),(-10,21,13,8),(26,13,7,6)): tex+=np.exp(-(((X-MX-x)/rx)**2+((Y-MY-y)/ry)**2)**2)
        im=im*(1-a)+a*(np.array((255,246,216),np.float32)*(1-.17*np.clip(cv2.GaussianBlur(tex,(0,0),2.2),0,1))[...,None])
    else:
        a=np.exp(-((r-MR)/1.1)**2)[...,None]*.30; im=im*(1-a)+a*np.array((150,165,180),np.float32); 
    return im
SK=[sky(False),sky(True)]
def poly(pts,sm=0):
    m=Image.new('L',(W*2,H*2)); ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in pts],fill=255); m=np.asarray(m.resize((W,H),Image.LANCZOS)).astype(np.float32)/255; return cv2.GaussianBlur(m,(0,0),sm) if sm else m
isl=[(-10,905),(-10,815),(30,800),(70,792),(120,790),(165,800),(200,815),(232,840),(262,858),(300,868),(330,905)]
hs=[]; q=np.random.default_rng(4)
for i in range(9): x=18+i*20; y=802-10*math.sin(i/2.7); hs+= [[(x,y+10),(x+1,y-7),(x+7,y-13),(x+13,y-6),(x+13,y+10)]]
hut=[(268,868),(268,838),(281,826),(294,838),(294,868)]
hill=[(1090,960),(700,960),(742,900),(780,872),(820,858),(850,820),(900,770),(960,735),(1030,715),(1090,705)]; quay=[(700,960),(700,884),(800,878),(800,960)]
IS=np.maximum.reduce([poly(isl),poly(hut)]+[poly(p) for p in hs]); HL=np.maximum(poly(hill),poly(quay)); town=[]
for _ in range(26):
    x=q.uniform(850,1070); top=np.interp(x,[820,850,900,960,1030,1090],[858,820,770,735,715,705]); town.append((x,top+q.uniform(14,110),q.uniform(.4,1)))
WIN=(872,812); HUTL=(281,848)
def base(k):
    f=k==1; im=SK[k].copy(); 
    for M,c in((IS,(17,26,38) if f else (5,8,13)),(HL,(14,21,31) if f else (4,7,12))): im=im*(1-M[...,None])+np.array(c,np.float32)*M[...,None]
    return im
BS=[base(0),base(1)]
LAY=[(862,.30,5,1.9,0),(892,.55,9,3.0,40),(935,1.0,15,4.6,0),(1040,1.7,24,7.4,90),(1175,2.7,36,11.5,200)]   # y, speed factor(unused), amp, px per day, phase
WC=[[(12,19,32),(11,18,30),(9,15,26),(7,12,21),(5,9,16)],[(38,60,82),(31,52,74),(25,44,65),(18,34,53),(11,23,39)]]
COLS=np.arange(W,dtype=np.float32)
def glow(im,x,y,r,c,a):
    if a<=.01: return
    z=int(r*4); x0,y0=int(x)-z,int(y)-z; yy,xx=np.mgrid[y0:y0+2*z+1,x0:x0+2*z+1]; ok=np.s_[max(0,-y0):min(2*z+1,H-y0),max(0,-x0):min(2*z+1,W-x0)]; g=(np.clip(np.exp(-(np.hypot(xx-x,yy-y)/r)**1.25)-.004,0,1)*a)[ok][...,None]*np.array(c,np.float32); s=np.s_[max(0,y0):max(0,y0)+g.shape[0],max(0,x0):max(0,x0)+g.shape[1]]; im[s]+=g
def spot(im,x,y,r,c,a):
    if a>.01 and 10<x<W-10: b=im[int(y)-9:int(y)+10,int(x)-9:int(x)+10]; yy,xx=np.mgrid[int(y)-9:int(y)+10,int(x)-9:int(x)+10]; m=(np.clip(r-np.hypot(xx-x,yy-y)+.5,0,1)*a)[...,None]; b[:]=b*(1-m)+np.array(c,np.float32)*m
def sm(t,a,b): k=min(1,max(0,(t-a)/(b-a))); return k*k*(3-2*k)
cache={}
def label(key,items,h):
    if key not in cache:
        im=Image.new('L',(W,h)); d=ImageDraw.Draw(im)
        for it in items:
            if it[0]=='line': d.line(it[1:5],fill=255,width=it[5])
            else: s,f,x,y,an=it; d.text((x,y),s,font=f,fill=255,anchor=an)
        cache[key]=np.asarray(im).astype(np.float32)/255
    return cache[key]
def paste(im,L,y,a,c=(255,246,222)):
    y=int(round(y)); y0,y1=max(0,y),min(H,y+L.shape[0])
    if a<=.01 or y1<=y0: return
    m=(L[y0-y:y1-y]*a)[...,None]; im[y0:y1]=im[y0:y1]*(1-m)+np.array(c,np.float32)*m
osr,osi,osb=F('os.ttf',46),F('osi.ttf',46),F('osb.ttf',46)
WD={'Mon':'Monday','Tue':'Tuesday','Wed':'Wednesday','Thu':'Thursday','Fri':'Friday','Sat':'Saturday','Sun':'Sunday'}
def row(e):
    if e.get('none'): return label(e['y'],[(str(e['y']),osb,130,34,'lm'),('no night',osi,280,34,'lm')],68)
    return label(e['y'],[(str(e['y']),osb,130,34,'lm'),(f"{WD[e['wd']]} {e['d']} Dec.",osr,280,34,'lm'),(e['true'],osr,765,34,'rm'),('line',672,38,772,33,3),(e['book'],osi,880,36,'rm')],68)
CAP=[(8.6,13.6,'The low note is the sea. One year lasts six seconds.'),(18.6,24.2,'A quick bell for the true tide. An answer, always a little late.'),(32.8,38.8,'Each full Moon is a high note. Each dark Moon is a low one.'),(39.6,45.6,'When one of them comes near, the other draws away.'),(54.6,60.4,'Some years the tide would not allow it.'),(202.0,207.6,'In April 1969 the low voice stops.')]
cf=F('k400.ttf',34)
def frame(t):
    day=(t-PRE)*DPS; cur=None; k=0.; vis=0.
    past=[e for e in ev if t>=PRE+e['s']-1.1]; 
    # moon state: 1 full, 0 dark; blends in just before each December
    st=1.0; 
    for i,e in enumerate(past):
        v=.5 if e.get('none') else float(e['full']); a=sm(t,PRE+e['s']-1.1,PRE+e['s']-.1); st=st*(1-a)+v*a
    im=(BS[0]*(1-st)+BS[1]*st).astype(np.float32)
    e=past[-1] if past else None; u=t-PRE-e['s'] if e else -9; on=e and not e.get('none')
    if on:
        war=e['y']<1946; 
        if u<.25:     # the last train, along the shore, stopping as the bell rings
            z=min(1,(u+1.1)/1.1); x0=1090-(1-(1-z)**2)*235
            for j in range(5): spot(im,x0+j*15,846,3.2,(120,150,205) if war else (255,214,140),(.55 if war else .95)*min(1,(u+1.1)/.2)*min(1,(.25-u)/.25+.0))
    if t>PRE+ev[0]['s']+20 or not ev:
        pass
    for x,y,b in town:
        lit=0 if (e and e['y']<1945) or t<PRE+3 else .55*b*(1 if t>PRE+ev[6]['s'] else 0); spot(im,x,y,1.7,(255,205,130),lit)
    late=LATE; D=3.0
    if on and e['y']>=1940:
        a=sm(u,-.5,0)*(1-sm(u,late+D+.35,late+D+.6)); spot(im,*WIN,3.4,(255,226,160),a); glow(im,*WIN,17,(120,88,36),a)
    if on:
        a=sm(u,late+D-.25,late+D+.25)*(1-.75*sm(u,late+D+.8,late+D+2.2)); a*=1-sm(t,TOTAL-5,TOTAL-2)*0; spot(im,*HUTL,3.6,(255,224,150),a); glow(im,*HUTL,34,(190,130,48),a)
    Yv=Y[:,0]
    for n,(y0,_,amp,ppd,phs) in enumerate(LAY):
        s=y0-amp*surf(day,(COLS-540+phs)/ppd); top=int(y0-amp-3); A=np.clip(Y[top:]-s[None]+.5,0,1)[...,None]; c=lerp(WC[0][n],WC[1][n],st); dp=np.clip((Y[top:]-s[None])/230,0,1)[...,None]; im[top:]=im[top:]*(1-A)+(c*(1-.45*dp))*A
        cr=np.exp(-((Y[top:]-s[None]-1.2)/1.5)**2)*(.05+st*(.10+.95*np.exp(-((COLS-MX)/(46+34*n))**2)))[None]; im[top:]+=cr[...,None]*np.array((205,196,160),np.float32)
        if n==0 and on and u>late+D-.25: a=sm(u,late+D-.25,late+D+.25)*(1-.75*sm(u,late+D+.8,late+D+2.2)); glow(im,HUTL[0],880,16,(80,52,18),a)
        if n==1 and on:
            z=(u-late)/D; z=0 if u<0 else min(1,max(0,z)); z=z*z*(3-2*z); bx=690-(690-322)*z; vis=sm(u,-.6,-.2)*(1-sm(u,late+D+.9,late+D+1.5))
            by=LAY[2][0]-LAY[2][2]*.5*float(surf(day,np.array([(bx-540)/LAY[2][3]],np.float32))[0])-14
            if vis>.01:
                p=Image.new('L',(140,80)); d=ImageDraw.Draw(p); d.polygon([(10,44),(126,44),(114,66),(26,66)],fill=255); d.rectangle((82,22,106,46),fill=255); p=np.asarray(p.resize((70,40),Image.LANCZOS)).astype(np.float32)/255*vis; b=im[int(by)-22:int(by)+18,int(bx)-35:int(bx)+35]; b[:]=b*(1-p[...,None])+np.array((6,9,14),np.float32)*p[...,None]
                n_=2 if e['who'] in('WT','TB') else 1
                if e['y']==1939 and u<0: n_=1
                for j in range(n_): x=bx-14+j*13; spot(im,x,by-5,3.3,(255,220,150),vis*sm(u,-.35 if j else -.05,.0 if j else .25)); glow(im,x,by-5,13,(105,70,26),vis*sm(u,-.1,.3))
    # the page of tables
    idx=len(past)-1
    if past and t<PRE+ev[-1]['s']+3.2:
        a=sm(u,-.25,.12) if on else sm(u,-.1,.4)
        for back in range(0,5):
            i=idx-back
            if i<0: break
            yy=236-(back+a-1)*56 if back else 236; al=a if back==0 else max(0,(1-(back+a-1)*.27))*.62
            paste(im,row(ev[i]),yy-34-60,al*(.55 if ev[i].get('none') else 1))
    if t>PRE+ev[-1]['s']+.2:      # 1978: a slip of paper
        z=sm(t,PRE+ev[-1]['s']+LATE,PRE+ev[-1]['s']+LATE+2.0); a=min(1,z*3)*(1-sm(t,TOTAL-4.2,TOTAL-2.4)); yy=470+90*z; L=label('slip',[('ERRATUM.',F('osb.ttf',34),540,44,'mm'),('14 December, evening.',F('os.ttf',38),540,96,'mm'),('For 7.48 read 8.08.',F('os.ttf',38),540,146,'mm')],190); m=np.zeros((190,W),np.float32); m[:,310:770]=1; paste(im,m,yy,a,(246,238,216)); paste(im,L,yy,a,(28,24,20))
    a=sm(t,.8,2.2)*(1-sm(t,7.0,8.2)); paste(im,label('t1',[('As Given in the Tables',F('os.ttf',82),540,60,'mm'),('Forty years of tide in Carrow harbour,',F('osi.ttf',38),540,140,'mm'),('played 4.9 million times too fast',F('osi.ttf',38),540,188,'mm')],230),470,a)
    for p,q_,s in CAP: paste(im,label(s,[(s,cf,540,30,'mm')],64),1262,.9*sm(t,p,p+.7)*(1-sm(t,q_-.7,q_)))
    f=sm(t,0,1.6)*(1-sm(t,TOTAL-2.6,TOTAL-.3)); return np.clip(im*f,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='stills':
        ts=[4,PRE+ev[0]['s']+1.6,PRE+ev[7]['s']+1,PRE+ev[8]['s']+3.6,PRE+ev[30]['s']+1.9,PRE+ev[36]['s']+1.7,PRE+ev[-1]['s']+4]; import time; t0=time.time(); fr=[frame(t) for t in ts]; print('s per frame',(time.time()-t0)/len(ts)); cv2.imwrite('sheet.jpg',np.hstack([cv2.resize(f[...,::-1],(432,540),interpolation=cv2.INTER_AREA) for f in fr])); cv2.imwrite('one.jpg',fr[5][...,::-1])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace('tmp_'+o,o)
