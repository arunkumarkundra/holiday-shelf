"""Opens the box with a real pointer, puts something in, and opens it again. python3 test.py, repo served on 8150."""
import json,math,sys,time
from playwright.sync_api import sync_playwright
good=bad=0
def ok(c,t):
    global good,bad
    if c: good+=1
    else: bad+=1; print('BAD',t)
A=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
def run(p,w,h,shots=None,full=True,seeds=(101,)):
    b=p.chromium.launch(args=A);x=b.new_context(viewport=dict(width=w,height=h),has_touch=True);g=x.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.goto('http://localhost:8150/open-me-slowly/');g.wait_for_timeout(1800);E=g.evaluate;m=g.mouse
    def until(js,s=12):
        t=time.time()
        while time.time()-t<s:
            if E(js): return True
            g.wait_for_timeout(60)
        return False
    def pos(x,y,z): return E(f'__b.scr({x},{y},{z})')
    still='!__b.moving&&!__b.halt'
    def panel():
        until(still);a=pos(1.67,-.04,.3);c=pos(1.67,-.04,-1.0);m.move(*a);m.down();m.move((a[0]+c[0])/2,(a[1]+c[1])/2,steps=6);m.move(*c,steps=6);m.up();return until('__b.S.stage>=1')
    def wheels():
        until(still);g.wait_for_timeout(500)
        for i in range(3):
            q=pos(1.57,-.19,(1-i)*.52);n=(E('__b.N')[i]-E(f'__b.drums[{i}].v'))%8
            if i==1 and n:   # one by swiping
                for _ in range(n): m.move(q[0],q[1]);m.down();m.move(q[0],q[1]-12,steps=3);m.move(q[0],q[1]-26,steps=3);m.up();g.wait_for_timeout(50)
            else:
                for _ in range(n): m.click(*q);g.wait_for_timeout(40)
        return until('__b.S.stage>=2')
    def knock(bad=False):
        until('__b.S.stage===2&&'+still);g.wait_for_timeout(200);q=pos(0,-.24,1.18);r=E('__b.rhythm');
        if bad: r=[0,.4]
        E(f'''new Promise(d=>{{const r={r},c=document.querySelector('#c'),f=t=>{{for(const k of['pointerdown','pointerup'])c.dispatchEvent(new PointerEvent(k,{{pointerId:1,clientX:{q[0]},clientY:{q[1]},bubbles:true}}))}};c.setPointerCapture=()=>{{}};r.forEach(t=>setTimeout(f,t*900));setTimeout(()=>{{delete c.setPointerCapture;d()}},r[r.length-1]*900+300)}})''');
        if bad: g.wait_for_timeout(1900);return E('__b.S.stage')==2
        return until('__b.S.stage>=3',4)
    def roll():
        until('__b.S.stage===3&&__b.b.drop===0&&'+still);cx,cy=w/2,min(h*.8,h-115);m.move(cx,cy);m.down();t=time.time();path=E('__b.maze.path.map(__b.maze.c)');k=1
        while time.time()-t<70 and E('__b.S.stage')==3 and not E('__b.halt'):
            s=E('({x:__b.b.x,z:__b.b.z,vx:__b.b.vx,vz:__b.b.vz})')
            while k<len(path)-1 and math.hypot(path[k][0]-s['x'],path[k][1]-s['z'])<.1: k+=1
            ax=(path[k][0]-s['x'])*2.2-s['vx']*1.1;az=(path[k][1]-s['z'])*2.2-s['vz']*1.1;m.move(cx+max(-1,min(1,ax))*105,cy+max(-1,min(1,az))*105)
        m.up();return until('__b.S.stage>=4')
    def tortoise():
        until(still);until('__b.walk>.02',25);a=E('__b.walk');ok(a>0,'walks when left alone');m.click(w/2,h*.2);g.wait_for_timeout(500);ok(E('__b.head')<.1,'hides when touched');v=E('__b.walk');g.wait_for_timeout(700);ok(E('__b.walk')==v,'stays put');return until('__b.S.stage===5',50)
    for sd in seeds:
        E(f'__b.reseed({sd})');g.wait_for_timeout(300)
        if full:
            # turning the box by hand, a tap that is not a push
            y=E('__b.V.yaw');m.move(w/2,h*.88 if h>700 else h*.15);m.down();m.move(w/2+80,h*.88 if h>700 else h*.15,steps=5);m.up();ok(E('__b.V.yaw')>y+.1,'turns');E('__b.look(-.62,.36)');until(still);m.click(*pos(1.67,-.04,.3));g.wait_for_timeout(200);ok(E('__b.S.stage')==0,'a tap does not open the panel')
        ok(panel(),f'panel {sd}');ok(wheels(),f'wheels {sd} {E("__b.N")}');
        if full: ok(knock(True),'a wrong knock is refused')
        ok(knock(),f'knock {sd} {E("__b.rhythm")}');ok(roll(),f'maze {sd} path {len(E("__b.maze.path"))}')
        if not full: continue
        ok(tortoise(),'tortoise');ok(until("!document.querySelector('#veil').hidden",8),'paper');g.wait_for_timeout(900);shots and g.screenshot(path=shots+'1.png');ok('Claude' in g.inner_text('#paper'),'first note')
        g.click('#acts button:first-child');g.click('#acts button:first-child');ok(g.is_visible('#write'),'an empty box is not shut');g.fill('#to','Amma');g.fill('#txt','The laddoo was me.');g.click('#mode');r=g.locator('#ink').bounding_box();m.move(r['x']+r['width']*.6,r['y']+r['height']*.6);m.down()
        for i in range(24): m.move(r['x']+r['width']*(.7+.1*math.cos(i/3.7)),r['y']+r['height']*(.6+.2*math.sin(i/3.7)))
        m.up();g.fill('#from','A neighbour');shots and g.screenshot(path=shots+'2.png');ok(E("document.documentElement.scrollWidth<=innerWidth"),'form fits');g.locator('#hard label').nth(1).click();g.click('#acts button:first-child');ok(until("__b.S.stage===0&&__b.S.note",8),'shut again');g.wait_for_timeout(2500);shots and g.screenshot(path=shots+'3.png');ok('Amma' in g.inner_text('#tag'),'tag');ok('Amma' in g.inner_text('#say'),'hand it over')
        g.reload();g.wait_for_timeout(2000);ok(E('__b.S.note.text')=='The laddoo was me.','kept after a reload');ok(E('__b.S.short')==1,'short')
        # the link carries the same box to another browser
        y=b.new_page();u=E("(()=>{const e=o=>btoa(String.fromCharCode(...new TextEncoder().encode(JSON.stringify(o)))).replace(/\\+/g,'-').replace(/\\//g,'_').replace(/=+$/,'');return location.href+'#b='+e({s:__b.S.seed,k:0,n:{to:'अम्मा',from:'ಮಗು',text:'hello',ink:[[1,2,3,4]]}})})()");y.goto(u);y.wait_for_timeout(1200);ok(y.evaluate("__b.S.note.to==='अम्मा'&&__b.S.note.from==='ಮಗು'&&!location.hash"),'a link carries the box');y.close()
        ok(panel(),'panel, second time');ok(until('__b.S.stage===2',8),'wheels already set');until(still);shots and g.screenshot(path=shots+'4.png');ok(knock(),'knock');ok(until('__b.S.stage===4',4),'no maze in the short one');ok(until('__b.S.stage===5',50),'tortoise again');until("!document.querySelector('#veil').hidden",8);g.wait_for_timeout(900);shots and g.screenshot(path=shots+'5.png');ok('laddoo' in g.inner_text('#paper') and 'A neighbour' in g.inner_text('#paper'),'the note arrives')
    ok(not err,err);b.close()
if __name__=='__main__':
    # one part at a time (phone, more, wide, small, hint): without a graphics card each takes some minutes
    J=dict(phone=lambda p:run(p,390,844,'/tmp/om'),more=lambda p:run(p,390,700,None,False,(5,77,1234,99999)),wide=lambda p:run(p,844,390,'/tmp/ow'),small=lambda p:run(p,320,568,'/tmp/os'))
    with sync_playwright() as p:
        for k in sys.argv[1:] or J: J[k](p);print(k,good,'good',bad,'bad',flush=True)
