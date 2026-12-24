# Reads lines.txt and sky2027.json, checks them, and writes once-round/lines.js.
# The words are lightly scrambled in lines.js, so that nobody reads December by accident. It is not a lock.
import re,json,datetime as d,collections,os,sys,base64
here=os.path.dirname(os.path.abspath(__file__)); S=[]; bad=[]
for n,l in enumerate(open(here+'/lines.txt'),1):
    l=l.rstrip('\n')
    if not l or l[0]=='#': continue
    if l[0]=='*': S.append([l[2:],[]]); continue
    S[-1][1].append((l[0],l[2:],n))
if len(S)!=73: bad.append(f'{len(S)} seasons')
days=[]; k=0
for name,L in S:
    if [x[0] for x in L]!=['-']*4+['=']: bad.append(f'{name}: not four days and a letter')
    for c,t,n in L:
        k+=1; day=d.date(2027,1,1)+d.timedelta(k-1); m=re.match(r'\[(\w{3})\] ',t); w=day.strftime('%a')
        if m: t=t[m.end():]; (None if m[1]==w else bad.append(f'line {n}: {day} is a {w}, not {m[1]}'))
        elif re.search(r'\b(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day\b',t) and not re.search('waiting for Thursday|On Thursday they all|marked Monday',t): bad.append(f'line {n}: names a weekday without a check')
        if re.search(r"['\"]|--|  |\s$",t): bad.append(f'line {n}: a straight quote or a stray space')
        if len(t)>205: bad.append(f'line {n}: {len(t)} characters')
        if not re.search(r'[.?’]$',t): bad.append(f'line {n}: no full stop')
        days.append(t)
if len(days)!=365: bad.append(f'{len(days)} days')
moon=json.load(open(here+'/sky2027.json'))
if '--list' in sys.argv:
    k=0
    for i,(name,L) in enumerate(S):
        print(f'\n{i+1}. {name}')
        for c,t,n in L: day=d.date(2027,1,1)+d.timedelta(k); print('  ',day.strftime('%a %d %b'),'|' if c=='-' else '✉',days[k]); k+=1
T=[(k,(d.date(2027,1,1)+d.timedelta(k)).month) for k,t in enumerate(days) if 'easpoon' in t]
if [m for _,m in T]!=[*range(1,13),12]: bad.append(f'teaspoons: one a month and one more in December, not {T}') # round.js finds these days by the word
op=collections.Counter(re.split(r'[ ,’]',t.lstrip('‘'))[0] for t in days); print('how the lines begin:',op.most_common(14)); print('words',sum(len(t.split()) for t in days),'longest',max(len(t) for t in days)); print('\n'.join(bad) or 'all well')
if not bad:
    enc=base64.b64encode(json.dumps({'names':[s[0] for s in S],'days':days},ensure_ascii=False,separators=(',',':')).encode()[::-1]).decode()
    os.makedirs(here+'/../../once-round',exist_ok=True); open(here+'/../../once-round/lines.js','w').write("// Made by workshop/once-round/build.py from lines.txt. Read it there if you must; it's better a day at a time.\nconst WORDS=(t=>JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(t),c=>c.charCodeAt(0)).reverse())))('"+enc+"');\n// where the moon is each evening of 2027, in degrees on from new\nconst MOON="+json.dumps(moon,separators=(',',':'))+";\nif(typeof module!=='undefined')module.exports={WORDS,MOON};\n")
sys.exit(bool(bad))
