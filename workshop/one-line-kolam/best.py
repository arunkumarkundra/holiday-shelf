"""Exact count of single-line kolams on ANY set of grid dots, by the BEST theorem.
Circle even dots clockwise and odd dots anticlockwise. At each gap between two neighbours, two strands arrive and two leave,
and both legal choices (cross / turn back) are exactly the two ways of matching arrivals to departures.
So kolams = all pairings, single-line kolams = Eulerian circuits = arborescences = det of the reduced Laplacian."""
from flint import fmpz_mat, fmpz
def digraph(dots):
    dots=set(dots); idx={}
    def e(d,s):
        a=(d[0]+[-1,0,1,0][s],d[1]+[0,1,0,-1][s])
        return idx.setdefault(tuple(sorted((d,a))),len(idx)) if a in dots else None
    arcs=[]
    for d in sorted(dots):
        L=[x for s in range(4) if (x:=e(d,s)) is not None]   # gaps in clockwise order
        if (d[0]+d[1])%2: L=L[::-1]
        for k in range(len(L)): arcs.append((L[k],L[(k+1)%len(L)]))
    return len(idx),arcs
def lap(dots):
    N,arcs=digraph(dots); M=[[0]*N for _ in range(N)]
    for a,b in arcs: M[a][a]+=1; M[a][b]-=1
    return M
def count(dots):
    M=lap(dots)
    return 1 if len(M)<2 else int(fmpz_mat([r[:-1] for r in M[:-1]]).det())
def rect(m,n): return [(i,j) for i in range(m) for j in range(n)]
def diamond(r): return [(i,j) for i in range(-r,r+1) for j in range(-r,r+1) if abs(i)+abs(j)<=r]
