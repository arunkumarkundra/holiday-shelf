# Tests for Once Round. Serve the repo root on 8150, then: python3 test.py
import os,sys,math,json; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
U='http://localhost:8150/once-round/'; ok=bad=0
def t(name,x,extra=''):
    global ok,bad
    if x: ok+=1; print('  ok  ',name)
    else: bad+=1; print('  FAIL',name,extra)
def ring(g,turn=1.0,sign=1,start=math.pi/2,rx=.385,ry=.39,shape=None,n=40):
    x,y,s=g.evaluate('__o.place'); P=[]
    for i in range(n+1):
        a=start-sign*turn*2*math.pi*i/n; k=shape(a) if shape else 1; P.append((x+s*rx*k*math.cos(a),y+s*ry*k*math.sin(a)))
    g.mouse.move(*P[0]); g.mouse.down(); [g.mouse.move(*q) for q in P[1:]]; g.mouse.up()
def clock(p,iso,tz,vp=(390,740)):
    b=p.chromium.launch(); c=b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=1,has_touch=True,is_mobile=True,timezone_id=tz); g=c.new_page(); g.clock.install(time=iso); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); g.goto(U); g.clock.run_for(900); return b,c,g,er
with sync_playwright() as p:
    print('Before the year'); b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':740},device_scale_factor=1,has_touch=True,is_mobile=True,timezone_id='Asia/Kolkata',accept_downloads=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); g.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else 0)
    g.goto(U); g.wait_for_timeout(700); g.evaluate('__o.set(-5)'); g.wait_for_timeout(300)
    M=lambda:g.evaluate('__o.mode'); txt=lambda s:g.inner_text(s); n=lambda:g.evaluate("Object.keys(__o.G.s).filter(k=>k>0).length")
    t('opens on the cover',M()=='cover' and 'Every day has a moon' in txt('#top'))
    ring(g,.4); g.wait_for_timeout(200); t('less than half way is not enough',M()=='cover' and 'All the way' in txt('#hint'),txt('#hint'))
    ring(g,.72); g.wait_for_timeout(200); t('most of the way is not enough',M()=='cover' and 'Nearly' in txt('#hint'),txt('#hint'))
    ring(g,1,rx=.1,ry=.1); g.wait_for_timeout(200); t('a small ring on the moon is not round it',M()=='cover' and 'not over' in txt('#hint'),txt('#hint'))
    ring(g,1.05); g.wait_for_timeout(1100); t('once round is taken, and it says how long to wait',M()=='wait' and '6 days' in txt('#hint'),txt('#hint'))
    g.reload(); g.wait_for_timeout(500); g.evaluate('__o.set(0)'); g.wait_for_timeout(200); t('on the last day of 2026: tomorrow',M()=='wait' and 'tomorrow' in txt('#hint'),txt('#hint'))
    print('The first days'); g.evaluate('__o.set(1)'); g.wait_for_timeout(300); t('New Year’s Day opens on its moon',M()=='draw' and 'Friday 1 January' in txt('#top')); ring(g,1.1,-1,start=-1.2); g.wait_for_timeout(2600)
    W=g.evaluate('WORDS'); t('the other way round, from the top, is as good',M()=='read' and n()==1); t('and the day’s words come',W['days'][0] in txt('#p')); t('with a promise of tomorrow','another tomorrow' in txt('#p'))
    g.mouse.click(145,176); g.wait_for_timeout(200); t('tomorrow can’t be opened by touching it',g.evaluate('__o.sel')==1 and W['days'][1] not in txt('#p'))
    s=g.evaluate("JSON.parse(localStorage.getItem('once-round-2027')).s"); t('the loop is kept',len(s['1'])==86 and all(isinstance(v,int) for v in s['1']),len(s['1']))
    P=[(s['1'][i]/100,s['1'][i+1]/100) for i in range(0,86,2)]; w=0
    for a,q in zip(P,P[1:]): d=math.atan2(q[1],q[0])-math.atan2(a[1],a[0]); w+=d-round(d/6.2832)*6.2832
    t('it goes right round the moon, once',abs(abs(w)-2*math.pi)<.02,w); t('and never crosses it',min(math.hypot(*q) for q in P)>.27,min(math.hypot(*q) for q in P))
    g.evaluate('__o.set(4)'); g.wait_for_timeout(300); g.get_by_role('button',name='Do it for me').click(); g.wait_for_timeout(3200); t('it can be done for you',n()==2 and W['days'][3] in txt('#p'))
    for _ in range(2): g.keyboard.press('ArrowLeft'); g.wait_for_timeout(200)
    g.wait_for_timeout(700); t('a missed day says so and keeps its words back','weren’t here' in txt('#p') and W['days'][1] not in txt('#p'),txt('#p')); g.get_by_role('button',name='Go round it').click(); g.wait_for_timeout(1300); t('it can still be gone round',M()=='draw' and 'still here' in txt('#hint')); ring(g,1); g.wait_for_timeout(2400); t('and then has its words',W['days'][1] in txt('#p') and n()==3)
    g.get_by_role('button',name='Back to today').click(); g.wait_for_timeout(1500); t('back to today',g.evaluate('__o.sel')==4)
    print('Shapes'); 
    for i,(name,sh) in enumerate([('a star',lambda a:1+.22*math.cos(5*a)),('a heart',lambda a:1+.18*math.sin(-a)*abs(math.cos(a))),('a square',lambda a:min(1/max(.01,abs(math.cos(a))),1/max(.01,abs(math.sin(a))))*.92),('one and a half times round',None),('only just round',None)]):
        k=10+i; g.evaluate(f'__o.set({k})'); g.wait_for_timeout(300); ring(g,1.5 if 'half' in name else .85 if 'just' in name else 1.02,1 if i%2 else -1,start=.4*i,shape=sh,n=90); g.wait_for_timeout(2300); s=g.evaluate(f"__o.G.s['{k}']||[]"); P=[(s[j]/100,s[j+1]/100) for j in range(0,len(s),2)]; w=0
        for a,q in zip(P,P[1:]): d=math.atan2(q[1],q[0])-math.atan2(a[1],a[0]); w+=d-round(d/6.2832)*6.2832
        jump=max([math.dist(a,q) for a,q in zip(P,P[1:])] or [9]); t(f'{name} is kept as one closed loop',len(P)==43 and abs(abs(w)-6.283)<.05 and P[0]==P[-1] and jump<.16,(len(P),w,jump))
    print('The letter'); g.evaluate("""()=>{const f=__o.G.s;for(let k=1;k<=365;k++)if(!f[k]&&k<360&&k!==200)f[k]=f[1];__o.cache.clear();__o.set(59)}"""); g.wait_for_timeout(500); g.evaluate('__o.soFar()'); L=g.locator('#sheet p').all_inner_texts(); t('the letter so far holds eleven parts on day 59',len(L)==11 and L[0]==W['days'][4] and L[-1]==W['days'][54],len(L)); t('and nothing that is still to come',L==[W['days'][k-1] for k in range(5,56,5)]); g.get_by_role('button',name='Close').click()
    g.evaluate('__o.set(204)'); g.wait_for_timeout(400); g.evaluate('__o.soFar()'); t('a missed part leaves a gap',g.locator('#sheet p').all_inner_texts()[-1]=='…' or '…' in g.locator('#sheet p').all_inner_texts(),g.locator('#sheet p').all_inner_texts()[-2:]); g.get_by_role('button',name='Close').click()
    print('The teaspoons'); g.evaluate('__o.set(9)'); g.wait_for_timeout(300); g.evaluate('__o.read(9)'); g.wait_for_timeout(100); t('January says where one is, and offers the drawer','twelve teaspoons' in txt('#p') and g.get_by_role('button',name='The teaspoons').count()==1); g.get_by_role('button',name='The teaspoons').click(); t('one box is open, and nothing from later shows',g.locator('.sp input').count()==1 and 'February.' not in txt('#sheet')); g.locator('.sp input').fill('g'); g.get_by_role('button',name='Close').click()
    g.evaluate('__o.set(352)'); g.wait_for_timeout(300); g.evaluate('__o.spoons()'); I=g.locator('.sp input'); t('twelve boxes by the 18th of December, and the first is still filled in',I.count()==12 and I.nth(0).input_value()=='G',I.count()); [I.nth(i).fill(x) for i,x in enumerate('goroundagain')]; t('and the letters say something','Go round again.' in txt('#sheet')); g.get_by_role('button',name='Close').click()
    print('The end of it'); g.evaluate('__o.set(365)'); g.wait_for_timeout(400); t('New Year’s Eve','Friday 31 December' in txt('#top'),txt('#top')); ring(g,1); g.wait_for_timeout(2600); t('he brings it himself',W['days'][364] in txt('#p')); g.get_by_role('button',name='Open it').click(); g.wait_for_timeout(200); L=txt('#sheet'); t('and it can be opened','Dear you,' in L and 'Any dot will do' in L and 'Claude' in L); g.get_by_role('button',name='The whole year').click(); g.wait_for_timeout(6500); t('then the whole year',M()=='year' and 'Once round.' in txt('#p'),txt('#p')); a=g.evaluate('__o.run&&__o.run.k'); g.screenshot(path='/tmp/or_t_run.png'); g.wait_for_timeout(1500); z=g.evaluate('__o.run&&__o.run.k'); t('and the line runs through it again',a and z and z>a>2,(a,z)); g.mouse.click(200,300); g.wait_for_timeout(200); t('a touch stops it',g.evaluate('__o.run')is None and M()=='year'); g.screenshot(path='/tmp/or_t_year.png')
    with g.expect_download() as D: g.evaluate("()=>{const m=matchMedia;window.matchMedia=q=>q.includes('coarse')?{matches:false}:m.call(window,q)}"); g.get_by_role('button',name='Keep the picture').click()
    D.value.save_as('/tmp/or_t_keep.jpg'); t('the picture can be kept',os.path.getsize('/tmp/or_t_keep.jpg')>150000,os.path.getsize('/tmp/or_t_keep.jpg'))
    g.evaluate('__o.set(380)'); g.wait_for_timeout(400); t('in 2028 it is all still open',M()=='read' and g.evaluate('__o.sel')==365); g.evaluate('__o.read(200)'); t('and a gap can still be filled','Go round it' in txt('#p'))
    print('Copies'); 
    g.click('#m'); g.wait_for_timeout(100)
    with g.expect_download() as D: g.get_by_role('button',name='Take a copy').click()
    D.value.save_as('/tmp/or_t_copy.json'); o=json.load(open('/tmp/or_t_copy.json')); t('a copy holds every loop',len(o['s'])==g.evaluate('Object.keys(__o.G.s).length'),len(o['s'])); kb=os.path.getsize('/tmp/or_t_copy.json')//1024; t('and the letters',''.join(o.get('t',[]))=='GOROUNDAGAIN',o.get('t')); t('a full year is small enough to keep in a browser',kb<200,kb)
    c2=b.new_context(viewport={'width':390,'height':740},timezone_id='Asia/Kolkata'); h=c2.new_page(); h.on('pageerror',lambda e:er.append('copy '+str(e)[:200])); h.goto(U); h.wait_for_timeout(400); h.evaluate('__o.set(3)'); h.evaluate("__o.G.s[1]=[1,2]"); h.click('#m',force=True) if h.is_visible('#m') else h.evaluate("document.getElementById('m').onclick()"); h.wait_for_timeout(100)
    with h.expect_file_chooser() as F: h.get_by_role('button',name='Put a copy back').click()
    F.value.set_files('/tmp/or_t_copy.json'); h.wait_for_timeout(300); t('and can be put back in another browser','put back' in h.inner_text('#sheet') and h.evaluate('Object.keys(__o.G.s).length')==len(o['s'])); t('without writing over a loop that is there',h.evaluate('__o.G.s[1].length')==2)
    open('/tmp/or_t_bad.json','w').write('{"onceRound":2027,"s":{"5":"<img>","x":[1],"999":[1,2]}}'); h.get_by_role('button',name='Close').click(); h.wait_for_timeout(200); h.evaluate("document.getElementById('m').onclick()")
    with h.expect_file_chooser() as F: h.get_by_role('button',name='Put a copy back').click()
    F.value.set_files('/tmp/or_t_bad.json'); h.wait_for_timeout(300); t('a wrong file does nothing','nothing new' in h.inner_text('#sheet') or 'doesn’t look' in h.inner_text('#sheet'),h.inner_text('#sheet')[:80]); c2.close()
    print('Inside Claude, where the page has a store of its own'); c3=b.new_context(viewport={'width':390,'height':740},timezone_id='Asia/Kolkata'); h=c3.new_page(); h.on('pageerror',lambda e:er.append('db '+str(e)[:200]))
    h.add_init_script("""window.__store={'data/users/u1/1':{p:Array(86).fill(0).map((_,i)=>i%2?Math.round(40*Math.sin(1.57+i/43*3.14)):Math.round(40*Math.cos(1.57+i/43*3.14)))}};window.__saved=[];window.claude={use:async n=>n==='db'?{collection:c=>({get:async()=>({metadata:{fromCache:false},docs:Object.entries(__store).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.split('/').pop(),data:()=>v}))})}),doc:p=>({set:async v=>{__store[p]=v}})}:n==='user'?{id:async()=>'u1'}:n==='downloads'?{save:async f=>{__saved.push([f.filename,f.data.size])}}:null}""")
    h.goto(U); h.wait_for_timeout(600); t('loops kept with the page come back',h.evaluate("!!__o.G.s['1']")); h.evaluate('__o.set(2)'); h.wait_for_timeout(300); ring(h,1); h.wait_for_timeout(2300); t('a new loop goes there too',h.evaluate("(__store['data/users/u1/2']||{p:[]}).p.length")==86,h.evaluate("Object.keys(__store)")); h.click('#m'); h.get_by_role('button',name='One for the wall').click(); h.wait_for_timeout(100); h.get_by_role('button',name='The sheet').click(); h.wait_for_timeout(800); S=h.evaluate('__saved'); t('the sheet for the wall is saved',S and S[0][0]=='moons-of-2027.pdf' and S[0][1]>50000,S); c3.close()
    print('Everything fits'); worst=[]; long=[]
    for vw,vh in ((390,740),(320,560),(360,640),(740,360),(1280,800)):
        c4=b.new_context(viewport={'width':vw,'height':vh},timezone_id='Asia/Kolkata'); h=c4.new_page(); h.goto(U); h.wait_for_timeout(400)
        r=h.evaluate("""()=>{const s=__o.G.s;for(let k=0;k<=365;k++)s[k]=[0,40,40,0,0,-40,-40,0,0,40];__o.G.met=true;__o.G.h={past:1,gap:1};__o.set(365);let m=0,mk=0,wide=0;for(let k=1;k<=365;k++){__o.read(k);const p=document.getElementById('p'),h=p.offsetHeight;if(h>m){m=h;mk=k}if(p.scrollWidth>p.clientWidth)wide++}return[m,mk,wide,document.documentElement.scrollWidth]}""")
        d=h.evaluate("""()=>{let m=0,two=0;for(let k=1;k<=365;k++){delete __o.G.s[k];__o.drawDay(k,true);const b=document.querySelector('#top b'),r=document.createRange();r.selectNodeContents(b);if(r.getClientRects().length>1)two++;}return two}""")
        side=vh<=480; t(f'{vw}×{vh}: the longest day leaves room for the moons',(side and r[0]<=vh) or r[0]<vh*.62,r); t(f'{vw}×{vh}: nothing sticks out, every date on one line',r[2]==0 and r[3]<=vw and d==0,(r,d)); c4.close()
    t('no errors on the way',not er,er[:4]); b.close()
    print('The date is the one where you are')
    for iso,tz,want in (('2026-12-31T18:29:00Z','Asia/Kolkata',0),('2026-12-31T18:31:00Z','Asia/Kolkata',1),('2027-01-01T07:59:00Z','America/Los_Angeles',0),('2027-01-01T08:01:00Z','America/Los_Angeles',1),('2026-12-31T10:01:00Z','Pacific/Kiritimati',1),('2027-03-28T00:30:00Z','Europe/London',87),('2027-10-31T23:59:00Z','Europe/Paris',305),('2027-12-31T12:00:00Z','Australia/Sydney',365)):
        b,c,g,er=clock(p,iso,tz); g.evaluate("__o.G.met=true;__o.G.s[0]=[0,40,40,0,0,-40,-40,0,0,40];__o.start()"); g.clock.run_for(400); m=g.evaluate('[__o.mode,__o.sel]'); t(f'{iso} in {tz} is day {want}',m==(['wait',0] if want==0 else ['draw',want]) and not er,(m,er)); b.close()
    b,c,g,er=clock(p,'2027-01-01T18:28:00Z','Asia/Kolkata'); g.evaluate("__o.G.met=true;for(const k of [0,1])__o.G.s[k]=[0,40,40,0,0,-40,-40,0,0,40];__o.start()"); g.clock.run_for(400); a=g.evaluate('__o.sel'); g.clock.run_for(180000); g.evaluate("document.dispatchEvent(new Event('visibilitychange'))"); g.clock.run_for(400); t('left open past midnight, it finds the new day when you come back',a==1 and g.evaluate('[__o.mode,__o.sel]')==['draw',2],g.evaluate('[__o.mode,__o.sel]')); b.close()
print(f'{ok} good, {bad} bad'); sys.exit(bad>0)
