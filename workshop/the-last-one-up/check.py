"""python3 check.py <out folder of render.py --stems>: is every note the note it should be, and does anything rub?"""
import json,sys,numpy as np
O=sys.argv[1];T=json.load(open(O+'/time.json'));Z=np.load(O+'/stems.npz');SR=44100;bad=0;NM='C C# D D# E F F# G G# A A# B'.split();nm=lambda m:NM[m%12]+str(m//12-1)
for k,L in T['notes'].items():
    x=Z[k];C=[];lv=[]
    for t,d,m in L:
        if d<.45: continue
        a=int((t+.12)*SR);n=int(min(d-.1,1.6)*SR);s=x[a:a+n];lv.append(20*np.log10(np.sqrt((s**2).mean())+1e-9))
        if k=='harp': continue
        g=440*2**((m-69)/12);X=np.abs(np.fft.rfft(s*np.hanning(n),4*SR));f=np.fft.rfftfreq(4*SR,1/SR);num=den=0
        for h in(1,2,3):
            q=(f>g*h*.96)&(f<g*h*1.04);i=X[q].argmax();num+=X[q][i]*1200*np.log2(f[q][i]/(g*h));den+=X[q][i]
        c=num/den;half=X[(f>g*.48)&(f<g*.52)].max()/X[(f>g*.96)&(f<g*1.04)].max();C.append(c)
        if abs(c)>18 or half>1.5: bad+=1;print(k,t,nm(m),'cents',round(c),'octave below',round(half,2))
    print(k.ljust(9),len(L),'notes','cents',round(float(np.mean(C)),1) if C else '-','+-',round(float(np.std(C)),1) if C else '-','level',round(float(np.median(lv)),1),'+-',round(float(np.std(lv)),1))
# what sounds together on every beat: seconds and ninths that stay for a beat or more
S=json.load(open(O+'/score.json'));seen={}
for b0,b1 in zip(T['bars'],T['bars'][1:]):
    for i in range(3):
        t=b0+(b1-b0)*(i+.5)/3;P=[(m,k) for a,d,m,k in S if a<=t<a+d-.05];
        for i1,(m,k) in enumerate(P):
            for q,j in P[:i1]:
                if abs(m-q)%12 in(1,11) and abs(m-q)<26: seen.setdefault((min(m,q),max(m,q)),[]).append((round(t,1),k,j))
for (a,b),L in sorted(seen.items(),key=lambda x:-len(x[1])): print(nm(a),nm(b),len(L),L[:4])
print('bad',bad)
