import ephem,subprocess,json,math,random
random.seed(1); P=[]
for _ in range(300):
    ms=random.randint(1577836800,2208988800)*1000; P.append([ms,random.uniform(-55,60),random.uniform(-180,180)])
js="const{Astro:A}=require('./page/astro.js');const P="+json.dumps(P)+";console.log(JSON.stringify(P.map(([t,a,b])=>Object.fromEntries(['Sun','Moon','Mercury','Venus','Mars','Jupiter','Saturn'].map(n=>{const o=A.body(n,t),h=A.altaz(o,t,a,b,o.km);return[n,[h.alt,h.az,o.km||0,o.lit||0]]})))))"
R=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True).stdout); W={}
for (ms,la,lo),r in zip(P,R):
    o=ephem.Observer(); o.lat,o.lon=str(la),str(lo); o.pressure=0; o.date=ephem.Date(ms/86400000+25567.5)
    for n,v in r.items():
        b=getattr(ephem,n)(o); d=math.degrees(ephem.separation((b.az,b.alt),(math.radians(v[1]),math.radians(v[0])))); W.setdefault(n,[]).append(d)
        if n=='Moon': W.setdefault('Moon km (geocentric)',[]).append(abs(ephem.Moon(o.date).earth_distance*149597870.7-v[2])); W.setdefault('Moon lit %',[]).append(abs(b.phase-100*v[3]))
for k,v in W.items(): print(k.ljust(22),'worst %.3f  median %.3f'%(max(v),sorted(v)[150]))
