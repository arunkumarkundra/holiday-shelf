from test_helpers import *
ok=bad=0
for n in range(3,22,2):
    f=mpf(2)**((n*n-1)//2)/(n*n)*prodq(n); q=quotient_det(Board(rect(n,n)),'quarter'); g=int(nint(f))==q and abs(f-q)<mpf(10)**-50; ok+=g; bad+=not g
print('quarter-turn formula, n=3..21: ok',ok,'bad',bad); ok=bad=0
for m in range(3,16,2):
    for n in range(m,16,2):
        f=mpf(2)**((2*m*n-m-n)//2)/(m*n)*prod(m,n,lambda k,l:(k+l)%2==0); q=quotient_det(Board(rect(m,n)),'half'); g=int(nint(f))==q and abs(f-q)<mpf(10)**-50; ok+=g; bad+=not g
print('half-turn formula, odd sides 3..15: ok',ok,'bad',bad)
print('diamonds:'); 
for r in range(1,9): c=count(diamond(r)); print(r+1,fac(c)[:120])
# trees (Siromoney family: one dot in every enclosed space) versus all single lines
def trees(dots):
    d=sorted(dots); ix={p:i for i,p in enumerate(d)}; M=[[0]*len(d) for _ in d]
    for p in d:
        for q in((p[0]+1,p[1]),(p[0],p[1]+1)):
            if q in ix: a,b=ix[p],ix[q]; M[a][a]+=1;M[b][b]+=1;M[a][b]-=1;M[b][a]-=1
    return int(fmpz_mat([r[:-1] for r in M[:-1]]).det())
print('tree kolams / all single-line kolams:'); 
for n in range(2,9): t=trees(rect(n,n)); N=count(rect(n,n)); print(n,t,f'{t/N:.4f}')
