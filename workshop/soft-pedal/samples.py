"""Cuts the piano recordings to what the page needs. They are the Salamander Grand Piano V3 by Alexander Holm (CC BY 3.0),
a real Yamaha C5, here in its soft layer. npm pack @audio-samples/piano-mp3-velocity5 gives the files. python3 samples.py <folder with the mp3s>"""
import sys,subprocess,json,numpy as np
SR=44100; src=sys.argv[1]; out='../../soft-pedal/piano/'
names='D#2 F#2 A2 C3 D#3 F#3 A3 C4 D#4 F#4 A4 C5 D#5 F#5 A5 C6'.split(); midi=[39+3*i for i in range(16)]; L=[]; X=[]
for n in names:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{src}/{n}v5.mp3','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    m=abs(x).max(1); on=max(0,int(np.argmax(m>m.max()*.08))-int(.010*SR)); x=x[on:on+int(9*SR)]; f=min(len(x)//2,int(2.5*SR)); x[-f:]*=(np.cos(np.linspace(0,np.pi,f))*.5+.5)[:,None]; x[:220]*=np.linspace(0,1,220)[:,None]
    X.append(x); L.append(20*np.log10(np.sqrt((x[:SR*3//4]**2).mean())))
# the recordings are uneven, note to note, as any piano is: move each two thirds of the way to a smooth line
fit=np.polyval(np.polyfit(midi,L,2),midi); G=[10**((f-l)*.67/20) for f,l in zip(fit,L)]
pk=max((abs(x)*g).max() for x,g in zip(X,G))
for m,x,g,n,l,f in zip(midi,X,G,names,L,fit):
    y=(x*g/pk*.89).astype(np.float32); subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-b:a','112k',f'{out}{m}.mp3'],input=y.tobytes()); print(n,m,f'{len(x)/SR:.1f}s level {l:.1f} line {f:.1f}')
