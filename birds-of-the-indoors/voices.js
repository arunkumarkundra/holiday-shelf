// Twelve household sounds, made sample by sample. Each returns a Float32Array at SR.
(function(root){
const SR=22050,TAU=Math.PI*2;
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const buf=s=>new Float32Array(Math.round(s*SR)),sm=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
const gate=(t,a,b,u=.01,d=.02)=>sm((t-a)/u)*sm((b-t)/d);
function add(o,at,len,f){const i0=Math.round(at*SR),n=Math.round(len*SR);for(let i=0;i<n;i++){const k=i0+i;if(k>=0&&k<o.length)o[k]+=f(i/SR,i)}}
function bp(x,f,q,type='bp'){const y=new Float32Array(x.length);let x1=0,x2=0,y1=0,y2=0;for(let i=0;i<x.length;i++){const fr=typeof f==='function'?f(i/SR):f,w=TAU*fr/SR,a=Math.sin(w)/(2*q),c=Math.cos(w);let b0,b1,b2;if(type==='bp'){b0=a;b1=0;b2=-a}else if(type==='lp'){b0=(1-c)/2;b1=1-c;b2=b0}else{b0=(1+c)/2;b1=-(1+c);b2=b0}const v=(b0*x[i]+b1*x1+b2*x2+2*c*y1-(1-a)*y2)/(1+a);x2=x1;x1=x[i];y2=y1;y1=v;y[i]=v}return y}
const mix=(o,x,g)=>{for(let i=0;i<o.length&&i<x.length;i++)o[i]+=x[i]*g;return o};
const noise=(s,r)=>{const o=buf(s);for(let i=0;i<o.length;i++)o[i]=r()*2-1;return o};
const ping=(o,at,fs,g,dec)=>fs.forEach(([f,a,d])=>add(o,at,Math.min(3,(d||1)*dec*7),t=>g*a*Math.sin(TAU*f*t)*Math.exp(-t/((d||1)*dec))*sm(t/.0012)));
function room(x,wet=.16,size=1){const o=Float32Array.from(x);for(const[d,g]of[[.0297,.72],[.0371,.7],[.0411,.68],[.0437,.66]]){const n=Math.round(d*size*SR),b=new Float32Array(n);let p=0,lp=0;for(let i=0;i<x.length;i++){const v=b[p];lp+=.45*(v-lp);b[p]=x[i]+lp*g;p=(p+1)%n;o[i]+=v*wet/2}}return o}
function finish(o,pk=.82){let m=0;for(const v of o)m=Math.max(m,Math.abs(v));const n=o.length,f=Math.round(.03*SR);for(let i=0;i<n;i++)o[i]*=pk/m*Math.min(1,i/60,(n-1-i)/f);return o}
const squash=(o,g)=>{let m=0;for(const v of o)m=Math.max(m,Math.abs(v));for(let i=0;i<o.length;i++)o[i]=Math.tanh(o[i]/m*g);return o};
const thump=(o,at,f,g,d=.05,r)=>{add(o,at,d*8,t=>g*Math.sin(TAU*(f*t+f*.25*(1-Math.exp(-t/.012))*.02))*Math.exp(-t/d));add(o,at,.012,()=>g*.5*(r()*2-1))};
const V={
cooker(){const r=rng(11),D=8.2,o=buf(D),N=noise(D,r),times=[[1.1,1.25],[3.7,1.35],[6.3,1.45]];
 const e=t=>{let v=0;for(const[a,l]of times)v+=gate(t,a,a+l,.09,.32)*(1-.18*(t-a));return v},p=t=>{let v=0;for(const[a]of times)if(t<a&&t>a-1.1)v=Math.max(v,(t-a+1.1)/1.1);return v};
 const f0=t=>2550+420*sm((times.reduce((m,[a])=>t>=a?t-a:m,0))/.35)+45*Math.sin(TAU*27*t),a=bp(N,f0,14),b=bp(N,t=>f0(t)*2.02,9),h=bp(N,5200,.8);let ph=0,sp=0;
 for(let i=0;i<o.length;i++){const t=i/SR,E=e(t),P=p(t);ph+=TAU*f0(t)/SR;if(r()<P*P*.0011)sp=1;sp*=.9975;o[i]=E*(a[i]*5+b[i]*2+.32*Math.sin(ph)+h[i]*.5)+h[i]*(.035+.07*P+.5*sp*P)}return finish(room(o,.2,1.1))},
fridge(){const r=rng(5),D=7.6,o=buf(D),N=bp(noise(D,r),420,1.1);const stop=5.35;let ph=0;
 for(let i=0;i<o.length;i++){const t=i/SR,sh=t>stop-.55&&t<stop?1:0,f=50*(1-.0*sh)*(t>stop?Math.max(.2,1-(t-stop)*2.2):1);ph+=TAU*f/SR;const E=t<stop?1:Math.exp(-(t-stop)/.13),w=1+.22*Math.sin(TAU*.7*t)+.1*Math.sin(TAU*1.13*t);const jud=1+.9*sh*Math.sin(TAU*11*t);
 o[i]=E*w*jud*(.5*Math.sin(2*ph)+.34*Math.sin(4*ph+1)+.3*Math.sin(6*ph+2)+.2*Math.sin(8*ph)+.17*Math.sin(12*ph+.4)+.1*Math.sin(18*ph)+.06*Math.sin(26*ph)+N[i]*.35)}
 for(let k=0;k<6;k++)thump(o,stop-.5+k*.092,150+20*k,.55,.02,r);ping(o,stop+.03,[[1830,.5],[2710,.4],[4120,.2]],.25,.05);return finish(room(o,.12))},
tap(){const r=rng(3),o=buf(8);[.35,1.62,2.9,4.17,6.05,7.3].forEach((a,i)=>{const f=[940,955,930,948,905,950][i];let ph=0;add(o,a,.3,t=>{ph+=TAU*(f*(1+1.05*sm(t/.055)))/SR;return .9*Math.sin(ph)*Math.exp(-t/.038)*sm(t/.002)});add(o,a-.013,.008,t=>.35*(r()*2-1));ph=0;let p2=0;add(o,a+.085,.2,t=>{p2+=TAU*(f*1.9*(1+.5*sm(t/.03)))/SR;return .2*Math.sin(p2)*Math.exp(-t/.02)*sm(t/.002)})});return finish(room(o,.55,1.5))},
fan(){const r=rng(9),D=7,o=buf(D),N=noise(D,r),a=bp(N,340,.7),b=bp(N,1500,.6),rev=2.35;for(let i=0;i<o.length;i++){const t=i/SR,p=(t*rev*3)%1,w=Math.exp(-Math.pow((p-.5)/.19,2)),k=[1,.86,1.12][Math.floor(t*rev*3)%3];o[i]=a[i]*(.5+1.7*w*k)+b[i]*(.08+.62*w*k)+.05*Math.sin(TAU*100*t)+.03*Math.sin(TAU*200*t)}
 for(let n=0;n*(1/rev)<D-.1;n++){const at=n/rev+.06;ping(o,at,[[1240,.6],[2380,.5],[3510,.3]],.34,.007);if(n%2)ping(o,at+.05,[[990,.5]],.12,.006)}return finish(room(o,.1))},
phone(){const r=rng(21),o=buf(6.6);const burst=(at,l)=>{let ph=0,lt=0;add(o,at,l+.05,t=>{const e=gate(t,0,l,.03,.045);ph+=TAU*(168+5*Math.sin(TAU*6*t))/SR*(.75+.25*sm(t/.06));const s=Math.sin(ph),hit=Math.max(0,s-.55)/.45;return e*(.42*s+.25*Math.sin(2*ph+.6)+.5*hit*(Math.sin(TAU*610*t)+.6*Math.sin(TAU*1370*t+1))+.35*hit*(r()*2-1))})};for(const b of[.25,3.55]){burst(b,.42);burst(b+.62,.42);burst(b+1.24,.42)}
 return finish(room(bp(mix(o,bp(o,620,3),1.2),120,.7,'hp'),.16,.8))},
inverter(){const r=rng(2),D=8,o=buf(D);let ph=0;add(o,0,1.25,t=>{ph+=TAU*50/SR*(t<.8?1:1-(t-.8)*1.4);return (t<.8?1:Math.exp(-(t-.8)/.1))*(.16*Math.sin(2*ph)+.14*Math.sin(6*ph)+.09*Math.sin(10*ph)+.05*(r()*2-1))});thump(o,.8,95,.8,.05,r);ping(o,.8,[[720,.5],[1610,.3]],.4,.03);
 for(const a of[2.1,3.75,5.4,7.05])add(o,a,.24,t=>gate(t,0,.2,.004,.008)*(.5*Math.sin(TAU*2730*t)+.16*Math.sin(TAU*5460*t+1)+.12*Math.sin(TAU*8190*t)));return finish(room(o,.3,1.4))},
stair(){const r=rng(14),D=6.8,o=buf(D),x=buf(D);const cr=(at,l,fa,fb,fc,g)=>{let p=0;add(x,at,l,t=>{const u=t/l,f=u<.6?fa+(fb-fa)*sm(u/.6):fb+(fc-fb)*sm((u-.6)/.4);p+=f*(1+.10*(r()-.5))/SR;if(p>=1){p-=1;return g*sm(u/.08)*sm((1-u)/.12)*(.55+.9*r())}return 0})};
 cr(.45,1.35,58,205,120,1);cr(2.05,.38,150,95,70,.55);cr(4.35,.85,85,240,190,.8);for(const[f,q,g]of[[430,9,1],[980,12,1.1],[1720,14,.9],[2650,12,.5]])mix(o,bp(x,f,q),g*8);thump(o,.36,82,.9,.045,r);thump(o,1.98,70,.6,.045,r);thump(o,4.26,78,.75,.045,r);return finish(room(o,.3,1.3))},
packet(){const r=rng(33),D=7.4,o=buf(D),x=buf(D);const d=t=>.55*gate(t,.3,1.25,.25,.1)+.2*gate(t,1.7,2,.05,.1)+1*gate(t,3.7,4.7,.1,.2)+.75*gate(t,4.95,6.6,.4,.3)*(.5+.5*Math.sin(TAU*1.7*t));for(let i=0;i<x.length;i++){const e=d(i/SR);if(r()<e*.012){const a=Math.pow(r(),3)*e,n=6+r()*26|0;for(let k=0;k<n&&i+k<x.length;k++)x[i+k]+=a*(r()*2-1)*Math.exp(-k/(n*.3))}}
 mix(o,bp(x,1900,.8,'hp'),1);mix(o,bp(x,3600,2.2),1.4);mix(o,bp(x,900,2),.5);return finish(squash(room(o,.08,.7),7))},
spoon(){const r=rng(8),o=buf(7.2);const G=[[1890,1,1],[3260,.7,.8],[4870,.5,.55],[6710,.3,.4],[8650,.16,.3]];let t=.3;while(t<4.4){const g=.42+.4*r(),b=1+(r()-.5)*.012;ping(o,t,G.map(([f,a,d])=>[f*b,a*(.6+.7*r()),d]),g,.05);if(r()<.35)ping(o,t+.045,G.map(([f,a,d])=>[f*b,a*.6,d]),g*.4,.03);t+=.178+.03*r()+(r()<.1?.12:0)}
 for(const a of[5.05,5.38])ping(o,a,[[1890,1,1.6],[3260,.8,1.2],[4870,.4,.8],[2440,.4,.7]],.95,.16);ping(o,6.15,[[760,.7],[1320,.5],[2890,.3]],.3,.035);return finish(room(o,.14,.8))},
tube(){const r=rng(6),D=7.4,o=buf(D);const tink=(a,g)=>{ping(o,a,[[3120,.8],[4710,.6],[6380,.4],[1450,.3]],g,.028)},bz=(a,b,g)=>add(o,a,b-a,t=>{const T=a+t,s=Math.sin(TAU*50*T);return g*gate(t,0,b-a,.006,.02)*(.5*Math.sign(s)*Math.pow(Math.abs(s),.3)*.4+.3*Math.sin(TAU*100*T)+.24*Math.sin(TAU*300*T+1)+.2*Math.sin(TAU*700*T)+.13*Math.sin(TAU*1100*T))});
 ping(o,.3,[[980,.8],[2100,.6]],.8,.012);tink(1.0,.6);bz(1.02,1.12,.6);tink(1.75,.7);bz(1.77,1.84,.6);tink(1.98,.5);bz(2,2.16,.7);tink(2.95,.75);bz(2.97,3.03,.6);tink(3.14,.5);bz(3.16,3.22,.6);tink(3.33,.8);bz(3.35,D,.42);return finish(room(o,.2,1.1))},
modem(){const r=rng(56),D=11.5,o=buf(D);add(o,0,1.0,t=>gate(t,0,.98)*.22*(Math.sin(TAU*350*t)+Math.sin(TAU*440*t)));const lo=[697,770,852,941],hi=[1209,1336,1477];'4801726'.split('').forEach((c,i)=>{const n=c==='0'?[3,1]:[(+c-1)/3|0,(+c-1)%3];add(o,1.08+i*.125,.08,t=>gate(t,0,.075,.003,.004)*.3*(Math.sin(TAU*lo[n[0]]*t)+Math.sin(TAU*hi[n[1]]*t)))});
 add(o,2.3,.75,t=>gate(t,0,.72)*.16*(Math.sin(TAU*400*t)+Math.sin(TAU*450*t)));let s=1;add(o,3.45,1.5,t=>{const k=Math.floor(t/.45)%2?-1:1;return gate(t,0,1.46)*.42*k*Math.sin(TAU*2100*t)});
 add(o,5.0,.5,t=>gate(t,0,.48)*.34*Math.sin(TAU*(Math.floor(t*150)%2?1180:980)*t));add(o,5.55,.55,t=>gate(t,0,.52)*.34*Math.sin(TAU*(Math.floor(t*90)%2?1850:1650)*t));
 add(o,6.15,.42,t=>gate(t,0,.4)*.24*(Math.sin(TAU*1200*t)+Math.sin(TAU*2400*t)));add(o,6.6,.5,t=>gate(t,0,.48,.01,.02)*.12*[150,450,750,1050,1500,2100,2550,3000,3450].reduce((a,f,i)=>a+Math.cos(TAU*f*t+i*i),0));
 const N=noise(D,r),a=bp(N,1800,.9),b=bp(N,900,2.5),c=bp(N,2700,2);for(let i=0;i<o.length;i++){const t=i/SR;o[i]+=1.1*a[i]*gate(t,7.2,8.5,.01,.02)*(1+.4*Math.sign(Math.sin(TAU*18*t)))+gate(t,8.56,D-.12,.01,.1)*(1.25*a[i]+.5*b[i]+.4*c[i]);if(t>8.5&&t<8.56)o[i]=.4*Math.sin(TAU*1800*t)}return finish(bp(bp(o,250,.7,'hp'),3700,.7,'lp'),.6)},
latch(){const r=rng(71),D=9,o=buf(D),x=buf(D);const jing=(at,n,g)=>{for(let k=0;k<n;k++){const f=2600+r()*3800;ping(o,at+k*.045+r()*.05,[[f,1],[f*1.47,.6],[f*2.09>10500?9800:f*2.09,.3]],g*(.4+.6*r()),.035)}};
 jing(.5,7,.22);jing(1.35,3,.1);for(let k=0;k<5;k++)ping(o,2.15+k*.055,[[2300+140*k,.6],[4100,.5],[6200,.3]],.3,.008);
 thump(o,3.2,210,.5,.02,r);ping(o,3.2,[[1150,.8],[2480,.6],[3900,.3]],.6,.022);ping(o,3.29,[[890,.7],[1900,.5]],.45,.02);
 let p=0;add(x,4.1,1.1,t=>{const u=t/1.1,f=70+85*sm(u);p+=f*(1+.12*(r()-.5))/SR;if(p>=1){p-=1;return .16*sm(u/.2)*sm((1-u)/.3)*(.5+r())}return 0});for(const[f,q]of[[620,10],[1310,12],[2100,12]])mix(o,bp(x,f,q),6);
 thump(o,6.35,74,.85,.07,r);const w=bp(noise(.5,r),260,.8);for(let i=0;i<w.length;i++){const k=Math.round(6.1*SR)+i;o[k]+=w[i]*.35*sm(i/SR/.22)*Math.exp(-Math.max(0,i/SR-.25)/.05)}
 ping(o,7.15,[[1020,.8],[2230,.5]],.24,.018);thump(o,7.16,160,.2,.02,r);return finish(squash(room(o,.42,1.6),2.2),.75)}
};
// short-time Fourier transform; returns [columns][rows] of level 0..1, low notes first
function sono(x,cols=300,rows=72,top=8000){const n=1024,re=new Float32Array(n),im=new Float32Array(n),out=[],hop=(x.length-n)/(cols-1);const win=Float32Array.from({length:n},(_,i)=>.5-.5*Math.cos(TAU*i/(n-1)));let mx=1e-9;
 for(let c=0;c<cols;c++){const s=Math.round(c*hop);for(let i=0;i<n;i++){let j=0,k=i;for(let b=0;b<10;b++){j=j<<1|k&1;k>>=1}re[j]=x[s+i]*win[i];im[j]=0}for(let L=2;L<=n;L*=2){const a=-TAU/L;for(let i=0;i<n;i+=L)for(let k=0;k<L/2;k++){const wr=Math.cos(a*k),wi=Math.sin(a*k),p=i+k,q=p+L/2,tr=re[q]*wr-im[q]*wi,ti=re[q]*wi+im[q]*wr;re[q]=re[p]-tr;im[q]=im[p]-ti;re[p]+=tr;im[p]+=ti}}
 const col=new Float32Array(rows);for(let r=0;r<rows;r++){const f=u=>120*Math.pow(top/120,u),a=Math.max(1,Math.floor(f(r/rows)*n/SR)),b=Math.max(a+1,Math.ceil(f((r+1)/rows)*n/SR));let m=0;for(let k=a;k<b;k++)m=Math.max(m,re[k]*re[k]+im[k]*im[k]);col[r]=m;mx=Math.max(mx,m)}out.push(col)}
 return out.map(c=>c.map(v=>Math.max(0,1+Math.log10(v/mx+1e-12)/5.2)))}
const api={SR,V,sono};if(typeof module!=='undefined')module.exports=api;else root.Voices=api})(this);
