"""Records a song as a steady group would play it, for ears.py: python3 listen.py <folder>, with the repo served on port 8150."""
import asyncio,sys,base64,subprocess;from playwright.async_api import async_playwright
JS="""async([i,k])=>{const S=__b.SONGS[i],sr=44100,T=S.bpm/60,ac=new OfflineAudioContext(2,Math.ceil((S.len/T+4)*sr),sr),to=__b.wire(ac),B={};await __b.get(ac,k,B);await __b.get(ac,'piano',B);
for(const a of S.acc)__b.hit(ac,to,B,'piano',a.m,a.v,.3+a.t/T,a.d/T);for(const n of S.notes){const h=n.all?[0,4,7,12]:[0];h.forEach((x,j)=>__b.hit(ac,to,B,k,n.m+x,n.all?.72:.78,.3+n.t/T+j*.06))}
const b=await ac.startRendering(),L=b.getChannelData(0),R=b.getChannelData(1),o=new Int16Array(L.length*2);let pk=0;for(let j=0;j<L.length;j++){pk=Math.max(pk,Math.abs(L[j]),Math.abs(R[j]));o[2*j]=Math.max(-1,Math.min(1,L[j]))*32767;o[2*j+1]=Math.max(-1,Math.min(1,R[j]))*32767}
const u=new Uint8Array(o.buffer);let t='';for(let j=0;j<u.length;j+=32768)t+=String.fromCharCode.apply(null,u.subarray(j,j+32768));return[btoa(t),pk]}"""
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(); g=await b.new_page(); await g.goto('http://localhost:8150/one-bell-each/')
        for i,k in ((1,'bell'),(3,'bell'),(5,'bell'),(7,'bell'),(3,'harp'),(1,'wood')):
            t,pk=await g.evaluate(JS,[i,k]); f=f'{sys.argv[1]}/{i}{k}.wav'; subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ac','2','-ar','44100','-i','-',f],input=base64.b64decode(t)); print(i,k,'peak',round(pk,2)); print('  ',subprocess.run(['python3','ears.py',f],capture_output=True,text=True,cwd='/home/claude/holiday-shelf/workshop').stdout.strip()[-400:])
        await b.close()
asyncio.run(m())
