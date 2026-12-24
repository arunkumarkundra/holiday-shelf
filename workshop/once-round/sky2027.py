# What the sky does in 2027. Uses astronomy-engine. Prints the events and writes sky2027.json (moon age for each day).
import astronomy as A, json, math, datetime as dt
T=lambda y,m,d,h=0:A.Time.Make(y,m,d,h,0,0)
def ist(t): return t.Utc()+dt.timedelta(hours=5,minutes=30)
f=lambda t:t.Utc().strftime('%d %b %H:%M UT')
start=T(2027,1,1); end=T(2028,1,1); ev=[]
add=lambda t,s:ev.append((t.ut,f(t),s))
# moon quarters
q=A.SearchMoonQuarter(start)
while q.time.ut<end.ut: add(q.time,['New moon','First quarter','Full moon','Last quarter'][q.quarter]); q=A.NextMoonQuarter(q)
s=A.Seasons(2027); add(s.mar_equinox,'EQUINOX March'); add(s.jun_solstice,'SOLSTICE June'); add(s.sep_equinox,'EQUINOX September'); add(s.dec_solstice,'SOLSTICE December')
a=A.SearchPlanetApsis(A.Body.Earth,start)
while a.time.ut<end.ut: add(a.time,f"Earth {'nearest to' if a.kind==A.ApsisKind.Pericenter else 'furthest from'} the sun, {a.dist_km/1e6:.2f} million km"); a=A.NextPlanetApsis(A.Body.Earth,a)
a=A.SearchLunarApsis(start); P=[]
while a.time.ut<end.ut: P.append((a.dist_km,a.time,a.kind)); a=A.NextLunarApsis(a)
n=min(P,key=lambda p:p[0]); x=max(P,key=lambda p:p[0]); add(n[1],f'Moon nearest of the year, {n[0]:.0f} km'); add(x[1],f'Moon furthest of the year, {x[0]:.0f} km')
e=A.SearchGlobalSolarEclipse(start)
while e.peak.ut<end.ut: add(e.peak,f'SOLAR ECLIPSE {e.kind.name} greatest at lat {e.latitude}, lon {e.longitude}'); e=A.NextGlobalSolarEclipse(e.peak)
e=A.SearchLunarEclipse(start)
while e.peak.ut<end.ut: add(e.peak,f'LUNAR ECLIPSE {e.kind.name} obscuration {e.obscuration:.2f} semi-duration penumbral {e.sd_penum:.0f} min'); e=A.NextLunarEclipse(e.peak)
for city,la,lo in [('Mumbai',19.08,72.88),('Bengaluru',12.97,77.59),('Kochi',9.97,76.28),('Delhi',28.61,77.21),('Kolkata',22.57,88.36),('Luxor',25.69,32.64),('London',51.5,-.13)]:
    l=A.SearchLocalSolarEclipse(T(2027,7,20),A.Observer(la,lo,0))
    if l.peak.time.ut<T(2027,8,10).ut: print(city,l.kind.name,f'obscuration {l.obscuration:.2f}',f(l.partial_begin.time),'alt %.0f'%l.partial_begin.altitude,'peak',f(l.peak.time),'alt %.0f'%l.peak.altitude,'end',f(l.partial_end.time),'alt %.0f'%l.partial_end.altitude)
for b in ['Mars','Jupiter','Saturn','Uranus','Neptune']:
    t=A.SearchRelativeLongitude(A.Body[b],0,start)
    if t.ut<end.ut: add(t,f'{b} opposite the sun (up all night)')
    t=A.SearchRelativeLongitude(A.Body[b],180,start)
    if t.ut<end.ut: add(t,f'{b} behind the sun')
for b in ['Mercury','Venus']:
    m=A.SearchMaxElongation(A.Body[b],start)
    while m.time.ut<end.ut: add(m.time,f'{b} furthest from the sun, {m.elongation:.0f} deg, {m.visibility.name}'); m=A.SearchMaxElongation(A.Body[b],m.time.AddDays(8))
    for ang,nm in((0,'between us and the sun'),(180,'behind the sun')):
        t=A.SearchRelativeLongitude(A.Body[b],ang,start)
        while t.ut<end.ut: add(t,f'{b} {nm}'); t=A.SearchRelativeLongitude(A.Body[b],ang,t.AddDays(8))
pv=A.SearchPeakMagnitude(A.Body.Venus,start)
if pv.time.ut<end.ut: add(pv.time,f'Venus brightest, magnitude {pv.mag:.1f}')
# close pairs of planets, and the moon beside bright things
B=['Mercury','Venus','Mars','Jupiter','Saturn']
def vec(b,t): v=A.GeoVector(b,t,True); r=math.sqrt(v.x**2+v.y**2+v.z**2); return(v.x/r,v.y/r,v.z/r)
def sep(p,q): return math.degrees(math.acos(max(-1,min(1,sum(i*j for i,j in zip(p,q))))))
STAR={'Aldebaran':(4.5987,16.509),'Regulus':(10.1395,11.967),'Spica':(13.4199,-11.161),'Antares':(16.4901,-26.432),'Pollux':(7.7553,28.026),'the Pleiades':(3.79,24.105)}
sv={k:(math.cos(math.radians(d))*math.cos(math.radians(r*15)),math.cos(math.radians(d))*math.sin(math.radians(r*15)),math.sin(math.radians(d))) for k,(r,d) in STAR.items()}
step=1/24; days=365; tr={}
N=int(days/step)+1; hist={}
sunv=[];
for k in range(N):
    t=start.AddDays(k*step) if False else A.Time(start.ut+k*step); V={b:vec(A.Body[b],t) for b in B}; M=vec(A.Body.Moon,t); S=vec(A.Body.Sun,t)
    for i,p in enumerate(B):
        for r in B[i+1:]: hist.setdefault((p,r),[]).append((sep(V[p],V[r]),t.ut,sep(V[p],S)))
    for p in B: hist.setdefault(('Moon',p),[]).append((sep(M,V[p]),t.ut,sep(V[p],S)))
    for p in sv:
        hist.setdefault(('Moon',p),[]).append((sep(M,sv[p]),t.ut,sep(sv[p],S)))
        for r in ['Venus','Mars','Jupiter','Saturn']: hist.setdefault((r,p),[]).append((sep(V[r],sv[p]),t.ut,sep(sv[p],S)))
for (p,r),h in hist.items():
    for i in range(1,len(h)-1):
        if h[i][0]<h[i-1][0] and h[i][0]<=h[i+1][0] and h[i][2]>14:
            lim=6 if p=='Moon' else 4
            if h[i][0]<lim: add(A.Time(h[i][1]),f'{p} and {r}, {h[i][0]:.1f} deg apart, {h[i][2]:.0f} deg from the sun')
ev.sort(); open('/tmp/sky2027.txt','w').write('\n'.join(f'{b}  {c}' for a,b,c in ev))
# the moon each evening: elongation in degrees at 15:00 UT (evening in Asia, afternoon in Europe, morning in America)
moon=[round(A.MoonPhase(A.Time(start.ut+d+15/24))) for d in range(365)]; json.dump(moon,open('sky2027.json','w')); print(len(ev),'events;',moon[:10])
