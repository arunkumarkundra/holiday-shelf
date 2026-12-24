from tides import *; import json,ephem
chosen={1939:26,1940:14,1957:7,1960:18,1962:11,1963:15,1965:22,1966:27,1967:16,1968:4,1969:9,1970:28,1971:2,1972:5,1973:24,1974:13,1975:18,1976:6,1978:14}
T0=dt.datetime(1938,12,1); M2=28.9841042/360*24   # cycles per day
F=110.0; DPS=F/M2                                  # days of sea per second of music
ev=[]
for y in range(1939,1979):
    c=[t for d in range(1,32) for t,h in highs(dt.date(y,12,d),17,23) if dt.time(19,31)<=t.time()<=dt.time(19,50)]
    if not c: ev.append(dict(y=y,none=True,s=(dt.datetime(y,12,16)-T0).total_seconds()/86400/DPS)); continue
    t=next((x for x in c if x.day==chosen.get(y)),c[0]); m=ephem.Moon(t+dt.timedelta(minutes=20))
    who='WT' if y<=1968 else 'T' if y<=1974 else 'TB' if y==1975 else 'T'
    ev.append(dict(y=y,d=t.day,wd=t.strftime('%a'),true=f'{t.hour-12}.{t.minute:02d}',book=(lambda b:f'{b.hour-12}.{b.minute:02d}')(t+dt.timedelta(minutes=20)),min=t.minute,full=m.phase>50,who=who,s=(t-T0).total_seconds()/86400/DPS))
json.dump(dict(F=F,DPS=DPS,ev=ev),open('events.json','w'))
if __name__=='__main__':
    print('days per second %.2f, a year %.2f s, speed-up x%.0f'%(DPS,365.2425/DPS,DPS*86400)); print('length to end of 1978 %.1f s'%((dt.datetime(1978,12,31)-T0).days/DPS))
    print({k:round(C[k][0]/360*24*DPS,2) for k in C}); print('beat M2-S2 %.2f Hz'%((30-28.9841042)/360*24*DPS))
    for e in ev: print(e['y'],'none' if e.get('none') else f"{e['wd']} {e['d']} {e['true']} -> {e['book']} {'full' if e['full'] else 'dark'} {e['who']}",round(e['s'],1),end=' ; ')
    print('\nlines',sum(1 for e in ev if not e.get('none')),'none',[e['y'] for e in ev if e.get('none')])
