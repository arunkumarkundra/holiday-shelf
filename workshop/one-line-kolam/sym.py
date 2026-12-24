"""Symmetric single-line kolams three ways: (L) listing on the full board, (D) dynamic programming on the folded board, (F) determinant / closed predictions."""
import itertools; from best import *
from fractions import Fraction
SD=[(-1,0),(0,1),(1,0),(0,-1)]
class Board:
    def __init__(s,dots):
        s.dots=sorted(dots); S=set(s.dots); s.gap={}; s.gaps=[]
        for d in s.dots:
            for v in((0,1),(1,0)):
                b=(d[0]+v[0],d[1]+v[1])
                if b in S: s.gap[frozenset((d,b))]=len(s.gaps); s.gaps.append((d,b))
        s.arcs=[]   # clockwise pieces: (gap,dot,1)->(next gap,dot,0)
        for d in s.dots:
            L=[s.gap[k] for v in SD if (k:=frozenset((d,(d[0]+v[0],d[1]+v[1])))) in s.gap]
            for i in range(len(L)): s.arcs.append(((L[i],d,1),(L[(i+1)%len(L)],d,0)))
        s.H=max(d[0] for d in s.dots); s.W=max(d[1] for d in s.dots)
    def maps(s):
        H,W=s.H,s.W
        return {'half':(lambda d:(H-d[0],W-d[1]),0),'quarter':(lambda d:(d[1],H-d[0]),0),'mirror':(lambda d:(d[0],W-d[1]),1),'updown':(lambda d:(H-d[0],d[1]),1),'diag':(lambda d:(d[1],d[0]),1)}
    def act(s,g):   # action on ends
        f,refl=g; return lambda e:(s.gap[frozenset(map(f,s.gaps[e[0]]))],f(e[1]),e[2]^refl)
def loops(B,on):
    J={}
    for i,(a,b) in enumerate(B.gaps):
        P=[((i,a,0),(i,b,0)),((i,a,1),(i,b,1))] if on[i] else [((i,a,0),(i,a,1)),((i,b,0),(i,b,1))]
        for x,y in P: J[x]=y; J[y]=x
    A={}
    for x,y in B.arcs: A[x]=y; A[y]=x
    seen=set(); n=0
    for p in A:
        if p in seen: continue
        n+=1; q=p
        while True:
            seen.add(q); q=A[q]; seen.add(q); q=J[q]
            if q==p: break
    return n
def orbits(B,names):
    M=B.maps(); p=list(range(len(B.gaps)))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for nm in names:
        g=M[nm][0]
        for e,(a,b) in enumerate(B.gaps): p[f(e)]=f(B.gap[frozenset((g(a),g(b)))])
    o={}
    for e in range(len(p)): o.setdefault(f(e),[]).append(e)
    return list(o.values())
def listing(B,names):
    O=orbits(B,names); c=0
    for x in range(1<<len(O)):
        on=[0]*len(B.gaps)
        for i,o in enumerate(O):
            if x>>i&1:
                for e in o: on[e]=1
        c+=loops(B,on)==1
    return c
def folded(B,name):
    """Fold by one symmetry; count choices that give ONE closed strand (or one strand joining the two fixed points)."""
    g=B.act(B.maps()[name]); rep={}
    ends=[(i,d,h) for i,ab in enumerate(B.gaps) for d in ab for h in(0,1)]
    for e in ends:
        if e not in rep:
            x=e
            while x not in rep: rep[x]=e; x=g(x)
    link={}; T=[]; done=set()
    def term(e): t=('T',len(T)); T.append(t); link[e]=t; link[t]=e
    for x,y in B.arcs:
        X,Y=rep[x],rep[y]
        if X in link: continue
        if X==Y: term(X)                       # piece of line mapped onto itself: passes through a fixed point
        else: link[X]=Y; link[Y]=X
    nodes=[]; seen=set()
    for i,(a,b) in enumerate(B.gaps):
        E=[rep[(i,d,h)] for d in(a,b) for h in(0,1)]; k=frozenset(E)
        if k in seen: continue
        seen.add(k); a0,a1,b0,b1=E; opts=[]
        for P in([(a0,a1),(b0,b1)],[(a0,b0),(a1,b1)]):
            Q=[]
            for x,y in P:
                if x==y: Q.append((x,None))
                elif (x,y) not in Q and (y,x) not in Q: Q.append((x,y))
            opts.append(Q)
        nodes.append((i,opts))
    return link,T,nodes
def dp(link,T,nodes,forbid_fixed=False):
    cur={tuple(sorted(link.items(),key=str)):1}
    # terminals created by nodes are numbered per state
    for z,(i,opts) in enumerate(nodes):
        nx={}; last=z==len(nodes)-1
        for st,w in cur.items():
            for Q in opts:
                L=dict(st); ok=True; closed=0
                for x,y in Q:
                    if y is None:
                        k=sum(1 for e in L if e[0]=='T'); t=('T',k); p=L.pop(x)
                        L[p]=t; L[t]=p
                    else:
                        p=L.pop(x)
                        if p==y: L.pop(y); closed+=1; continue
                        q=L.pop(y); L[p]=q; L[q]=p
                nt=sum(1 for e in L if e[0]=='T')
                if closed and (not last or closed>1 or L): continue
                if nt>2 or (not last and any(e[0]=='T' and L[e][0]=='T' for e in L)): continue
                # canonical terminal names
                ren={}; 
                for e in sorted((e for e in L if e[0]!='T'),key=str):
                    if L[e][0]=='T': ren.setdefault(L[e],('T',len(ren)))
                for e in L:
                    if e[0]=='T': ren.setdefault(e,('T',len(ren)))
                R=tuple(sorted(((ren.get(a,a),ren.get(b,b)) for a,b in L.items()),key=str)); nx[R]=nx.get(R,0)+w
        cur=nx
    return sum(cur.values())
def quotient_det(B,name):
    """Rotations that keep the chessboard colours: Eulerian circuits of the folded one-way graph."""
    g=B.act(B.maps()[name]); cls={}
    for i in range(len(B.gaps)):
        x=(i,B.gaps[i][0],0)
        if i in cls: continue
        k=len(set(cls.values()))
        while x[0] not in cls: cls[x[0]]=k; x=g(x)
    N=len(set(cls.values())); size={}
    for i in cls: size[cls[i]]=size.get(cls[i],0)+1
    M=[[0]*N for _ in range(N)]
    for x,y in B.arcs:
        a,b=(x[0],y[0]) if sum(x[1])%2==0 else (y[0],x[0]); r=Fraction(1,size[cls[a]]); M[cls[a]][cls[a]]+=r; M[cls[a]][cls[b]]-=r
    M=[[int(v) for v in r[:-1]] for r in M[:-1]]; return int(fmpz_mat(M).det())
