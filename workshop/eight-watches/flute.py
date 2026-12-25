"""Turns six long, soft, plain flute notes and one harp string into the material the page plays from.
python3 flute.py <folder of a VSCO-2-CE checkout>    (Versilian Studios, CC0)
Each flute note is straightened: its pitch is measured cycle by cycle and taken out, and so is any slow swelling, so that the
page can put the raga's own pitch and loudness in. Every file starts at the same point of the wave and holds whole waves only,
so two neighbouring notes can be mixed while the voice slides from one to the other, and the end runs into the beginning."""
import sys,json,subprocess,wave,numpy as np
from scipy.signal import butter,sosfiltfilt,hilbert,resample_poly
from scipy.interpolate import CubicSpline
S=44100;src=sys.argv[1]+'/';out='../../eight-watches/sound/'
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(S),'-'],capture_output=True).stdout,np.float32).astype(float)
def wr(f,x):
    with wave.open(out+f,'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050); w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
J={}
for n,m in (('C3',60),('E3',64),('A3',69),('C4',72),('E4',76),('A4',81)):
    x=rd(f'{src}Woodwinds/Flute/susNV/LDFlute_susNV_{n}_v1_1.wav'); on=int(np.argmax(abs(x)>abs(x).max()*.1)); x=x[on+int(.9*S):on+int(7.4*S)]; f0=440*2**((m-69)/12)
    b=sosfiltfilt(butter(4,[f0*.75,f0*1.35],'band',fs=S,output='sos'),x); ph=np.unwrap(np.angle(hilbert(b)))/(2*np.pi); e=int(.1*S); ph,x=ph[e:-e],x[e:-e]
    N=22050/f0; c0=np.ceil(ph[0]); cyc=int((ph[-1]-c0)); at=np.interp(c0+np.arange(int(cyc*N))/N,np.maximum.accumulate(ph),np.arange(len(ph)))
    y=CubicSpline(np.arange(len(x)),sosfiltfilt(butter(8,9000,'low',fs=S,output='sos'),x))(at)
    env=np.sqrt(sosfiltfilt(butter(2,1.2,'low',fs=22050,output='sos'),y**2).clip(1e-9)); y/=(env/env.mean())**.8
    xf=int(round(.35*22050/N)); L=cyc-xf; k=int(L*N); r=np.linspace(0,1,int(xf*N)); tail=np.interp(np.arange(len(r))/N+L,np.arange(len(y))/N,y); y=y[:k]; y[:len(r)]=y[:len(r)]*np.sin(r*np.pi/2)**2+tail*np.cos(r*np.pi/2)**2
    y*=.2/np.sqrt((y**2).mean()); wr(f'flute{m}.wav',y); J[m]=[round(N,6),L]; print(n,m,'waves',L,f'{len(y)/22050:.1f}s','peak',round(abs(y).max(),2),'pitch wander before, cents',round(1200*np.std(np.diff(ph[::2205])/(f0*.05))/np.log(2),1))
x=rd(src+'Strings/Harp/KSHarp_A2_mf.wav'); on=int(np.argmax(abs(x)>abs(x).max()*.08)); x=resample_poly(x[max(0,on-200):on+int(10*S)],1,2); x=sosfiltfilt(butter(2,1700,'low',fs=22050,output='sos'),x); x[:500]*=np.sin(np.linspace(0,np.pi/2,500))**2; x[-22050:]*=np.linspace(1,0,22050); wr('harp45.wav',x/abs(x).max()*.9)
print(json.dumps(J))
