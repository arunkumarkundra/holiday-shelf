"""Cuts the recordings the page needs. python3 samples.py <folder of a VSCO-2-CE checkout>
Bells: a glockenspiel, played back slower than recorded, so that it sounds lower and rounder. Harp and marimba: as recorded.
All three from VS Chamber Orchestra: Community Edition (CC0). The piano is Soft Pedal's (Salamander, Alexander Holm, CC BY 3.0)."""
import sys,subprocess,json,shutil,numpy as np
SR=44100;src=sys.argv[1]+'/';out='../../one-bell-each/sound/'
W={'bell':[('Percussion/Glock/glock_medium_G4.wav',79),('Percussion/Glock/glock_medium_C5.wav',84),('Percussion/Glock/glock_medium_G5.wav',91)],
'harp':[(f'Strings/Harp/KSHarp_{n}_mf.wav',m) for n,m in (('B3',59),('D4',62),('F4',65),('A4',69),('C5',72),('E5',76),('G5',79),('B5',83))],
'wood':[(f'Percussion/Marimba/Marimba_hit_Outrigger_{n}_loud_01.wav',m) for n,m in (('B2',59),('F3',65),('C4',72),('G4',79),('B4',83))]}
J={}
for k,L in W.items():
    J[k]=[]
    for f,m in L:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src+f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
        a=abs(x).max(1); on=max(0,int(np.argmax(a>a.max()*.08))-int(.006*SR)); x=x[on:on+int((4.5 if k!='wood' else 2.6)*SR)]; n=min(len(x)//2,int(1.5*SR)); x[-n:]*=(np.cos(np.linspace(0,np.pi,n))*.5+.5)[:,None]; x[:260]*=np.linspace(0,1,260)[:,None]
        s=x[2000:2000+SR].mean(1); X=abs(np.fft.rfft(s*np.hanning(len(s)),2**19)); fr=np.fft.rfftfreq(2**19,1/SR); t=440*2**((m-69)/12); w=(fr>t*.95)&(fr<t*1.05); real=69+12*np.log2(fr[w][X[w].argmax()]/440)
        if k=='bell': # a glockenspiel's second partial is louder than its note, and that is what makes it pierce: turn everything above the note well down
            F=np.fft.rfft(x,axis=0); fq=np.fft.rfftfreq(len(x),1/SR); f0=440*2**((m-69)/12); u=np.clip((np.log2(np.maximum(fq,1)/f0)-.35)/.7,0,1); F*=(10**(-(21*u*u*(3-2*u)+7*np.clip(np.log2(np.maximum(fq,1)/f0)-1.5,0,3))/20))[:,None]; x=np.fft.irfft(F,len(x),axis=0); x[:260]*=np.linspace(0,1,260)[:,None]
        x*=.16/np.sqrt((x[:SR//2]**2).mean()); x*=min(1,.95/abs(x).max()); name=f'{k}{m}.mp3'
        subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-b:a','96k',out+name],input=x.astype(np.float32).tobytes()); J[k].append([m,round(float(real),3)]); print(name,round(float(real),2),round(len(x)/SR,1),'peak',round(float(abs(x).max()),2))
J['piano']=[]
for m in range(36+3,73,3): shutil.copy(f'../../soft-pedal/piano/{m}.mp3',out+f'piano{m}.mp3'); J['piano'].append([m,m])
print(json.dumps(J,separators=(',',':')))
