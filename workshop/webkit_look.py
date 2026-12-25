# Opens a page in WebKit, the engine behind Safari on iPhones, and takes pictures. Needs: apt-get install gir1.2-webkit2-4.1 python3-gi python3-gi-cairo xvfb
# Run: xvfb-run -a -s "-screen 0 1600x1400x24" python3.12 webkit_look.py steps.json     steps: {"url":..,"w":390,"h":800,"steps":[["js","..."],["wait",500],["shot","/tmp/a.png"],["get","expression"]]}
# If the page comes out blank or the run hangs: run it with WEBKIT_DISABLE_COMPOSITING_MODE=1 (seen on 25 December).
import sys,json,os
os.environ.setdefault('WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS','1'); os.environ.setdefault('GDK_BACKEND','x11'); os.environ.setdefault('LIBGL_ALWAYS_SOFTWARE','1')
import gi
gi.require_version('Gtk','3.0'); gi.require_version('WebKit2','4.1')
from gi.repository import Gtk,WebKit2,GLib
C=json.load(open(sys.argv[1])); C=C if isinstance(C,list) else [C]
CATCH="window.__er=[];addEventListener('error',e=>__er.push((e.message||'load failed '+(e.target&&(e.target.src||e.target.href)))+''),true);addEventListener('unhandledrejection',e=>__er.push('promise '+e.reason));const ce=console.error;console.error=(...a)=>{__er.push(a.join(' ').slice(0,200));ce(...a)}"
def page(c,done):
    m=WebKit2.UserContentManager(); m.add_script(WebKit2.UserScript.new(CATCH,WebKit2.UserContentInjectedFrames.TOP_FRAME,WebKit2.UserScriptInjectionTime.START,None,None))
    v=WebKit2.WebView.new_with_user_content_manager(m); s=v.get_settings(); s.set_enable_webgl(True); s.set_user_agent('Mozilla/5.0 (iPhone; CPU iPhone OS 26_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Mobile/15E148 Safari/604.1')
    w=Gtk.Window(); w.set_default_size(c.get('w',390),c.get('h',800)); w.set_decorated(False); w.add(v); w.show_all(); steps=list(c['steps']); out=[]
    def nxt(*_):
        if not steps:
            def fin(o,r): 
                try: e=v.evaluate_javascript_finish(r).to_string()
                except Exception as x: e=str(x)
                out.append('errors '+e); print(c.get('name',c['url']),'|',' | '.join(out),flush=True); w.destroy(); done()
            v.evaluate_javascript('JSON.stringify(window.__er)',-1,None,None,None,fin); return False
        k,a=steps.pop(0)
        if k=='wait': GLib.timeout_add(a,nxt)
        elif k=='shot':
            def got(o,r): 
                try: v.get_snapshot_finish(r).write_to_png(a)
                except Exception as x: out.append('shot '+str(x))
                nxt()
            v.get_snapshot(WebKit2.SnapshotRegion.VISIBLE,WebKit2.SnapshotOptions.NONE,None,got)
        else:
            def ran(o,r):
                try: q=v.evaluate_javascript_finish(r); (out.append(q.to_string()) if k=='get' else None)
                except Exception as x: out.append('js: '+str(x)[:200])
                nxt()
            v.evaluate_javascript(a,-1,None,None,None,ran)
        return False
    started=[0]
    def ch(vw,ev):
        if ev==WebKit2.LoadEvent.FINISHED and not started[0]: started[0]=1; GLib.timeout_add(c.get('settle',900),nxt)
    v.connect('load-changed',ch); v.load_uri(c['url'])
Q=list(C)
def go():
    if Q: page(Q.pop(0),go)
    else: Gtk.main_quit()
go(); GLib.timeout_add_seconds(int(os.environ.get('LIMIT','240')),Gtk.main_quit); Gtk.main()
