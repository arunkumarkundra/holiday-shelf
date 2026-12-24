import random,time; from formula import *
def F(m,n): return nint(mpf(2)**(2*m*n-m-n-1)*S(m,n)/(m*n))
fit={(m,n) for m in range(2,6) for n in range(m,6)}; ok=bad=0
for m in range(2,16):
    for n in range(m,16):
        if (m,n) in fit: continue
        x=mpf(2)**(2*m*n-m-n-1)*S(m,n)/(m*n); c=count(rect(m,n))
        if int(nint(x))==c and abs(x-c)<mpf(10)**-100: ok+=1
        else: bad+=1; print('BAD',m,n)
print('unseen grids up to 15x15: ok',ok,'bad',bad)
for m,n in((25,25),(17,30)):
    c=count(rect(m,n)); print(m,n,'digits',len(str(c)),'match',int(F(m,n))==c)
# determinant vs listing every kolam, on random irregular dot shapes
def brute(dots):
    d=sorted(dots); ix={p:i for i,p in enumerate(d)}; E=[(ix[p],ix[q]) for p in d for q in((p[0],p[1]+1),(p[0]+1,p[1])) if q in ix]; k=0
    for x in range(1<<len(E)):
        L=[0]*len(d)
        for t,(a,b) in enumerate(E):
            if x>>t&1: w=1<<a|1<<b; L[a]^=w; L[b]^=w
        r=0
        while L:
            v=L.pop()
            if v: r+=1; l=v&-v; L=[u^v if u&l else u for u in L]
        k+= r==len(d)-1
    return k,len(E)
random.seed(5); good=0
for _ in range(25):
    s={(0,0)}; N=random.randint(4,11)
    while len(s)<N:
        p=random.choice(sorted(s)); q=random.choice([(1,0),(0,1),(-1,0),(0,-1)]); s.add((p[0]+q[0],p[1]+q[1]))
    k,e=brute(s); assert k==count(s),(s,k,count(s)); good+=1
print('irregular shapes: ok',good)
from mpmath import catalan,exp
print('growth per dot 2e^(2G/pi) =',mp.nstr(2*exp(2*catalan/pi),12),' share per dot',mp.nstr(exp(2*catalan/pi)/2,12))
for n in(3,5,8,10,20): print(n,'single-line share: 1 in',mp.nstr(mpf(2)**(2*n*n-2*n)/count(rect(n,n)),8))
