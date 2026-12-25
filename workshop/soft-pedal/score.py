"""Reads pieces.py, checks it, writes MEI (for engraving) and the notes with their times (for playing)."""
import re,json,sys
from fractions import Fraction as Fr
from pieces import P
ST={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}; SH='fcgdaeb'
def keyacc(k): return {n:'#' for n in SH[:k]} if k>0 else {n:'b' for n in SH[::-1][:-k]} if k<0 else {}
def ln(s): d=s.endswith('.'); n=int(s.rstrip('.')); q=Fr(4,n); return q*Fr(3,2) if d else q
def voice(txt,pid,staff,lay):
    bars=[];cur=None;k=0
    for bi,b in enumerate(txt.replace('\n',' ').strip().split('|')):
        out=[];t=Fr(0)
        for tok in b.split():
            e=dict(slS='(' in tok,slE=')' in tok,tie='~' in tok,stac='!' in tok); tok=re.sub(r'[()~!]','',tok)
            if '/' in tok: tok,cur=tok.split('/')
            e.update(dur=cur,q=ln(cur),t=t,bar=bi+1); t+=e['q']
            if tok=='r': e['rest']=True
            else:
                e['p']=[]
                for x in tok.split('+'):
                    m=re.fullmatch(r'([a-g])(#|b)?(\d)',x); assert m,(pid,bi+1,x); k+=1
                    e['p'].append(dict(n=m[1],a=m[2] or '',o=int(m[3]),m=ST[m[1]]+{'#':1,'b':-1,None:0}[m[2]]+12*(int(m[3])+1),id=f'{pid}{staff}{lay}n{k}'))
            out.append(e)
        bars.append(out)
    return bars
def load(p):
    V={}
    for s,h in ((1,'rh'),(2,'lh')):
        for l,t in enumerate(p[h],1): V[s,l]=voice(t,p['id'],s,l)
    blen=Fr(4*p['meter'][0],p['meter'][1]); n=len(V[1,1])
    for k,v in V.items():
        assert len(v)==n,(p['id'],k,len(v),n)
        for i,b in enumerate(v): 
            L=sum(e['q'] for e in b); assert L==blen,(p['id'],k,'bar',i+1,str(L))
    return V,blen,n
def mei(p):
    V,blen,n=load(p); ka=keyacc(p['key']); esc=lambda s:s.replace('&','&amp;')
    ctl={i:[] for i in range(1,n+1)}; body=[]; state={}
    for i in range(1,n+1):
        S=[]
        for s in (1,2):
            acc={}; # written accidentals in this bar, both layers of a staff, in time order
            ev=sorted(((e['t'],l,j) for (st,l),v in V.items() if st==s for j,e in enumerate(v[i-1]) if 'p' in e))
            for t,l,j in ev:
                for q in V[s,l][i-1][j]['p']:
                    now=acc.get((q['n'],q['o']),ka.get(q['n'],''))
                    q['show']=q['a']!=now; acc[q['n'],q['o']]=q['a']
            Ls=[]
            for (st,l),v in V.items():
                if st!=s: continue
                x=[];grp=None
                two=len(p['rh' if s==1 else 'lh'])>1
                if len(v[i-1])==1 and v[i-1][0].get('rest'): Ls.append(f'<layer n="{l}"><mRest'+(' visible="false"' if two and l==2 else '')+'/></layer>'); continue
                for j,e in enumerate(v[i-1]):
                    g=int(e['t']/Fr(p['beam'],2)) if e['dur']=='8' and 'p' in e else None
                    if p['meter']==(6,8): g=int(e['t']/Fr(3,2)) if g is not None else None
                    if grp is not None and g!=grp: x.append('</beam>'); grp=None
                    nx=v[i-1][j+1] if j+1<len(v[i-1]) else None
                    un=Fr(3,2) if p['meter']==(6,8) else Fr(p['beam'],2)
                    if g is not None and grp is None and nx and nx['dur']=='8' and 'p' in nx and int(nx['t']/un)==g: x.append('<beam>'); grp=g
                    d=f'dur="{e["dur"].rstrip(".")}"'+(' dots="1"' if e['dur'].endswith('.') else ''); sd=f' stem.dir="{"up" if l==1 else "down"}"' if two else ''
                    if e.get('rest'):
                        if e['slS'] and nx: nx['slS']=True
                        x.append(f'<rest {d}/>'); state[s,l]=(); continue
                    held=state.get((s,l)) or (); N=[]
                    for q in e['p']:
                        prev=q['m'] in held
                        ti='m' if e['tie'] and prev else 'i' if e['tie'] else 't' if prev else ''
                        ac={'#':'s','b':'f','':'n'}[q['a']]
                        N.append(dict(q=q,x=f'xml:id="{q["id"]}" pname="{q["n"]}" oct="{q["o"]}"'+(f' tie="{ti}"' if ti else ''),ac=f'<accid accid="{ac}"/>' if q['show'] and not prev else f'<accid accid.ges="{ac}"/>' if q['a'] else ''))
                    ar='<artic artic="stacc"/>' if e['stac'] else ''
                    if len(N)==1: x.append(f'<note {N[0]["x"]} {d}{sd}>{N[0]["ac"]}{ar}</note>')
                    else: x.append(f'<chord {d}{sd}>'+ar+''.join(f'<note {q["x"]}>{q["ac"]}</note>' for q in N)+'</chord>')
                    state[s,l]=[q['m'] for q in e['p']] if e['tie'] else ()
                    if e['slS']: state['sl',s,l]=(e['p'][-1 if s==1 else 0]['id'],i)
                    if e['slE'] and ('sl',s,l) in state: a,bi=state.pop(('sl',s,l)); ctl[bi].append(f'<slur startid="#{a}" endid="#{e["p"][-1 if s==1 else 0]["id"]}" curvedir="{"below" if s==2 and not two else "above"}"/>')
                if grp is not None: x.append('</beam>')
                Ls.append(f'<layer n="{l}">'+''.join(x)+'</layer>')
            S.append(f'<staff n="{s}">'+''.join(Ls)+'</staff>')
        if i in p['marks']: ctl[i].append(f'<dynam staff="1" place="below" tstamp="1">{p["marks"][i]}</dynam>')
        if i==1: ctl[i].append(f'<tempo staff="1" tstamp="1" place="above">{esc(p["mood"])}</tempo>')
        if i in p['words']: ctl[i].append(f'<dir staff="1" tstamp="1" place="above"><rend fontstyle="italic">{esc(p["words"][i])}</rend></dir>')
        for s in (1,2):  # a hand that has to roll the notes
            for t in {e['t'] for (st,l),v in V.items() if st==s for e in v[i-1]}:
                h=[q for (st,l),v in V.items() if st==s for e in v[i-1] if e['t']==t and 'p' in e for q in e['p']]
                if h and max(q['m'] for q in h)-min(q['m'] for q in h)>12 and (p['id'],i)!=('kettle',22): ctl[i].append('<arpeg plist="'+' '.join('#'+q['id'] for q in sorted(h,key=lambda q:q['m']))+'"/>')
        if i in p['fermata']: ctl[i].append(f'<fermata staff="1" tstamp="1" place="above"/>')
        body.append(f'<measure n="{i}" xml:id="{p["id"]}m{i}"'+(' right="end"' if i==n else '')+'>'+''.join(S)+f'@@{i}@@</measure>')
    x=''.join(body)
    for i in ctl: x=x.replace(f'@@{i}@@',''.join(ctl[i]))
    k=p['key']; ks='0' if k==0 else f'{abs(k)}{"s" if k>0 else "f"}'
    return f'''<?xml version="1.0" encoding="UTF-8"?><mei xmlns="http://www.music-encoding.org/ns/mei" meiversion="5.0"><meiHead><fileDesc><titleStmt><title>{esc(p["title"])}</title></titleStmt><pubStmt/></fileDesc></meiHead><music><body><mdiv><score><scoreDef meter.count="{p["meter"][0]}" meter.unit="{p["meter"][1]}" keysig="{ks}"><staffGrp symbol="brace" bar.thru="true"><staffDef n="1" lines="5" clef.shape="G" clef.line="2"/><staffDef n="2" lines="5" clef.shape="F" clef.line="4"/></staffGrp></scoreDef><section>{x}</section></score></mdiv></body></music></mei>'''
def notes(p):
    """[start, length, midi, hand, voice, ids...] in quarter notes; tied notes are joined."""
    V,blen,n=load(p); N=[]
    for (s,l),v in V.items():
        op={}
        for i,b in enumerate(v):
            for e in b:
                if 'p' not in e: op={}; continue
                nop={}
                for q in e['p']:
                    if q['m'] in op: z=op[q['m']]; z['d']+=e['q']; z['ids'].append(q['id'])
                    else: z=dict(t=i*blen+e['t'],d=e['q'],m=q['m'],s=s,l=l,ids=[q['id']],st=e['stac'],bar=i+1); N.append(z)
                    if e['tie']: nop[q['m']]=z
                op=nop
    return sorted(N,key=lambda z:(z['t'],z['m'])),blen,n
NM='C C# D Eb E F F# G Ab A Bb B'.split(); nm=lambda m:NM[m%12]+str(m//12-1)
def check(p):
    N,blen,n=notes(p); rep=[]
    T=sorted({z['t'] for z in N})
    for t in T:
        on=[z for z in N if z['t']<=t<z['t']+z['d']]
        for s in (1,2):
            h=[z['m'] for z in on if z['s']==s]; st=[z['m'] for z in N if z['s']==s and z['t']==t]
            if len(st)>1 and max(st)-min(st)>12: rep.append((t,'wide hand',[nm(x) for x in st]))
        r=[z['m'] for z in on if z['s']==1]; l=[z['m'] for z in on if z['s']==2]
        if r and l and min(r)<=max(l) and p['id']!='cats': rep.append((t,'hands meet',nm(min(r)),nm(max(l))))
        beat=t%1==0
        st=[z['m'] for z in on]
        for a in st:
            for b in st:
                if b-a in(1,13) : rep.append((t,'semitone',nm(a),nm(b)))
    # parallel fifths and octaves between the lowest and highest sounding notes that move together
    pr=None
    for t in T:
        on=[z for z in N if z['t']==t]; r=[z for z in on if z['s']==1]; l=[z for z in on if z['s']==2]
        if r and l:
            a,b=max(z['m'] for z in r),min(z['m'] for z in l)
            if pr and pr[0]!=a and pr[1]!=b and (a-b)%12==(pr[0]-pr[1])%12 and (a-b)%12 in(0,7) and (a-pr[0])*(b-pr[1])>0: rep.append((t,'parallel',(a-b)%12,nm(pr[0])+'/'+nm(pr[1]),nm(a)+'/'+nm(b)))
            pr=(a,b)
    print(f"\n{p['title']}: {n} bars, {len(N)} notes, {nm(min(z['m'] for z in N))} to {nm(max(z['m'] for z in N))}")
    for r in rep: print('  bar',int(r[0]//blen)+1,'beat',float(r[0]%blen)+1,*r[1:])
if __name__=='__main__':
    for p in P: mei(p); check(p)
