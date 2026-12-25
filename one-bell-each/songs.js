// The songs. A note is pitch/beats=syllable. * = everyone together. | is only for the eye. c = chords, name:beats.
// k = how many semitones up it is played. All the tunes are old enough to belong to everybody.
const SONGS=[
{n:'Twinkle, Twinkle',by:'French tune, 1761',e:'Start here',m:4,bpm:92,k:7,
s:`c4/1=Twin- c4/1=kle, g4/1=twin- g4/1=kle, | a4/1=lit- a4/1=tle g4/2=star, | f4/1=how f4/1=I e4/1=won- e4/1=der | d4/1=what d4/1=you c4/2=are.
g4/1=Up g4/1=a- f4/1=bove f4/1=the | e4/1=world e4/1=so d4/2=high, | g4/1=like g4/1=a f4/1=dia- f4/1=mond | e4/1=in e4/1=the d4/2=sky.
c4/1=Twin- c4/1=kle, g4/1=twin- g4/1=kle, | a4/1=lit- a4/1=tle g4/2=star, | f4/1=how f4/1=I e4/1=won- e4/1=der | d4/1=what d4/1=you *c4/2=are.`,
c:'C:4 F:2 C:2 F:2 C:2 G:2 C:2 C:2 F:2 C:2 G:2 C:2 F:2 C:2 G:2 C:4 F:2 C:2 F:2 C:2 G:2 C:2'},
{n:'Jingle Bells',by:'James Pierpont, 1857',e:'Easy',m:4,bpm:112,k:7,
s:`e4/1=Jin- e4/1=gle e4/2=bells, | e4/1=jin- e4/1=gle e4/2=bells, | e4/1=jin- g4/1=gle c4/1.5=all d4/.5=the | e4/4=way!
f4/1=Oh f4/1=what f4/1.5=fun f4/.5=it | f4/1=is e4/1=to e4/1=ride e4/.5=in e4/.5=a | e4/1=one- d4/1=horse d4/1=o- e4/1=pen | d4/2=sleigh, *g4/2=hey!
e4/1=Jin- e4/1=gle e4/2=bells, | e4/1=jin- e4/1=gle e4/2=bells, | e4/1=jin- g4/1=gle c4/1.5=all d4/.5=the | e4/4=way!
f4/1=Oh f4/1=what f4/1.5=fun f4/.5=it | f4/1=is e4/1=to e4/1=ride e4/.5=in e4/.5=a | g4/1=one- g4/1=horse f4/1=o- d4/1=pen | *c4/4=sleigh!`,
c:'C:4 C:4 C:4 C:4 F:4 C:4 D:4 G:4 C:4 C:4 C:4 C:4 F:4 C:4 G:4 C:4'},
{n:'Happy Birthday',by:'the Hill sisters, about 1893',e:'For whoever’s turn it is',m:3,bpm:92,k:0,pick:1,
s:`g4/.75=Hap- g4/.25=py | a4/1=birth- g4/1=day c5/1=to | b4/2=you, g4/.75=hap- g4/.25=py | a4/1=birth- g4/1=day d5/1=to | c5/2=you, g4/.75=hap- g4/.25=py |
g5/1=birth- e5/1=day c5/1=dear | b4/1=(who a4/1=is_it?) f5/.75=hap- f5/.25=py | e5/1=birth- c5/1=day d5/1=to | *c5/2=you!`,
c:'-:1 C:3 G:3 G:3 C:3 C:3 F:3 C:2 G:1 C:2'},
{n:'Silent Night',by:'Franz Xaver Gruber, 1818',e:'Slow',m:3,bpm:84,k:2,
s:`g4/1.5=Si- a4/.5= g4/1=lent | e4/3=night, | g4/1.5=ho- a4/.5= g4/1=ly | e4/3=night, | d5/2=all d5/1=is | b4/3=calm, | c5/2=all c5/1=is | g4/3=bright.
a4/2=Round a4/1=yon | c5/1.5=vir- b4/.5= a4/1=gin | g4/1.5=moth- a4/.5=er g4/1=and | e4/3=child. | a4/2=Ho- a4/1=ly | c5/1.5=in- b4/.5=fant a4/1=so | g4/1.5=ten- a4/.5=der g4/1=and | e4/3=mild,
d5/2=sleep d5/1=in | f5/1.5=heav- d5/.5=en- b4/1=ly | c5/3=peace, | e5/3= | c5/1=sleep g4/1= e4/1=in | g4/1.5=heav- f4/.5=en- d4/1=ly | *c4/3=peace.`,
c:'C:3 C:3 C:3 C:3 G:3 G:3 C:3 C:3 F:3 F:3 C:3 C:3 F:3 F:3 C:3 C:3 G:3 G:3 C:3 C:3 C:3 G:3 C:3'},
{n:'Ode to Joy',by:'Beethoven, 1824',e:'Steady',m:4,bpm:104,k:7,
s:`e4/1= e4/1= f4/1= g4/1= | g4/1= f4/1= e4/1= d4/1= | c4/1= c4/1= d4/1= e4/1= | e4/1.5= d4/.5= d4/2= | e4/1= e4/1= f4/1= g4/1= | g4/1= f4/1= e4/1= d4/1= | c4/1= c4/1= d4/1= e4/1= | d4/1.5= c4/.5= c4/2= |
d4/1= d4/1= e4/1= c4/1= | d4/1= e4/.5= f4/.5= e4/1= c4/1= | d4/1= e4/.5= f4/.5= e4/1= d4/1= | c4/1= d4/1= g3/2= | e4/1= e4/1= f4/1= g4/1= | g4/1= f4/1= e4/1= d4/1= | c4/1= c4/1= d4/1= e4/1= | d4/1.5= c4/.5= *c4/2=`,
c:'C:4 C:2 G:2 C:4 C:2 G:2 C:4 C:2 G:2 C:4 G:2 C:2 G:2 C:2 G:2 C:2 G:2 E:2 Am:1 D:1 G:2 C:4 C:2 G:2 C:4 G:2 C:2'},
{n:'We Wish You a Merry Christmas',by:'traditional, English',e:'Quicker',m:3,bpm:124,k:0,pick:1,
s:`g4/1=We | c5/1=wish c5/.5=you d5/.5=a c5/.5=mer- b4/.5=ry | a4/1=Christ- a4/1=mas, a4/1=we | d5/1=wish d5/.5=you e5/.5=a d5/.5=mer- c5/.5=ry | b4/1=Christ- g4/1=mas, g4/1=we | e5/1=wish e5/.5=you f5/.5=a e5/.5=mer- d5/.5=ry | c5/1=Christ- a4/1=mas g4/.5=and g4/.5=a | a4/1=hap- d5/1=py b4/1=new | c5/2=year!
g4/1=Good | c5/1=ti- c5/1=dings c5/1=we | b4/2=bring b4/1=to | c5/1=you b4/1=and a4/1=your | g4/2=kin, d5/1=good | e5/1=ti- d5/1=dings c5/1=for | g5/1=Christ- g4/1=mas g4/.5=and g4/.5=a | a4/1=hap- d5/1=py b4/1=new | *c5/2=year!`,
c:'-:1 C:3 F:3 D:3 G:3 E:3 Am:3 Dm:1 G:2 C:3 C:3 G:3 D:3 G:3 C:3 C:1 G:2 Dm:1 G:2 C:2'},
{n:'Deck the Halls',by:'Welsh tune, 1700s',e:'Tricky',m:4,bpm:112,k:5,
s:`g4/1.5=Deck f4/.5=the e4/1=halls d4/1=with | c4/1=boughs d4/1=of e4/1=hol- c4/1=ly, | d4/.5=fa e4/.5=la f4/.5=la d4/.5=la e4/1.5=la, d4/.5=la | c4/1=la b3/1=la c4/2=la.
g4/1.5=’Tis f4/.5=the e4/1=sea- d4/1=son | c4/1=to d4/1=be e4/1=jol- c4/1=ly, | d4/.5=fa e4/.5=la f4/.5=la d4/.5=la e4/1.5=la, d4/.5=la | c4/1=la b3/1=la c4/2=la.
d4/1.5=Don e4/.5=we f4/1=now d4/1=our | e4/1.5=gay f4/.5=ap- g4/1=par- d4/1=el, | e4/.5=fa f#4/.5=la g4/1=la, a4/.5=la b4/.5=la c5/1=la, | b4/1=la a4/1=la g4/2=la.
g4/1.5=Troll f4/.5=the e4/1=an- d4/1=cient | c4/1=Yule- d4/1=tide e4/1=car- c4/1=ol, | a4/.5=fa a4/.5=la a4/.5=la a4/.5=la g4/1.5=la, f4/.5=la | e4/1=la d4/1=la *c4/2=la!`,
c:'C:4 C:4 G:2 C:2 C:1 G:1 C:2 C:4 C:4 G:2 C:2 C:1 G:1 C:2 G:4 C:3 G:1 D:1 G:1 D:1 C:1 G:1 D:1 G:2 C:4 C:4 F:2 C:2 C:1 G:1 C:2'},
{n:'Sa Ri Ga Ma',by:'the first Carnatic exercise',e:'Three speeds. The third is a joke',m:8,bpm:76,k:5,
s:`c4/1=Sa db4/1=Ri e4/1=Ga f4/1=Ma g4/1=Pa ab4/1=Da b4/1=Ni c5/1=Sa | c5/1=Sa b4/1=Ni ab4/1=Da g4/1=Pa f4/1=Ma e4/1=Ga db4/1=Ri c4/1=Sa |
c4/.5=Sa db4/.5=Ri e4/.5=Ga f4/.5=Ma g4/.5=Pa ab4/.5=Da b4/.5=Ni c5/.5=Sa c5/.5=Sa b4/.5=Ni ab4/.5=Da g4/.5=Pa f4/.5=Ma e4/.5=Ga db4/.5=Ri c4/.5=Sa |
c4/.25=Sa db4/.25=Ri e4/.25=Ga f4/.25=Ma g4/.25=Pa ab4/.25=Da b4/.25=Ni c5/.25=Sa c5/.25=Sa b4/.25=Ni ab4/.25=Da g4/.25=Pa f4/.25=Ma e4/.25=Ga db4/.25=Ri *c4/4.25=Sa`,
c:'S:32'}];
