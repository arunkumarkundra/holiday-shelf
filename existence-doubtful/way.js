// Finds a way by sea from one place to another. Places are [x, y] on the chart: x in degrees, y as in Chart.my.
const Way=(()=>{'use strict';
const W=360,H=172,LA0=-85.5,deg=Math.PI/180,sea=new Uint8Array(W*H),near=new Uint8Array(W*H);
for(let j=0;j<H;j++)for(let i=0;i<W;i++){const la=LA0+j,lo=-179.5+i;let ok=la>-77&&la<84.6;for(const a of[-.25,.25])for(const b of[-.25,.25])if(Chart.cell(la+a,lo+b)>-10)ok=false;sea[j*W+i]=ok?1:0}
for(let j=1;j<H-1;j++)for(let i=0;i<W;i++){let k=0;for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)k+=!sea[(j+a)*W+(i+b+W)%W];near[j*W+i]=k?1:0}
const node=(x,y)=>{let i=Math.round(x+179.5),j=Math.round(Chart.lat(y)-LA0),best=-1,bd=1e9;for(let r=0;r<9&&best<0;r++)for(let a=-r;a<=r;a++)for(let b=-r;b<=r;b++){const jj=j+a,ii=((i+b)%W+W)%W;if(jj<0||jj>=H||!sea[jj*W+ii])continue;const d=a*a+b*b*Math.cos((LA0+jj)*deg)**2;if(d<bd){bd=d;best=jj*W+ii}}return best};
const clear=(p,q)=>{const n=Math.ceil(Math.hypot(q[0]-p[0],q[1]-p[1])/.25);for(let k=1;k<n;k++){const t=k/n;if(Chart.depth(Chart.lat(p[1]+(q[1]-p[1])*t),p[0]+(q[0]-p[0])*t)>-8)return false}return true};
const g=new Float64Array(W*H),prev=new Int32Array(W*H),shut=new Uint8Array(W*H),heap=new Int32Array(W*H*3),key=new Float64Array(W*H*3),COS=Array.from({length:H},(_,j)=>Math.cos((LA0+j)*deg));
function find(from,to){ // to[0] may be any of its copies round the world; the answer runs on from from[0]
 const s=node(...from),e=node(...to);let P=[];
 if(s>=0&&e>=0&&s!==e){const ej=e/W|0,ei=e%W,cosE=Math.cos((LA0+ej)*deg);g.fill(1e9);prev.fill(-1);shut.fill(0);let size=0;
  const hu=n=>{const j=n/W|0;let d=Math.abs(n%W-ei);d=Math.min(d,W-d);return Math.hypot(j-ej,d*Math.min(COS[j],cosE))*.98};
  const push=(n,f)=>{let i=size++;if(size>=heap.length-2)return;while(i){const p=(i-1)>>1;if(key[p]<=f)break;heap[i]=heap[p];key[i]=key[p];i=p}heap[i]=n;key[i]=f};
  const pop=()=>{const t=heap[0],n=heap[--size],f=key[size];let i=0;for(;;){let a=2*i+1;if(a>=size)break;if(a+1<size&&key[a+1]<key[a])a++;if(key[a]>=f)break;heap[i]=heap[a];key[i]=key[a];i=a}heap[i]=n;key[i]=f;return t};
  const cold=Math.abs(LA0+ej)>70||Math.abs(Chart.lat(from[1]))>70;
  g[s]=0;push(s,hu(s));while(size){const n=pop();if(n===e)break;if(shut[n])continue;shut[n]=1;const j=n/W|0,i=n%W,c=COS[j];
   for(let a=-1;a<2;a++)for(let b=-1;b<2;b++){if(!a&&!b)continue;const jj=j+a;if(jj<0||jj>=H)continue;const ii=(i+b+W)%W,m=jj*W+ii;if(shut[m]||!sea[m]||a&&b&&(!sea[j*W+ii]||!sea[jj*W+i]))continue;let d=(a&&b?Math.sqrt(1+c*c):a?1:c)*(near[m]?1.7:1);const la=LA0+jj;if(la>72||la<-66)d*=cold?1.15:3;const q=g[n]+d;if(q<g[m]-1e-9){g[m]=q;prev[m]=n;push(m,q+hu(m))}}}
  for(let n=e;n>=0&&P.length<4000;n=n===s?-1:prev[n])P.unshift([n%W-179.5,Chart.my(LA0+(n/W|0))])}
 P=[from,...P,to].map(p=>[...p]);for(let k=1;k<P.length;k++)while(Math.abs(P[k][0]-P[k-1][0])>180)P[k][0]+=P[k][0]<P[k-1][0]?360:-360;
 // pull the string tight, then round the corners
 const Q=[P[0]];let i=0;while(i<P.length-1){let k=P.length-1;while(k>i+1&&!clear(P[i],P[k]))k=k-i>12?i+((k-i)*.7|0):k-1;Q.push(P[k]);i=k}
 let R=Q;for(let r=0;r<3;r++){const T=[R[0]];for(let k=0;k<R.length-1;k++){const a=R[k],b=R[k+1],L=Math.hypot(b[0]-a[0],b[1]-a[1]),c=Math.min(.25,1.5/L);if(k)T.push([a[0]+(b[0]-a[0])*c,a[1]+(b[1]-a[1])*c]);if(k<R.length-2)T.push([b[0]-(b[0]-a[0])*c,b[1]-(b[1]-a[1])*c])}T.push(R.at(-1));R=T}
 const cum=[0];for(let k=1;k<R.length;k++)cum.push(cum[k-1]+Math.hypot(R[k][0]-R[k-1][0],R[k][1]-R[k-1][1]));return{P:R,cum,L:cum.at(-1)}}
function along(w,d){const{P,cum}=w;let a=0,b=cum.length-1;while(b-a>1){const m=(a+b)>>1;cum[m]<=d?a=m:b=m}const t=(d-cum[a])/Math.max(1e-6,cum[b]-cum[a]);return[P[a][0]+(P[b][0]-P[a][0])*t,P[a][1]+(P[b][1]-P[a][1])*t,a]}
return{find,along}})();
