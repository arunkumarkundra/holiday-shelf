import re,time; from best import *
known={(int(a),int(b)):int(k) for a,b,k in re.findall(r'(\d+)x(\d+) single=(\d+)',open('counts.txt').read())}
bad=[k for k in known if count(rect(*k))!=known[k]]
print('rectangles checked',len(known),'mismatches',bad)
print('diamonds (Ishimoto: 1, 240, 11661312):',[count(diamond(r)) for r in (1,2,3,4)])
for n in (9,10,20):
    t=time.time(); c=count(rect(n,n)); print(n,c if n<11 else f'{len(str(c))} digits', fmpz(c).factor() if n<11 else '',round(time.time()-t,2),'s')
