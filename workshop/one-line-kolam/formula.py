from best import *; from mpmath import mp,mpf,cos,pi,sqrt,log,nint
mp.dps=700
def S(m,n):
    r=mpf(1); a=[cos(pi*k/m) for k in range(m+1)]; b=[cos(pi*l/n) for l in range(n+1)]
    for k in range(m+1):
        for l in range(n+1):
            if (k,l) not in((0,0),(m,n)): r*=1-a[k]*b[l]
    return sqrt(r)
if __name__=='__main__':
    print('step 1: fit the constant on small grids: log2( count*m*n / sqrt(product) )')
    fit={}
    for m in range(2,6):
        for n in range(m,6):
            c=log(mpf(count(rect(m,n)))*m*n/S(m,n),2); fit[m,n]=c; print((m,n),mp.nstr(c,12), 'E =',2*m*n-m-n)
