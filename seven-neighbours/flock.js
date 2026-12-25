// A flock in three dimensions. Metres and seconds; x to the right, y away from you, z up.
// Every bird knows only its k nearest neighbours. Nobody leads, and nothing here knows about the flock as a whole.
(function(root){
function Flock(N,seed=7){
 let s=seed;const rnd=()=>(s=s*16807%2147483647)/2147483647,F=n=>new Float32Array(n);
 const X=F(N),Y=F(N),Z=F(N),U=F(N),V=F(N),W=F(N),AX=F(N),AY=F(N),AZ=F(N),ROLL=F(N),AL=F(N).fill(9),AS=F(N),DIR=F(N),ON=new Uint8Array(N).fill(1),MAXK=20,NB=new Int32Array(N*MAXK),NC=new Uint8Array(N),BK=F(N),TX=F(N),TY=F(N),TZ=F(N);
 const w={N,X,Y,Z,U,V,W,ROLL,AL,AS,ON,NB,NC,MAXK,k:7,t:0,R:26,alt:27,hawk:null,sleep:0,cx:0,cy:0,cz:27,rnd,down:0,turn:0};
 const a0=rnd()*6.28;for(let i=0;i<N;i++){const a=rnd()*6.283,r=Math.cbrt(rnd()),b=rnd()*2-1,q=Math.sqrt(1-b*b),S=Math.cbrt(N/1000);X[i]=r*q*Math.cos(a)*13*S;Y[i]=r*q*Math.sin(a)*11*S;Z[i]=27+r*b*4.5*S;U[i]=10*Math.cos(a0)+rnd()-.5;V[i]=10*Math.sin(a0)+rnd()-.5;W[i]=rnd()-.5;DIR[i]=rnd()<.5?-1:1;BK[i]=.85+.3*rnd()}
 // the search for neighbours: birds are sorted into boxes, and each looks in the boxes around its own
 let H=2.6,nx=1,ny=1,nz=1,x0=0,y0=0,z0=0,start=new Int32Array(1),items=new Int32Array(N),cell=new Int32Array(N);
 function sort(){let a=1e9,b=1e9,c=1e9,d=-1e9,e=-1e9,f=-1e9;for(let i=0;i<N;i++)if(ON[i]){const x=X[i],y=Y[i],z=Z[i];if(x<a)a=x;if(x>d)d=x;if(y<b)b=y;if(y>e)e=y;if(z<c)c=z;if(z>f)f=z}
  x0=a;y0=b;z0=c;H=2.6;for(;;){nx=Math.max(1,Math.ceil((d-a)/H+.01));ny=Math.max(1,Math.ceil((e-b)/H+.01));nz=Math.max(1,Math.ceil((f-c)/H+.01));if(nx*ny*nz<60000)break;H*=1.3}
  const M=nx*ny*nz+1;if(start.length<M)start=new Int32Array(M);else start.fill(0,0,M);for(let i=0;i<N;i++)if(ON[i]){const q=((Z[i]-z0)/H|0)*nx*ny+((Y[i]-y0)/H|0)*nx+((X[i]-x0)/H|0);cell[i]=q;start[q+1]++}for(let i=1;i<M;i++)start[i]+=start[i-1];const at=start.slice(0,M);for(let i=0;i<N;i++)if(ON[i])items[at[cell[i]]++]=i}
 const bd=F(MAXK+1),bi=new Int32Array(MAXK+1);
 function look(i,k){const x=X[i],y=Y[i],z=Z[i],a=(x-x0)/H|0,b=(y-y0)/H|0,c=(z-z0)/H|0;let n=0;for(let r=1;r<=6;r++){n=0;const w2=(r*H)**2;let tot=0;
   for(let kz=Math.max(0,c-r);kz<=Math.min(nz-1,c+r);kz++)for(let ky=Math.max(0,b-r);ky<=Math.min(ny-1,b+r);ky++){const o=(kz*ny+ky)*nx;for(let q=start[o+Math.max(0,a-r)],e=start[o+Math.min(nx-1,a+r)+1];q<e;q++){const j=items[q];if(j===i)continue;tot++;const dx=X[j]-x,dy=Y[j]-y,dz=Z[j]-z,d=dx*dx+dy*dy+dz*dz;if(n<k||d<bd[n-1]){let p=n<k?n++:n-1;while(p>0&&bd[p-1]>d){bd[p]=bd[p-1];bi[p]=bi[p-1];p--}bd[p]=d;bi[p]=j}}}
   if(n>=k&&bd[n-1]<=w2)break;if(r===2&&n>=k)break}
  NC[i]=n;for(let q=0;q<n;q++)NB[i*MAXK+q]=bi[q]}
 let tick=0;
 w.step=dt=>{sort();const K=Math.min(MAXK,w.k),ph=tick++%3,h=w.hawk,sl=w.sleep;w.t+=dt;let cx=0,cy=0,cz=0,cn=0,tr=0;
  for(let i=0;i<N;i++){if(!ON[i])continue;const x=X[i],y=Y[i],z=Z[i],u=U[i],v=V[i],q=W[i];cx+=x;cy+=y;cz+=z;cn++;
   if(i%3===ph){look(i,K);const n=NC[i];let mx=0,my=0,mz=0,ex=0,ey=0,ez=0,sx=0,sy=0,sz=0,mu=0,mv=0,mw=0,al=0,ad=0;
    for(let p=0;p<n;p++){const j=NB[i*MAXK+p],dx=X[j]-x,dy=Y[j]-y,dz=Z[j]-z,d=Math.sqrt(dx*dx+dy*dy+dz*dz)+1e-3;mx+=dx;my+=dy;mz+=dz;ex+=dx/d;ey+=dy/d;ez+=dz/d;const g=Math.exp(-d*d/1.5)*9/d;sx-=dx*g;sy-=dy*g;sz-=dz*g;mu+=U[j]-u;mv+=V[j]-v;mw+=W[j]-q;if(AL[j]>.06&&AL[j]<.24&&AS[j]>al){al=AS[j];ad=DIR[j]}}
    let ax=(rnd()-.5)*5,ay=(rnd()-.5)*5,az=(rnd()-.5)*3;if(n){const c=Math.min(1,Math.hypot(ex,ey,ez)/n*1.6),kc=1.5*c*BK[i]/n;ax+=mx*kc+sx+mu*2.4/n;ay+=my*kc+sy+mv*2.4/n;az+=mz*kc+sz+mw*2.4/n}
    // frightened? tip over to one side and back. The neighbours copy it, a little less each time
    if(al>.12&&AL[i]>1.1){AL[i]=0;AS[i]=al*.965;DIR[i]=ad}
    // home: turn back towards the roost when too far out, and keep to a height
    if(sl<=0||w.t<TZ[i]){const r=Math.hypot(x,y);if(r>w.R*.55){const g=Math.min(9,(r-w.R*.55)*.42),tx=-x/r,ty=-y/r;ax+=tx*g;ay+=ty*g}az+=-.42*(z-w.alt)-1.1*q}
    else{const dx=TX[i]-x,dy=TY[i]-y,dz=w.nest.z-z,d=Math.hypot(dx,dy,dz);ax=ax*.5+(dx/d*13-u)*2.2;ay=ay*.5+(dy/d*13-v)*2.2;az=az*.5+(dz/d*13-q)*2.2;if(d<1.7){ON[i]=0;w.down++;continue}}
    AX[i]=ax;AY[i]=ay;AZ[i]=az}
   let ax=AX[i],ay=AY[i],az=AZ[i];
   if(h){const dx=x-h.x,dy=y-h.y,dz=z-h.z,d=Math.sqrt(dx*dx+dy*dy+dz*dz)+.1;if(d<11){const g=46*(1-d/11)**1.3/d;ax+=dx*g;ay+=dy*g;az+=dz*g*.8;if(d<8&&AL[i]>1.1){AL[i]=0;AS[i]=1;DIR[i]=(dx*v-dy*u)>0?1:-1}}}
   const sp=Math.sqrt(u*u+v*v+q*q)+1e-3,fx=u/sp,fy=v/sp,fz=q/sp,rx=fy,ry=-fx,rl=Math.hypot(rx,ry)+1e-3;let zig=0;AL[i]+=dt;if(AL[i]<.52){const p=AL[i]/.52;zig=Math.sin(p*6.283)*AS[i]*DIR[i];ax+=rx/rl*zig*15;ay+=ry/rl*zig*15}
   const ln=(10*BK[i]-sp)*1.3;ax+=fx*ln;ay+=fy*ln;az+=fz*ln;const am=Math.sqrt(ax*ax+ay*ay+az*az),lim=h?38:24;if(am>lim){const g=lim/am;ax*=g;ay*=g;az*=g}
   const lat=(ax*rx+ay*ry)/rl,tgt=Math.atan(lat/9.8)+zig*.9;ROLL[i]+=(tgt-ROLL[i])*Math.min(1,dt/.09);tr+=Math.abs(ROLL[i]);
   U[i]=u+ax*dt;V[i]=v+ay*dt;W[i]=q+az*dt;const ns=Math.hypot(U[i],V[i],W[i]),mx=h?17:14;if(ns>mx){U[i]*=mx/ns;V[i]*=mx/ns;W[i]*=mx/ns}X[i]=x+U[i]*dt;Y[i]=y+V[i]*dt;Z[i]=z+W[i]*dt;if(Z[i]<2.5){Z[i]=2.5;if(W[i]<0)W[i]*=-.3}}
  if(cn){w.cx=cx/cn;w.cy=cy/cn;w.cz=cz/cn;w.turn=tr/cn}w.up=cn};
 // bedtime: a few go first, and then everybody wants to
 w.bed=nest=>{w.nest=nest;w.sleep=1;for(let i=0;i<N;i++){const a=rnd()*6.283,r=Math.sqrt(rnd());TX[i]=nest.x+Math.cos(a)*r*nest.r;TY[i]=nest.y+Math.sin(a)*r*nest.r*.5;TZ[i]=w.t+2+11*Math.pow(rnd(),.7)}};
 w.near=i=>{const o=[];for(let q=0;q<NC[i];q++)o.push(NB[i*MAXK+q]);return o};
 // for tests: how much they agree, how many separate groups there are (joined when nearer than 5 m), and how far to the nearest
 w.measure=()=>{let a=0,b=0,c=0,n=0;for(let i=0;i<N;i++)if(ON[i]){const p=Math.hypot(U[i],V[i],W[i]);a+=U[i]/p;b+=V[i]/p;c+=W[i]/p;n++}const par=Int32Array.from({length:N},(_,i)=>i),f=i=>{while(par[i]!==i)i=par[i]=par[par[i]];return i};let nd=0;for(let i=0;i<N;i++){if(!ON[i])continue;let m=1e9;for(let j=0;j<N;j++)if(j!==i&&ON[j]){const d=(X[i]-X[j])**2+(Y[i]-Y[j])**2+(Z[i]-Z[j])**2;if(d<m)m=d;if(d<25)par[f(i)]=f(j)}nd+=Math.sqrt(m)}const g={};for(let i=0;i<N;i++)if(ON[i])g[f(i)]=(g[f(i)]||0)+1;const z=Object.values(g).sort((x,y)=>y-x);let sx=0,sy=0,sz=0;for(let i=0;i<N;i++){sx+=(X[i]-w.cx)**2;sy+=(Y[i]-w.cy)**2;sz+=(Z[i]-w.cz)**2}return{agree:+(Math.hypot(a,b,c)/n).toFixed(2),groups:z.length,biggest:+(z[0]/n).toFixed(2),nearest:+(nd/n).toFixed(2),spread:[sx,sy,sz].map(q=>+Math.sqrt(q/n).toFixed(1)),roll:+w.turn.toFixed(2)}};
 return w}
if(typeof module!=='undefined')module.exports=Flock;else root.Flock=Flock})(this);
