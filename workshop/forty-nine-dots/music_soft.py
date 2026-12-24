import json,numpy as np; from scipy.signal import fftconvolve,butter,sosfilt; import wave
SR=44100; J=json.load(open('path.json')); path=J['path']; dots=J['dots']; n=196
PULSE=.285; INTRO=4.0; SOLO=INTRO; BRIDGE=SOLO+n*PULSE; CANON=BRIDGE+7*PULSE; END=CANON+n*PULSE; TOTAL=END+8.0
SA=220*2**(1/12)            # A#3-ish tonic
SCALE=[7,5,2,0,-2,-5,-7]    # row 0 (top) .. row 6: symmetric about Sa
if __name__=='__main__':
    N=int(TOTAL*SR)+SR; dry=np.zeros((N,2)); wet=np.zeros((N,2)); rng=np.random.default_rng(7)
    def add(buf,t,x,g,pan):
        i=int(t*SR); x=x[:N-i]; a=(pan+1)*np.pi/4; buf[i:i+len(x),0]+=x*g*np.cos(a); buf[i:i+len(x),1]+=x*g*np.sin(a)
    def pluck(semi,dur,bright=1.,slide=0.):     # veena-like string: harmonics with pluck-point comb, damping, and a slide in from the previous note
        T=min(dur*1.0+1.6,5.); t=np.arange(int(T*SR))/SR; f=SA*2**((semi+slide*np.exp(-t/.075))/12)
        vib=1+.0022*np.sin(2*np.pi*5.1*t)*np.clip((t-.25)/.5,0,1); ph=2*np.pi*np.cumsum(f*vib)/SR; x=np.zeros_like(t)
        for k in range(1,8):
            if k*SA*2**(semi/12)>2600: break
            a=np.sin(np.pi*k*.31)/k**(1.75/bright**.3); x+=a*np.sin(k*ph+k*.7)*np.exp(-t*(.62+.30*k**1.3))
        att=np.sin(np.pi/2*np.clip(t/.030,0,1))**2; rel=np.clip((T-t)/.7,0,1); nse=0*t
        return (x+nse)*att*rel
    def drone():
        t=np.arange(N)/SR; out=np.zeros((N,2))
        # tanpura: Pa Sa Sa sa, slow cycle; each stroke has a blooming comb of harmonics
        cyc=[(-5,0),(0,1),(0,2),(-12,3)]; step=4*PULSE; T0=0.2
        L=int(6.5*SR); tt=np.arange(L)/SR; S={}
        for semi,_ in cyc:
            f=SA*2**(semi/12); x=np.zeros(L)
            for k in range(1,16):
                if f*k>2200: break
                bloom=np.exp(-((tt-.12-k*.075)/(.45+.05*k))**2)*.8+.35*np.exp(-tt*.9); x+=np.sin(2*np.pi*f*k*tt*(1+rng.uniform(-3e-4,3e-4))+rng.uniform(0,6.28))*bloom*np.exp(-f*k/1300)/k**.9
            S[semi]=x*np.sin(np.pi/2*np.clip(tt/.16,0,1))**2*np.clip((6.5-tt)/2.5,0,1)
        k=0; T=T0
        while T<TOTAL-7:
            semi=cyc[k%4][0]; add(out,T,S[semi],1.,-.35 if k%2 else .35); T+=step; k+=1
        return out
    def thom(): t=np.arange(int(.55*SR))/SR; return np.sin(2*np.pi*(66*t+22*.04*(1-np.exp(-t/.04))))*np.exp(-t/.17)*np.sin(np.pi/2*np.clip(t/.014,0,1))**2
    def ta(): t=np.arange(int(.12*SR))/SR; x=rng.standard_normal(len(t))*np.exp(-t/.016); return sosfilt(butter(2,[420,1300],'band',fs=SR,output='sos'),x)*.5*np.clip(t/.006,0,1)+.30*np.sin(2*np.pi*395*t)*np.exp(-t/.045)*np.clip(t/.008,0,1)
    def dhin(): t=np.arange(int(.35*SR))/SR; return (np.sin(2*np.pi*SA*t)+.5*np.sin(2*np.pi*SA*2.02*t))*np.exp(-t/.10)*np.clip(t/.014,0,1)
    log=[]
    # visits of light v: position path[(i+off)%n]; rot = quarter turns
    def events(off):
        ev=[]; i=0
        P=[path[(i+off)%n]>>2 for i in range(n)]; i=0
        while i<n:
            l=1
            while i+l<n and P[i+l]==P[i]: l+=1
            ev.append((i,l,dots[P[i]][0],dots[P[i]][1])); i+=l
        return ev
    # solo: height sings, sideways position is a soft low shadow
    prev=None; pc=None; E=events(0)
    for q,(i,l,r,c) in enumerate(E):
        t=SOLO+i*PULSE; nx=E[(q+1)%len(E)]; swell=.82+.18*np.sin(np.pi*(i%49)/49)
        if r!=prev:
            d=l+(nx[1] if nx[2]==r else 0); add(dry,t,pluck(SCALE[r]+0,d*PULSE,1.1,0 if prev is None else (SCALE[prev]-SCALE[r])*.55),.55*swell*(1.12 if i%7==0 else 1),(c-3)/6); log.append((t,0,r))
        if c!=pc and i>=49:
            add(dry,t,pluck(SCALE[c]-12,l*PULSE,.6),.26*min(1,(i-49)/49+.35),-(r-3)/5)
        prev=r; pc=c
    # canon: four lights, a quarter turn apart, entering one by one
    ENT=[0,14,28,49]; oct_=[0,0,-12,0]; gain=[.46,.40,.50,.36]
    for v in range(4):
        prev=None; E=events(49*v)
        for q,(i,l,r,c) in enumerate(E):
            if i<ENT[v]: prev=None; continue
            if r==prev: continue
            nx=E[(q+1)%len(E)]; d=l+(nx[1] if nx[2]==r else 0); t=CANON+i*PULSE; fade=min(1,(i-ENT[v])/10+.45)
            add(dry,t+rng.uniform(0,.007),pluck(SCALE[r]+oct_[v],d*PULSE,[1.,.8,.7,1.][v],0 if prev is None else (SCALE[prev]-SCALE[r])*.4),gain[v]*fade,(c-3)/4); prev=r
    # percussion: seven beats as 3 + 2 + 2
    A,B,C=thom(),ta(),dhin(); bars=int(n/7)
    for part,t0 in((0,SOLO),(1,CANON)):
        for b in range(bars):
            if part==0 and b<14: continue
            lv=.22*min(1,(b-13)/7) if part==0 else (.20+.12*min(1,b/14))
            if part==1 and b>=26: lv*=.6
            for beat,(x,g) in {0:(A,1.),3:(B,.42),5:(B,.5),2:(C,.12),6:(C,.16)}.items(): add(dry,t0+(b*7+beat)*PULSE,x,lv*g*1.25,0 if x is A else .25)
            if part==1 and b>=7 and b%7==6:
                for z,b2 in enumerate((3.5,4,4.5,5.5,6,6.5)): add(dry,t0+(b*7+b2)*PULSE,B,lv*(.22+.05*z),-.2)
    # last chord: symmetric about Sa, then Sa alone
    for k,s in enumerate((-12,-5,0,7,12)): add(dry,END+k*.09,pluck(s,3.5,.9),.42,(k-2)/3)
    add(dry,END+2.4,pluck(0,4,.8),.40,0); add(dry,END+2.4,pluck(-12,4,.6),.36,0); add(dry,END,A,.5,0)
    dr=drone(); env=np.clip(np.arange(N)/SR/2.5,0,1)*np.clip((TOTAL-np.arange(N)/SR)/5,0,1); dr*=env[:,None]
    dr*=.046/np.sqrt((dr[SR*5:SR*50]**2).mean()); dry*=.115/np.sqrt((dry[int(CANON*SR):int(END*SR)]**2).mean())
    m=int(4.5*SR); tt=np.arange(m)/SR; ir=rng.standard_normal((m,2))*(np.exp(-tt/.95)*np.clip(tt/.03,0,1))[:,None]; ir=sosfilt(butter(2,[150,1900],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
    src=dry+.5*dr; wet=np.stack([fftconvolve(src[:,k],ir[:,k])[:N] for k in(0,1)],1)
    mix=dry+dr+.42*wet; mix=mix[:int(TOTAL*SR)]; mix-=mix.mean(0); pk=np.abs(mix).max(); mix=sosfilt(butter(1,4200,'low',fs=SR,output='sos'),mix,axis=0); mix*=.70/np.abs(mix).max()
    mix[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))[:,None]
    w=wave.open('music_soft.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
    db=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9)
    print('total',round(TOTAL,2),'peak before limiter',round(pk,3)); 
    for nm,a,b in(('intro',0,INTRO),('solo 1st half',SOLO,SOLO+28),('solo 2nd half',SOLO+28,BRIDGE),('bridge',BRIDGE,CANON),('canon start',CANON,CANON+8),('canon full',CANON+16,END),('outro',END,TOTAL)): print(nm.ljust(14),round(db(mix[int(a*SR):int(b*SR)]),1),'dBFS')
    # verify pitch of solo notes by autocorrelation-free check: strongest expected bin vs neighbours
    ok=0; tot=0
    for t,_,r in log:
        seg=dry[int((t+.10)*SR):int((t+.27)*SR)].mean(1); z=1<<16; X=np.abs(np.fft.rfft(seg*np.hanning(len(seg)),z)); f=np.fft.rfftfreq(z,1/SR)
        en=[X[np.argmin(abs(f-SA*2**(s/12)))]+X[np.argmin(abs(f-2*SA*2**(s/12)))]for s in SCALE]; tot+=1; ok+=int(np.argmax(en))==r
    print('solo notes whose own pitch is the strongest:',ok,'of',tot)
