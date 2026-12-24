import json,sys,subprocess,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
from music import *
W,H,FPS=1080,1350,30; S=126.; X0=(W-6*S)/2; Y0=300.
side,cw,on=J['side'],J['cw'],J['on']; V=[(0,-1),(1,0),(0,1),(-1,0)]
def end(d,s,sg):
    c=np.array([dots[d][1],dots[d][0]],float); v=np.array(V[s],float); w=np.array([-v[1],v[0]]); e=side[d][s]
    return (c+v*.5,(w+sg*v)/2**.5) if e>=0 and on[e] else (c+v*.36,w)
Q=64; pts=[]
for a in path:
    d,q=a>>2,a&3; p,u=end(d,q,-1); r,w=end(d,(q+1)%4,1)
    if not cw[d]: p,u,r,w=r,-w,p,-u
    h=np.hypot(*(r-p))*.39; t=np.linspace(0,1,257)[:,None]; B=(1-t)**3*p+3*(1-t)**2*t*(p+u*h)+3*(1-t)*t*t*(r-w*h)+t**3*r
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(B,axis=0).T))]; z=np.linspace(0,L[-1],Q+1)[:-1]; pts.append(np.stack([np.interp(z,L,B[:,k]) for k in(0,1)],1))
pts=np.concatenate(pts)*S+[X0,Y0]; M=len(pts)
def pos(u): x=(u%n)*Q; i=int(x); f=x-i; return pts[i%M]*(1-f)+pts[(i+1)%M]*f
rng=np.random.default_rng(3)
def noise(sig,seed): r=np.random.default_rng(seed).standard_normal((H,W)).astype(np.float32); r=cv2.GaussianBlur(r,(0,0),sig) if sig else r; return r/r.std()
# floor
base=np.array([150,40,24],np.float32); fl=base*(1+.030*noise(0,1)+.035*noise(2.2,2)+.05*noise(60,4))[...,None]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); vg=1.06-.42*(((xx-W/2)/(W*.75))**2+((yy-Y0-3*S)/(H*.72))**2); floor=np.clip(fl*vg[...,None],0,255).astype(np.uint8)
# powder line: distance and time of arrival for every pixel
D=np.full((H,W),99.,np.float32); A=np.full((H,W),1e9,np.float32); R=22
for i in range(M):
    x,y=pts[i]; x0,y0=int(x)-R,int(y)-R; Yy,Xx=np.mgrid[y0:y0+2*R+1,x0:x0+2*R+1]; d=np.hypot(Xx-x,Yy-y).astype(np.float32); s=np.s_[y0:y0+2*R+1,x0:x0+2*R+1]
    A[s]=np.where(d<6.4,np.minimum(A[s],i/Q),np.where((d<D[s])&(A[s]>1e8)|(d<D[s])&(D[s]>=6.4),i/Q,A[s])); D[s]=np.minimum(D[s],d)
g1,g2,g3=noise(0,11),noise(1.1,12),noise(9,13); wd=6.6+.9*g3+.7*g2
al=np.clip((wd-D)/2.2+.5,0,1)*np.clip(.93+.09*g1+.06*g2,0,1); grains=(rng.random((H,W))<.30*np.exp(-np.clip(D-wd,0,99)/4.2))&(D>wd)&(D<21); al=np.where(grains,np.maximum(al,.35+.45*rng.random((H,W))),al).astype(np.float32)
sh=cv2.GaussianBlur(al,(0,0),3.); sh=np.roll(sh,(3,2),(0,1))           # soft shadow under the powder
idx=np.flatnonzero((al.ravel()>.02)&(A.ravel()<1e8)); idx=idx[np.argsort(A.ravel()[idx],kind='stable')]; arr=A.ravel()[idx]
done=np.clip(floor*(1-.28*np.clip(sh,0,1)[...,None])*(1-al[...,None])+np.array([255,250,240],np.float32)*al[...,None],0,255).astype(np.uint8)
# sprites
def glow(rad,col,core=0.): z=int(rad*2.6); y,x=np.mgrid[-z:z+1,-z:z+1]; r=np.hypot(x,y); g=np.exp(-(r/rad)**2)[...,None]*np.array(col,np.float32); return g+(np.exp(-(r/(rad*.30))**2)*core)[...,None]*255
COL=[(255,190,40),(60,190,255),(255,95,170),(90,235,120)]; HEAD=[glow(19,[c*.95 for c in k],1.) for k in COL]; TAIL=[glow(12,[c*.50 for c in k]) for k in COL]; PURE=[(255,176,0),(0,150,255),(240,40,140),(40,200,70)]; HALO=[glow(30,[c*.8 for c in k]) for k in COL]; HIT=[glow(34,[c*.75 for c in k]) for k in COL]
def put(img,sp,x,y,g):
    if g<=.01: return
    z=sp.shape[0]//2; x,y=int(round(x)),int(round(y)); s=np.s_[max(0,y-z):y+z+1,max(0,x-z):x+z+1]; q=sp[max(0,z-y):,max(0,z-x):][:img[s].shape[0],:img[s].shape[1]]; img[s]=np.clip(img[s]+q*g,0,255).astype(np.uint8)
def tint(img,rad,col,x,y,g):
    z=int(rad*2.2); x,y=int(round(x)),int(round(y)); yy_,xx_=np.mgrid[-z:z+1,-z:z+1]; a=(np.exp(-(np.hypot(xx_,yy_)/rad)**4)*g)[...,None]; s=np.s_[y-z:y+z+1,x-z:x+z+1]
    img[s]=np.clip(img[s]*(1-a)+np.array(col,np.float32)*a,0,255).astype(np.uint8)
def disc(img,x,y,r,col):
    if r>0: cv2.circle(img,(int(x*16),int(y*16)),int(r*16),col,-1,cv2.LINE_AA,4)
F=lambda f,s:ImageFont.truetype(f,s)
def text(lines):
    im=Image.new('L',(W,H)); dr=ImageDraw.Draw(im)
    for s,f,y in lines: dr.text((W/2,y),s,font=f,fill=255,anchor='mm')
    return np.asarray(im).astype(np.float32)/255
b,m,ms=F('b700.ttf',76),F('m400.ttf',36),F('m600.ttf',36)
T=[(text([('Forty-nine dots',b,130)]),.5,INTRO+3),
   (text([('One line',b,115),('The higher the dot, the higher the note',m,182)]),INTRO+4.2,BRIDGE-13*7*PULSE+0),
   (text([('One line',b,115),('Every seven beats make a bar. Seven bars make an arm.',m,182)]),BRIDGE-13*7*PULSE+.9,BRIDGE+.3),
   (text([('Four lights',b,115),('The same tune, each a quarter turn away',m,182)]),CANON+.2,CANON+98*PULSE),
   (text([('Four lights',b,115),('When one climbs, the one opposite falls',m,182)]),CANON+98*PULSE+.9,END-.8),
   (text([('One kolam of 46,592',b,115),('7 × 7 single lines that survive a quarter turn',m,182)]),END+1.2,TOTAL+9)]
foot=text([('The tune is read from the line itself, in the scale of raga Madhyamavati.',F('m400.ttf',28),1262)])
visits=[[] for _ in range(4)]
for v in range(4):
    P=[path[(i+49*v)%n]>>2 for i in range(n)]; visits[v]=[(i,P[i]) for i in range(n) if i==0 or P[i]!=P[i-1]]
order=sorted(range(49),key=lambda d:(max(abs(dots[d][0]-3),abs(dots[d][1]-3)),np.arctan2(dots[d][0]-3,dots[d][1]-3)))
ENT=[0,14,28,49]
class Canvas:
    def __init__(s): s.c=floor.copy(); s.k=0
    def to(s,u):
        k=np.searchsorted(arr,u,'right')
        if k>s.k: j=idx[s.k:k]; s.c.reshape(-1,3)[j]=done.reshape(-1,3)[j]; s.k=k
def frame(cv,t):
    u=min(max((t-SOLO)/PULSE,0),n); cv.to(-1 if t<SOLO else u if u<n else 1e8); img=cv.c.copy()
    for z,d in enumerate(order):
        t0=.7+z*.055; q=min(max((t-t0)/.22,0),1); r=11*(q*(1+.5*np.sin(np.pi*q))) 
        disc(img,X0+dots[d][1]*S,Y0+dots[d][0]*S,r,(255,200,60))
    def hits(v,uu,start,amp):
        for i,d in visits[v]:
            dt=(uu-i)*PULSE
            if i>=start and 0<=dt<1.6: put(img,HIT[v],X0+dots[d][1]*S,Y0+dots[d][0]*S,amp*np.exp(-dt/.42))
    def light(v,uu,amp,lo):
        for j in range(16,0,-1):
            w=uu-j*.17
            if w>=lo: tint(img,9,PURE[v],*pos(w+49*v),amp*.55*(1-j/17))
        p_=pos(uu+49*v); put(img,HALO[v],*p_,amp*.8); tint(img,15,PURE[v],*p_,amp); tint(img,6.5,(255,255,255),*p_,amp)
    if SOLO<=t<BRIDGE+.6: uu=min((t-SOLO)/PULSE,n); a=min(1,(t-SOLO)/.3)*min(1,max(0,(BRIDGE+.6-t)/.6)); hits(0,uu,0,.8*a); light(0,uu,a,0)
    if CANON-.5<=t<END+1.5:
        uu=min(max((t-CANON)/PULSE,0),n); out=min(1,max(0,(END+1.5-t)/1.5))
        for v in range(4):
            a=min(1,max(0,(uu-ENT[v])/3 if v else (t-CANON+.5)/.5))*out
            if a>0: hits(v,uu,ENT[v],.75*out); light(v,uu,a,ENT[v]-.01)
    if t>=END:       # last chord: a ring opening from the centre, then the centre alone
        for d in range(49):
            r=np.hypot(dots[d][0]-3,dots[d][1]-3); dt=t-END-r*.16
            if 0<=dt<3: put(img,HIT[0],X0+dots[d][1]*S,Y0+dots[d][0]*S,.9*np.exp(-dt/.6))
        dt=t-END-2.4
        if dt>=0: put(img,HIT[0],X0+3*S,Y0+3*S,1.3*np.exp(-dt/1.6))
    for L,a,bb in T:
        k=min(1,max(0,(t-a)/.8))*min(1,max(0,(bb-t)/.7))
        if k>0: s=np.s_[60:225]; img[s]=(img[s]*(1-(L[s]*k)[...,None])+np.array([255,250,240])*(L[s]*k)[...,None]).astype(np.uint8)
    k=.8*min(1,max(0,(t-1.5)/1)); s=np.s_[1235:1290]; img[s]=(img[s]*(1-(foot[s]*k)[...,None])+np.array([255,232,205])*(foot[s]*k)[...,None]).astype(np.uint8)
    f=min(1,t/.6)*min(1,max(0,(TOTAL-t)/1.6)); return img if f>=1 else (img*f).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='stills':
        cv=Canvas()
        for k,t in enumerate((2.6,INTRO+17,BRIDGE-4,CANON+40,END+2.6)): cv2.imwrite(f's{k}.jpg',frame(cv,t)[...,::-1])
        sh=np.hstack([cv2.resize(cv2.imread(f's{k}.jpg'),(540,675),interpolation=cv2.INTER_AREA) for k in range(5)]); cv2.imwrite('sheet.jpg',sh)
    else:
        nf=int(TOTAL*FPS); p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i music.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 224k -movflags +faststart -shortest tmp.mp4'.split(),stdin=subprocess.PIPE); cv=Canvas()
        for i in range(nf): p.stdin.write(frame(cv,i/FPS).tobytes())
        p.stdin.close(); assert p.wait()==0; import os; os.replace('tmp.mp4','forty_nine_dots.mp4'); print('frames',nf)
