# Writes pieces of the night to sound files and measures them with workshop/ears.py. Serve the repo root on 8150 first. python3 listen.py [all]
import os,sys,base64,subprocess; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE+'/..')
P=[('station',26,30),('moon',80,22),('river',165,26),('wedding',244,32),('beside',284,26),('rain',340,28),('frogs',406,30),('tunnels',468,40),('junction',520,34),('mist',580,28),('morning',640,34),('home',700,28)]
if sys.argv[1:]==['all']: P=[('whole',0,730)]
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.goto('http://localhost:8150/window-seat/'); g.wait_for_timeout(600)
    for n,t,s in P:
        r=g.evaluate("""async([t,s])=>{const b=await Sound.render(t,s),d=b.getChannelData(0),o=new Int16Array(d.length);let m=0;for(let i=0;i<d.length;i++){m=Math.max(m,Math.abs(d[i]));o[i]=Math.max(-1,Math.min(1,d[i]))*32767}const u=new Uint8Array(o.buffer);let q='';for(let i=0;i<u.length;i+=32768)q+=String.fromCharCode(...u.subarray(i,i+32768));return[m,btoa(q)]}""",[t,s])
        f=f'/tmp/ws_{n}.wav'; subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar','22050','-ac','1','-i','-',f],input=base64.b64decode(r[1])); import ears; print(n.ljust(10),'peak %.2f'%r[0],ears.meas(ears.load(f,0,s)))
    b.close()
