"""Hostile check of PROOF.md steps 3-4 in exact rational arithmetic: build the product walk Q explicitly, remove the forced sites,
split sites into gaps, and compare every intermediate claim with the real gap graph."""
from fractions import Fraction as Fr
from best import *; from flint import fmpq_mat, fmpq, fmpq_poly
def pseudo(P):   # product of nonzero eigenvalues of I-P = sum of principal cofactors
    n=len(P); M=fmpq_mat([[fmpq(int(i==j))-P[i][j] for j in range(n)] for i in range(n)]); c=M.charpoly()
    assert c[0]==0 and c[1]!=0; return c[1]*(-1)**(n-1), M
def minor(M,v):
    n=M.nrows(); I=[i for i in range(n) if i!=v]; return fmpq_mat([[M[i,j] for j in I] for i in I]).det()
def Q(m,n):
    S=[(y,x) for y in range(m+1) for x in range(n+1)]; ix={s:i for i,s in enumerate(S)}; P=[[fmpq(0)]*len(S) for _ in S]; forced=set()
    for (y,x) in S:
        V=(y+x)%2==0; c,top=(y,m) if V else (x,n)
        t=[c+d for d in(-1,1) if 0<=c+d<=top]
        if len(t)==1: forced.add((y,x))
        for u in t: P[ix[y,x]][ix[(u,x) if V else (y,u)]]+=fmpq(1,len(t))
    return S,ix,P,forced
half=fmpq(1,2)
for m in range(2,7):
    for n in range(2,7):
        S,ix,P,F=Q(m,n); pq,M=pseudo(P)
        w=lambda s:(half if s[0] in(0,m) else fmpq(1))*(half if s[1] in(0,n) else fmpq(1))
        assert sum((w(s) for s in S),fmpq(0))==m*n                                    # weights add to mn
        for j in range(len(S)): assert sum((w(s)*P[ix[s]][j] for s in S),fmpq(0))==w(S[j])  # stationary
        cof=[minor(M,i) for i in range(len(S))]; cp=cof[0]/w(S[0])*half; assert all(cof[i]==2*cp*w(S[i]) for i in range(len(S)))
        # forced block has determinant 1
        Fi=[ix[s] for s in S if s in F]; U=[ix[s] for s in S if s not in F]
        assert fmpq_mat([[M[a,b] for b in Fi] for a in Fi]).det()==1
        # censored walk on unforced sites
        A=fmpq_mat([[P[a][b] for b in U] for a in U]); B=fmpq_mat([[P[a][b] for b in Fi] for a in U]); C=fmpq_mat([[P[a][b] for b in U] for a in Fi]); D=fmpq_mat([[M[a,b] for b in Fi] for a in Fi])
        R=A+B*D.inv()*C; R=[[R[i,j] for j in range(len(U))] for i in range(len(U))]
        assert sum((w(S[u]) for u in U),fmpq(0))*2==2*m*n-m-n                          # gaps per site
        # compare full nonzero spectrum with the true gap graph
        N,arcs=digraph(rect(m,n)); W=[[fmpq(0)]*N for _ in range(N)]
        for a,b in arcs: W[a][b]+=half
        cw=fmpq_mat(W).charpoly(); cr=fmpq_mat(R).charpoly(); lo=lambda c:[c[i] for i in range(c.degree()+1)]
        a,b=lo(cw),lo(cr)
        while a[0]==0:a=a[1:]
        while b[0]==0:b=b[1:]
        assert a==b,(m,n,a,b)
        assert fmpq(2)**(N-1)*cp==count(rect(m,n))
print('every step of the proof holds exactly for all 25 grids 2..6 x 2..6')
