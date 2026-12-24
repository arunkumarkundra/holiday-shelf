from sym import *
from sympy import factorint
from mpmath import mp,mpf,cos,pi,log,nint
mp.dps=500
fac=lambda k:' '.join(f'{p}^{e}' for p,e in factorint(k).items()) if k else '0'
def prod(m,n,keep):
    r=mpf(1); seen={(0,0),(m,n)}
    for k in range(m+1):
        for l in range(n+1):
            if (k,l) in seen: continue
            seen|={(k,l),(m-k,n-l)}
            if keep(k,l): r*=1-cos(pi*k/m)*cos(pi*l/n)
    return r
def prodq(n):   # rotation-invariant modes: pairs {k,l}, k+l even, k<l once
    r=mpf(1); seen=set()
    for k in range(n+1):
        for l in range(n+1):
            if (k+l)%2: continue
            orb={(k,l),(l,k),(n-k,n-l),(n-l,n-k)}
            if orb&seen or (0,0) in orb: continue
            seen|=orb; r*=1-cos(pi*k/n)*cos(pi*l/n)
    return r
