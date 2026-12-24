"""Tide tables for the invented harbour in the story 'The Wrong Line'. Real constituent speeds and day-by-day astronomy (mean longitudes),
invented local constants. True evening high waters in December; the 'wrong line' is the night whose tide best suits the last train."""
import math,datetime as dt
C={'M2':(28.9841042,1.92,'2h2s'),'S2':(30.0,.66,''),'N2':(28.4397295,.38,''),'K1':(15.0410686,.11,''),'O1':(13.9430356,.09,'')}
g={'M2':214,'S2':262,'N2':190,'K1':150,'O1':22}
def astro(t):   # degrees: s moon, h sun, p perigee (Meeus/Schureman mean longitudes)
    T=(t-dt.datetime(2000,1,1,12)).total_seconds()/86400/36525
    return (218.3164477+481267.88123421*T,280.46646+36000.76983*T,83.3532465+4069.0137287*T)
def height(t):
    s,h,p=astro(t); a=15*(t.hour+t.minute/60+t.second/3600)   # hour angle of mean sun, civil time
    V={'M2':2*a+2*h-2*s,'S2':2*a,'N2':2*a+2*h-3*s+p,'K1':a+h+90,'O1':a+h-2*s-90}
    return sum(C[k][1]*math.cos(math.radians(V[k]-g[k])) for k in C)
def highs(day,lo=0,hi=24):
    o=[]; t=dt.datetime(day.year,day.month,day.day)+dt.timedelta(hours=lo); H=[height(t+dt.timedelta(minutes=i)) for i in range(-1,int((hi-lo)*60)+2)]
    for i in range(1,len(H)-1):
        if H[i]>=H[i-1] and H[i]>H[i+1]: o.append((t+dt.timedelta(minutes=i-1),H[i]))
    return o
if __name__=='__main__':
    print('December, evening high water nearest 19:50 between 5 and 23 Dec; printed = true + 20')
    for y in list(range(1947,1977)):
        best=None
        for d in range(5,24):
            for t,h in highs(dt.date(y,12,d),17,23):
                x=abs((t-dt.datetime(y,12,d,19,50)).total_seconds())/60
                if best is None or x<best[0]: best=(x,t,h)
        t=best[1]; print(y,t.strftime('%a %d Dec'),'true',t.strftime('%H:%M'),'printed',(t+dt.timedelta(minutes=20)).strftime('%H:%M'),'ferry',(t+dt.timedelta(minutes=60)).strftime('%H:%M'),f'{best[2]+2.6:.1f} m')
    for y in (1975,): 
        for d in range(8,20): print(dt.date(y,12,d).strftime('%a %d'),' '.join(f"{t:%H:%M} {h+2.6:.1f}m" for t,h in highs(dt.date(y,12,d))))
