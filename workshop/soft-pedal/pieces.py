"""The six pieces, written out. One bar between bars '|'. A note is name, octave, '/', length: a4/4 c5/2.
A length stays until it changes. r = rest, + joins a chord, ~ ties to the next note, ! is staccato, ( and ) hold a slur.
rh, lh: one or two voices each. marks: bar -> what is printed. vel: loudness points (bar, 0..1). slow: (bar, factor) points on the tempo."""
P=[]
P.append(dict(id='first',pedal='bar',title='First One Up',key=-1,meter=(3,4),bpm=76,beam=4,mood='Unhurried',
rh=['''(a4/4 c5/2 | g4/2.) | (f4/4 a4/2 | d5/2 c5/4) | (c5/4 a4 f4 | bb4/2 a4/4 | a4/2 g4/4~ | g4/2.) |
(a4/4 c5/2 | g4/2.) | (f4/4 a4/2 | d5/2 c5/4) | (c5/4 f5/2 | d5/2 bb4/4 | a4/4 g4/2 | f4/2.) |
(f5/4 e5 d5 | e5/2 c#5/4) | (d5/4 c5 a4 | b4/2 d5/4) | (d5/4 c5 bb4 | a4/2 c5/4 | bb4/4 a4 g4 | g4/2.) |
(a4/4 c5/2 | g4/2.) | (f4/4 a4/2 | d5/2 c5/4) | (c5/4 f5/2 | d5/2 bb4/4 | a4/4 g4/2 | f4/2.)'''],
lh=['''f3/4 a3+c4/2 | e3/4 g3+c4/2 | d3/4 a3+c4/2 | bb2/4 f3+a3/2 | a2/4 f3+c4/2 | g2/4 f3+bb3/2 | c3/4 f3+bb3/2 | c3/4 e3+bb3/2 |
f3/4 a3+c4/2 | e3/4 g3+c4/2 | d3/4 a3+c4/2 | bb2/4 f3+a3/2 | a2/4 f3+c4/2 | bb2/4 f3+d4/2 | c3/4 e3+bb3/2 | f2/4 c3 a3 |
d3/4 a3+d4/2 | c#3/4 g3+e4/2 | c3/4 a3+d4/2 | b2/4 g3+d4/2 | bb2/4 f3+d4/2 | a2/4 f3+c4/2 | g2/4 f3+bb3/2 | c3/4 e3+bb3/2 |
f3/4 a3+c4/2 | e3/4 g3+c4/2 | d3/4 a3+c4/2 | bb2/4 f3+a3/2 | a2/4 f3+c4/2 | bb2/4 f3+d4/2 | c3/4 e3+bb3/2 | f2+c3+a3/2.'''],
marks={1:'p',17:'mp',25:'pp'},words={31:'slowing'},vel=[(1,.42),(4,.55),(8,.4),(12,.56),(16,.4),(18,.62),(22,.55),(24,.42),(25,.34),(29,.44),(32,.26)],
slow=[(1,1),(7,1),(8,.9),(9,1),(15,.95),(16,.86),(17,1.03),(23,.95),(24,.8),(25,.96),(30,.92),(31,.78),(32,.62)],fermata=[32]))

G='g2/8 d3 b3 a3 b3 d3';B='b2/8 f#3 d4 b3 d4 f#3';D='a2/8 f#3 d4 a3 d4 f#3'
P.append(dict(id='kettle',pedal='bar',title='Kettle',key=1,meter=(6,8),bpm=58,beam=6,mood='Filling, then patient',
rh=['''r/2. | r/2. | (a4/4. b4 | d5/2.) | (b4/4. a4/8 b4/4 | a4/2.) |
(a4/4. b4 | d5/4. f#5) | (d5/4. b4/8 d5/4 | b4/2.) | (b4/4. d5 | f#5/4. g5) | (f#5/4. d5/8 b4/4 | d5/2.) |
(d5/4. f#5/8 g5/4 | a5/2.) | (g5/4. f#5/8 d5/4 | f#5/2.) |
f#5/8 a5 f#5 a5 f#5 a5 | g5/8 b5 g5 b5 g5 b5 | b5/2.~ | b5/2. |
(a5/8 g5 f#5 d5 b4 a4 | g5/8 f#5 d5 b4 a4 f#4 | f#5/8 d5 b4 a4 f#4 d4 | b4/2.) |
(a4/4. b4 | d5/2.) | (b4/4. a4/8 b4/4 | a4/2.) | b4/2.~ | b4/2.'''],
lh=['|'.join([G,G,G,G,B,D,G,B,G,D,G,D,B,D,G,D,B,D,G,G,'g2+d3+b3/2.~','g2+d3+b3/2.',G,D,B,G,G,G,B,D,'g2/8 d3 b3/2~','g2+d3+b3/2.'.replace('/2.','/2.')])],
marks={1:'pp',7:'p',15:'mp',19:'mf',21:'p',27:'pp'},words={19:'nearly',21:'off',23:'poured'},vel=[(1,.28),(6,.4),(12,.5),(18,.56),(20,.62),(21,.44),(22,.4),(23,.52),(26,.38),(28,.34),(32,.22)],
slow=[(1,.96),(7,1),(14,.96),(15,1.02),(18,1),(19,1.05),(20,1.1),(21,.9),(23,.94),(26,.86),(27,.95),(29,.9),(30,.8),(32,.62)],fermata=[22,32]))

P.append(dict(id='cats',pedal=(22,22),title='Two Cats, One Chair',key=1,meter=(4,4),bpm=96,beam=4,mood='On soft feet',
rh=['''(d5/2 b4/4 c5 | b4/4 a4 g4/2) | (d5/4 c5 b4 d5 | f#5/4 e5 d5/2) | (d5/4 g5 f#5/8 e5 d5/4 | b4/2 a4/4 b4) | (g4/4 d5 c5 d5/8 e5 | b4/2 a4) |
(d5/2 c5 | b4/4 a4 g4/2) | (d5/4 c5 b4 d5 | f#5/4 e5 d5/2) | (a5/4 g5 f#5 d5 | c5/4 b4 a4 f#4) | (g4/2 f#4/4 a4 | b4/2 a4) | (g4/2 f#4 | g4/1) |
d4!/4 r d4! r | d4!/8 r d4! r d4! r d4! r | r/1 | g4+b4/1'''],
lh=['''r/1 | (d4/2 b3/4 c4 | b3/4 a3 g3/2) | (d4/4 c4 b3 d4 | f#4/4 e4 d4/2) | (d4/4 g4 f#4/8 e4 d4/4 | b3/2 a3/4 b3) | (g3/4 d4 c4 d4/8 e4 |
b3/2 a3) | (d4/2 c4 | b3/4 a3 g3/2) | (d4/4 c4 b3 d4 | f#4/4 e4 d4/2) | (a4/4 g4 f#4 d4 | c4/4 b3 a3 f#3) | (g3/2 f#3/4 a3 | b3/2 a3) | g3/1 |
r/4 d4! r d4! | r/8 d4! r d4! r d4! r d4! | r/1 | g3+d4/1'''],
marks={1:'p',9:'mp',17:'p',21:'pp'},words={19:'both want the same key',21:'(a look)',22:'they share'},vel=[(1,.42),(4,.52),(8,.44),(13,.62),(16,.46),(18,.4),(19,.42),(20,.56),(22,.28)],
slow=[(1,1),(7,1),(8,.94),(9,1),(15,1),(17,.95),(18,.84),(19,.96),(20,1.06),(21,.85),(22,.7)],fermata=[22]))

R=lambda x,y:f'{x}/8 e5 {y} e5 {x} e5 {y} e5'
P.append(dict(id='rain',pedal='bar',title='Tin Roof',key=0,meter=(4,4),bpm=66,beam=2,mood='The left hand has the tune',
rh=['|'.join(['r/4 r/8 e5/8 r/2','r/8 e5 r e5 c5 e5 a4 e5',R('a4','c5'),R('a4','c5'),R('a4','c5'),R('a4','c5'),R('g4','c5'),R('g4','b4'),R('a4','c5'),R('f4','a4'),R('a4','d5'),R('a4','b4'),R('g#4','b4'),R('a4','c5'),R('a4','c5'),R('g4','c5'),R('g4','b4'),
'g4/8 e5 c5 e5 r e5 c5 e5','a4/8 e5 r e5 c5 e5 r e5','r/8 e5 r/4 c5/8 e5 r/4','r/4 a4/8 e5 r/2','r/4 r/8 e5 r/2','r/1'])],
lh=['''r/1 | r/1 | (r/4 e3 g3 a3 | c4/2. g3/4 | a3/2. g3/4 | a3/1) | (r/4 e3 g3 a3 | b3/2. a3/4 | g3/4 a3 c4/2 | a3/2. f3/4) | (f3/2 a3 | b3/2 a3 | g#3/1) |
(r/4 e3 g3 a3 | c4/2. a3/4 | g3/2 e4 | d4/2 b3 | c4/1) | (r/4 a3 g3 f3 | g3/1) | (a3/2 f3 | e3/1) | c3+g3/1''',
'''r/1 | r/1 | a2/1 | a2/1 | f2/1 | f2/1 | c3/1 | b2/1 | a2/1 | d3/1 | d3/1 | e2/1 | e2/1 | a2/1 | f2/1 | g2/1 | g2/1 | c3/1 | f2/1 | c3/1 | f2/1 | c3/1 | r/1'''],
tune='lh',marks={1:'pp',3:'p',15:'mp',19:'p',21:'pp'},words={18:'easing off',22:'the last drop'},vel=[(1,.26),(3,.38),(8,.5),(12,.54),(13,.44),(16,.57),(18,.48),(20,.36),(23,.22)],
slow=[(1,.92),(3,1),(12,.97),(13,.84),(14,1),(17,.94),(18,.9),(20,.88),(22,.72),(23,.62)],fermata=[23]))

A=['(a4/8 d5 f#5 d5 | e5/4 a4)','f#4+d5/2 | g4+b4','(b4/8 e5 g5 e5 | f#5/4 d5)','g4+b4/2 | e4+c#5','(b4/8 d5 g5 d5 | f#5/8 e5 d5/4)']
L=['d3+a3/2 | c#3+a3','(b2/8 d3 f#3 d3 | e3/4 g3)','e3+b3/2 | d3+a3','(g2/8 b2 e3 g3 | a3/4 a2)','g3+d4/2 | d3+a3']
RA='|'.join([A[0],A[1],A[2],A[3],A[0],A[1],A[4]])+'|(e5/8 d5 c#5 b4 | d5/2)'
LA='|'.join([L[0],L[1],L[2],L[3],L[0],L[1],L[4]])+'|(a2/8 c#3 e3 g3 | f#3/4 d3)'
P.append(dict(id='dishes',pedal=(17,24),title='You Wash, I’ll Dry',key=2,meter=(2,4),bpm=92,beam=2,mood='Handing things over',
rh=[RA+'''|(f#5/4. e5/8 | d5/4 b4) | (e5/4. d5/8 | c#5/4 a4) | (d5/4. c#5/8 | b4/4 g4) | (e4/8 a4 c#5 e5 | g5/2) |'''+RA+'|r/2|f#5!/4 r'],
lh=[LA+'''|b2/8 f#3 b3 f#3 | b2/8 f#3 b3 f#3 | a2/8 e3 a3 e3 | a2/8 e3 a3 e3 | g2/8 d3 g3 d3 | g2/8 d3 g3 d3 | a2+g3/2~ | a2+g3/2|'''+LA+'|(d3/8 f#3 a3 d4) | r/2'],
marks={1:'p',17:'mp',23:'mf',25:'p',41:'pp'},words={24:'nearly dropped it'},vel=[(1,.42),(7,.52),(16,.42),(17,.52),(22,.46),(24,.66),(25,.4),(31,.52),(40,.4),(42,.3)],
slow=[(1,1),(15,1),(16,.9),(17,.94),(21,.92),(23,1),(24,.62),(25,.94),(27,1),(38,1),(40,.85),(41,.9),(42,.8)],fermata=[24,42]))

lf=['f2/8 c3 a3 c4 a3 c3','e2/8 c3 g3 c4 g3 c3','d2/8 a2 f3 a3 f3 a2','bb2/8 f3 a3 d4 a3 f3','a2/8 f3 a3 c4 a3 f3','bb2/8 f3 bb3 d4 bb3 f3','c3/8 g3 bb3 e4 bb3 g3','f2/8 c3 a3 c4 a3 c3']
P.append(dict(id='last',pedal='bar',title='Last Light Off',key=-1,meter=(3,4),bpm=60,beam=6,mood='Slowly. Leave more out each time',
rh=['''(a4/4 c5/2 | g4/2.) | (f4/4 a4/2 | d5/2 c5/4) | (c5/4 f5/2 | d5/2 bb4/4 | a4/4 g4/2 | f4/2.) |
r/4 (c5/2 | g4/2.) | r/4 (a4/2 | d5/2.) | r/4 (f5/2 | d5/2.) | r/4 (g4/2 | f4/2.) |
r/4 c5/2 | r/2. | r/4 a4/2 | r/2. | r/4 f5/2 | r/2. | r/4 g4/2 | r/2. | r/2. | a4/2.'''],
lh=['|'.join(lf+lf+['f2/4 c3 a3','e2/4 c3 g3','d2/4 a2 f3','bb2/4 f3 a3','a2/4 c3 a3','bb2/4 f3 d4','c3/4 g3 bb3','f2/4 c3 a3','f2+c3/2.','r/2.'])],
marks={1:'p',9:'pp'},words={17:'one lamp left',26:'and up again tomorrow'},vel=[(1,.48),(4,.56),(8,.42),(9,.42),(13,.48),(16,.36),(17,.36),(21,.4),(24,.28),(26,.27)],
slow=[(1,1),(7,.95),(8,.88),(9,.98),(15,.93),(16,.84),(17,.92),(23,.85),(24,.72),(25,.6),(26,.55)],fermata=[26]))
