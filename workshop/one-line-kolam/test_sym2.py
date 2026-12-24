from sym import *; from sympy import factorint; from mpmath import mp,mpf,cos,pi,log,nint; import time,json
mp.dps=400
fac=lambda k:' '.join(f'{p}^{e}' for p,e in factorint(k).items()) if k else '0'
def prod(m,n,keep):
    r=mpf(1); seen={(0,0),(m,n)}
    for k in range(m+1):
        for l in range(n+1):
            if (k,l) in seen: continue
            seen|={(k,l),(m-k,n-l)}
            if keep(k,l): r*=1-cos(pi*k/m)*cos(pi*l/n)
    return r
print('HALF TURN, both odd: log2(N_half * mn / prod over k+l even)')
for m,n in[(3,3),(3,5),(5,5),(3,7),(5,7),(7,7),(7,9),(9,11)]:
    q=quotient_det(Board(rect(m,n)),'half'); E=2*m*n-m-n; print((m,n),q if q<1e9 else '',fac(q),mp.nstr(log(q*m*n/prod(m,n,lambda k,l:(k+l)%2==0),2),10),'E/2=',E//2)
print('QUARTER TURN, odd')
def prodq(n):   # rotation-invariant modes: pairs {k,l}, k+l even, k<l once
    r=mpf(1); seen=set()
    for k in range(n+1):
        for l in range(n+1):
            if (k+l)%2: continue
            orb={(k,l),(l,k),(n-k,n-l),(n-l,n-k)}
            if orb&seen or (0,0) in orb: continue
            seen|=orb; r*=1-cos(pi*k/n)*cos(pi*l/n)
    return r
for n in(3,5,7,9,11,13):
    q=quotient_det(Board(rect(n,n)),'quarter'); E=2*n*n-2*n; print(n,q if q<1e12 else '',fac(q)[:90],mp.nstr(log(q*n*n/prodq(n),2),10),'E/4=',E//4)
print('HALF TURN, one side even (centre gap must cross)')
for m,n in[(2,3),(2,5),(2,7),(3,4),(4,5),(3,6),(5,6),(4,7),(3,8)]:
    a=dp(*folded(Board(rect(m,n)),'half')); assert a%2==0; N=count(rect(m,n)); print((m,n),a//2,fac(a//2),'| N =',fac(N))
print('MIRROR through a column of dots (n odd)'); mir={}
for m,n in[(2,3),(3,3),(4,3),(5,3),(3,5),(4,5),(5,5),(6,5),(3,7),(5,7),(7,7)]:
    t=time.time(); a=dp(*folded(Board(rect(m,n)),'mirror')); mir[m,n]=a; print((m,n),a,fac(a),round(time.time()-t,1),'s',flush=True)
json.dump({f'{a}x{b}':c for (a,b),c in mir.items()},open('mirror_odd.json','w'))
print('UP TO TURNING AND FLIPPING, n x n')
for n in range(2,9):
    N=count(rect(n,n)); B=Board(rect(n,n))
    if n%2: h,q,mi=quotient_det(B,'half'),quotient_det(B,'quarter'),mir[n,n]
    else: h=q=0; mi=(1 if n==2 else count(rect(n,n//2)))*2**(n-1)
    t=N+2*q+h+2*mi; assert t%8==0; print(n,t//8,f'(quarter {q}, half {h}, mirror {mi})')
# direct check of the 3x3 answer
B=Board(rect(3,3)); M=B.maps(); gs=[lambda d:d]; r=M['quarter'][0]; f=M['mirror'][0]
G=[]; 
for k in range(4):
    for z in(0,1):
        def g(d,k=k,z=z):
            for _ in range(k): d=r(d)
            return f(d) if z else d
        G.append(g)
S=set()
for x in range(4096):
    on=[x>>i&1 for i in range(12)]
    if loops(B,on)==1:
        s={frozenset(map(g,B.gaps[i])) for g in[G[0]] for i in range(12) if on[i]}; S.add(min(tuple(sorted(tuple(sorted(map(g,e))) for e in s)) for g in G))
print('3x3 classes by listing:',len(S))
