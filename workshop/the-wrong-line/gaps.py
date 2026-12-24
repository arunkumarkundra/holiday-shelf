from tides import *
def eve(y): return [t for d in range(1,32) for t,h in highs(dt.date(y,12,d),16.5,24)]
for y in(1946,1954,1955,1958,1959,1961,1964):
    e=eve(y); near=[(a,b) for a,b in zip(e,e[1:]) if a.time()<dt.time(19,31) and b.time()>dt.time(19,50) and (b-a).days<2]
    print(y,' ; '.join(f'{a:%d} {a:%H:%M} | {b:%d} {b:%H:%M}' for a,b in near))
for y in(1975,1976): 
    h=[t for t in eve(y) if dt.time(19,51)<=t.time()<=dt.time(22,30)]; print(y,'nights the boat waits for the 8.25 honestly (true HW 7.51-10.30):',len(h),[f'{t:%d} {t:%H:%M}' for t in h])
sel={1957:7,1960:18,1962:11,1963:15,1965:22,1966:27,1967:16,1968:4,1969:9,1970:28,1971:2,1972:5,1973:24,1974:13,1975:18,1976:6}
for y,d in sel.items():
    t=[t for t in eve(y) if t.day==d][0]; print(y,d,t.strftime('%a %H:%M'),end=' | ')
print(); print('Sat 25 Oct 1975 is a',dt.date(1975,10,25).strftime('%A'))
