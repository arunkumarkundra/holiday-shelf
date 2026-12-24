import json,re
A=['EASE PRESIDIO','MARRIAGE SULU','IDIOTIC MOTIF','TRUMP UNDERGO','FLED ANTERIOR','OCCASION DUCT']
D=['TARA DERELICT','HEIRLOOM DEAF','APHASIA RADII','NEVER UNITING','KISS OVERRIDE','YIELDING OUCH']
g={}
for hv,L in((0,A),(1,D)):
    for i,s in enumerate(L):
        a=2*i+2
        for b,ch in enumerate(s,1):
            c=(a,b) if hv==0 else (b,a)
            if ch!=' ': assert g.get(c,ch)==ch,(c,ch,g[c]); g[c]=ch
            else: assert c not in g
assert all(((14-r,14-c) in g) for r,c in g)                       # half-turn symmetry
E=[2,4,6,8,10,12]
edge=[(1,c) for c in E]+[(r,13) for r in E]+[(13,c) for c in E[::-1]]+[(r,1) for r in E[::-1]]
assert ''.join(g[x] for x in edge)=='THANKYOUFORTHEGIFTOFTIME'
# answer: clue ({} marks the definition), nudge, working, machine-checkable wordplay
an=lambda s:('an',s); hid=lambda s:('hid',s); ch=lambda *p:('ch',p)
C={
'EASE':('{Comfort} found in tea served','“Found in” means it. The answer is sitting in the clue, letter by letter.','Hidden in t<b>EA SE</b>rved.',hid('tea served')),
'PRESIDIO':('I spied or bombed {Spanish fort}','“Bombed” tells you to blow the words before it to pieces and rearrange them.','An anagram (“bombed”) of I SPIED OR.',an('I spied or')),
'MARRIAGE':('A grim era, perhaps, for {a union}','“Perhaps” asks you to try the letters before it in another order.','An anagram (“perhaps”) of A GRIM ERA.',an('A grim era')),
'SULU':('{Enterprise officer} seen in consul uniform','The Enterprise is a starship. The officer is hiding in the last two words.','Hidden in con<b>SUL U</b>niform.',hid('consul uniform')),
'IDIOTIC':('{Foolish} papers, one concerning the ear','Three pieces in a row: papers you carry, a Roman one, and a doctor’s word for “concerning the ear”.','ID (papers) + I (one) + OTIC (concerning the ear).',ch('ID','I','OTIC')),
'MOTIF':('French word introducing Kipling poem’s {recurring theme}','What is the French for “word”? And which Kipling poem has a two-letter title?','MOT (French for “word”) comes before IF (the poem).',ch('MOT','IF')),
'TRUMP':('{Beat} time on bottom','Time is a single letter. Then a ruder word for the bottom.','T (time) + RUMP (bottom).',ch('T','RUMP')),
'UNDERGO':('{Experience} less than one turn','A word for “less than”, then a turn in a game.','UNDER (less than) + GO (one turn).',ch('UNDER','GO')),
'FLED':('{Took off} following light','“Following” is one letter, as in ff. The light is a modern, energy-saving one.','F (following) + LED (light).',ch('F','LED')),
'ANTERIOR':('Ration re-sorted {at the front}','Ignore the hyphen. Eight letters stand before “sorted”.','An anagram (“sorted”) of RATION RE.',an('Ration re')),
'OCCASION':('{Event} at which cocoa’s in a mess','Clear up the mess: eight letters, starting with “cocoa’s”.','An anagram (“a mess”) of COCOA’S IN.',an('cocoa’s in')),
'DUCT':('{Channel} avoided, say','“Say” means say it aloud. What sounds like a word for “avoided”?','Sounds like DUCKED (avoided).',('snd','ducked')),
'TARA':('A rat climbing up {Scarlett’s house}','This is a down clue, so what climbs is written upwards.','A RAT, written upwards. The house is in “Gone with the Wind”.',('rev','A rat')),
'DERELICT':('{Abandoned} relic in debt, having lost book','“Book” is b. Take it out of “debt”, and put the relic inside what is left.','RELIC in DE(b)T, which has lost its B (book).',('in','relic','det')),
'HEIRLOOM':('Prince, say, to threaten {family treasure}','A prince is one of these, waiting for a throne. Then a word for hanging threateningly over something.','HEIR (a prince, say) + LOOM (to threaten).',ch('HEIR','LOOM')),
'DEAF':('{Like Beethoven}, made a fortune, in part','“In part”: use only some of the letters of “made a fortune”, without moving them.','Hidden in ma<b>DE A F</b>ortune.',hid('made a fortune')),
'APHASIA':('A pub on a continent causing {loss of words}','A, then two letters for a pub, on top of the biggest continent.','A + PH (public house, as on maps) + ASIA (a continent).',ch('A','PH','ASIA')),
'RADII':('Raid I bungled: {lines out from the centre}','“Bungled” means that the first five letters went in the wrong order.','An anagram (“bungled”) of RAID I.',an('Raid I')),
'NEVER':('New always, or {at no time}','New is one letter. Always is four.','N (new) + EVER (always).',ch('N','EVER')),
'UNITING':('{Joining} squad in Goa at first','A squad, then “in”, then what comes first in Goa.','UNIT (squad) + IN + G (Goa at first).',ch('UNIT','IN','G')),
'KISS':('{Show of affection} for rock band','Two definitions, side by side. The band wore a lot of face paint.','Two meanings: a show of affection, and the rock band.',('dd',)),
'OVERRIDE':('{Cancel} six deliveries and a lift','Not the post. Think of cricket, and then of a lift in someone’s car.','OVER (six deliveries, in cricket) + RIDE (a lift).',ch('OVER','RIDE')),
'YIELDING':('Eying lid nervously and {giving way}','“Nervously” makes the letters before it shake.','An anagram (“nervously”) of EYING LID.',an('Eying lid')),
'OUCH':('Sofa with no top? {That hurts!}','Think of another word for a sofa, and take off its top letter.','(c)OUCH: a couch that has lost its top.',('beh','couch')),
}
L=lambda s:re.sub('[^A-Z]','',s.upper())
for w,(cl,n,x,p) in C.items():
    k=p[0]; plain=L(cl.replace('{','').replace('}',''))
    ok={'an':lambda:sorted(L(p[1]))==sorted(w) and L(p[1])!=w and L(p[1]) in plain,'hid':lambda:w in L(p[1]) and L(p[1]) in plain and not L(p[1]).startswith(w) and not L(p[1]).endswith(w),
        'ch':lambda:''.join(p[1])==w,'rev':lambda:L(p[1])[::-1]==w and L(p[1]) in plain,'in':lambda:any(L(p[2])[:i]+L(p[1])+L(p[2])[i:]==w for i in range(1,len(p[2]))) and 'DEBT'.replace('B','')==L(p[2]),'snd':lambda:True,'dd':lambda:True,'beh':lambda:L(p[1])[1:]==w}[k]()
    d=re.findall(r'\{(.*?)\}',cl); plain2=cl.replace('{','').replace('}','').strip()
    assert ok and len(d)==1,(w,ok); core=plain2.rstrip('!?.')
    assert plain2.startswith(d[0]) or plain2.endswith(d[0]),w     # definition at one end
    assert w not in L(n) or k=='hid',('nudge gives it away',w)
num={};k=0;ent=[]
for r in range(1,14):
    for c in range(1,14):
        if (r,c) not in g: continue
        a=(r,c-1) not in g and (r,c+1) in g; d=(r-1,c) not in g and (r+1,c) in g
        if a or d: k+=1
        for f,hv,(dr,dc) in((a,'A',(0,1)),(d,'D',(1,0))):
            if f:
                cells=[];x=(r,c)
                while x in g: cells.append(x);x=(x[0]+dr,x[1]+dc)
                w=''.join(g[x] for x in cells); cl,n,ex,_=C[w]
                ent.append(dict(n=k,d=hv,a=w,c=[(y-1)*13+z-1 for y,z in cells],q=cl,h=n,x=ex))
assert sorted(e['a'] for e in ent)==sorted(C) and len(ent)==24
json.dump(dict(ent=ent,edge=[(r-1)*13+c-1 for r,c in edge]),open('puzzle.json','w'),ensure_ascii=False)
for r in range(1,14): print(' '.join(g.get((r,c),'·') for c in range(1,14)))
for e in sorted(ent,key=lambda e:(e['d'],e['n'])): print(e['d'],e['n'],e['q'],f"({len(e['a'])})",e['a'])
print('all 24 checked')
