# rough stand-ins for "harsh": how much energy sits where ears are most sensitive, brightness, and roughness (fast beating between partials)
import sys,subprocess,numpy as np
def load(f,ss=0,t=60):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',f,'-ac','1','-ar','32000','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,'<f4').astype(float)
def aw(f): f2=f*f; return (12194**2*f2*f2/((f2+20.6**2)*np.sqrt((f2+107.7**2)*(f2+737.9**2))*(f2+12194**2)+1e-9))
def meas(x,sr=32000):
    n=8192;h=4096;w=np.hanning(n);F=np.array([np.abs(np.fft.rfft(x[i:i+n]*w))**2 for i in range(0,len(x)-n,h)]);f=np.fft.rfftfreq(n,1/sr);P=F.mean(0)*aw(f)**2;T=P.sum()
    share=lambda a,b:100*P[(f>=a)&(f<b)].sum()/T
    rough=[]
    for S in F[::6]:
        q=S*aw(f)**2;pk=[i for i in range(2,1300) if q[i]>q[i-1] and q[i]>=q[i+1] and q[i]>1e-4*q.max()];pk=sorted(pk,key=lambda i:-q[i])[:40];r=0
        for a in range(len(pk)):
            for b in range(a):
                f1,f2=sorted((f[pk[a]],f[pk[b]]));s=.24/(.0207*f1+18.96);d=f2-f1;r+=np.sqrt(q[pk[a]]*q[pk[b]])*(np.exp(-3.5*s*d)-np.exp(-5.75*s*d))
        rough.append(r/(q.sum()+1e-12))
    return dict(centroid=round((P*f).sum()/T),s1k2=round(share(1000,2000),1),s2k5=round(share(2000,5000),1),s5k=round(share(5000,16000),1),rough=round(1000*float(np.mean(rough)),1),rms_db=round(10*np.log10(np.mean(x*x)+1e-12),1))
if __name__=='__main__':
    for a in sys.argv[1:]:
        f,*r=a.split('@');print(a.split('/')[-1].ljust(34),meas(load(f,*(map(float,r[0].split(',')) if r else (0,70)))))
