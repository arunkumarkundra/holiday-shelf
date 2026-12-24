# Checks the rules and the awkward cases of Existence Doubtful. Serve the repo root on 8150 first.
import os,re; os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
U='http://localhost:8150/existence-doubtful/'; bad=[]
def ok(c,t): print(('ok   ' if c else 'BAD  ')+t); (None if c else bad.append(t))
with sync_playwright() as p:
    b=p.chromium.launch(); c=b.new_context(viewport={'width':390,'height':740},has_touch=True,is_mobile=True,accept_downloads=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); g.goto(U); g.wait_for_timeout(1200)
    st=lambda:g.evaluate('__s.st'); wait=lambda s,t=40:g.wait_for_function(f"__s.st==='{s}'",timeout=t*1000); btn=lambda t:g.get_by_role('button',name=t).first.click()
    spot=lambda k,dy=0:g.evaluate("([k,dy])=>{const i=__s.by[k],p=Chart.px(i.x+Math.round((Chart.cam.x-i.x)/360)*360,i.y),r=document.getElementById('c').getBoundingClientRect();return[p[0]+r.left,p[1]+r.top+dy]}",[k,dy])
    ok('E.D.' in g.inner_text('#p'),'the first page says what E.D. means'); btn('Go and look'); g.wait_for_timeout(2300); ok(st()=='choose','one touch and the chart is there')
    g.touchscreen.tap(*[200,60]); ok(st()=='choose','touching the sky does nothing')
    g.touchscreen.tap(*spot('sandy')); ok(st()=='sail','touching the island sails there'); wait('cross')
    # looking longer changes nothing
    btn('Look a little longer'); ok(st()=='cross' and 'sea' in g.inner_text('#p'),'looking longer finds only sea')
    x,y=spot('sandy',34); g.mouse.move(x-60,y); g.mouse.down(); g.mouse.move(x-40,y+3); g.mouse.move(x-35,y+3); g.mouse.up(); ok(st()=='cross','a short scratch is not a line')
    g.mouse.move(x-90,y); g.mouse.down(); [g.mouse.move(x-90+i*9,y+(i%3)) for i in range(21)]; g.mouse.up(); ok(st()=='struck','a line through the name counts'); wait('story'); ok(g.evaluate("__s.G.done.sandy.pen.length")>8,'the line is kept as it was drawn')
    g.reload(); g.wait_for_timeout(1200); ok('Carry on' in g.inner_text('#p'),'coming back: carry on'); btn('Carry on'); g.wait_for_timeout(2300); ok(g.evaluate("!!__s.G.done.sandy"),'nothing is lost')
    # the only one that is there, both ways
    def bouvet(waits):
        g.evaluate("()=>{for(const k of['sandy','morrell','sarah','podesta','aurora'])__s.G.done[k]={pen:[[-3,0],[3,0]]};delete __s.G.done.bouvet;delete __s.G.done.thompson;__s.goTo('bouvet')}"); wait('sail'); D=[]
        ok(not re.search('since|1808|real|there',g.inner_text('#p')),'nothing on the way gives it away')
        while st()=='sail': D.append(g.evaluate('__s.depthNow()')); g.wait_for_timeout(250)
        (None if waits else ok(D[0]>2000 and D[-1]<100 and len([d for d in D if 150<d<2300])>=4,f'the depth gives it away, and there is time to see it: {D[-14::2]}')); wait('cross')
        btn('Look a little longer' if waits else 'Cross it out'); wait('story'); return g.inner_text('#p')
    t=bouvet(False); ok('crossed out a real island' in t and not g.evaluate("__s.next().id==='thompson'"),'crossed out in the fog'); btn('Put it back'); g.wait_for_timeout(400); ok('Stet' in g.inner_text('#p') and g.evaluate("__s.next().id==='thompson'"),'and put back')
    t=bouvet(True); ok('You waited' in t and 'crossed out' not in t,'or found by waiting')
    btn('Sail to Thompson'); wait('cross'); btn('Look a little longer'); g.wait_for_function("__s.st==='cross'&&document.querySelector('#p').innerText.includes('gone')",timeout=15000); btn('Cross it out'); wait('story'); ok('This time there’s nothing' in g.inner_text('#p'),'the next one is not there, fog or no fog')
    ok(g.evaluate("__s.next().id")=='null','then one more appears'); g.locator('#p .acts button').first.click(); wait('cross'); btn('Cross it out'); wait('story'); btn('One more thing'); g.wait_for_timeout(500); ok('go and look' in g.inner_text('#p'),'the last page')
    btn('Look for the 380'); g.wait_for_timeout(1600); ok(g.evaluate("Chart.cell(-19.25,159.75)")==-380 and '380' in g.inner_text('#p'),'the 380 is in the table'); btn('Back'); g.wait_for_timeout(300)
    g.evaluate("navigator.canShare=undefined"); 
    with g.expect_download(timeout=20000) as d: btn('Keep your chart')
    d.value.save_as('/tmp/ed_keep.jpg'); ok(os.path.getsize('/tmp/ed_keep.jpg')>150000,'the chart can be kept')
    g.click('#lb'); t=g.inner_text('#list'); ok(t.count('Crossed out')==7 and 'It’s there' in t and 'Eos' in t,'the list knows what happened, and says where it comes from'); n=g.evaluate("[...document.querySelectorAll('#list a')].map(a=>a.href).filter(h=>!h.startsWith('https://')).length"); ok(n==0,'every source is a link'); g.get_by_role('button',name='Back to the chart').click()
    # far away places and turning the phone
    btn('See the others') if st()=='end' else None; g.wait_for_timeout(700); g.evaluate("__s.goTo('buss')"); g.set_viewport_size({'width':740,'height':390}); g.wait_for_timeout(400); g.set_viewport_size({'width':390,'height':740}); wait('cross'); ok(True,'turning the phone on the way does no harm'); btn('Cross it out'); wait('story')
    btn('Choose another'); g.wait_for_timeout(900); a=g.evaluate('Chart.cam.x'); g.mouse.move(200,420); g.mouse.down(); [g.mouse.move(200-i*12,420) for i in range(10)]; g.mouse.up(); ok(g.evaluate('Chart.cam.x')>a+8,'the chart can be dragged')
    for k in('bermeja','moore','crocker','dougherty'): g.evaluate(f"__s.goTo('{k}')"); wait('cross'); btn('Cross it out'); wait('story')
    ok(g.evaluate("!__s.next()") and 'last page' in g.inner_text('#p'),'and when all are done, the last page again')
    btn('The last page'); g.click('#lb'); btn('Start again'); btn('Tap again'); g.wait_for_timeout(500); ok(st()=='title' and g.evaluate("Object.keys(__s.G.done).length")==0,'start again takes two taps')
    ok(not er,'no errors '+str(er[:3])); c.close()
    c=b.new_context(viewport={'width':390,'height':740},reduced_motion='reduce',has_touch=True,is_mobile=True); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); g.goto(U); g.wait_for_timeout(1000); g.get_by_role('button',name='Go and look').click(); g.wait_for_timeout(600); g.evaluate("__s.goTo('sandy')"); g.wait_for_function("__s.st==='cross'",timeout=5000); g.get_by_role('button',name='Cross it out').click(); g.wait_for_function("__s.st==='story'",timeout=5000); ok(not er,'less motion: there at once'); c.close()
    c=b.new_context(viewport={'width':1280,'height':800}); g=c.new_page(); g.goto(U); g.wait_for_timeout(1000); g.keyboard.press('Tab'); g.keyboard.press('Tab'); g.get_by_role('button',name='Go and look').focus(); g.keyboard.press('Enter'); g.wait_for_timeout(2300); g.locator('#lb').focus(); g.keyboard.press('Enter'); g.wait_for_timeout(200); g.get_by_role('button',name='Podesta Island').focus(); g.keyboard.press('Enter'); ok(g.evaluate('__s.st')=='sail','keyboard alone can sail'); c.close()
    print('\nFAILED:' if bad else '\nall good',bad); b.close()
