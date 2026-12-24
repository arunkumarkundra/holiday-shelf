import random, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from sympy import factorint
import re
rows=sorted({(int(a),int(b),int(k)) for a,b,k in re.findall(r'(\d+)x(\d+) single=(\d+)',open('counts.txt').read())},key=lambda t:(t[0]!=t[1],t))
for a,b,k in rows: print(f'{a}x{b}',k,' '.join(f'{p}^{e}' for p,e in factorint(k).items()))
n=7; edges=[((i,j),(i,j+1)) for i in range(n) for j in range(n-1)]+[((i,j),(i+1,j)) for i in range(n-1) for j in range(n)]
rot=lambda p:(p[1],n-1-p[0]); key=lambda a,b:tuple(sorted((a,b)))
orb,seen=[],set()
for a,b in edges:
    if key(a,b) in seen: continue
    o=[];x,y=a,b
    while key(x,y) not in o: o.append(key(x,y)); x,y=rot(x),rot(y)
    seen|=set(o); orb.append(o)
def loops(E):
    L=[0]*(n*n)
    for a,b in E:
        a=a[0]*n+a[1]; b=b[0]*n+b[1]; m=1<<a|1<<b; L[a]^=m; L[b]^=m
    r=0
    while L:
        v=L.pop()
        if v:
            r+=1; l=v&-v; L=[w^v if w&l else w for w in L]
    return n*n-r
random.seed(2026); best=None; hits=0; T=60000
for _ in range(T):
    E=[e for o in orb if random.random()<.72 for e in o]
    if loops(E)==1:
        hits+=1
        if best is None or len(E)>len(best): best=E
print('orbits',len(orb),'hits',hits,'of',T,'crossings',len(best))
E=set(best); D=[(-1,0),(0,1),(1,0),(0,-1)]  # N E S W as (row, col)
fig=plt.figure(figsize=(8,8),facecolor='#7a2e1d'); ax=fig.add_axes([0,0,1,1]); ax.axis('off'); ax.set_aspect('equal'); ax.set_xlim(-1,n); ax.set_ylim(n,-1)
t=np.linspace(0,1,24)[:,None]
def end(d,s,on,sg):  # point on side s of dot d, with tangent when moving clockwise
    v=np.array([D[s][1],D[s][0]],float); w=np.array([-v[1],v[0]]); c=np.array([d[1],d[0]],float)
    return (c+v*.5,(w+sg*v)/2**.5) if on else (c+v*.36,w)
for i in range(n):
    for j in range(n):
        d=(i,j); on=[key(d,(i+a,j+b)) in E for a,b in D]
        for s in range(4):
            p,u=end(d,s,on[s],-1); q,w=end(d,(s+1)%4,on[(s+1)%4],1); h=.3*np.linalg.norm(q-p)/.5*.72
            c=(1-t)**3*p+3*(1-t)**2*t*(p+h*u*.9)+3*(1-t)*t*t*(q-h*w*.9)+t**3*q
            ax.plot(c[:,0],c[:,1],color='#fbf6ec',lw=4,solid_capstyle='round')
        ax.plot(j,i,'o',color='#f0c36a',ms=8)
fig.savefig('kolam_7x7_single_line.png',dpi=130)
