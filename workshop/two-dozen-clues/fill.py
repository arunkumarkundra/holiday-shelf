# 13x13, entries on even rows and columns; the 24 edge squares spell the message clockwise from the top left
import json,random,sys,time,itertools
from collections import defaultdict
random.seed(int(sys.argv[1])); T=float(sys.argv[2])
BAD=set('NAZI DILDO MILF KILL KILLER RAPE HITLER GESTAPO HOMO DEI TOUT MOU TORI EVO'.split())|set(open('bad.txt').read().split())
score={}
for w,q in json.load(open('words.json')):
    if w not in BAD: score[w]=max(q,score.get(w,0))
MIN=2.35
byl=defaultdict(list)
for w,q in score.items():
    if q>=MIN: byl[len(w)].append(w)
idx={}
for L,ws in byl.items():
    ws.sort()
    for i,w in enumerate(ws):
        for p,c in enumerate(w): idx.setdefault((L,p,c),0); idx[(L,p,c)]|=1<<i
full={L:(1<<len(ws))-1 for L,ws in byl.items()}
msg='THANKYOUFORTHEGIFTOFTIME'; E=[2,4,6,8,10,12]
edge=[(1,c) for c in E]+[(r,13) for r in E]+[(13,c) for c in E[::-1]]+[(r,1) for r in E[::-1]]
fixed=dict(zip(edge,msg))
def slots(bl):
    s=[]
    for hv in(0,1):
        for a in E:
            run=[]
            for b in range(1,15):
                cell=(a,b) if hv==0 else (b,a)
                if b<14 and cell not in bl: run.append(cell)
                else:
                    if len(run)>1: s.append((hv,tuple(run)))
                    run=[]
    return s
def pats():
    for ctr in ([(6,6),(8,8)],[(6,8),(8,6)]):
        for a in itertools.product((5,7,9,0),repeat=4):
            bl=set(ctr)
            for (r,hv),k in zip(((2,0),(4,0),(2,1),(4,1)),a):
                if k: 
                    for rr,kk in((r,k),(14-r,14-k)): bl.add((rr,kk) if hv==0 else (kk,rr))
            yield bl
P=[bl for bl in pats() if all((lambda m:m)(__import__('functools').reduce(lambda m,a:m&idx.get((len(c),a[0],fixed[a[1]]),0) if a[1] in fixed else m,enumerate(c),full.get(len(c),0))) for _,c in slots(bl))]
print(len(P),'patterns')
def bits(m):
    while m:
        b=m&-m; yield b.bit_length()-1; m^=b
def attempt(bl,lim):
    S=slots(bl)
    if any(len(c) not in byl for _,c in S): return None
    dom=[]
    for _,c in S:
        m=full[len(c)]
        for p,x in enumerate(c):
            if x in fixed: m&=idx.get((len(c),p,fixed[x]),0)
        if not m: return None
        dom.append(m)
    where=defaultdict(list)
    for i,(_,c) in enumerate(S):
        for p,x in enumerate(c): where[x].append((i,p))
    cross=[[(p,)+[w for w in where[x] if w[0]!=i][0] for p,x in enumerate(c) if len(where[x])==2] for i,(_,c) in enumerate(S)]
    n=[0]; asg={}
    def rec(dom):
        n[0]+=1
        if n[0]>lim: return None
        left=[i for i in range(len(S)) if i not in asg]
        if not left: return dict(asg)
        i=min(left,key=lambda i:dom[i].bit_count()+random.random()); L=len(S[i][1]); ws=byl[L]
        c=[k for k in bits(dom[i])]
        if len(c)>400: c=random.sample(c,400)
        c.sort(key=lambda k:-score[ws[k]]-random.random()*1.1)
        for k in c[:25]:
            w=ws[k]
            if w in asg.values(): continue
            d=list(dom); d[i]=1<<k; ok=True
            for p,j,q in cross[i]:
                if j in asg: continue
                d[j]&=idx.get((len(S[j][1]),q,w[p]),0)
                if not d[j]: ok=False;break
            if ok:
                asg[i]=w; r=rec(d)
                if r: return r
                del asg[i]
            if n[0]>lim: return None
        return None
    r=rec(dom)
    return r and (S,[r[i] for i in range(len(S))])
best=[];t=time.time();tr=0
while time.time()-t<T:
    bl=random.choice(P); r=attempt(bl,1500); tr+=1
    if r:
        S,ws=r; sc=sum(min(score[w],4.2) for w in ws)/len(ws)-.35*sum(len(w)==3 for w in ws)/4+min(len(ws),30)*0; best.append((round(sc,3),ws,sorted(bl)))
best.sort(key=lambda x:-x[0]); print(tr,len(best))
json.dump(best[:200],open(f'fills{sys.argv[1]}.json','w'))
for b in best[:12]: print(b[0],' '.join(b[1]))
