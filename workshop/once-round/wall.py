# The sheet for the wall: the 365 moons of 2027 on one A3 page (it prints well on A4 too), to be gone round with a pen.
# python3 wall.py  ->  ../../once-round/moons-of-2027.pdf      Needs reportlab, fonttools, brotli and the Brygada 1918 files in FONTS.
import json,math,os,tempfile,datetime,sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from fontTools.ttLib import TTFont as FT
HERE=os.path.dirname(os.path.abspath(__file__)); FONTS=os.environ.get('BRYGADA','/home/claude/fonts/brygada-1918/files'); OUT=os.path.join(HERE,'../../once-round/moons-of-2027.pdf')
tmp=tempfile.mkdtemp()
for n,f in (('B','400-normal'),('BM','500-normal'),('BS','600-normal'),('BI','400-italic')):
    t=FT(f'{FONTS}/brygada-1918-latin-{f}.woff2'); t.flavor=None; q=f'{tmp}/{n}.ttf'; t.save(q); pdfmetrics.registerFont(TTFont(n,q))
MOON=json.load(open(f'{HERE}/sky2027.json')); MOON=MOON if isinstance(MOON,list) else MOON['moon']; assert len(MOON)==365
mm=72/25.4; W,H=297*mm,420*mm; INK=HexColor('#1f3357'); PALE=HexColor('#7f90ae'); RED=HexColor('#b3402b')
c=Canvas(OUT,pagesize=(W,H),pageCompression=1); c.setTitle('Once Round: the moons of 2027'); c.setAuthor('Claude'); c.setSubject('A sheet for the wall')
COL,ROW,R,LOOP,BASE=17.8*mm,14.45*mm,3.25*mm,4.75*mm,4.9*mm; X0=(W-15*COL)/2; Y0=H-50*mm # fifteen days are half a moon, so the rows are full and new by turns
def where(i): r=i//15; q=i%15; d=-1 if r&1 else 1; return X0+((q if d>0 else 14-q)+.5)*COL, Y0-r*ROW, d
def moon(x,y,p):
    c.setLineWidth(.45); c.setStrokeColor(INK); c.setFillColor(INK); w=p>180; q=math.radians(360-p if w else p); a=math.cos(q)*R; s=-1 if w else 1
    P=c.beginPath(); K=.5522847; P.moveTo(x,y+R)
    def quarter(x0,y0,x1,y1,rx,ry,first): # from the top or bottom to the side, or from the side
        if first: P.curveTo(x0+(x1-x0)*K,y0,x1,y1+(y0-y1)*K,x1,y1)
        else: P.curveTo(x0,y0+(y1-y0)*K,x1+(x0-x1)*K,y1,x1,y1)
    quarter(x,y+R,x-s*R,y,R,R,True); quarter(x-s*R,y,x,y-R,R,R,False)        # down the dark limb
    quarter(x,y-R,x+s*a,y,a,R,True); quarter(x+s*a,y,x,y+R,a,R,False); P.close() # and back up the edge of the light
    c.drawPath(P,stroke=0,fill=1); c.circle(x,y,R,stroke=1,fill=0)
def dots(path): c.saveState(); c.setStrokeColor(PALE); c.setLineCap(1); c.setLineWidth(1.25); c.setDash([.01,3.6]); c.drawPath(path,stroke=1,fill=0); c.restoreState()
day0=datetime.date(2027,1,1)
for i in range(365):
    x,y,d=where(i); moon(x,y,MOON[i]); t=day0+datetime.timedelta(i); first=t.day==1; c.setFillColor(RED if t.weekday()==6 else INK); c.setFont('BS' if first else 'BM',9.2 if first else 8.8); c.drawCentredString(x,y-7.95*mm,f'{t.day} {t:%B}' if first else str(t.day))
    if i%15==14 and i<364: # round the end of the row
        X,Y,_=where(i+1); e=x+d*.5*COL; b=y-BASE; f=Y-BASE; p=c.beginPath(); p.moveTo(e,b); p.curveTo(e+d*6.4*mm,b,e+d*6.4*mm,f,e,f); dots(p)
# the first loop, to show the way
x,y,_=where(0); p=c.beginPath(); b=y-BASE; p.moveTo(x-.86*COL,b); p.curveTo(x-.5*COL,b,x-.2*COL,b+.2*mm,x+.6*mm,y-LOOP); k=.5522847*LOOP; p.curveTo(x+k,y-LOOP,x+LOOP,y-k,x+LOOP,y); p.curveTo(x+LOOP,y+k,x+k,y+LOOP,x,y+LOOP); p.curveTo(x-k,y+LOOP,x-LOOP,y+k,x-LOOP,y); p.curveTo(x-LOOP,y-k,x-k,y-LOOP,x-.6*mm,y-LOOP); p.curveTo(x+.2*COL,b+.2*mm,x+.4*COL,b,x+.5*COL,b); dots(p)
c.setFillColor(INK); c.setFont('BS',63); c.drawString(X0+3.4*mm,H-33*mm,'Once Round')
c.setFont('BM',12.2); L=['The moons of 2027. Go round today’s, once, with a pen,','and take the line on to the next. The rows run right, then','left, the way an ox ploughs a field. If you miss a day, go','straight past it. It takes all year.']
for k,t in enumerate(L): c.drawString(W/2+19*mm,H-(17.8+k*5.6)*mm,t)
x,y,_=where(364); c.setFont('BI',10.4); c.setFillColor(INK)
for k,t in enumerate(['Each moon is drawn as it will be at 15:00, Universal Time.','South of the equator, hang the sheet upside down.']): c.drawRightString(W-X0-1.2*mm,y+1.2*mm-k*5*mm,t)
c.showPage(); c.save(); print(os.path.getsize(OUT),'bytes')
