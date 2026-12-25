"""The lamps' notes: six harp strings and one glockenspiel bar, softened. python3 samples.py <folder of a VSCO-2-CE checkout> (Versilian Studios, CC0)"""
import sys,subprocess,numpy as np
from scipy.signal import butter,sosfiltfilt
S=44100
for f,m in (('E3',52),('G3',55),('B3',59),('D4',62),('F4',65),('A4',69)):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{sys.argv[1]}/Strings/Harp/KSHarp_{f}_mf.wav','-f','f32le','-ac','2','-ar',str(S),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
    a=abs(x).max(1); on=max(0,int(np.argmax(a>a.max()*.08))-260); x=x[on:on+7*S].copy(); x=sosfiltfilt(butter(1,2200,'low',fs=S,output='sos'),x,axis=0)
    n=int(.035*S); x[:n]*=(np.sin(np.linspace(0,np.pi/2,n))**2)[:,None]; k=min(len(x)//2,3*S); x[-k:]*=(np.cos(np.linspace(0,np.pi,k))*.5+.5)[:,None]; x*=.14/np.sqrt((x[:S]**2).mean()); x*=min(1,.9/abs(x).max())
    subprocess.run(['ffmpeg','-y','-v','error','-f','f64le','-ac','2','-ar',str(S),'-i','-','-b:a','96k',f'../../lamps-on-the-river/sound/harp{m}.mp3'],input=x.tobytes()); print(f,m,round(len(x)/S,1),round(abs(x).max(),2))
