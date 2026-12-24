# Plays the game with a (simulated) finger. python3 play.py [phone|small|wide|land] [number of drawings]
import os,sys,json,math,random; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
which=sys.argv[1] if len(sys.argv)>1 else 'phone'; N=int(sys.argv[2]) if len(sys.argv)>2 else 9
VP={'phone':(390,740),'small':(320,560),'wide':(1280,800),'land':(780,360)}[which]; touch=which!='wide'
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','oh-my-hand','drawings.json')))
SET=['jug','house','cherry','ship','cat','washer','camel','hand','elephant','barley','pig','lyre','tunic','bent','beast','rock','wheel','sandals','scorpion','profile','hammer','card','wind','ink']
WORDS=dict(jug='a jug and two cups',cherry='blossom',ship='boat',washer='washing machine',barley='wheat',bent='being late',beast='a bad idea',rock='castle',wind='a hot day')
random.seed(5)
def sample(k,w,h):
    P=[p[:2] for p in D[k] if p[1]>4]; xs=[p[0] for p in P]; ys=[p[1] for p in P]; s=min(w*.72/(max(xs)-min(xs)),h*.60/(max(ys)-min(ys))); a,b=random.uniform(-.03,.03),random.uniform(.94,1.06)
    return [((p[0]-(min(xs)+max(xs))/2)*s*b+w/2+(p[1]-100)*a+random.gauss(0,.8),(p[1]-(min(ys)+max(ys))/2)*s+h*.54+random.gauss(0,.8)) for p in P]
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport=dict(width=VP[0],height=VP[1]),device_scale_factor=2 if touch else 1,has_touch=touch,is_mobile=touch); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else None)
    g.goto('http://localhost:8150/dont-lift-a-finger/'); g.wait_for_timeout(900); cd=c.new_cdp_session(g); n=[0]
    def shot(k): g.screenshot(path=f'/tmp/dl_{which}_{k}.png')
    st=lambda:g.evaluate('__g.st')
    def finger(t,x=0,y=0): cd.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t in('touchEnd','touchCancel') else [{'x':x,'y':y,'id':1}]}) if touch else {'touchStart':lambda:(g.mouse.move(x,y),g.mouse.down()),'touchMove':lambda:g.mouse.move(x,y),'touchEnd':lambda:g.mouse.up()}[t]()
    def draw(k,part=1.0,mid=None):
        r=g.evaluate("(()=>{const r=document.querySelector('#paper').getBoundingClientRect();return[r.left,r.top,r.width,r.height]})()"); P=sample(k,r[2],r[3]); Q=[P[0]]
        for a,e in zip(P,P[1:]):
            m=max(1,int(math.hypot(e[0]-a[0],e[1]-a[1])/14)); Q+=[(a[0]+(e[0]-a[0])*i/m,a[1]+(e[1]-a[1])*i/m) for i in range(1,m+1)]
        Q=Q[:max(3,int(len(Q)*part))]; finger('touchStart',r[0]+Q[0][0],r[1]+Q[0][1])
        for i,q in enumerate(Q[1:]):
            finger('touchMove',r[0]+max(6,min(r[2]-6,q[0])),r[1]+max(6,min(r[3]-6,q[1])))
            if mid and i==int(len(Q)*.6): g.wait_for_timeout(60); shot(mid)
        finger('touchEnd'); g.wait_for_timeout(420)
    def tap(t): q=g.get_by_role('button',name=t,exact=True); q.first.tap() if touch else q.first.click()
    print('start:',st()); shot('0try'); draw('pig',.9); print('after the first line:',st()); shot('1tried'); tap('Let’s play'); g.wait_for_timeout(250); shot('2peek')
    names=['','Amma','Ravi','','Meena','','','Joe','','','','']
    for i in range(N):
        k=SET[i%len(SET)]; g.evaluate("w=>{}",''); assert st()=='peek',st()
        r=g.evaluate("(()=>{const r=document.querySelector('#peek').getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]})()"); finger('touchStart',*r); g.wait_for_timeout(420)
        if i==0: shot('3word'); w=g.inner_text('#peek'); print('word:',w)
        finger('touchEnd'); g.wait_for_timeout(120); assert st()=='ready',st()
        if i==0: shot('4ready')
        draw(k,1,'5draw' if i==0 else None); assert st()=='ask',st()
        if i==0: shot('6ask')
        tap('They got it' if i%4 else 'They gave up'); g.wait_for_timeout(200)
        g.evaluate("([i,w,n])=>{const d=__g.G.d;d[d.length-1].w=w;__g.set(d)}",[i,WORDS.get(k,k),'']); nm=names[i%len(names)]
        if nm: g.fill('#nm',nm)
        if i in(0,3): shot('7told' if i==0 else '8told')
        tap('Pass the phone on'); g.wait_for_timeout(80)
    shot('9peek'); g.locator('#jn').tap() if touch else g.locator('#jn').click(); g.wait_for_timeout(1500); shot('a_draw'); g.wait_for_timeout(N*1100+1800); shot('b_wait'); print('phase',g.evaluate('__g.phase()'))
    g.locator('#sw').tap() if touch else g.locator('#sw').click(); g.wait_for_timeout(1900); shot('c_half'); g.wait_for_timeout(3600); shot('d_lit')
    f=g.evaluate("async()=>{const b=await __g.render();return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)})}"); import base64; open(f'/tmp/dl_{which}_pic.jpg','wb').write(base64.b64decode(f.split(',')[1])); print('picture',os.path.getsize(f'/tmp/dl_{which}_pic.jpg')//1024,'KB; stored',g.evaluate("localStorage.getItem('dont-lift-a-finger').length")//1024,'KB'); print('errors',er[:4]); b.close()
