"""python3 render.py <VSCO folder> <out folder>: plays piece.py on recorded instruments (VSCO 2 CE, CC0), writes the-last-one-up.wav, and time.json for the page."""
import sys,subprocess,glob,re,os,json,numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.interpolate import interp1d
import piece as P
V,O=sys.argv[1],sys.argv[2];SR=44100;rg=np.random.default_rng(26)
N=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2).astype(np.float64)
SETS=dict(violin=('Strings/Solo Violin/Arco Vib',1,'_f'),viola=('Strings/Viola Section/susvib',2,'_v2_1'),cello=('Strings/Cello Section/susvib',2,'_v3_1'),flute=('Woodwinds/Flute/susvib',2,'_v1_1'),clarinet=('Woodwinds/Clarinet/susLong',2,'_v1_'),horn=('Brass/F Horn/sus',2,'_v2_1'),harp=('Strings/Harp',1,'_m'))
HI=dict(clarinet='_v2_',horn='_v3_1')   # the loud string recordings have far less hiss; the filter below takes their edge off
LOWEST=dict(violin=180,viola=105,cello=55,flute=220,clarinet=120,horn=85,harp=55)
def tune(x,m):
    g=440*2**((m-69)/12);s=x[int(.4*SR):int(2.8*SR)];X=np.abs(np.fft.rfft(s*np.hanning(len(s)),8*SR));f=np.fft.rfftfreq(8*SR,1/SR);n=d=0
    for h in range(1,6):
        k=(f>g*h*.97)&(f<g*h*1.03)
        if not k.any(): break
        i=X[k].argmax();n+=X[k][i]*f[k][i]/h;d+=X[k][i]
    return n/d
BANK={}
def bank(ins,tag):
    d,o,_=SETS[ins];L={}
    for f in sorted(glob.glob(f'{V}/{d}/*.wav')):
        b=os.path.basename(f)
        if tag not in b: continue
        m=re.search(r'_([A-G])(#?)(-?\d)',b);n=12*(int(m[3])+o)+N[m[1]]+bool(m[2])
        if n in L or (ins=='harp' and n in(31,69,93,95)) or (ins,n)==('cello',64): continue   # noisy or badly out of tune
        x=load(f);a=np.abs(x).max(1);on=np.argmax(a>.03*a.max());x=x[max(0,on-200):];mono=x.mean(1);
        if ins!='harp': lev=np.sqrt((mono[int(.6*SR):int(2.6*SR)]**2).mean())
        else: lev=np.abs(mono[:SR]).max()*.35
        fr=tune(mono,n);c=1200*np.log2(fr/(440*2**((n-69)/12)))
        if abs(c)>40: print('?',ins,b,round(c));c=0;fr=440*2**((n-69)/12)
        L[n]=(x/lev,fr)
    return L
for i in SETS: BANK[i]=bank(i,SETS[i][2]);BANK[i+'+']=bank(i,HI[i]) if i in HI else BANK[i]
PAN=dict(violin=-.42,flute=-.12,clarinet=.16,horn=.42,viola=.30,cello=.5,harp=-.3);GAIN=dict(violin=-1.5,flute=-2.0,clarinet=-3,horn=-3,viola=-2,cello=0,harp=0)
WARM=dict(violin=2500,viola=2300,cello=2000,flute=3000,clarinet=2800,horn=1800,harp=3400)
def pitch(x,r,off,n):
    k=off*SR+np.arange(n)*r;k=k[k<len(x)-2];i=k.astype(int);f=(k-i)[:,None];return x[i]*(1-f)+x[i+1]*f
def play(tr,ins,t,d,m,db,join=False,last=False):
    """one held note. join: tied smoothly to the note before, so it begins inside the recording and not at the bow's first touch"""
    B=BANK[ins+('+' if db>-1.5 else '')];b=min(B,key=lambda q:(abs(q-m),q));x,fr=B[b];r=440*2**((m-69)/12)/fr
    if ins=='harp':
        tail=2.6 if last else .45 if m<52 else .95;n=int(min(d+tail,7)*SR);y=pitch(x,r,0,n);n=len(y);e=np.ones(n);k=int(.012*SR);e[:k]=np.linspace(0,1,k)**.7;q=int(min(1.5 if last else tail,n/SR*.6)*SR);e[-q:]*=np.linspace(1,0,q)**1.6
    else:
        at=.075 if join else .11;rl=.55 if last else .13;off=(.35+rg.random()*.5) if join else 0;t-=(.035 if join else .07);n=int((d+rl+.05)*SR);y=pitch(x,r,off,n);n=len(y);e=np.ones(n);k=int(at*SR);e[:k]=np.sin(np.linspace(0,np.pi/2,k))**(1 if join else 1.5);q=int(rl*SR);e[-q:]*=np.cos(np.linspace(0,np.pi/2,q))**(2 if last else 1)
        u=np.arange(n)/n;e*=1+.16*np.sin(np.pi*np.minimum(1,u*1.08))*min(1,d/1.4)-.08   # every note breathes a little
    y=y*e[:,None]*10**(db/20);a=int(t*SR);a0=max(0,a);z=y[a0-a:];tr[a0:a0+len(z)]+=z[:len(tr)-a0]
# --- time: bars to seconds
bars=[];EV=[];marks=[];t=0
def addbar(bpm,stretch=(1,1,1)):
    global t
    bars.append([t,[60/bpm*s for s in stretch]]);t+=sum(bars[-1][1])
def at(b,beat):
    s,q=bars[b];i=min(2,int(beat));return s+sum(q[:i])+q[i]*(beat-i) if beat<3 else s+sum(q)+(at(b+1,beat-3)-(bars[b+1][0]) if b+1<len(bars) else (beat-3)*q[2])
t=1.2;plan=[]
marks.append(('begin',t));b0=0
for ch in('G','Em7','C','D7'): addbar(82);plan.append(('harp',len(bars)-1,ch,'flow',-4))
ALL=['violin','flute','clarinet','horn','viola','cello'];here=list(ALL);notes=[]
for s in P.S:
    b=len(bars);marks.append((s['name'],t));fade=-.7*P.S.index(s)
    for i in range(16): addbar(s['bpm']*(1+.02*np.sin(np.pi*(i%8)/7)),(1,1.03,1.14) if i==15 else (1,1,1.05) if i==7 else (1,1,1))
    ch=s.get('ch',P.CH)
    for i in range(16): plan.append(('harp',b+i,ch[i],s['harp'],-3.5 if len(here)>3 else -1.5 if len(here)>1 else -1))
    for ins,L in s['parts'].items():
        for k,(p,d,m) in enumerate(L):
            j=k>0 and abs(L[k-1][0]+L[k-1][1]-p)<1e-6 and (k%1000) and not (p%12==0 and p>0);nx=k+1<len(L) and abs(p+d-L[k+1][0])<1e-6
            sw=2.2*np.sin(np.pi*((p%12)+.6)/12.6)-1.1;hi=.10*(m-L[0][2])
            notes.append((ins,b,p,d,m,s['lev'].get(ins,-4)+fade+sw+min(1.5,max(-1.5,hi)),j,not nx))
    if s['leaves']:
        w=s['leaves'];b=len(bars);marks.append(('bye '+w,t));addbar(s['bpm']*.86,(1,1.1,1.25));addbar(s['bpm']*.80,(1,1.1,1.5));up=dict(flute=12,violin=12).get(w,0)
        reg=dict(flute=(86,83),horn=(62,59),clarinet=(74,71),violin=(86,83),viola=(62,59),cello=(50,47))[w]
        notes.append((w,b,0,2,reg[0],-1,False,False));notes.append((w,b,2,1.35,reg[1],-2.5,True,True))
        here.remove(w);plan.append(('chord',b,(43,50,59),None,-6))
        ans=dict(violin=(74,71),flute=(74,71),clarinet=(67,67),horn=(59,55),viola=(62,62),cello=(43,43))
        for h in here:
            q=ans[h];notes.append((h,b+1,0,2,q[0],-8,False,q[0]==q[1] and False));notes.append((h,b+1,2,1.4,q[1],-9.5,True,True))
        if len(here)<2: plan.append(('answer',b+1,None,None,-5))
        t+=.35;marks.append(('dark '+w,at(b,3)-.2))
b=len(bars);marks.append(('alone',t))
for i,q in enumerate(P.LAST['bpm']): addbar(q,(1,1,1.12) if i in(3,7) else (1,1,1))
for i in range(8): plan.append(('harp',b+i,P.CH[i],'sparse',-4.5))
for p,d,m in P.LAST['tune']: plan.append(('one',b,(p,d,m),None,0))
eb=len(bars);addbar(46);addbar(44,(1,1.1,1.3))
plan.append(('one',eb,(0,2,74),None,-2));plan.append(('one',eb,(2,3,71),None,-4))
end=bars[-1][0]+sum(bars[-1][1])+.6;marks.append(('lamp',end+1.0));T=int((end+7)*SR)
TR={i:np.zeros((T,2)) for i in PAN};EV={i:[] for i in PAN};SC=[]
def h(t0,d,m,db): play(TR['harp'],'harp',t0+rg.normal(0,.006),d,m,db,last=t0>LASTT);EV['harp'].append((round(t0,2),round(min(d,2.5),2),m));SC.append((t0,d,m,'harp',db))
LASTT=bars[eb][0]-.5;BI={}   # which bar of sixteen each bar is, for the two bars where the harp's chord moves
for k,b,x,st,db in plan:
    if k=='harp': BI.setdefault(b,0)
q=[b for k,b,x,st,db in plan if k=='harp'];
for i,b in enumerate(q): BI[b]=(i-4)%16 if i>=4 else 0
for k,b,x,st,db in plan:
    if k=='harp':
        for p,d,m,v in P.harp(x,st,0,BI[b]): h(at(b,p),d*60/80,m,db+20*np.log10(v)+rg.normal(0,.5))
    elif k=='chord':
        for i,m in enumerate(x): h(at(b,0)+.05*i,4,m,db-i)
    elif k=='answer': h(at(b,0),2,62,db);h(at(b,2),2,59,db-2)
    elif k=='one': p,d,m=x;h(at(b+int(p//3),p%3),d*1.1,m,db+1)
h(end,6,43,-3.5);h(end+.03,6,31+12+12-12,-9)
for ins,b,p,d,m,db,j,l in notes:
    t0=at(b+int(p//3),p%3);t1=at(b+int(p//3),p%3+d);play(TR[ins],ins,t0+rg.normal(0,.008),t1-t0,m,db+GAIN[ins],j,l);EV[ins].append((round(t0,2),round(t1-t0,2),m));SC.append((t0,t1-t0,m,ins,db))
if '--stems' in sys.argv: np.savez(O+'/stems.npz',**{k:v.mean(1).astype('f4') for k,v in TR.items()})
# --- the room
L=int(2.3*SR);tt=np.arange(L)/SR;ir=np.stack([sosfilt(butter(2,[180,2600],'band',fs=SR,output='sos'),rg.standard_normal(L)*10**(-3*tt/2.0)) for _ in(0,1)],1);ir[:int(.012*SR)]=0;ir/=np.sqrt((ir**2).sum(0))
mix=np.zeros((T,2));wet=np.zeros((T,2));LV={}
for i,x in TR.items():
    x=sosfilt(butter(2,WARM[i],'low',fs=SR,output='sos'),x,axis=0);x=sosfilt(butter(4,LOWEST[i],'high',fs=SR,output='sos'),x,axis=0);p=(PAN[i]+1)*np.pi/4;m=x.mean(1);y=np.stack([m*np.cos(p)*1.0+.35*x[:,0],m*np.sin(p)*1.0+.35*x[:,1]],1);mix+=y;wet+=y*.34;a=np.abs(m)>1e-4;LV[i]=round(10*np.log10((m[a]**2).mean()+1e-12),1)
for c in(0,1): mix[:,c]+=fftconvolve(wet[:,c],ir[:,c])[:T]
mix*=.80/np.abs(mix).max();mix=np.tanh(mix*1.15)/np.tanh(1.15)*.62;f=int(3*SR);mix[-f:]*=np.linspace(1,0,f)[:,None]**1.5
os.makedirs(O,exist_ok=True);p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',O+'/the-last-one-up.wav'],stdin=subprocess.PIPE);p.communicate(mix.astype('<f4').tobytes())
json.dump(dict(end=round(T/SR,2),marks=[(a,round(b,2)) for a,b in marks],notes={k:sorted(v) for k,v in EV.items()},bars=[round(q[0],2) for q in bars]),open(O+'/time.json','w'),separators=(',',':'))
json.dump(sorted((round(a,3),round(b,3),c,d) for a,b,c,d,_ in SC),open(O+'/score.json','w'))
print('seconds',round(T/SR,1),'levels',LV,[(a,round(b,1)) for a,b in marks])
