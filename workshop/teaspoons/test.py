# Finds the twelve teaspoons, turns each one over, and takes pictures. Serve the repo root on 8150, then: python3 test.py [phone|small|wide]
import os,sys; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
W={'phone':(390,760),'small':(320,560),'wide':(1280,800)}; which=sys.argv[1] if len(sys.argv)>1 else 'phone'; vp=W[which]; ok=bad=0
def t(n,x,e=''):
    global ok,bad
    if x: ok+=1
    else: bad+=1; print('  FAIL',n,e)
num=lambda k:f"const r=document.getElementById('rg');r.value={k};r.dispatchEvent(new Event('input'))"
P=[('lamps-on-the-river','G','',None),('banyan-halt','O','',None),('eight-watches','R',"document.querySelectorAll('#day button')[2].click()","document.querySelectorAll('#day button')[5].click()"),('one-line-kolam','O','',None),
('sky-tonight','U',"const d=document.getElementById('date');d.value='2027-05-18';d.dispatchEvent(new Event('change'));const s=document.getElementById('t');s.value=540;s.dispatchEvent(new Event('input'))","const d=document.getElementById('date');d.value='2027-11-18';d.dispatchEvent(new Event('change'));const s=document.getElementById('t');s.value=540;s.dispatchEvent(new Event('input'))"),
('there-was-a-heron','N','',None),('four-twenties','D',num(12),num(13)),('the-ladder','A','',None),('birds-of-the-indoors','G','',None),('existence-doubtful','A',"for(const k in __s.by)__s.G.done[k]={pen:[[-3,0],[3,0]]};__s.story(__s.by.null,true)","__s.story(__s.by.sandy,true)"),('answer-back','I','',None),('two-dozen-clues','N','',None)]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl'])
    for d,L,go,no in P:
        c=b.new_context(viewport={'width':vp[0],'height':vp[1]},device_scale_factor=2 if which!='wide' else 1,is_mobile=which!='wide',has_touch=which!='wide',timezone_id='Asia/Kolkata'); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); g.on('console',lambda m:er.append(m.text[:160]) if m.type=='error' else 0)
        g.goto(f'http://localhost:8150/{d}/'); g.wait_for_timeout(1500); s=g.locator('.tsp')
        if no: g.evaluate('()=>{'+no+'}'); g.wait_for_timeout(300); t(d+': not there when it shouldn’t be',s.count()==0 or not s.first.is_visible())
        if go: g.evaluate('()=>{'+go+'}'); g.wait_for_timeout(500)
        t(d+': exactly one',s.count()==1,s.count())
        if s.count(): 
            g.evaluate("()=>document.querySelector('.tsp').scrollIntoView({block:'center',behavior:'instant'})"); g.wait_for_timeout(700); q=s.first.bounding_box(); x,y=q['x']+q['width']/2,q['y']+q['height']/2; hit=g.evaluate("([x,y])=>{for(const[a,b]of[[0,0],[0,14],[0,-14],[8,8],[-8,-8],[0,24]]){const e=document.elementFromPoint(x+a,y+b);if(e&&e.closest('.tsp'))return[x+a,y+b]}return null}",[x,y]); t(d+': can be touched',hit,q); t(d+': on the screen',0<=x<=vp[0] and 0<=y<=vp[1],(x,y)); g.screenshot(path=f'/tmp/ts_{which}_{d}.png')
            if hit: g.mouse.click(*hit); g.wait_for_timeout(300); o=g.locator('.tsO'); t(d+': turns over, with the right letter',o.count()==1 and f': {L}.' in o.inner_text(),o.count() and o.inner_text()); g.keyboard.press('Escape'); g.wait_for_timeout(80); t(d+': and goes back',o.count()==0)
        t(d+': no errors',not er,er[:3]); c.close()
    b.close()
print(which,ok,'good,',bad,'bad'); sys.exit(bad>0)
