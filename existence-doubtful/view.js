// The view from the deck, drawn the way old charts drew their coasts: horizontal lines, thicker where it is darker.
const View=(()=>{'use strict';
const clamp=(v,a=0,b=1)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,smooth=(a,b,v)=>{v=clamp((v-a)/(b-a));return v*v*(3-2*v)},mix=(p,q,t)=>[lerp(p[0],q[0],t),lerp(p[1],q[1],t),lerp(p[2],q[2],t)],css=(c,a=1)=>`rgba(${c[0]|0},${c[1]|0},${c[2]|0},${a})`,hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
/* ---------- noise ---------- */
const N=256,R=new Float32Array(N*N);{let s=7;for(let i=0;i<N*N;i++){s=(s*1103515245+12345)&0x7fffffff;R[i]=s/0x7fffffff}}
function noise(x,y){const i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j,u=a*a*(3-2*a),v=b*b*(3-2*b),i0=i&255,i1=(i+1)&255,j0=(j&255)*N,j1=((j+1)&255)*N;return(R[j0+i0]*(1-u)+R[j0+i1]*u)*(1-v)+(R[j1+i0]*(1-u)+R[j1+i1]*u)*v}
const fbm=(x,y,o=4)=>{let a=.5,s=0,t=0;for(let i=0;i<o;i++){s+=a*noise(x,y);t+=a;x=x*2.03+17.1;y=y*2.03+5.7;a*=.5}return s/t};
/* ---------- plates: small pictures made of darkness (0..1), nothing = -1 ---------- */
function plate(w,h,f){const d=new Float32Array(w*h);for(let j=0;j<h;j++)for(let i=0;i<w;i++)d[j*w+i]=f((i+.5)/w*2-1,(j+.5)/h);return{w,h,d}}
function look(p,u,v){ // u -1..1 across, v 0..1 up
 const x=(u+1)/2*p.w-.5,y=v*p.h-.5;if(x<0||y<-.5||x>=p.w-1||y>=p.h-1)return-1;const i=x|0,j=y<0?0:y|0,a=x-i,b=y<0?0:y-j,d=p.d,k=j*p.w+i,q=d[k],r=d[k+1],s=d[k+p.w],t=d[k+p.w+1];
 if(q<0||r<0||s<0||t<0){const m=(q<0?0:(1-a)*(1-b))+(r<0?0:a*(1-b))+(s<0?0:(1-a)*b)+(t<0?0:a*b);if(m<.5)return-1;return((q<0?0:q*(1-a)*(1-b))+(r<0?0:r*a*(1-b))+(s<0?0:s*(1-a)*b)+(t<0?0:t*a*b))/m}
 return(q*(1-a)+r*a)*(1-b)+(s*(1-a)+t*a)*b}
// a range of hills: several ridges, one behind the other, lit from the left
function hills({seed=1,layers=4,rough=1,top=u=>1-u*u,ice=0,w=420,h=170,dark=.5,even=0}={}){
 const L=[];for(let k=0;k<layers;k++){const back=k/(layers-1||1),P=new Float32Array(w);for(let i=0;i<w;i++){const u=(i+.5)/w*2-1,n=fbm(u*3.1*rough+seed*13.7+k*5.1,seed*3.3+k*9.7,5),r=1-Math.abs(2*fbm(u*2.2*rough+seed*7.7+k*3.3,k*4.4+seed,4)-1)*1.35;P[i]=Math.max(0,top(u)*lerp(.30+.12*k,1,back)*lerp(.32+.50*n+.42*r,1+(n-.5)*.06,even))}L.push(P)}
 let m=0;for(const P of L)for(const v of P)m=Math.max(m,v);for(const P of L)for(let i=0;i<w;i++)P[i]/=m*1.02;
 const p={w,h,d:new Float32Array(w*h).fill(-1),top:new Float32Array(w),L};for(let i=0;i<w;i++)for(const P of L)p.top[i]=Math.max(p.top[i],P[i]);
 const rel=(u,y,k)=>1-Math.abs(2*fbm(u*4.6*Math.sqrt(rough)+y*1.3+k*9.3+seed*2.1,y*1.25+k*3.1-u*.8,3)-1);
 for(let i=0;i<w;i++)for(let j=0;j<h;j++){const y=(j+.5)/h;for(let k=0;k<layers;k++){const P=L[k];if(P[i]<=y)continue;const down=(P[i]-y)/(P[i]+.02),u=i/w*2-1,far=k/layers,s=(P[Math.min(w-1,i+4)]-P[Math.max(0,i-4)])*w/16,d=(rel(u+.014,y*2.2,k)-rel(u-.014,y*2.2,k))/.028;
   let v=dark*(.80-far*.42)-clamp(d*.115,-.42,.42)-clamp(s*.10,-.25,.25)+(y<.04?.25:0)+down*.10;if(ice)v=clamp(v,0,1)*.62-.10+(down<.12?-.10:0);p.d[j*w+i]=clamp(v,.02,.98);break}}
 return p}
function words(lines,font,w,h,stretch=1){const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.textAlign='center';g.fillStyle='#000';let z=h;for(;z>10;z-=2){g.font=font.replace('$',z+'px');if(Math.max(...lines.map(s=>g.measureText(s).width))<w*.985)break}const cap=g.measureText('E').actualBoundingBoxAscent*stretch,gap=cap*.24;let y=h-2;for(const s of[...lines].reverse()){g.save();g.translate(w/2,y);g.scale(1,stretch);g.fillText(s,0,0);g.restore();y-=cap+gap}
 const D=g.getImageData(0,0,w,h).data,p={w,h,d:new Float32Array(w*h),tall:(h-y-gap)/h};for(let j=0;j<h;j++)for(let i=0;i<w;i++){const a=D[((h-1-j)*w+i)*4+3]/255;p.d[j*w+i]=a>.5?.9:-1}return p}
/* ---------- the picture ---------- */
let cv,c,W=0,H=0,D=1;
const S={hv:0,yh:0,t:0,go:0,dark:0,sky:hex('#f6dcc4'),sea:hex('#cfe6ee'),ink:hex('#14304a'),fog:0,cloud:.5,swell:1,isle:null,coast:null,still:0,wind:0};
function fit(canvas,w,h,q=1){cv=canvas;D=Math.max(1,Math.min(2.5,devicePixelRatio||1)*q);W=w;H=h;cv.width=Math.round(w*D);cv.height=Math.round(h*D);c=cv.getContext('2d');skyAt=-9}
let th=new Float32Array(2400);
function line(y,n,dx,wob){ // one line of the engraving, th[] holds its thickness at every step
 let on=false,s=0;for(let i=0;i<=n;i++){const a=i<n&&th[i]>.16;if(a&&!on){on=true;s=i}else if(!a&&on){on=false;c.moveTo(s*dx,y+(wob?wob(s*dx):0)-th[s]/2);for(let k=s+1;k<i;k++)c.lineTo(k*dx,y+(wob?wob(k*dx):0)-th[k]/2);for(let k=i-1;k>=s;k--)c.lineTo(k*dx,y+(wob?wob(k*dx):0)+th[k]/2);c.closePath()}}}
// S.isle: {x,w,h,k, top(u) = height 0..1 or null, q(u,v) = darkness or -1, tint, u0,u1}
/* the lines of the sky keep to a sheet of their own, drawn again a few times a second: clouds are slow */
let skyCv=null,sc=null,skyAt=-9,skyY=0,skySp=0;
function heavens(yh,sp){skyCv=skyCv||document.createElement('canvas');const h=Math.ceil(yh),w=Math.round(W*D),hh=Math.round(h*D);if(skyCv.width!==w||skyCv.height!==hh){skyCv.width=w;skyCv.height=hh}else skyCv.getContext('2d').clearRect(0,0,w,hh);const keep=c;c=skyCv.getContext('2d');c.setTransform(D,0,0,D,0,0);const dx=6,n=Math.min(2399,Math.ceil(W/dx)+1);c.fillStyle=css(S.ink);c.beginPath();
 for(let y=h-sp*.5;y>-sp;y-=sp){const hgt=(h-y)/h,blue=smooth(.02,1.05,hgt),low=smooth(0,.10,hgt),lo=.47-.10*S.cloud;for(let i=0;i<n;i++){const x=i*dx,cl=fbm(x*.0040+S.wind*.016+S.t*.006+3,hgt*4.2+x*.0004,4);let a=sp*(.05+.36*blue)*(1-smooth(lo,lo+.13,cl))*low;if(cl>.5&&cl<.56)a+=sp*.10*(1-hgt);th[i]=a}line(y,n,dx)}
 c.fill();c=keep;skyAt=S.t;skyY=h;skySp=sp}
function draw(){const{hv,yh,t,go,ink,fog}=S,sp=S.sp||3.4,I=S.isle&&S.isle.k>0?S.isle:null;
 c.setTransform(D,0,0,D,0,0);
 // tints
 const top=c.createLinearGradient(0,0,0,yh),paper=[253,251,245],dusk=[58,66,104],dim=(p,k=1)=>mix(p,dusk,S.dark*.80*k);top.addColorStop(0,css(dim(mix(S.sky,paper,fog*.8))));top.addColorStop(1,css(dim(mix(mix(S.sky,paper,.72),paper,fog),.62)));c.fillStyle=top;c.fillRect(0,0,W,yh);
 const sea=c.createLinearGradient(0,yh,0,hv);sea.addColorStop(0,css(dim(mix(mix(S.sea,paper,.45),paper,fog),.8)));sea.addColorStop(1,css(dim(mix(S.sea,paper,fog*.55))));c.fillStyle=sea;c.fillRect(0,yh,W,hv-yh+1);
 const clear=(1-fog)*(1-fog);if(clear>.004){if(!skyCv||S.t-skyAt>.2||S.t<skyAt||skySp!==sp||skyCv.width!==Math.round(W*D)||Math.abs(skyY-yh)>yh*.35)heavens(yh,sp);c.globalAlpha=clear;c.drawImage(skyCv,0,yh-skyY,W,skyCv.height/D);c.globalAlpha=1}
 // the land: a tint, then its own lines, in step with those of the sky
 let rim=null;if(I&&I.top){rim=new Path2D();const b=new Path2D(),u0=I.u0??-1,u1=I.u1??1,m=Math.ceil((u1-u0)*90);let on=false,X=0;const end=()=>{b.lineTo(X,yh);b.closePath();on=false};
  for(let i=0;i<=m;i++){const u=lerp(u0,u1,i/m),q=I.top(u),x=I.x+u*I.w/2;if(q>.002){if(!on){on=true;rim.moveTo(x,yh);b.moveTo(x,yh)}X=x;rim.lineTo(x,yh-q*I.h);b.lineTo(x,yh-q*I.h)}else if(on){rim.lineTo(X,yh);end()}}if(on){rim.lineTo(X,yh);end()}
  c.globalAlpha=I.k*(1-fog);c.fillStyle=css(mix(mix(I.tint||paper,paper,fog),dusk,S.dark*.75));c.fill(b);c.globalAlpha=1}
 if(S.coast&&fog<.97){c.globalAlpha=1-fog;coast(S.coast,paper);c.globalAlpha=1}
 c.fillStyle=css(ink);if(clear>.002&&(I||S.coast)){c.beginPath();
  if(I){const u0=I.u0??-1.02,u1=I.u1??1.02,dx=I.dx||(I.w<80?1:1.9),a=Math.max(0,I.x+u0*I.w/2),b=Math.min(W,I.x+u1*I.w/2),n=Math.min(2399,Math.ceil((b-a)/dx)),hi=Math.min(yh+sp,I.h*(I.high||1.02));if(n>1){c.save();c.translate(a,0);for(let up=sp*.5;up<hi;up+=sp){for(let i=0;i<n;i++){const q=I.q((a+i*dx-I.x)/(I.w/2),up/I.h);th[i]=q>=0?sp*(.06+.82*q)*I.k*clear:0}line(yh-up,n,dx)}c.restore()}}
  if(S.coast){const K=S.coast,dx=2.4,n=Math.min(2399,Math.ceil(W/dx)+1);let hi=0;for(let i=0;i<K.n;i++)hi=Math.max(hi,K.near[i],K.far[i]);for(let up=sp*.5;up<hi;up+=sp){for(let i=0;i<n;i++){const q=coastAt(K,i*dx,up);th[i]=q>=0?sp*(.05+.74*q)*clear:0}line(yh-up,n,dx)}}
  c.fill()}
 // the sea: lines that come nearer to you
 c.beginPath();const mirror=I&&!I.dry,dx=mirror?2.6:4,n=Math.min(2399,Math.ceil(W/dx)+1);
 for(let k=0,y=yh+1.1;y<hv+6;k++){const down=y-yh,p=down/(hv-yh),near=clamp(p),am=S.swell*(.15+near*near*5.2),fz=1/(down+4),sx=(.6+18*fz)*.05,a1=k*1.7+t*1.05,a2=-k*.9+t*.7+go*2,a3=k*2.9-t*1.6;
  const wob=x=>{const X=(x-W/2)*sx;return(Math.sin(X*1.1+a1)*.55+Math.sin(X*.43+a2)*.75+Math.sin(X*2.3+a3)*.22)*am},base=lerp(.55,2.1,near),veil=lerp(1,0,fog*(1-near*.75)),n1=k*7.13+t*.35,n2=k*3.7+go*4+t*.22,n3=k*1.3-t*.1,n4=k*.31+go*1.3,deep=mirror?1-smooth(0,I.h*.8+8,down):0;
  for(let i=0;i<n;i++){const x=i*dx,X=(x-W/2)*sx;let a=base*smooth(.24,.62,noise(X*1.3+n1,n2)*.62+noise(X*.35+n3,n4)*.5);
   if(deep>0){const q=I.q((x+Math.sin(down*.55+x*.035+t*2.1)*(1+down*.10)-I.x)/(I.w/2),down*1.28/I.h);if(q>=0)a+=I.k*(.25+q)*1.5*deep}
   th[i]=a*veil}
  line(y,n,dx,wob);y+=2.3+near*4.6}
 c.fill();
 // a firm horizon, and the outline of the land
 c.globalAlpha=1-fog;c.fillRect(0,yh-.45,W,.9);if(rim){c.globalAlpha=(1-fog)*I.k;c.lineWidth=1.3;c.lineJoin='round';c.strokeStyle=css(ink);c.stroke(rim);if(I.under){c.globalAlpha*=I.alpha??1;c.beginPath();for(let i=0;i<=180;i++){const u=i/90-1,y=yh-I.under(u)[0]*I.h;i?c.lineTo(I.x+u*I.w/2,y):c.moveTo(I.x+u*I.w/2,y)}c.stroke()}}c.globalAlpha=1}
/* real coasts on the horizon: heights by column, near and far */
function coastAt(K,x,up){const i=clamp(x/W*(K.n-1),0,K.n-1.001),a=i|0,f=i-a,b=lerp(K.near[a],K.near[a+1],f),e=lerp(K.far[a],K.far[a+1],f);if(up<b){const s=(K.near[a+1]-K.near[a]);return clamp(.40-s*.05+(fbm(x*.09+up*.05,up*.09+4,3)-.5)*.9+(up<3?.2:0),.05,.95)}if(up<e){const s=(K.far[a+1]-K.far[a]);return clamp(.16-s*.035+(fbm(x*.07-up*.04+40,up*.08,3)-.5)*.5,.02,.6)}return-1}
function coast(K,paper){for(const[A,col]of[[K.far,'#e9e0cc'],[K.near,'#efdca6']]){c.fillStyle=css(mix(hex(col),paper,S.fog));c.beginPath();c.moveTo(0,S.yh);for(let i=0;i<K.n;i++)c.lineTo(i/(K.n-1)*W,S.yh-A[i]);c.lineTo(W,S.yh);c.fill()}}
return{S,fit,draw,plate,look,hills,words,noise,fbm,smooth,lerp,clamp,mix,hex,get W(){return W},get H(){return H}}})();
