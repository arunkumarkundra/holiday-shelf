from tides import *
# last train in 20:25, on the quay by 20:31. The boat leaves 40 min after the PRINTED evening high water.
# A wrong line is needed only when true+40 < 20:31 <= true+60, i.e. true time 19:31..19:50
for y in range(1946,1977):
    c=[(t,h) for d in range(1,32) for t,h in highs(dt.date(y,12,d),17,23) if dt.time(19,31)<=t.time()<=dt.time(19,50)]
    print(y,' | '.join(f'{t:%a %d} {t:%H:%M} -> {t+dt.timedelta(minutes=20):%H:%M} boat {t+dt.timedelta(minutes=60):%H:%M}' for t,h in c) or 'none')
for y,d in((1976,5),(1976,6),(1976,7),(1976,20),(1976,21)): print(y,d,[f'{t:%H:%M} {h+2.6:.1f}' for t,h in highs(dt.date(y,12,d))])
