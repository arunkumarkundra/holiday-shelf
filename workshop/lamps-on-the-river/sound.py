import base64,numpy as np,wave
from playwright.sync_api import sync_playwright
INIT="""window.AudioContext=function(){const o=new OfflineAudioContext(2,44100*50,44100);window.__off=o;o.resume=async()=>{};o.suspend=async()=>{};return o}"""
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.add_init_script(INIT); g.goto('http://localhost:8150/lamps-on-the-river/'); g.wait_for_timeout(500)
    d=g.evaluate("""async()=>{const OLD=false;__r.boot();if(!OLD)await new Promise(r=>setTimeout(r,1500));const N=[146.83,174.61,196,220,261.63,293.66,349.23,392];let t=6,i=0;while(t<44){__r.chime(N[(i*3)%8],i<5?.9:.34,(i%5-2)*.25,t);t+=i<5?2.2:6;i++}const b=await __off.startRendering(),L=b.getChannelData(0),R=b.getChannelData(1),o=new Int16Array(L.length*2);for(let i=0;i<L.length;i++){o[2*i]=L[i]*32767;o[2*i+1]=R[i]*32767}let s='';const u=new Uint8Array(o.buffer);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}"""); b.close()
d=base64.b64decode(d);w=wave.open('river.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(44100);w.writeframes(d);w.close();x=np.frombuffer(d,'<i2')/32768;print('peak %.2f'%abs(x).max())
