import base64,json,wave,sys,numpy as np
from playwright.sync_api import sync_playwright
ids=sys.argv[2:]; sec=int(sys.argv[1])
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto('http://localhost:8129/index.html'); g.wait_for_timeout(400)
    for k in ids:
        r=g.evaluate(f"__w.bounce('{k}',{sec})"); d=base64.b64decode(r['pcm']); w=wave.open(f'{k}.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100); w.writeframes(d); w.close(); json.dump(r['log'],open(f'{k}.json','w'))
        x=np.frombuffer(d,'<i2').astype(float)/32768; print(k,len(x)//88200,'s peak %.2f rms %.3f clipped %d'%(abs(x).max(),x.std(),(abs(x)>.999).sum()), [l[1] for l in r['log']][:9])
    b.close()
