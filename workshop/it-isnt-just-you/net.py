import numpy as np
best=None
for sd in range(4000):
    r=np.random.default_rng(sd);n=16;E=set();deg=np.ones(n)*.6
    # everybody arrives and makes one or two friends, mostly popular ones
    E.add((0,1));deg[0]+=1;deg[1]+=1
    for i in range(2,n):
        for j in r.choice(i,size=min(i,1+(r.random()<.42)),replace=False,p=deg[:i]/deg[:i].sum()): E.add((int(j),i));deg[j]+=1;deg[i]+=1
    d=np.zeros(n,int);N=[[] for _ in range(n)]
    for a,b in E: d[a]+=1;d[b]+=1;N[a].append(b);N[b].append(a)
    m=[np.mean([d[j] for j in N[i]]) for i in range(n)];less=sum(m[i]>d[i] for i in range(n));eq=sum(m[i]==d[i] for i in range(n))
    if eq or d.max()>7 or less not in(12,13): continue
    # layout
    P=r.random((n,2))*[300,300]
    for it in range(900):
        F=np.zeros((n,2));D=P[:,None]-P[None];L=np.hypot(D[...,0],D[...,1])+1e-3;F+=(D/L[...,None]**2*3200).sum(1)
        for a,b in E: v=P[b]-P[a];l=np.hypot(*v)+1e-3;f=v/l*(l-78)*.35;F[a]+=f;F[b]-=f
        F-=(P-150)*.045*[1.35,.8];P+=np.clip(F,-9,9)*(1-it/900)**.6*.4
    P-=P.min(0);w,h=P.max(0);
    # score: crossing edges, close nodes to edges
    def cr(a,b,c,d_):
        o=lambda p,q,s:(q[0]-p[0])*(s[1]-p[1])-(q[1]-p[1])*(s[0]-p[0]);return o(a,b,c)*o(a,b,d_)<0 and o(c,d_,a)*o(c,d_,b)<0
    EL=sorted(E);X=sum(cr(P[a],P[b],P[c],P[e]) for i,(a,b) in enumerate(EL) for c,e in EL[:i] if len({a,b,c,e})==4)
    near=1e9
    for a,b in EL:
        for i in range(n):
            if i in(a,b): continue
            v=P[b]-P[a];t=np.clip(((P[i]-P[a])@v)/(v@v),0,1);near=min(near,np.hypot(*(P[a]+t*v-P[i])))
    if X or near<24: continue
    s=-abs(w/h-.95)*40+near+d.std()*12
    if best is None or s>best[0]: best=(s,sd,less,d.tolist(),EL,P.round().astype(int).tolist(),w,h,near,d.mean(),np.mean(m))
print(best)
