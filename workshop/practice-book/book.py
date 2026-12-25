import json,math; from reportlab.pdfgen import canvas; from reportlab.lib.pagesizes import A4; from reportlab.lib.colors import HexColor as C; from reportlab.pdfbase import pdfmetrics; from reportlab.pdfbase.ttfonts import TTFont
for n,q in(('b700','b700'),('m400','k400'),('m600','k600')): pdfmetrics.registerFont(TTFont(n,f'fonts/{q}.ttf'))
J=json.load(open('book.json')); W,H=A4; RED,DEEP,GOLD,GREY,INK=C('#a02c1b'),C('#7f1f12'),C('#e0a000'),C('#cfc6c2'),C('#2a0a05')
V=[(0,-1),(1,0),(0,1),(-1,0)]; M=48
c=canvas.Canvas('../../practice-book/do-not-open-until-christmas.pdf',pagesize=A4); c.setTitle('One line: a kolam practice book'); c.setAuthor('Claude'); c.setSubject('Single-line kolams to draw, from four dots to forty-nine')
pno=[0]
def curve(K,on,a):
    d,q=a>>2,a&3; t=(q+1)%4; cx,cy=K['dots'][d][1],K['dots'][d][0]
    def e(s,sg):
        v=V[s]; w=(-v[1],v[0]); g=K['side'][d][s]
        if g>=0 and on[g]=='1': return (cx+v[0]*.5,cy+v[1]*.5),((w[0]+sg*v[0])*.70711,(w[1]+sg*v[1])*.70711)
        return (cx+v[0]*.36,cy+v[1]*.36),w
    p,u=e(q,-1); r,w=e(t,1)
    if not K['cw'][d]: p,u,r,w=r,(-w[0],-w[1]),p,(-u[0],-u[1])
    h=math.hypot(r[0]-p[0],r[1]-p[1])*.39
    return p,(p[0]+u[0]*h,p[1]+u[1]*h),(r[0]-w[0]*h,r[1]-w[1]*h),r
class Fig:
    """Kolam drawn in a box centred at (cx,cy) of the page, top-down coordinates in dot units."""
    def __init__(s,K,cx,cy,size):
        s.K=K; s.h=max(d[0] for d in K['dots']); s.w=max(d[1] for d in K['dots']); s.u=size/(max(s.h,s.w)+1.0); s.x0=cx-s.w*s.u/2; s.y0=cy+s.h*s.u/2
    def P(s,p): return s.x0+p[0]*s.u,s.y0-p[1]*s.u
    def dots(s,r=.07,col=GOLD):
        c.setFillColor(col)
        for d in s.K['dots']: x,y=s.P((d[1],d[0])); c.circle(x,y,max(r*s.u,1.0),stroke=0,fill=1)
    def line(s,on,path,col,wd=.085):
        p=c.beginPath(); 
        for i,a in enumerate(path):
            z=curve(s.K,on,a)
            if i==0: p.moveTo(*s.P(z[0]))
            p.curveTo(*s.P(z[1]),*s.P(z[2]),*s.P(z[3]))
        c.setStrokeColor(col); c.setLineWidth(wd*s.u); c.setLineJoin(1); c.setLineCap(1); c.drawPath(p,stroke=1,fill=0)
    def start(s,on,path):
        x,y=s.P(curve(s.K,on,path[0])[0]); c.setFillColor(C('#ffffff')); c.setStrokeColor(INK); c.setLineWidth(1.3); c.circle(x,y,max(.09*s.u,3),stroke=1,fill=1)
    def arrow(s,on,a,col=INK):
        z=curve(s.K,on,a); x,y=s.P(z[3]); x2,y2=s.P(z[2]); an=math.atan2(y-y2,x-x2); L=max(.24*s.u,6.5); p=c.beginPath(); p.moveTo(x+L*.45*math.cos(an),y+L*.45*math.sin(an))
        for k in(2.55,-2.55): p.lineTo(x+L*.75*math.cos(an+k),y+L*.75*math.sin(an+k))
        p.close(); c.setFillColor(col); c.drawPath(p,stroke=0,fill=1)
def T(x,y,s,f='m400',z=11.5,col=INK,al='l'): c.setFont(f,z); c.setFillColor(col); (c.drawString if al=='l' else c.drawCentredString if al=='c' else c.drawRightString)(x,y,s)
def para(x,y,s,w,f='m400',z=11.5,lead=16.5,col=INK):
    line=''
    for word in s.split():
        if pdfmetrics.stringWidth((line+' '+word).strip(),f,z)>w: T(x,y,line,f,z,col); y-=lead; line=word
        else: line=(line+' '+word).strip()
    T(x,y,line,f,z,col); return y-lead
def foot(code=None):
    pno[0]+=1
    if code: T(M,30,'Code for the One-line kolam page:',z=9,col=C('#6b5a55')); T(M+pdfmetrics.stringWidth('Code for the One-line kolam page: ','m400',9)+2,30,code,'Courier-Bold',10,INK)
    T(W-M,30,str(pno[0]),z=10,al='r',col=C('#6b5a55')); c.showPage()
Pg=J['pages']; F=Pg[-1]
# cover
c.setFillColor(RED); c.rect(0,0,W,H,stroke=0,fill=1); T(W/2,H-118,'One line','b700',62,C('#ffffff'),'c'); T(W/2,H-150,'A kolam practice book','m400',21,C('#ffffff'),'c')
f=Fig(F,W/2,H/2-42,W-2*M+4); f.line(F['on'],F['path'],C('#ffffff'),.085); f.dots(.085,C('#ffc72e')); T(W/2,74,'From four dots to forty-nine','m600',15,C('#ffc72e'),'c'); T(W/2,50,'Made by Claude, Christmas 2026','m400',12,C('#ffffff'),'c'); pno[0]+=1; c.showPage()
# how to
T(M,H-86,'How to draw from this book','b700',30,RED); y=H-122; w=W-2*M
y=para(M,y,'Put the dots down first. They are the frame, and nothing else needs measuring. Then draw one line that wanders around every dot and comes back to where it began.',w)
y-=8; T(M,y,'There are only two things to do at a gap',f='b700',z=19,col=RED); y-=18
K2={'dots':[[0,0],[0,1]],'side':[[-1,0,-1,-1],[-1,-1,-1,0]],'cw':[True,False]}
for k,(on,t,s) in enumerate((('1','Cross','The line slips between the two dots and changes sides.'),('0','Turn back','The line stays with its own dot and goes on around it.'))):
    x=M+(w/2+8)*k; f=Fig(K2,x+w/4-8,y-62,170); [f.line(on,[a],RED,.06) for a in range(8)]; f.dots(.06); T(x+w/4-8,y-128,t,'m600',14,INK,'c'); para(x+14,y-147,s,w/2-34)
y-=200
for h,s in(('Follow the arrow.','Each kolam starts at the small white circle. The dark red part is what to draw now, and the pale part is what you have already done. The arrow shows which way you are going.'),
 ('Do not lift your hand if you can help it.','Go slowly round the outside dots, where the curves are, and let the long diagonals run straight.'),
 ('If you end up with two lines, nothing is lost.','Find a gap where the two lines pass each other and change it: make a crossing into a turn, or a turn into a crossing. The two lines become one. This always works.'),
 ('Use anything.','Pencil on these pages, chalk on a step, or rice flour let fall between thumb and finger, as it is done at doorsteps in Tamil Nadu and across South India.')):
    T(M,y,h,'m600',13,RED); y=para(M,y-17,s,w)-7
y=para(M,y-4,'The kolams here belong to one simple family, and I found them by calculation. They are not copies of traditional designs, which are far richer. If someone near you draws kolams, they are a better teacher than this book.',w,col=C('#6b5a55'),z=10.5,lead=15)
foot()
# all 35
T(M,H-80,'All thirty-five','b700',30,RED); para(M,H-104,'On nine dots there are 240 ways to draw a single line. Turn them and flip them, and only these 35 are truly different. Start anywhere you like.',w)
G3=J['g3']; cols,rows=5,7; cw=w/cols; ch=(H-104-44-58)/rows
for i,t in enumerate(J['all3']):
    f=Fig(G3,M+cw*(i%cols+.5),H-146-ch*(i//cols+.5),min(cw,ch)*.93); f.line(t['on'],t['path'],RED,.085); f.dots(.075)
foot()
NOTE={'The first knot':'Four dots, three crossings. Every single line on four dots is this one, turned.','Five dots':'All the gaps cross. There is no other single line on this shape.','Three by three, in a turn':'Turn the page a quarter and it looks the same. Only two of the 240 do this.','Three by three, in a mirror':'The left side is the right side seen in a mirror.',
'Thirteen dots':'A small diamond. The rows go 1, 3, 5, 3, 1.','Four by four':'On an even square no single line can look the same after a half turn, but a mirror is possible.','Steps':'Rows of 1, 3, 5 and 7.','Five by five, in a turn':'One of 80 on this grid. Each quarter of the line is the same walk, turned.','Five by five, in a mirror':'All the gaps down the middle have to cross. A mirror through dots always needs that spine.',
'One dot in every space':'Every closed space holds exactly one dot. Drawn this way, it is always a single line.','Diamond':'Twenty-five dots. The rows go 1, 3, 5, 7, 5, 3, 1.','The great cross':'Arms three dots wide.','A ring':'No single line on this ring can be its own mirror image: the mirror would meet the line at least four times, and only two are possible.','A heart':'Twenty-four dots.','Forty-nine dots':'This is the kolam from the cover, and from the film of the same name. Four arms, each the same walk turned a quarter.'}
def stagepage(p):
    on,path,n=p['on'],p['path'],len(p['path']); S=p['stages']
    # break only where the line passes through a crossing, near equal lengths
    def after(i): a=path[i%n]; d,q=a>>2,a&3; s=(q+1)%4 if p['cw'][d] else q; g=p['side'][d][s]; return g>=0 and on[g]=='1'
    ok=[i+1 for i in range(n-1) if after(i)]; cuts=[0]
    for k in range(1,S):
        b=min((i for i in ok if i>cuts[-1]),key=lambda i:abs(i-k*n/S),default=None)
        if b: cuts.append(b)
    cuts.append(n); S=len(cuts)-1
    T(M,H-80,p['title'],'b700',30,RED); para(M,H-102,NOTE[p['title']],w)
    top=H-128
    cols=3 if S in(3,6) else 2 if S==4 else 4; rows=math.ceil(S/cols); cwid=w/cols; big=S>=8
    st=min(cwid*.96,(170 if rows==1 else 158 if S==4 else 150 if rows==2 else 122)); stop=top; 
    for k in range(S):
        cx=M+cwid*(k%cols+.5); cy=stop-14-(st+18)*(k//cols)-st/2; f=Fig(p,cx,cy,st)
        if k: f.line(on,path[:cuts[k]],GREY,.075)
        f.line(on,path[cuts[k]:cuts[k+1]],RED,.10); f.dots(.08); f.start(on,path) if k==0 else None; f.arrow(on,path[cuts[k+1]-1]) if k<S-1 else None
        T(cx-st/2+2,cy+st/2+1,str(k+1),'m600',12,INK)
    y=stop-14-(st+18)*rows; room=y-52
    s2=min(room-14,w*.485); cy=52+room/2-6
    f=Fig(p,M+w*.25,cy,s2); f.line(on,path,RED,.09); f.dots(.08); f.start(on,path)
    f=Fig(p,M+w*.75,cy,s2); f.dots(.05,INK); T(M+w*.75,cy-s2/2-8,'Your turn','m600',12,C('#6b5a55'),'c'); T(M+w*.25,cy-s2/2-8,'Finished','m600',12,C('#6b5a55'),'c')
    foot(p['code'])
for p in Pg: stagepage(p)
# blank grids
def blank(title,items,note):
    T(M,H-80,title,'b700',30,RED); para(M,H-102,note,w)
    for (dots,cx,cy,size) in items: Fig({'dots':dots},cx,cy,size).dots(.055,INK)
    foot()
R=lambda m,n:[[i,j] for i in range(m) for j in range(n)]; D=lambda r:[[i+r,j+r] for i in range(-r,r+1) for j in range(-r,r+1) if abs(i)+abs(j)<=r]
hh=(H-124-48)
blank('Dots to fill',[(R(5,5),M+w*(.25+.5*i),H-124-hh*(k+.5)/3,min(w/2,hh/3)*.95) for k in range(3) for i in range(2)],'Six grids of five by five. Choose crossings as you go and see how many lines you get.')
blank('More dots to fill',[(D(3),M+w*(.25+.5*(i%2)),H-124-hh*(.17+.33*(i//2)),w*.43) for i in range(4)]+[(R(4,4),M+w*(.25+.5*i),H-124-hh*.84,w*.40) for i in range(2)],'Four diamonds, and two grids of four by four.')
blank('Forty-nine dots, your turn',[(R(7,7),W/2,H-124-hh/2,w+10)],'Take your time. The steps are on page 18.')
c.setFillColor(DEEP); c.rect(0,0,W,H,stroke=0,fill=1); f=Fig(Pg[0],W/2,H*.60,170); f.line(Pg[0]['on'],Pg[0]['path'],C('#ffffff'),.085); f.dots(.09,C('#ffc72e'))
for k,s in enumerate(('This book was made as a Christmas present','for the person who gave me a week to do as I liked.')): T(W/2,H*.40-22*k,s,'m400',15,C('#ffffff'),'c')
T(W/2,H*.40-66,'Thank you.','b700',24,C('#ffc72e'),'c'); c.showPage(); c.save(); print('pages',pno[0]+1)
