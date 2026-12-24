import json,numpy as np,ephem,datetime as dt,math; from scipy.signal import fftconvolve,butter,sosfilt; import wave,sys
from tides import C,g,astro
E=json.load(open('events.json')); DPS=E['DPS']; ev=E['ev']; SR=44100; PRE=5.0; T0=dt.datetime(1938,12,1); ENDS=257.2; TOTAL=PRE+ENDS+15
def sec(d): return PRE+(d-T0).total_seconds()/86400/DPS
YEAR=365.2425/DPS
def syz():
    out=[]; 
    for kind,f in(('full',ephem.next_full_moon),('dark',ephem.next_new_moon)):
        d=ephem.Date('1938/11/25')
        while True:
            d=f(d); t=d.datetime()
            if t>dt.datetime(1978,12,20): break
            if t>T0: out.append((sec(t),kind,ephem.Moon(d).earth_distance*149597870.7,t.year+(t.timetuple().tm_yday-1)/365.25))
            d=ephem.Date(d+1)
    return sorted(out)
SY=syz()
if __name__=='__main__':
    N=int(TOTAL*SR); rng=np.random.default_rng(12); dry=np.zeros((N,2)); far=np.zeros((N,2)); hz=lambda s:220*2**(s/12)
    def add(b,t,x,gn,pan=0.):
        i=int(t*SR)
        if i<0 or i>=N: return
        x=x[:N-i]; a=(pan+1)*np.pi/4; b[i:i+len(x),0]+=x*gn*np.cos(a); b[i:i+len(x),1]+=x*gn*np.sin(a)
    def tone(f,parts,T,att=.003):
        t=np.arange(int(T*SR))/SR; x=sum(a*np.sin(2*np.pi*f*r*t+p)*np.exp(-t/d) for r,a,d,p in parts if f*r<12000); return x*np.clip(t/att,0,1)*np.clip((T-t)/.3,0,1)
    BELLW=[(.5,.5,4.2,0),(1,1,3.4,1),(1.25,.32,2.2,2),(1.5,.30,1.9,3),(2,.55,1.7,4),(2.52,.18,1.0,5),(3.01,.20,.8,6),(4.1,.12,.45,1),(5.4,.06,.25,2)]
    BELLT=[(1,1,2.7,0),(2.0,.42,1.5,1),(3.0,.16,.8,2),(4.18,.16,.5,3),(5.43,.09,.3,4),(8.2,.04,.12,5)]
    WOOD=[(1,1,.42,0),(3.93,.22,.09,1),(9.2,.05,.03,2)]
    FELT=[(1,1,.62,0),(2,.36,.40,1),(3,.14,.26,2),(4,.07,.17,3),(5,.03,.1,4)]
    # ---- the tide itself, 4.9 million times too fast. M2 = 110 Hz
    t=np.arange(N)/SR; days=(t-PRE)*DPS; ph={}
    s,h,p=astro(T0); V={'M2':2*h-2*s,'S2':0,'N2':2*h-3*s+p,'K1':h+90,'O1':h-2*s-90}
    def sea(shift):   # shift: minutes of delay, the far side of the harbour
        x=np.zeros(N)
        for k,(sp,am,_) in C.items(): x+=am*(1.5 if k in('K1','O1') else 1)*np.cos(2*np.pi*(sp/360*24)*(days-shift/1440)+math.radians(V[k]-g[k]))
        x/=2.9; y=np.tanh(2.1*x+.42)-np.tanh(.42); return .55*x+.45*y            # shallow water bends the wave and gives it overtones
    lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x); hp=lambda x,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
    L,R=sea(0),sea(38); fade=np.interp(t,[PRE-3.5,PRE+4,PRE+ENDS-2,PRE+ENDS+7],[0,1,1,0]); era=np.interp(t,[sec(dt.datetime(y,1,1)) for y in(1939,1945,1947,1968)]+[sec(dt.datetime(1969,4,15)),sec(dt.datetime(1975,11,1)),sec(dt.datetime(1976,2,1)),sec(dt.datetime(1979,1,1))],[.72,.72,1,1,.55,.55,1,1])
    dr=np.stack([hp(lp(L,820),40),hp(lp(R,820),40)],1)*(fade*era)[:,None]; dr*=.062/np.sqrt((dr[int(60*SR):int(120*SR)]**2).mean())
    # ---- real sea at the start and the end
    n=rng.standard_normal((N,2)); w=np.stack([lp(hp(n[:,k],240),1500) for k in(0,1)],1); sw=.5+.5*np.sin(2*np.pi*t/5.6-1.2); w*=((.25+.75*sw**2)*np.interp(t,[0,1.5,PRE+2,PRE+11,PRE+ENDS-3,PRE+ENDS+4,TOTAL-4,TOTAL],[0,1,1,.10,.10,1,1,0]))[:,None]; w*=.030/np.sqrt((w[:int(4*SR)]**2).mean())
    # ---- pads, a chord a year
    CH={'A':(-24,-12,-5,0,4),'F':(-15,-8,-3,0,4),'D':(-19,-7,-3,2,6),'E':(-17,-5,-1,4,8),'B':(-22,-10,-3,2,6)}
    def chord(y): 
        if y<1946: return 'AADAFADE'[(y-1939)%8]
        if y<1969: return 'ADAEFDBE'[(y-1946)%8]
        if y<1975: return 'FDFBDE'[y-1969]
        return {1975:'A',1976:'D',1977:'E',1978:'E'}.get(y,'A')
    def pad(semi,T):
        k=int(T*SR); tt=np.arange(k)/SR; f=hz(semi); x=np.zeros(k)
        for det,pn in((-.0028,0),(.0,1.7),(.0031,3.1)):
            for q in range(1,9): x+=np.sin(2*np.pi*f*(1+det)*q*tt+pn*q)/q**1.55*(1+.12*np.sin(2*np.pi*.23*tt+q))
        return x*np.clip(tt/1.7,0,1)**1.3*np.clip((T-tt)/2.1,0,1)**1.3
    gone={e['y'] for e in ev if e.get('none')}
    for y in range(1939,1979):
        lv={True:.30,False:1.}[y in gone]*(.55 if y<1946 else .6 if 1969<=y<1975 else 1.); t0=sec(dt.datetime(y,1,1))-.9
        for i,q in enumerate(CH[chord(y)]): add(far,t0,pad(q,YEAR+2.4),.027*lv*(1.25 if i<2 else 1),(-.7,.7,-.4,.4,0)[i])
    for i,q in enumerate(CH['A']): add(far,PRE+ENDS+.2,pad(q,11.5),.034,(-.7,.7,-.4,.4,0)[i])
    # ---- the two voices of the Moon: pitch = how near she was
    SC=[-12,-10,-8,-5,-3,0,2,4,7,9]; dec=[e['s']+PRE for e in ev]
    for ts,kind,km,yr in SY:
        near=min(1,max(0,(405800-km)/(405800-356500))); q=SC[int(round(near*9))]; W=kind=='dark'
        a=np.interp(yr,[1938.9,1940,1945.5,1947.5,1960,1968.9,1969.3,1974.8,1975.9,1979],[.25,.5,.6,.95,1,1,.8,.65,.95,1.])
        if W: a*=np.interp(yr,[1938.9,1939.9,1940.2,1969.2,1969.31,1975.95,1976.1,1979],[1,1,1,1,0,0,.75,.9])
        elif yr<1939.98: a=0                                   # she had not come yet
        a*=min([1]+[.25+.75*min(1,abs(ts-d)/1.3) for d in dec]); 
        for e in ev:
            if e.get('none') and abs(ts-PRE-e['s'])<1.0: a*=.35
        if a>.01: add(dry,ts+rng.uniform(-.006,.006),tone(hz(q+(0 if W else 12)),FELT,1.5),(.135 if W else .088)*a*(.85+.3*near),-.45 if W else .45)
    # ---- the wrong lines
    P7=[7,9,12,14,16,19,21,24]; LATE=.34
    add(dry,sec(dt.datetime(1938,12,12)),tone(hz(0),BELLW,6),.20,-.25)
    for e in ev:
        if e.get('none'): continue
        s=PRE+e['s']; y=e['y']; q=P7[int(round((e['min']-31)/19*7))]; g_=1 if y>1939 else 1.15
        add(dry,s,tone(hz(q),BELLT,5),.215*g_,.3); add(far,s,tone(hz(q),BELLT,5),.05,.3)
        if y<=1968: add(dry,s+LATE,tone(hz(0 if e['full'] else -5),BELLW,6),.27*g_,-.3)
        elif y<=1975: add(dry,s+LATE,tone(hz(-5),WOOD,1.6),.26,-.65)
        if y==1975: add(dry,s+2*LATE,tone(hz(16),BELLT,5),.12,-.1)
        if y in(1976,1978): add(dry,s+LATE,tone(hz(7 if y==1976 else 4),BELLW,6),.20,-.1)
        if y==1978:
            k=int(.05*SR); add(dry,s+LATE-.02,hp(rng.standard_normal(k),3500)*np.exp(-np.arange(k)/SR/.010),.05,-.1); add(dry,s+3*LATE,tone(hz(24),BELLT,6),.11,.2); add(dry,s+5*LATE,tone(hz(-12),BELLW,8),.24,0)
    # ---- room
    m=int(4.2*SR); tt=np.arange(m)/SR; ir=rng.standard_normal((m,2))*np.exp(-tt/.95)[:,None]; ir=sosfilt(butter(2,[170,4600],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); src=dry+1.0*far+.12*dr
    wet=np.stack([fftconvolve(src[:,k],ir[:,k])[:N] for k in(0,1)],1); mix=dr+w+dry+far+.55*wet; mix-=mix.mean(0); pk=np.abs(mix).max(); mix=np.tanh(mix/pk*1.5)/np.tanh(1.5)*.9; mix[-int(2*SR):]*=np.linspace(1,0,int(2*SR))[:,None]
    o=wave.open('tide.wav','wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((mix*32767).astype('<i2').tobytes()); o.close()
    db=lambda a:round(20*np.log10(np.sqrt((a**2).mean())+1e-9),1); cut=lambda x,a,b:x[int(sec(a)*SR):int(sec(b)*SR)]; D=dt.datetime
    for nm,a,b in(('war',D(1939,2,1),D(1945,5,1)),('two voices',D(1947,2,1),D(1968,10,1)),('one voice',D(1969,6,1),D(1975,10,1)),('after',D(1976,1,1),D(1978,12,1))): print(nm.ljust(11),'mix',db(cut(mix,a,b)),'| before limiter: drone',db(cut(dr,a,b)),'notes',db(cut(dry,a,b)),'pads',db(cut(far,a,b)))
    # is each bell heard above everything else?
    v=[]
    for e in ev:
        if e.get('none'): continue
        i=int((PRE+e['s'])*SR); v.append(db(mix[i:i+int(.3*SR)])-db(mix[i-int(.35*SR):i-int(.05*SR)]))
    print('bell onset above what was just before, dB: min %.1f median %.1f'%(min(v),sorted(v)[len(v)//2]),'| peak before limiter',round(pk,2),'| Moon notes',len(SY),'| length',round(TOTAL,1))
