# Makes the surfaces. Everything is noise, grain and drawn fibres: no photographs. All tiles repeat without a seam.
import numpy as np, cv2, sys, os
OUT='../../oh-my-hand/skin'; os.makedirs(OUT,exist_ok=True)
N=900
def hexc(s): s=s.lstrip('#'); return np.array([int(s[i:i+2],16) for i in(0,2,4)],np.float32)
def noise(seed,beta=2,lo=1,hi=1e9,sx=1,sy=1,n=N):
    """spectral noise, mean 0 sd 1. sx>1 stretches along x, sy>1 along y"""
    r=np.random.default_rng(seed); f=np.fft.fftfreq(n)*n; fx,fy=np.meshgrid(f*sx,f*sy); k=np.hypot(fx,fy); k[0,0]=1
    a=k**(-beta/2); a[(k<lo)|(k>hi)]=0; a[0,0]=0
    z=np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*a).real.astype(np.float32); return z/z.std()
def light(h,ang=-120,s=1.):
    """slope lighting of a height map, lit from the upper left"""
    a=np.deg2rad(ang); gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2
    return -(gx*np.cos(a)+gy*np.sin(a))*s
def blur(z,s):
    k=int(s*3)*2+1; p=k; q=cv2.copyMakeBorder(z,p,p,p,p,cv2.BORDER_WRAP); return cv2.GaussianBlur(q,(k,k),s)[p:-p,p:-p]
def wrapdraw(fn,n=N,ss=1):
    """fn(img,dx,dy) draws once; called nine times so that shapes cross the edges"""
    m=np.zeros((n,n),np.uint8)
    for dx in(-n,0,n):
        for dy in(-n,0,n): fn(m,dx,dy)
    return m.astype(np.float32)/255
def dots(seed,count,r0,r1,squash=(1,1),val=(90,255),n=N):
    r=np.random.default_rng(seed); P=[(r.uniform(0,n),r.uniform(0,n),r.uniform(r0,r1)*r.uniform(*squash),r.uniform(r0,r1),r.uniform(0,180),int(r.uniform(*val))) for _ in range(count)]
    def f(m,dx,dy):
        for x,y,a,b,t,v in P:
            if -30<x+dx<n+30 and -30<y+dy<n+30: cv2.ellipse(m,(int((x+dx)*16),int((y+dy)*16)),(max(1,int(a*16)),max(1,int(b*16))),t,0,360,v,-1,cv2.LINE_AA,4)
    return wrapdraw(f,n)
def fibres(seed,count,length,width=1,curl=.15,dirn=None,spread=.3,val=(60,255),n=N):
    r=np.random.default_rng(seed); P=[]
    for _ in range(count):
        L=r.uniform(*length); a=r.uniform(0,2*np.pi) if dirn is None else np.deg2rad(dirn)+r.normal(0,spread); x,y=r.uniform(0,n,2); k=r.normal(0,curl); pts=[]; st=6
        for i in range(int(L/st)+1): pts.append((x,y)); x+=np.cos(a)*st; y+=np.sin(a)*st; a+=k*.1+r.normal(0,curl*.25)
        P.append((np.array(pts),int(r.uniform(*val)),width))
    def f(m,dx,dy):
        for p,v,w in P:
            q=p+[dx,dy]
            if q[:,0].max()<0 or q[:,0].min()>n or q[:,1].max()<0 or q[:,1].min()>n: continue
            cv2.polylines(m,[np.round(q*16).astype(np.int32)],False,v,w,cv2.LINE_AA,4)
    return wrapdraw(f,n)
def col(base,*layers):
    """base colour, then (map, colour) blends with map 0..1, or a bare map that lightens (+) and darkens (-)"""
    im=np.ones((base_n(layers),)*2+(3,),np.float32)*hexc(base)
    for l in layers:
        if isinstance(l,tuple): m,c=l; m=np.clip(m,0,1)[...,None]; im=im*(1-m)+hexc(c)*m
        else: im=im*(1+l[...,None])
    return im
def base_n(ls): l=ls[0]; return (l[0] if isinstance(l,tuple) else l).shape[0]
def save(name,im,q=62):
    im=np.clip(im,0,255).astype(np.uint8); p=f'{OUT}/{name}.webp'; cv2.imwrite(p,cv2.cvtColor(im,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_WEBP_QUALITY,q]); print(name,os.path.getsize(p)//1024,'KB',(im.reshape(-1,3).mean(0)).astype(int))
S={}
def skin(f): S[f.__name__]=f; return f
sm=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))

@skin
def clay():
    h=noise(1,2.6,2)*1.2+noise(2,1.6,30,400)*.35; pits=dots(3,420,.8,3.2,(.7,1.6)); finger=noise(4,3,2,30,sx=3)*.8
    return col('#c79a73',(sm(noise(5,2.4,1,9),-.2,1.8)*.35,'#b18561'),(sm(noise(6,2.4,1,9),.1,2)*.3,'#d9b28b'),light(h+finger,s=.12),light(-blur(pits,1.2)*7,s=.13),-pits*.09,noise(7,.4,150)*.012)
@skin
def clay2():
    h=noise(11,2.4,2)*1.2+noise(12,1.4,40,500)*.4; pits=dots(13,700,.6,2.4,(.7,1.8)); salt=sm(noise(14,1.6,6,200),1.3,2.6)
    return col('#a9a08b',(sm(noise(15,2.4,1,9),-.2,1.8)*.35,'#968b77'),(salt*.4,'#cfc8b6'),light(h,s=.12),light(-blur(pits,1.1)*6,s=.13),-pits*.08,noise(17,.4,150)*.012)
@skin
def earth():
    h=noise(21,2,4)*1.2+noise(22,1.2,60,500)*.6; peb=dots(23,260,1.5,6,(.6,1.3))
    return col('#4b382b',(sm(noise(24,2.2,1,12),0,2)*.5,'#3b2b21'),(sm(noise(25,2.2,2,20),.5,2.3)*.4,'#6a5240'),light(h,s=.10),light(blur(peb,1.4)*8,s=.10),noise(26,.3,120)*.03)
@skin
def limestone():
    h=noise(31,2.8,2)*1.3+noise(32,1.7,24,400)*.3; chips=sm(noise(33,3.4,2,26),1.45,1.62); fos=dots(34,260,.6,2.2,(.5,2))
    return col('#e9e0cd',(sm(noise(35,2.4,1,8),0,2)*.45,'#dccdaf'),(sm(noise(36,2.4,2,14),.7,2.4)*.3,'#cdbb9c'),light(h,s=.075),light(-blur(chips,2.2)*6,s=.10),-chips*.03,-fos*.07,noise(37,.3,200)*.010)
@skin
def granite():
    a=noise(41,.9,45,260); b=noise(42,.9,45,260); c=noise(43,.8,70,330); h=noise(44,2.4,2)*1.2
    return col('#474549',(sm(a,.6,1.2)*.55,'#6b676a'),(sm(b,1.0,1.6)*.55,'#7a6460'),(sm(c,1.1,1.6)*.6,'#2d2c31'),(sm(noise(45,2.4,1,8),.2,2)*.3,'#3f3d43'),light(h,s=.10),noise(46,.2,220)*.03)
@skin
def rose():
    h=noise(51,2.3,2)*1.2+noise(52,1.3,40,450)*.45; bed=noise(53,2.2,2,120,sx=7)
    return col('#d0a083',(sm(bed,.1,2)*.35,'#bd8465'),(sm(noise(54,2.4,1,9),.3,2)*.4,'#dfb79b'),(sm(noise(55,2,3,40),1.1,2.4)*.35,'#a86a50'),light(h,s=.085),noise(56,.3,160)*.022)
@skin
def palm():
    g=noise(61,1.5,3,400,sx=26); g2=noise(62,1.1,30,450,sx=40); rib=np.sin(np.arange(N)*2*np.pi*36/N)[:,None].repeat(N,1).astype(np.float32); fl=sm(noise(63,1.7,6,200,sx=9),1.4,2.6)
    return col('#cdb06c',(sm(g,0,2.2)*.4,'#b4934f'),(sm(-g,.3,2.4)*.35,'#dfc688'),g2*.022,rib*.014,(fl*.45,'#8a6733'),light(noise(64,2.6,1,20,sx=4)*2,s=.06))
@skin
def leafwood():
    y=np.arange(N)[:,None]; w=noise(71,2.8,1,8,sx=5)*.8; ph=(y/N*13+w*.55); ring=(np.sin(ph*2*np.pi)*.5+.5).astype(np.float32); g=noise(72,1.0,30,450,sx=34); por=fibres(73,900,(8,46),1,.01,0,.012,(60,200))
    return col('#6d4b35',(ring**3*.38,'#543726'),(sm(noise(74,2.4,1,8,sx=3),.2,2)*.35,'#81604a'),g*.035,-por*.10,light(noise(75,2.4,2,60,sx=5),s=.08))
@skin
def papyrus():
    y=noise(81,.9,12,300,sx=34); x=noise(82,.9,12,300,sy=34); s1=noise(83,.2,8,40,sx=60); s2=noise(84,.2,8,40,sy=60); f=fibres(85,170,(60,420),1,.02,0,.02,(70,220)); v=fibres(86,120,(60,420),1,.02,90,.02,(50,170))
    return col('#dcc08a',(sm(noise(87,2.4,1,8),.2,2)*.4,'#cba868'),s1*.020,s2*.015,y*.020,x*.013,-f*.13,-v*.08,(sm(noise(88,1.8,6,120,sx=5),1.5,2.6)*.4,'#a67f46'))
@skin
def oldpaper():
    laid=np.sin(np.arange(N)*2*np.pi*150/N)[:,None].repeat(N,1).astype(np.float32); f=fibres(91,520,(20,120),1,.35,None,.3,(40,160)); fl=noise(92,1.5,20,300)
    return col('#d3c9b7',(sm(noise(93,2.5,1,8),0,2)*.4,'#c2b49c'),(sm(noise(94,2.2,2,18),1.3,2.8)*.25,'#a9967a'),laid*.012,-f*.085,fl*.013,light(noise(95,2.6,2,40),s=.06))
@skin
def sandstone():
    bed=noise(101,2.1,2,160,sx=6); h=noise(102,2.2,3)*1.1+noise(103,1.0,80,450)*.6; var=sm(noise(104,2.3,1,10),.7,2.2)
    return col('#994026',(sm(bed,0,2.1)*.4,'#80331c'),(sm(-bed,.4,2.3)*.35,'#ab5232'),(var*.40,'#6b2a1c'),light(h,s=.095),noise(105,.2,180)*.035)
@skin
def mirror():
    h=noise(111,3,2)*1.5; cr=np.abs(noise(112,2.2,5,90)); cr=1-sm(cr,.0,.035); cr*=sm(noise(113,2.4,1,8),.1,1.2); sc=fibres(114,90,(30,190),1,.03,None,.3,(40,150))
    return col('#d8924e',(sm(noise(115,2.5,1,7),-.1,2)*.5,'#c77735'),(sm(noise(116,2.5,1,8),.3,2)*.45,'#e8b47a'),(sm(noise(117,2.0,4,50),1.3,2.5)*.4,'#a45a2a'),light(h,s=.11),-cr*.20,sc*.07,noise(118,.3,220)*.010)
@skin
def vellum():
    fo=np.zeros((N,N),np.float32); r=np.random.default_rng(121); dens=sm(noise(122,2.5,1,6),-.4,1.4)
    d=dots(123,5200,.5,1.1,(.8,1.6),(60,190)); vein=1-sm(np.abs(noise(124,2.6,2,18)),0,.05)
    return col('#f0e5ca',(sm(noise(125,2.6,1,6),0,2)*.5,'#e4d3ab'),(sm(noise(126,2.5,1,9),.8,2.4)*.35,'#d5bd8d'),-d*dens*.20,-vein*.04,noise(127,1.3,30,400)*.008,light(noise(128,2.8,1,12)*2,s=.08))
@skin
def cairo():
    f=fibres(131,700,(15,90),1,.5,None,.3,(40,170)); fold=np.zeros((N,N),np.float32)
    for y in(150,450,750): fold[y-1:y+2]=1
    stain=sm(noise(132,2.6,1,7),.6,2.1); edge=sm(1-np.abs(noise(133,2.4,1,7)-.9),.86,1)
    return col('#d9c4a0',(stain*.45,'#c3a676'),(edge*.12,'#9b7a4a'),-f*.10,noise(134,1.5,20,300)*.016,light(blur(fold,1.5)*9,ang=-90,s=.05),light(noise(135,2.6,2,40),s=.06))
@skin
def pine():
    y=np.arange(N)[:,None]/N; x=np.arange(N)[None,:]/N; w=noise(141,3,1,6,sx=3)*.35; d=np.zeros((N,N),np.float32); kn=[]
    for kx,ky,r in((.23,.30,.030),(.74,.72,.040)):
        dx=(x-kx+.5)%1-.5; dy=(y-ky+.5)%1-.5; e=np.hypot(dx/2.2,dy); d=d+(np.sign(dy)*np.exp(-(e/(r*2.4))**2)*1.05).astype(np.float32); kn.append(sm(-e,-r,-r*.72))
    ph=(y*9+w+d*.9)%1; late=sm(ph,.55,.93)*(1-sm(ph,.95,1)); g=noise(142,1.0,40,450,sx=36); k=np.clip(sum(kn),0,1)
    return col('#d6a26a',(late*.5,'#b27643'),(sm(noise(143,2.4,1,8,sx=2),.2,2)*.35,'#e3b883'),(k*.6,'#99643a'),g*.032,light(noise(144,2.2,3,90,sx=8),s=.07))
@skin
def birch():
    r=np.random.default_rng(151); L=[(r.uniform(0,N),r.uniform(0,N),r.uniform(8,62)*(1 if r.random()<.8 else 1.9),r.uniform(.9,2.6),int(r.uniform(90,235))) for _ in range(190)]
    def f(m,dx,dy):
        for x,y,a,b,v in L: cv2.ellipse(m,(int((x+dx)*16),int((y+dy)*16)),(int(a*16),max(12,int(b*16))),0,0,360,v,-1,cv2.LINE_AA,4)
    l=wrapdraw(f); peel=noise(152,1.7,3,160,sx=9)
    return col('#e6cdb4',(sm(peel,.2,2.2)*.42,'#d3ab8a'),(sm(-peel,.5,2.4)*.45,'#f3e4d2'),(l*.50,'#94694c'),light(peel*1.2,s=.09),noise(153,1,60,400,sx=6)*.014)
@skin
def hanji():
    f=fibres(161,230,(70,420),1,.22,None,.3,(60,220)); g=fibres(162,900,(15,80),1,.5,None,.3,(30,120)); cl=noise(163,2.2,3,60)
    return col('#f3eee2',(sm(noise(164,2.5,1,7),.2,2)*.4,'#e8dfca'),-blur(f,.7)*.15,-g*.05,cl*.011)
@skin
def newsprint():
    f=fibres(171,1500,(6,34),1,.4,None,.3,(40,170))
    return col('#d9d4c5',(sm(noise(172,2.5,1,7),.1,2)*.45,'#c9bfa6'),-f*.09,noise(173,.6,60,450)*.018,(sm(noise(174,1.8,10,200),2.2,3.2)*.3,'#9c8a68'))
@skin
def boards():
    x=np.arange(N)[None,:]; out=np.ones((N,N,3),np.float32)*hexc('#46311f'); P=3; wd=N//P
    for i in range(P):
        s=slice(i*wd,(i+1)*wd); w=noise(181+i,2.8,1,8,sy=5)*.8; ph=(x/N*(17+i*3)+w*.6); ring=(np.sin(ph*2*np.pi)*.5+.5).astype(np.float32); g=noise(186+i,1.0,30,450,sy=34); im=col(['#4a3422','#41301f','#503726'][i],(ring**3*.4,'#32210f'),g*.05,light(noise(190+i,2.3,2,80,sy=6),s=.09)); out[:,s]=im[:,s]
    gap=np.zeros((N,N),np.float32)
    for i in range(P): gap[:,(i*wd-2)%N if i else N-2]=1; gap[:,(i*wd-1)%N if i else N-1]=1; gap[:,i*wd]=1
    out*=(1-gap*.75)[...,None]; hl=np.roll(gap,3,1)*(1-gap); out*=(1+hl*.18)[...,None]
    nails=np.zeros((N,N),np.uint8)
    for i in range(P):
        for y in(140,590): cv2.circle(nails,(i*wd+150,y),5,255,-1,cv2.LINE_AA)
    n=nails.astype(np.float32)/255; out=out*(1-n[...,None]*.7)*(1+light(blur(n,1.2)*6,s=.12)[...,None]); return out
@skin
def cave():
    h=noise(201,3.0,1)*2.2+noise(202,2.0,14,300)*.55; run=noise(203,2.2,2,60,sy=5); pock=dots(204,240,1.2,5,(.7,1.5))
    return col('#a78a6c',(sm(noise(205,2.4,1,7),-.1,1.9)*.45,'#8a6d53'),(sm(noise(206,2.5,1,9),.5,2.3)*.45,'#c4aa8a'),(sm(run,.6,2.4)*.35,'#6f5644'),light(h,s=.13),light(-blur(pock,1.6)*8,s=.12),noise(207,.3,200)*.018)
@skin
def palm2():
    g=noise(211,1.5,3,400,sx=26); g2=noise(212,1.1,30,450,sx=40); rib=np.sin(np.arange(N)*2*np.pi*36/N)[:,None].repeat(N,1).astype(np.float32); fl=sm(noise(213,1.7,6,200,sx=9),1.5,2.7)
    return col('#c39a63',(sm(g,0,2.2)*.36,'#aa7f4a'),(sm(-g,.3,2.4)*.35,'#d8b684'),g2*.020,rib*.013,(fl*.35,'#85592d'),light(noise(214,2.6,1,20,sx=4)*2,s=.06))
@skin
def notebook():
    f=fibres(221,700,(10,60),1,.4,None,.3,(40,170)); r=np.zeros((N,N),np.float32)
    for k in range(13): y=int(k*N/13); r[y:y+2]=1
    return col('#dfe1da',(sm(noise(222,2.5,1,7),.1,2)*.4,'#cfd0c3'),-f*.05,(r*.16,'#7d93a8'),noise(223,1.3,30,400)*.010)
if __name__=='__main__':
    for k in (sys.argv[1:] or S): save(k,S[k](),dict(hanji=82,vellum=82,newsprint=80,oldpaper=80,cairo=78,notebook=80,palm2=68,palm=68,granite=50,clay2=52,rose=54).get(k,62))
