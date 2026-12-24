# The hand on the wall: a left hand, with paint blown round it. Made from circles and noise, not from any real stencil.
import numpy as np,cv2
from skins import noise,sm,hexc,OUT
W,H=900,1180; yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def cap(x0,y0,r0,x1,y1,r1):
    dx,dy=x1-x0,y1-y0; t=np.clip(((xx-x0)*dx+(yy-y0)*dy)/(dx*dx+dy*dy),0,1); return np.hypot(xx-x0-t*dx,yy-y0-t*dy)-(r0+(r1-r0)*t)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def finger(*j):
    d=None
    for (a,b,c),(e,f,g) in zip(j,j[1:]):
        q=cap(a,b,c,e,f,g); d=q if d is None else smin(d,q,6)
    return d
parts=[ # little, ring, middle, index (narrowed to a point), thumb
 finger((338,612,33),(286,500,30),(252,408,26),(236,356,22)),
 finger((392,580,36),(364,436,33),(345,318,29),(338,256,24)),
 finger((456,570,37),(452,410,34),(449,282,30),(447,212,25)),
 finger((520,586,37),(540,450,31),(560,340,20),(570,272,9)),
 finger((560,760,50),(630,676,41),(694,604,34),(736,556,28))]
palm=smin(cap(388,640,70,512,640,72),cap(400,760,88,505,770,92),60); palm=smin(palm,cap(430,860,80,470,1010,76),70); arm=cap(455,980,76,452,1300,84)
d=palm
for p in parts: d=smin(d,p,16)
d=smin(d,arm,40)
n=lambda s,b,lo,hi=1e9,sx=1,sy=1:cv2.resize(noise(s,b,lo,hi,sx,sy,1200),(1200,1200))[:H,:W]
d=d+n(301,2.2,10,200)*2.1
soft=2.2+11*sm(n(302,2.4,2,12),.4,1.6)                    # here and there the paint crept under the hand
edge=np.clip((d+soft*.5)/soft,0,1)
cx,cy=450,620; far=np.hypot((xx-cx)/1.0,(yy-cy)/1.12)
base=np.exp(-(np.maximum(d,0)/(150+42*n(303,2.4,1,6)))**1.5); fade=1-sm(far,330,560); base*=fade
low=1-sm(yy,930,1120); base*=low
base*=sm(np.minimum(xx,W-xx),0,150)*sm(yy,0,60)
grain=.86+.16*n(304,1.0,30,500)+.10*n(305,2.2,4,40)
a=edge*base*np.clip(grain,.3,1.15)*.97
r=np.random.default_rng(306); m=np.zeros((H,W),np.uint8)
k=0
while k<15000:
    an=r.uniform(0,2*np.pi); q=r.gamma(3.2,105); x=cx+np.cos(an)*q; y=cy+np.sin(an)*q*1.1-20
    k+=1
    if not(3<x<W-3 and 3<y<H-3): continue
    if y>1010 and r.random()<.75: continue
    s=r.gamma(1.7,.62)+.35; s=min(s,5.2); cv2.circle(m,(int(x*16),int(y*16)),int(s*16),int(r.uniform(90,235)),-1,cv2.LINE_AA,4)
edgefade=np.minimum(np.minimum(xx,W-xx),np.minimum(yy,H-yy)); dm=m.astype(np.float32)/255*edge*sm(edgefade,0,70)
drip=np.zeros((H,W),np.uint8)
for x0,y0,L,w in((302,838,120,5),(618,846,86,4),(660,800,52,3)):
    x=x0
    for i in range(L): x+=r.normal(0,.25); cv2.circle(drip,(int(x*16),int((y0+i)*16)),int(w*(1-.45*i/L)*16),int(190*(1-.55*i/L)),-1,cv2.LINE_AA,4)
    cv2.circle(drip,(int(x*16),int((y0+L)*16)),int(w*.8*16),190,-1,cv2.LINE_AA,4)
al=1-(1-np.clip(a,0,1))*(1-dm*.85)*(1-cv2.GaussianBlur(drip,(0,0),1).astype(np.float32)/255*.6*edge)
t=np.clip(a*1.05+n(307,2.2,3,60)*.05,0,1)[...,None]; rgb=hexc('#b04a2a')*(1-t)+hexc('#7a2415')*t
from PIL import Image
im=np.dstack([rgb,np.clip(al,0,1)*255]).astype(np.uint8); im[im[...,3]<6]=[122,36,21,0]
Image.fromarray(im,'RGBA').save(f'{OUT}/hand.webp',quality=42,alpha_quality=62,method=6)
import os; print('hand',os.path.getsize(f'{OUT}/hand.webp')//1024,'KB')
