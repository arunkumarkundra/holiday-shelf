"""THE LAST ONE UP: the music, written out. Seven players in a full house say good night one at a time.
3/4, G major. A line is 'note:beats' separated by spaces; bars are marked with |; r is a rest.
Every section has sixteen bars on the same chords (A, 8 bars; B, 8 bars). After it, a two-bar tag: whoever is leaving says D-B, 'good night', and the rest answer."""
PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def mid(n): a=n.replace('#','');return 12*(int(a[1])+1)+PC[a[0]]+('#' in n)
def line(s,up=0,bars=None):
    out=[];t=0;n=0
    for b in s.split('|'):
        n+=1;c=0
        for w in b.split():
            a,d=w.split(':');d=float(d)
            if a!='r': out.append((t+c,d,mid(a)+up))
            c+=d
        assert abs(c-3)<1e-6,(n,b,c);t+=3
    if bars: assert n==bars,(n,bars)
    return out
CH=['G','Em7','C','D','G/B','C','Am7','G','Em','Bm/D','C','G/B','Am7','G/B','C','D7']
TUNE="D5:2 B4:1|A4:2 G4:1|E4:1 G4:1 A4:1|A4:3|D5:2 B4:1|E5:2 D5:1|B4:1 A4:2|G4:3|E5:2 D5:1|D5:2 B4:1|G4:1 A4:1 B4:1|D5:3|E5:2 G5:1|D5:2 B4:1|A4:2 G4:1|A4:3"
BASS="G2:3|E2:3|C3:3|D3:3|B2:3|C3:3|A2:1 D3:2|G2:3|E3:3|D3:3|C3:3|B2:3|A2:3|B2:3|C3:3|D3:2 D2:1"
V1="D4:3|D4:3|E4:3|D4:3|D4:3|E4:3|E4:1 D4:2|D4:3|G4:3|F#4:3|E4:3|D4:3|C4:3|D4:3|E4:3|G4:2 F#4:1"
V2="B3:3|G3:3|G3:3|F#3:3|G3:3|G3:3|G3:1 F#3:2|B3:3|B3:3|B3:3|G3:3|G3:3|G3:3|G3:3|G3:3|C4:3"
# what each player has, section by section
S=[]
def sec(name,leaves,parts,bpm,harp='flow',lev=None): S.append(dict(name=name,leaves=leaves,parts={k:line(v,bars=16) if isinstance(v,str) else v for k,v in parts.items()},bpm=bpm,harp=harp,lev=lev or {}))
sec('everybody',None,dict(violin=TUNE,viola=V1,cello=BASS,
 horn=V2,
 clarinet="r:3|r:3|r:3|r:1 F#4:1 A4:1|G4:3|G4:3|r:3|r:1 D4:1 G4:1|B4:3|r:3|r:3|r:1 G4:1 B4:1|C5:3|B4:3|E4:3|D4:3",
 flute="r:3|r:3|r:3|r:3|r:3|r:3|r:3|r:1 D5:1 G5:1|G5:3|F#5:3|E5:3|r:1 B5:1 A5:1|G5:3|G5:2 D5:1|E5:3|D5:3"),84,
 lev=dict(violin=0,flute=-3,clarinet=-3,horn=-5,viola=-5,cello=-2))
sec('flute','flute',dict(
 flute="D5:1.5 E5:0.5 B4:1|A4:2 G4:1|E4:1 G4:1 A4:1|A4:1 B4:1 D5:1|D5:1.5 E5:0.5 B4:1|E5:1 G5:1 D5:1|B4:1 A4:2|G4:2 D5:1|G5:2 E5:1|D5:1 E5:1 B4:1|G4:1 A4:1 B4:1|D5:3|E5:1 G5:1 A5:1|B5:2 G5:1|A5:1 G5:1 E5:1|D5:3",
 violin="r:3|r:3|r:3|r:3|G4:3|G4:3|G4:1 F#4:2|G4:3|B4:3|F#4:3|E4:3|r:1 G4:1 B4:1|C5:3|D5:3|C5:3|C5:3",
 clarinet=V1,horn="r:3|r:3|r:3|r:3|G3:3|G3:3|G3:1 F#3:2|G3:3|B3:3|B3:3|G3:3|G3:3|G3:3|G3:3|G3:3|A3:3",cello=BASS,viola="B3:3|G3:3|G3:3|F#3:3|r:3|r:3|r:3|r:3|G4:3|D4:3|C4:3|B3:3|C4:3|G3:3|E4:3|F#4:3"),84,
 lev=dict(flute=1,violin=-6,clarinet=-7,horn=-8,cello=-4,viola=-7))
sec('horn','horn',dict(
 horn="D4:2 B3:1|A3:2 G3:1|E3:1 G3:1 A3:1|A3:3|D4:2 B3:1|E4:2 D4:1|B3:1 A3:2|G3:3|E4:2 D4:1|D4:2 B3:1|G3:1 A3:1 B3:1|D4:3|E4:2 G4:1|D4:2 B3:1|A3:2 G3:1|A3:3",
 violin="r:3|r:3|r:3|r:1 F#5:1 D5:1|G5:3|G5:3|G5:1 F#5:2|D5:3|B4:3|F#5:3|E5:3|r:1 B4:1 G4:1|C5:3|D5:3|E5:3|G5:2 F#5:1",
 clarinet="r:1 D4:1 G4:1|r:1 G4:1 B4:1|r:1 E4:1 G4:1|r:1 F#4:1 A4:1|r:1 G4:1 B4:1|r:1 G4:1 C5:1|r:1 F#4:1 A4:1|r:1 D4:1 G4:1|r:1 G4:1 B4:1|r:1 F#4:1 B4:1|r:1 E4:1 G4:1|r:1 G4:1 B4:1|r:1 E4:1 G4:1|r:1 G4:1 B4:1|r:1 E4:1 G4:1|r:1 D4:1 A4:1",
 viola="D4:3|D4:3|E4:3|D4:3|D4:3|C4:3|C4:1 D4:2|D4:3|G4:3|F#4:3|E4:3|D4:3|C4:3|D4:3|E4:3|C4:3",cello=BASS),82,
 lev=dict(horn=1,violin=-8,clarinet=-8,viola=-7,cello=-3))
sec('clarinet','clarinet',dict(
 clarinet="B4:2 A4:1|G4:2 E4:1|D4:1 G4:1 B4:1|A4:3|B4:2 D5:1|E5:2 C5:1|B4:2 G4:1|F#4:3|E4:1 G4:1 B4:1|A4:2 F#4:1|G4:1 A4:1 B4:1|D5:3|E5:2 G5:1|D5:2 B4:1|A4:2 G4:1|A4:3",
 violin="r:3|r:3|r:3|r:3|G4:3|A4:3|G4:3|D4:3|G4:3|F#4:3|E4:3|G4:3|G4:3|G4:3|E4:3|G4:2 F#4:1",
 viola="G3:3|G3:3|G3:3|F#3:3|G3:3|E4:3|E4:3|A3:3|B3:3|B3:3|C4:3|D4:3|C4:3|D4:3|C4:3|C4:3",
 cello="E3:3|C3:3|B2:3|D3:3|E3:3|A2:3|E3:3|D3:3|E3:3|D3:3|C3:3|B2:3|A2:3|B2:3|C3:3|D3:2 D2:1"),80,
 lev=dict(clarinet=1,violin=-8,viola=-6,cello=-3))
S[-1]['ch']=['Em','C','G/B','D','Em','Am7','Em','D']+CH[8:]
sec('violin','violin',dict(
 violin="D5:1.5 E5:0.5 B4:1|A4:1 B4:0.5 A4:0.5 G4:1|E4:1 G4:1 A4:1|A4:1 D5:1 F#5:1|G5:2 D5:1|E5:1 G5:1 E5:1|D5:0.5 B4:0.5 A4:2|G4:3|B5:2 G5:1|F#5:2 D5:1|E5:1 G5:1 A5:1|B5:3|A5:1 G5:1 E5:1|D5:2 B4:1|A4:1 B4:1 G4:1|A4:3",
 viola=V1.replace('G4:2 F#4:1','G4:2 F#4:1'),
 cello="G2:2 D3:1|E2:2 B2:1|C3:2 G2:1|D3:2 A2:1|B2:2 D3:1|C3:2 E3:1|A2:1 D3:2|G2:3|E3:2 B2:1|D3:2 F#3:1|C3:2 G3:1|B2:2 G3:1|A2:2 E3:1|B2:2 D3:1|C3:2 E3:1|D3:2 D2:1"),78,
 lev=dict(violin=1,viola=-6,cello=-3))
sec('viola','viola',dict(
 viola="D4:2 B3:1|A3:2 G3:1|E3:1 G3:1 A3:1|A3:3|D4:2 B3:1|E4:2 D4:1|B3:1 A3:2|G3:3|E4:2 D4:1|D4:2 B3:1|G3:1 A3:1 B3:1|D4:3|E4:2 G4:1|D4:2 B3:1|A3:2 G3:1|A3:3",
 cello="G2:1 D3:2|E2:1 B2:2|C3:1 G2:1 E2:1|D2:1 F#2:1 A2:1|B2:1 D3:1 G3:1|C3:2 E3:1|A2:1 D3:2|G2:1 B2:1 D3:1|E3:2 B2:1|D3:2 F#3:1|C3:1 E3:1 G3:1|B2:1 G3:2|A2:1 C3:1 E3:1|B2:1 D3:1 G2:1|C3:2 E3:1|D3:2 D2:1"),76,harp='half',
 lev=dict(viola=1,cello=-3))
sec('cello','cello',dict(
 cello="D4:2 B3:1|A3:2 G3:1|E3:1 G3:1 A3:1|A3:3|D4:2 B3:1|E4:2 D4:1|B3:1 A3:2|G3:3|E3:2 D3:1|D3:2 B2:1|G2:1 A2:1 B2:1|D3:3|E3:2 G3:1|D3:2 B2:1|A2:2 G2:1|A2:3"),72,harp='half',
 lev=dict(cello=1))
# the harp alone: only the first half, and slower and slower
LAST=dict(tune=line("D5:2 B4:1|A4:2 G4:1|E4:1 G4:1 A4:1|A4:3|D5:2 B4:1|E5:2 D5:1|B4:1 A4:2|G4:3",bars=8),bpm=[66,66,65,63,64,62,57,50])
TONES={'G':(43,50,55,59,62),'Em7':(40,47,55,59,62),'Em':(40,47,55,59,64),'C':(36,48,55,60,64),'D':(38,50,57,62,66),'G/B':(47,50,55,62,67),'Am7':(45,48,55,60,64),'Bm/D':(38,50,59,62,66),'D7':(38,50,57,60,66),'D7b':(38,50,54,60,66)}
def harp(ch,style,t0,bar):
    a=TONES[ch];o=[]
    if bar%16==6: a,b=TONES['Am7'],TONES['D7'];pat=[a[0],a[2],b[0]+12,b[2],b[3],b[4]]
    else: pat=[a[0],a[1],a[2],a[3],a[4],a[3]]
    if bar%16==15: pat=[38,50,55,60,57+0,54]
    if style=='flow': return [(t0+i*.5,3-i*.5,p,[.9,.55,.6,.62,.7,.5][i]) for i,p in enumerate(pat)]
    return [(t0,3,pat[0],.85),(t0+1,2,pat[2],.55),(t0+2,1,pat[4 if style=='half' else 3],.55)]
