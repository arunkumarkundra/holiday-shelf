"""Plays all six pieces with the page's own piano, faster than real time, and saves soft-pedal/soft-pedal.mp3.
Serve the repo on port 8150 first. python3 record.py <folder for the wavs>"""
import asyncio,sys,base64,subprocess,json;from playwright.async_api import async_playwright
O=sys.argv[1]; NAMES={}
JS="""async k=>{const s=__s,m=s.M.find(x=>x.id===k),sr=44100,pre=new OfflineAudioContext(2,sr,sr);window.__S=window.__S||await s.load(pre);const ac=new OfflineAudioContext(2,Math.ceil((m.end+1.2)*sr),sr),to=s.wire(ac,s.room(ac));
for(const n of m.n)s.strike(ac,to,window.__S,n,n[0]+.25,1);const b=await ac.startRendering(),L=b.getChannelData(0),R=b.getChannelData(1),o=new Int16Array(L.length*2);let pk=0;for(let i=0;i<L.length;i++){pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i]));o[2*i]=Math.max(-1,Math.min(1,L[i]))*32767;o[2*i+1]=Math.max(-1,Math.min(1,R[i]))*32767}
let u=new Uint8Array(o.buffer),t='';for(let i=0;i<u.length;i+=32768)t+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return[btoa(t),pk,m.title]}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(); g.on('pageerror',lambda e:print('ERROR',e)); await g.goto('http://localhost:8150/soft-pedal/')
        for k in 'first kettle cats rain dishes last'.split():
            t,pk,ti=await g.evaluate(JS,k); r=base64.b64decode(t); f=f'{O}/{k}.wav'
            subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ac','2','-ar','44100','-i','-',f],input=r); print(k,'peak',round(pk,3),round(len(r)/4/44100,1),'s')
        await b.close()
    lst=''.join(f"file '{O}/{k}.wav'\n" for k in 'first kettle cats rain dishes last'.split()); open(O+'/list.txt','w').write(lst)
    subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',O+'/list.txt','-b:a','128k','-metadata','title=Soft Pedal','-metadata','artist=Claude','-metadata','date=2026','-metadata','comment=Six short pieces for a quiet piano. Piano: Salamander Grand Piano by Alexander Holm, CC BY 3.0','../../soft-pedal/soft-pedal.mp3'])
asyncio.run(m())
