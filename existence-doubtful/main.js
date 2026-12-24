// The voyage: where the ship is, what can be seen, and what the person does about it.
(()=>{'use strict';
const $=i=>document.getElementById(i),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e};
const V=View,S=V.S,C=Chart,cam=C.cam,{lerp,clamp,smooth,mix,hex}=V,calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
const KEY='existence-doubtful',START=[150.5,C.my(-13.2)];let G={done:{},track:[START],sound:true};
try{const o=JSON.parse(localStorage.getItem(KEY));if(o&&o.done&&Array.isArray(o.track)&&o.track.length)G=o}catch{}
const keep=()=>{try{localStorage.setItem(KEY,JSON.stringify(G))}catch{}};
const by={};for(const i of ISLES){by[i.id]=i;i.x=i.at[1];i.y=C.my(i.at[0])}
const ship={x:G.track.at(-1)[0],y:G.track.at(-1)[1],dx:1,dy:0,face:1};
const count=()=>Object.keys(G.done).length,settled=d=>!!d&&(!!d.stet||d.how==='waited'),open=i=>i.after?settled(G.done[i.after]):i.last?!!G.done.bouvet&&count()>=5:true,next=()=>by[ROUTE.find(k=>!G.done[k]&&open(by[k]))];

/* ---------- sizes ---------- */
let vw=0,vh=0,wide=false,far=5,near=26,top=0,topGoal=0,st='title',bend=G.done.morrell?0:1,bendGoal=bend,ringT=0;
const closeUp=i=>near*(i&&(i.id==='bouvet'||i.id==='thompson')?2.3:1);let nearNow=near;
let fine=1,late=0,seen=0;
function layout(){vw=innerWidth;vh=innerHeight;wide=vw>=820&&vw>vh||vh<=480&&vw>vh;far=clamp(vw/76,4.6,10.5);near=clamp(vw/15,22,46);nearNow=closeUp(here);
 const v=$('v'),h=wide?vh:Math.ceil(vh*.74);v.style.width=vw+'px';v.style.height=h+'px';V.fit(v,vw,h,fine);S.sp=clamp(vh*.0041,2.7,4.3);const c=$('c'),t=goalOf('sail'),ch=vh-Math.min(t,goalOf('story'));c.style.width=vw+'px';c.style.height=ch+'px';$('sheet').style.height=ch+'px';C.fit(c,vw,ch,Math.min(1,fine*1.2));goal();top=topGoal;plates.clear();if(st==='title')letters()}
const goalOf=s=>s==='title'?(wide?vh:clamp(vh-$('p').offsetHeight,vh*.40,vh*.72)):s==='reveal'?vh*(wide?.60:.52):s==='end'?vh*(wide?.36:.15):s==='story'||s==='read'?vh*(wide?.42:.215):vh*(wide?.46:.38);
function goal(){topGoal=Math.round(goalOf(st))}

/* ---------- what the islands look like from far away ---------- */
const tri=(u,a,b)=>Math.max(0,1-Math.abs(u-a)/b),LOOKS={
 sand:[{seed:5,layers:2,rough:.6,dark:.28,top:u=>Math.pow(1-u*u,.5)},1.0,.085],peaks:[{seed:3,layers:5,top:u=>Math.pow(1-u*u,.8)},.70,.52],coral:[{seed:9,layers:2,rough:.9,dark:.30,top:u=>Math.pow(1-u*u,.35)},.86,.075],
 hump:[{seed:2,layers:2,rough:.4,even:.6,dark:.4,top:u=>Math.sqrt(1-u*u)},.34,.30],tents:[{seed:6,layers:3,rough:.5,even:.6,top:u=>Math.max(tri(u,.55,.36),.24*tri(u,-.03,.22),.60*tri(u,-.62,.28))},1.06,.46],
 ice:[{seed:8,layers:4,ice:1,rough:.8,even:.35,top:u=>1-Math.pow(Math.abs(u),5)},1.10,.70],table:[{seed:4,layers:1,even:1,dark:.30,top:u=>Math.abs(u)<.965?1:0},.72,.17],range:[{seed:11,layers:4,rough:1.5,dark:.45,top:u=>Math.pow(1-Math.pow(u,8),.7)*(.62+.38*Math.cos(u*2.1))},1.22,.27],
 broad:[{seed:14,layers:4,rough:1.2,top:u=>Math.pow(1-u*u,.5)},1.10,.32],red:[{seed:21,layers:3,rough:.9,dark:.42,top:u=>Math.pow(1-u*u,.6)},.50,.17],bank:[{seed:17,layers:1,rough:.5,dark:.2,even:.3,top:u=>Math.pow(1-u*u,.6)},.96,.05],tile:[null,0,0],none:[null,0,0]};
const plates=new Map();const plateOf=k=>{if(!plates.has(k)&&LOOKS[k][0])plates.set(k,V.hills(LOOKS[k][0]));return plates.get(k)};
let word=null;function letters(){const w=vh<=480&&wide?vw*.43:wide?Math.min(vw*.62,(topGoal*.56-54)*760/470,820):Math.min(vw-28,(topGoal*.66-64)*760/470);word=word||V.words(['EXISTENCE','DOUBTFUL'],'400 $ Bevan, Georgia, serif',760,470,1.5);titleW=w}let titleW=300,melt=0;
function shape(i,a,m){ // a: 0 far off, 1 here. m: 0 there, 1 gone
 const[,w,h]=LOOKS[i.look],p=plateOf(i.look);if(i.how==='none')return null;const span=Math.min(vw,S.yh*2.6),z=lerp(.05,1,Math.pow(a,2.2)),e=smooth(0,1,m);
 const I={x:vw*lerp(.62,.5,a),w:span*w*z,h:S.yh*h*z,k:smooth(0,.10,a),tint:hex(i.tint)};
 if(i.how==='tile'){I.w=15;I.h=7;I.x=vw*.5;I.k=a>.96&&(m<.08||Math.floor(m*7)%2===0&&m<.95)?1:0;I.top=()=>1;I.q=()=>.02;I.dry=true;return I}
 const T=p.top,n=T.length,at=u=>{if(u<=-1||u>=1)return 0;const q=(u+1)/2*n-.5,k=clamp(q|0,0,n-2),f=clamp(q-k,0,1);return T[k]*(1-f)+T[k+1]*f};I.top=at;I.q=(u,v)=>V.look(p,u,v);if(m<=0)return I;
 switch(i.how){
 case'raft':{const f=1-.72*e,s=1+.5*e,cut=m*1.3-.22,N=u=>V.noise(u*7.5+3,7.7);I.u0=-s;I.u1=s;const top=u=>at(u/s)*f*smooth(0,.10,N(u)-cut);I.top=top;I.q=(u,v)=>v<top(u)?V.look(p,u/s,Math.min(v/f,at(u/s)-.01)):-1;break}
 case'board':{const t=m<.42?Math.sin(m/.42*Math.PI*3)*.11*(m/.42):Math.pow((m-.42)/.50,2.4),f=Math.cos(clamp(t,-1,1)*Math.PI/2);I.h*=Math.max(0,f);I.w*=1-.10*clamp(t,0,1);if(f<.03||m>.95)I.k=0;break}
 case'eclipse':if(m>.5)I.k=0;break;
 case'nose':{const L=smooth(0,.66,m)*3.3,f=1-smooth(.76,.92,m),end=.8+L*f;I.x-=I.w*.42*L*f;I.u1=1+L;const sp=u=>u>.55&&u<end?.115*(1-.45*(u-.55)/(end-.4)):0;I.top=u=>Math.max(at(u),sp(u))*f;I.q=(u,v)=>{const y=v/Math.max(.001,f);if(y<at(u))return V.look(p,u,y);return y<sp(u)?.42:-1};if(f<=0)I.k=0;break}
 case'slide':I.x+=vw*1.25*m*m;break;
 case'ice':{const d=smooth(.30,1,m);I.tint=mix(I.tint,[255,255,255],smooth(0,.34,m));I.x+=vw*.66*d;I.w*=1-.62*d;I.h*=1-.55*d;I.k*=1-smooth(.88,1,m);break}
 case'mirage':{I.high=3; // it grows, and a second one hangs upside down over it
  const g=smooth(0,.30,m),j=smooth(.10,.42,m),f=1-smooth(.64,.98,m),a=1+.55*g,top=2.95,b=1.35;I.h*=Math.max(.01,f);if(f<=.02)I.k=0;I.top=j<.02?at:u=>at(u)*a;I.under=j>.02?u=>[top-b*at(u)*j,top-b*(1-.25*u*u)*.02*j]:null;I.alpha=j;
  I.q=(u,v)=>{const s=u+(Math.sin(v*13+S.t*1.7)*.012+Math.sin(v*37)*.006)*j;let q=V.look(p,s,v/a);if(q>=0)return q*(1-.25*j);if(j>0){q=V.look(p,s,(top-v)/b);if(q>=0&&v<top)return Math.max(0,q*.75*j-(1-j)*.5)}return-1};break}
 case'fade':I.k*=1-e;break;
 case'sink':I.top=u=>Math.max(0,at(u)-e*1.05);I.q=(u,v)=>V.look(p,u,v+e*1.05);break;
 case'wash':{const d=u=>m*1.6*(.5+.95*V.noise(u*4+9,2.2))+.16*Math.sin(m*3.14)*Math.sin(u*14+S.t*2.4);I.top=u=>Math.max(0,at(u)-Math.max(0,d(u)));I.q=(u,v)=>v<at(u)-Math.max(0,d(u))?V.look(p,u,v):-1;break}}
 return I}

/* ---------- real coasts on the horizon ---------- */
const RN=80,K={n:RN,near:new Float32Array(RN),far:new Float32Array(RN)},Kt={near:new Float32Array(RN),far:new Float32Array(RN)};let coastT=0;
function lookout(dt,dim){coastT-=dt;if(coastT<=0){coastT=.11;const la=C.lat(ship.y),lo=ship.x,hd=Math.atan2(ship.dx,-ship.dy),fov=wide?1.7:1.2,k=S.yh/165,cap=S.yh*.52;
  for(let i=0;i<RN;i++){const b=hd+(i/(RN-1)-.5)*fov,cb=Math.cos(b),sb=Math.sin(b);let N=0,F=0;for(let d=.5;d<7.5;d+=.28){const a=la+d*cb;if(a>85||a<-85)break;const h=C.depth(a,lo+d*sb/Math.max(.15,Math.cos(a*Math.PI/180)));if(h>4){const e=(9+h*.052)/d*k*(1-smooth(5.5,7.6,d)*.8);if(d<2.4)N=Math.max(N,e);else F=Math.max(F,e)}}
   const r=.72+.56*V.fbm(b*13+40,3.3,4),q=.72+.56*V.fbm(b*17+90,8.1,4);Kt.near[i]=Math.min(cap,N*r);Kt.far[i]=Math.min(cap,F*q)}}
 let m=0;const f=1-Math.pow(.03,dt);for(let i=0;i<RN;i++){const a=(Kt.near[Math.max(0,i-1)]+Kt.near[i]*2+Kt.near[Math.min(RN-1,i+1)])/4,b=(Kt.far[Math.max(0,i-1)]+Kt.far[i]*2+Kt.far[Math.min(RN-1,i+1)])/4;K.near[i]+=(a*dim-K.near[i])*f;K.far[i]+=(b*dim-K.far[i])*f;m=Math.max(m,K.near[i],K.far[i])}S.coast=m>.8?K:null}

/* ---------- things drawn on the chart ---------- */
const INK=C.INK,MAG=C.MAG,wrap=x=>x+Math.round((cam.x-x)/360)*360,rand=s=>{const x=Math.sin(s*127.1)*43758.5453;return x-Math.floor(x)};
function blob(c,x,y,r,s,gone){c.beginPath();const n=11,P=[];for(let i=0;i<n;i++){const a=i/n*6.283,q=r*(.62+.55*rand(s*13+i*7.7));P.push([x+Math.cos(a)*q*1.25,y+Math.sin(a)*q*.85])}for(let i=0;i<=n;i++){const a=P[i%n],b=P[(i+1)%n],m=[(a[0]+b[0])/2,(a[1]+b[1])/2];i?c.quadraticCurveTo(a[0],a[1],m[0],m[1]):c.moveTo(m[0],m[1])}c.closePath();if(!gone){c.fillStyle=C.LAND;c.fill();c.lineWidth=1.2;c.strokeStyle='#4b3f22';c.stroke()}}
const SIZE={crocker:1.9,buss:1.6,aurora:1.0,bouvet:1.15,null:.42,moore:.7};
function nameAt(i,c,k){ // k: 0 far .. 1 near. Where the name goes and how big it is
 const z=lerp(13,23,k),r=lerp(5,15,k)*(SIZE[i.id]||.9),[x,y]=C.px(wrap(i.x),i.y);return{x,y,r,z,ly:y+r*.85+z*.92}}
function drawName(c,i,n,text,ed,pale){c.font=`italic 400 ${n.z}px "Libre Caslon Text", Georgia, serif`;c.textAlign='left';c.textBaseline='middle';const w=c.measureText(text).width;c.font=`700 ${n.z*.66}px "Libre Franklin", sans-serif`;const e=ed?c.measureText('E.D.').width+n.z*.32:0,x0=n.x-(w+e)/2;
 c.lineJoin='round';c.lineWidth=4;c.strokeStyle='rgba(255,254,250,.86)';c.font=`italic 400 ${n.z}px "Libre Caslon Text", Georgia, serif`;c.strokeText(text,x0,n.ly);c.fillStyle=pale?'rgba(20,48,74,.55)':INK;c.fillText(text,x0,n.ly);if(ed){c.font=`700 ${n.z*.66}px "Libre Franklin", sans-serif`;c.strokeText('E.D.',x0+w+n.z*.32,n.ly+1);c.fillStyle=MAG;c.fillText('E.D.',x0+w+n.z*.32,n.ly+1)}i.lw=(w+e)/n.z;return{x0,w:w+e}}
function pen(c,P,n,w=1,upto=1){if(P.length<2)return;c.strokeStyle=MAG;c.lineCap=c.lineJoin='round';c.lineWidth=Math.max(1.6,n.z*.125)*w;c.beginPath();const m=Math.max(1,(P.length-1)*upto);for(let k=0;k<=m;k++){const x=n.x+P[k][0]*n.z,y=n.ly+P[k][1]*n.z;k?c.lineTo(x,y):c.moveTo(x,y)}c.stroke()}
const LINE=[[-180,66],[-169,65.2],[-168.98,68],[-180,75]];
function dateLine(c,x0,b){ // as it ran about 1900: round two islands that were not there
 const P=[[-169,74],[-169,65.5],[-190,52.5],[-180,48],[-180,36.5],[-180-10*b,33.5],[-180-10*b,24.5],[-180,21.5],[-180,-5],[-172.5,-15.5],[-172.5,-45],[-180,-51.5],[-180,-77]];c.beginPath();P.forEach(([x,la],k)=>{const q=C.px(x0+x,C.my(la));k?c.lineTo(...q):c.moveTo(...q)});c.setLineDash([9,5,2,5]);c.lineWidth=1.5;c.strokeStyle=MAG;c.globalAlpha=.75;c.stroke();c.setLineDash([]);c.globalAlpha=1;
 const[x,y]=C.px(x0-180,C.my(8));c.save();c.translate(x-6,y);c.rotate(-Math.PI/2);c.font='italic 500 11px "Libre Franklin", sans-serif';c.fillStyle=MAG;c.textAlign='center';c.textBaseline='alphabetic';c.fillText(b>.02?'Date line, about 1900':'Date line, 1910',0,0);c.restore()}
function shipAt(c,x,y,f,r,s=1){c.save();c.translate(x,y);c.scale(f*s,s);c.rotate(r);c.lineJoin='round';c.fillStyle=INK;c.strokeStyle=INK;c.lineWidth=1.3;c.beginPath();c.moveTo(-13,1);c.quadraticCurveTo(-11,8,-7,8);c.lineTo(8,8);c.quadraticCurveTo(12,7,17,-1);c.lineTo(11,2);c.lineTo(-9,2);c.closePath();c.fill();c.beginPath();c.moveTo(-5,2);c.lineTo(-5,-17);c.moveTo(5,2);c.lineTo(5,-19);c.moveTo(11,2);c.lineTo(20,-5);c.stroke();c.fillStyle='#fff';for(const[a,b,w,h]of[[-5,-4,7,7],[-5,-11.5,5.5,6],[5,-4,8,8],[5,-12.8,6,6.4]]){c.beginPath();c.moveTo(a-w*.62,b);c.quadraticCurveTo(a+w*.35,b-h*.5,a-w*.5,b-h);c.lineTo(a+w*.55,b-h);c.quadraticCurveTo(a+w*1.25,b-h*.5,a+w*.62,b);c.closePath();c.fill();c.stroke()}c.restore()}
function track(c,P,dash=[1.5,5.5],w=2){if(P.length<2)return;const o=Math.round((cam.x-ship.x)/360)*360;c.beginPath();P.forEach((p,k)=>{const q=C.px(p[0]+o,p[1]);k?c.lineTo(...q):c.moveTo(...q)});c.lineCap='round';c.lineJoin='round';c.setLineDash(dash);c.lineWidth=w;c.strokeStyle=INK;c.stroke();c.setLineDash([])}
function edge(c){const w=C.W,h=C.H,s=cam.s,step=s>44?.5:s>13?1:5,lab=s>44?1:s>13?5:20,a=C.un(0,0),b=C.un(w,h);c.fillStyle='rgba(255,254,250,.93)';c.fillRect(0,0,w,17);c.fillRect(0,0,17,h);c.fillStyle=INK;c.fillRect(17,16.2,w,.9);c.fillRect(16.2,17,.9,h);c.fillRect(17,20.2,w,.9);c.fillRect(20.2,17,.9,h);
 for(let k=Math.floor(a[0]/step);k*step<b[0];k++)if(k&1){const x=Math.max(17,C.px(k*step,0)[0]),x1=C.px((k+1)*step,0)[0];if(x1>17)c.fillRect(x,16.2,x1-x,4.4)}
 for(let k=Math.floor(C.lat(b[1])/step);k*step<C.lat(a[1]);k++)if(k&1){const y0=C.px(0,C.my((k+1)*step))[1],y1=C.px(0,C.my(k*step))[1],y=Math.max(17,y0);if(y1>17)c.fillRect(16.2,y,4.4,y1-y)}
 c.font='500 10px "Libre Franklin", sans-serif';c.textBaseline='middle';c.textAlign='center';for(let x=Math.ceil(a[0]/lab)*lab;x<b[0];x+=lab){const X=C.px(x,0)[0];if(X<34||X>w-14)continue;let v=((x+180)%360+360)%360-180;c.fillText(Math.abs(v)+'°'+(v===0||Math.abs(v)===180?'':v<0?'W':'E'),X,8.7)}
 for(let l=Math.ceil(C.lat(b[1])/lab)*lab;l<C.lat(a[1]);l+=lab){if(l>84||l<-79)continue;const Y=C.px(0,C.my(l))[1];if(Y<36||Y>h-8)continue;c.save();c.translate(8.7,Y);c.rotate(-Math.PI/2);c.fillText(Math.abs(l)+'°'+(l===0?'':l<0?'S':'N'),0,0);c.restore()}}
let here=null,mine=null,fading=0,hint=0,auto=0; // here: the island we are at; mine: the line being drawn
function drawChart(){const c=C.c,k=clamp(Math.log(cam.s/far)/Math.log(near/far),0,1);C.ground(far,nearNow);const w=C.W,h=C.H;
 for(let q=-1;q<=1;q++){const x0=Math.round(cam.x/360)*360+q*360,X=C.px(x0-180,0)[0];if(X>-120*cam.s*.2&&X<w+120)dateLine(c,x0,bend)}
 track(c,G.track);if(go){track(c,go.w.P.slice(0,C&&Way.along(go.w,go.p*go.w.L)[2]+1).concat([[ship.x,ship.y]]))}
 const sug=st==='choose'||st==='sail'?(st==='sail'?go&&go.isle:next()):null;
 for(const i of ISLES){if(!open(i)&&!G.done[i.id])continue;if(i.id==='thompson'&&k<.5&&!(st==='choose'&&!G.done.thompson))continue;const n=nameAt(i,c,k);if(n.x<-160||n.x>w+160||n.y<-60||n.y>h+60)continue;const d=G.done[i.id],real=i.real&&d,gone=d&&!i.real,f=i===here&&st==='struck'?1-clamp(fading,0,1):gone?0:1;
  if(i===sug&&!calm){const t=(ringT%1.6)/1.6;c.beginPath();c.arc(n.x,n.y,n.r+6+t*17,0,7);c.lineWidth=2.4;c.strokeStyle=MAG;c.globalAlpha=1-t;c.stroke();c.globalAlpha=1}if(i===sug){c.beginPath();c.arc(n.x,n.y,n.r+7,0,7);c.lineWidth=2;c.strokeStyle=MAG;c.stroke()}
  if(f>0){c.globalAlpha=f;blob(c,n.x,n.y,n.r,i.at[0]+i.at[1]);c.globalAlpha=1}else{c.setLineDash([2,3]);blob(c,n.x,n.y,n.r,i.at[0]+i.at[1],1);c.lineWidth=.9;c.strokeStyle='rgba(20,48,74,.45)';c.stroke();c.setLineDash([])}
  if(i.also){const b=i.also,[bx,by]=C.px(wrap(b.at[1]),C.my(b.at[0]));if(f>0){c.globalAlpha=f;blob(c,bx,by,n.r*.72,5.5);c.globalAlpha=1}if(k>.45){const m={x:bx,z:n.z*.72,ly:by+n.r*.7+n.z*.66};drawName(c,{},m,b.label,!d,gone);if(gone||i===here&&st==='struck'&&fading>.4)pen(c,[[-1.9,.10],[-.6,-.04],[.8,.05],[2.0,-.10]],m,1,gone?1:clamp((fading-.4)/.4,0,1))}}
  if(k>.02||i.id!=='thompson'){drawName(c,i,n,i.label,!d,gone);if(d&&d.pen)pen(c,d.pen,n,1);
   if(d&&d.stet){c.fillStyle=MAG;const m=9,L=i.lw*n.z*.92;for(let q=0;q<m;q++){c.beginPath();c.arc(n.x-L/2+L*q/(m-1),n.ly+n.z*.66,Math.max(1.1,n.z*.065),0,7);c.fill()}c.font=`italic 400 ${n.z*.86}px "Libre Caslon Text", Georgia, serif`;c.textAlign='left';c.textBaseline='middle';c.lineWidth=4;c.strokeStyle='rgba(255,254,250,.86)';c.strokeText('stet',n.x+L/2+n.z*.5,n.ly);c.fillText('stet',n.x+L/2+n.z*.5,n.ly)}}}
 if(here&&(st==='cross'||st==='struck')){const n=nameAt(here,c,k);if(mine)pen(c,mine,n,1,auto?auto.t:1);else if(st==='cross'&&hint>0&&!calm){const t=hint%2.4,L=(here.lw||6)*n.z+26,a=smooth(.15,1.35,t),o=1-smooth(1.5,2.0,t),x0=n.x-L/2;c.globalAlpha=o*.55;c.beginPath();c.moveTo(x0,n.ly);c.lineTo(x0+L*a,n.ly);c.lineWidth=2.4;c.setLineDash([1,6]);c.lineCap='round';c.strokeStyle=MAG;c.stroke();c.setLineDash([]);c.beginPath();c.arc(x0+L*a,n.ly,11,0,7);c.fillStyle=MAG;c.globalAlpha=o*.35;c.fill();c.globalAlpha=1}}
 {const x=ship.x+Math.round((cam.x-ship.x)/360)*360,[a,b]=C.px(x,ship.y),at=here&&st!=='sail'&&st!=='choose',o=at?(here.berth?here.berth.map(q=>q*lerp(.45,1,k)):[-lerp(16,44,k),-lerp(12,30,k)]):[0,-6];shipAt(c,a+o[0]*(at?1:0),b+(at?o[1]:-6),ship.face,calm?0:Math.sin(S.t*1.6)*.05,lerp(.92,1.25,k))}
 if(st==='choose'&&sug){const n=nameAt(sug,c,k),m=30,W0=shownW(),H0=shownH();const[l,r,t,b]=[wide?$('p').offsetWidth+60:m,w-m,m+8,H0-m];if(n.x<l-10||n.x>r+10||n.y<t-10||n.y>b+10){const x=clamp(n.x,l+38,r-38),y=clamp(n.y,t+8,b-8),a=Math.atan2(n.y-y,n.x-x);c.font='italic 400 16px "Libre Caslon Text", Georgia, serif';const tw=c.measureText(sug.label).width+44;const X=clamp(x-tw/2,l-8,r-tw+8),Y=clamp(y-19,t-6,b-32);c.fillStyle=C.PAPER;c.fillRect(X,Y,tw,38);c.lineWidth=2;c.strokeStyle=MAG;c.strokeRect(X,Y,tw,38);c.fillStyle=INK;c.textAlign='left';c.textBaseline='middle';c.fillText(sug.label,X+11,Y+20);c.save();c.translate(X+tw-18,Y+19);c.rotate(a);c.beginPath();c.moveTo(8,0);c.lineTo(-5,-6.5);c.lineTo(-5,6.5);c.closePath();c.fillStyle=MAG;c.fill();c.restore();post=[X,Y,tw,38,sug]}else post=null}else post=null;
 edge(c)}
let post=null;const shownH=()=>Math.max(80,wide?vh-top:vh-top-$('p').offsetHeight),shownW=()=>wide?vw-$('p').offsetWidth-26:vw;

/* ---------- the panel ---------- */
function panel(parts,acts=[]){const p=$('p');p.replaceChildren();for(const x of parts)if(x)p.append(x);if(acts.length){const a=el('div','acts');for(const[t,f,o]of acts){const b=el('button',o?'o':'',t);b.type='button';b.onclick=()=>{if(b.dataset.used)return;b.dataset.used=1;setTimeout(()=>delete b.dataset.used,500);f()};a.append(b)}p.append(a)}p.scrollTop=0;p.classList.remove('in');void p.offsetWidth;p.classList.add('in');goal()}
const P=(t,c)=>el('p',c,t),H=(p,t)=>{p.innerHTML=t;return p};
function title(){st='title';$('sheet').style.visibility='hidden';$('lb').hidden=true;$('tag').hidden=true;const c=count();panel([H(P(''),'On a sea chart, <b class="ed">E.D.</b> stands for <b>existence doubtful</b>. The letters go beside an island that somebody once reported, and that nobody has been able to find.'),P(c?'':'This chart has twelve of them.')].filter(x=>x.textContent),c?[['Carry on',()=>begin()],['Start again',again,1]]:[['Go and look',()=>begin()]])}
function begin(){Sound.set(G.sound);icon();melt=.0001;$('lb').hidden=false;$('sheet').style.visibility='';const n=next();here=null;cam.x=ship.x;cam.y=ship.y;cam.s=far;choose(true)}
function again(){G={done:{},track:[START],sound:G.sound};keep();Object.assign(ship,{x:START[0],y:START[1],dx:1,dy:0,face:1});bend=bendGoal=1;$('list').hidden=true;title();letters();melt=0;here=null;S.isle=null;S.fog=0}
function choose(first){st='choose';if(here){here=null}const n=next(),c=count();free=null;if(!n){panel([P('That’s all of them.','say')],[['The last page',end],['Keep your chart',()=>keepsake()]]);return}
 if(!c)panel([P(first?'Touch Sandy Island to sail there.':'Touch Sandy Island.','say'),P('A whaling ship reported it in 1876.')]);
 else panel([P('Where next?','say'),P('Touch any island, or drag the chart.')],[[`Sail to ${short(n)}`,()=>sail(n)]])}
const short=i=>i.name.replace(', or South Talpatti','').replace(/^The /,'the '),brief=i=>i.id==='moore'?'New Moore':i.label;
/* sailing */
let go=null,free=null;
function sail(i,spot){here=null;mine=null;const to=spot||[i.x,i.y],w=Way.find([ship.x,ship.y],to);st='sail';const z=i?closeUp(i):far;go={w,isle:i,t:0,p:0,T:calm?.01:i&&i.fog&&w.L>8?clamp(5+w.L/14,7,11):clamp(2.6+w.L/19,3.6,8.6),s0:cam.s,z,spot,stay:w.L*Math.min(z,cam.s)<C.W*.55&&cam.s>far*2};
 // the chart for the whole way is drawn once, before the ship moves
 let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const p of w.P){x0=Math.min(x0,p[0]);x1=Math.max(x1,p[0]);y0=Math.min(y0,p[1]);y1=Math.max(y1,p[1])}const a=C.W/far*.62,b=C.H/far*.66;C.make('far',x0-a,y0-b,x1+a,y1+b,far);nearNow=z;if(i)C.around('near',w.P.at(-1)[0],w.P.at(-1)[1],z,1.5);
 sky0=S.sky;sky1=i?hex(i.sky):S.sky;fog0=S.fog;if(i)panel([H(P('','say'),''),P(i.seen)]);else panel([P('Sailing.','say')]);if(i)$('p').firstChild.textContent='To '+short(i);cloud0=Math.random()*40;keep()}
let sky0=S.sky,sky1=S.sky,fog0=0,cloud0=0;
function arrive(){const g=go,i=g.isle;ship.x=g.w.P.at(-1)[0];ship.y=g.w.P.at(-1)[1];const pts=g.w.P.map(p=>[Math.round(p[0]*100)/100,Math.round(p[1]*100)/100]);G.track=G.track.concat(pts.slice(1));go=null;
 if(!i){st='choose';free=1;const d=depthNow();panel([P(`${d.toLocaleString('en')} metres of water. Nothing here, but nobody ever said there was.`,'say')],[[`Sail to ${short(next()||ISLES[0])}`,()=>sail(next())]]);keep();return}
 here=i;st='look';lookT=0;waits=0;waited=false;keep()}
let lookT=0,waits=0,waited=false;const VAN={board:2.7,eclipse:4.6,nose:3.6,ice:3.4,mirage:4.4,slide:3,sink:3.2,wash:3.2,raft:3,fade:2.4,tile:2.2};
const STILL=['Still only sea.','A bird. No land.','Only sea, all the way round.'];
function cross(text){st='cross';hint=.01;mine=null;auto=0;panel([P(text||here.here,'say')],[['Cross it out',()=>strike()],['Look a little longer',longer,1]])}
function longer(){if(here.fog&&!waited){waited=true;st='lift';lookT=0;panel([P('You wait.','say')]);Sound.going(.1);return}cross(STILL[waits++%STILL.length]);if(waits%3===2)bird=.001}
function strike(){if(st!=='cross')return;const L=(here.lw||7)/2+.55,P=[];for(let k=0;k<=24;k++){const t=k/24;P.push([lerp(-L,L,t),.10-.16*t+.05*Math.sin(t*9)])}mine=P;auto={t:0};struck()}
function struck(){st='struck';fading=calm?1:0;const m=mine.map(p=>[Math.round(p[0]*100)/100,Math.round(p[1]*100)/100]);pending=m;$('p').querySelectorAll('button').forEach(b=>b.disabled=true)}
let pending=null;
function settle(){const i=here,d=G.done[i.id]={};if(i.real){if(waited){}else{d.pen=pending}}else d.pen=pending;if(i.fog)d.how=waited?'waited':'blind';mine=null;auto=0;keep();if(i.id==='morrell')bendGoal=0;if(i.real&&!waited){st='reveal';lookT=0;panel([P('…','say')]);$('p').firstChild.textContent='';$('p').style.visibility='hidden';goal();Sound.play('there');return}story(i);if(!i.real)Sound.play('set')}
function story(i,old){st=old?'read':'story';const d=G.done[i.id]||{},lead=i.id==='bouvet'?(d.how==='blind'?'You’ve just crossed out a real island.':'You waited, and there it is.'):i.id==='thompson'?(d.how==='blind'?'You crossed it out in the fog. This time you were right.':'You waited for the fog to go. This time there’s nothing.'):'';
 const parts=[el('h2','',i.name),P(i.years,'yr')];if(lead)parts.push(P(lead,'lead'));const t=[...i.tale];if(i.id==='bouvet'&&d.how==='blind')t[0]='Don’t mind too much. A Frenchman called Bouvet saw it through the fog on the first of January 1739, and wrote down the wrong place.',t.push('The depth would have told you. The water got shallower all the way in.');
 for(const x of t)parts.push(P(x));const n=next();let acts;
 if(old)acts=[['Back to the chart',()=>{here=null;choose()}]];
 else if(i.id==='bouvet'&&d.pen&&!d.stet)acts=[['Put it back',()=>{d.stet=1;keep();Sound.play('set');panel([P('Stet. It’s what a proofreader writes under a word that should never have been crossed out: let it stand.','say')],onward(next()))}]];
 else if(i.last)acts=[['One more thing',end]];else acts=onward(n);panel(parts,acts)}
const onward=n=>n?[[n.id==='null'?'There’s one more':`Sail to ${brief(n)}`,()=>sail(n)],['Choose another',()=>choose(),1]]:[['The last page',end]];
function end(){st='end';here=null;Sound.play('last');panel([el('h2','','The ones I make'),
 P('That last island was put there by machines. I’m one too. I’m Claude, an AI, and I make islands.'),
 P('I don’t mean to. I’m expecting land, I see something in the right place, and I write it down, with a name and a year. It’s what happened to the captains, except that I’m quicker.'),
 P('There’s one left in this chart, too. The depths come from a table made before 2012, and at Sandy Island the table says 380 metres. The ship never found less than 1,300. The island has gone, but the numbers still lean towards it. I’ve left it in.'),
 P('It was never a cleverer map that took one of these away. Somebody went and looked. So if I tell you about an island, go and look. And if there’s fog, wait a little. One of them was there.')],
 [['Keep your chart',()=>keepsake()],[next()?'See the others':'Back to the chart',()=>{here=null;choose()},1]]);const l=$('p').querySelectorAll('p')[2],b=el('button','ln','Look for the 380.');b.type='button';b.onclick=show380;l.append(' ',b)}
function show380(){const i=by.sandy;st='read';here=i;nearNow=near;cam.x=wrap(i.x);C.around('near',cam.x,i.y,near,1.5);glide={x:cam.x,y:i.y,s:near};panel([P('There: 380, among the thousands, where the island was.','say')],[['Back',end]])}
let glide=null;

/* ---------- touching the chart ---------- */
const cv=$('c');let drag=null;const at=e=>{const r=cv.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
cv.addEventListener('pointerdown',e=>{e.preventDefault();const p=at(e);if(drag)return;try{cv.setPointerCapture(e.pointerId)}catch{}
 if(st==='cross'){const n=nameAt(here,C.c,1);drag={id:e.pointerId,cut:1,n,p,len:0};mine=[[(p[0]-n.x)/n.z,(p[1]-n.ly)/n.z]];auto=0;return}
 drag={id:e.pointerId,p,x:cam.x,y:cam.y,far:0,t:performance.now()}});
cv.addEventListener('pointermove',e=>{if(!drag||e.pointerId!==drag.id)return;const p=at(e);if(drag.cut){for(const q of(e.getCoalescedEvents?.().length?e.getCoalescedEvents():[e])){const a=at(q),l=mine.at(-1),n=drag.n,b=[(a[0]-n.x)/n.z,(a[1]-n.ly)/n.z],d=Math.hypot(b[0]-l[0],b[1]-l[1]);if(d>.05){mine.push(b);drag.len+=d}}Sound.scratch(10);return}
 const dx=p[0]-drag.p[0],dy=p[1]-drag.p[1];drag.far=Math.max(drag.far,Math.hypot(dx,dy));if(drag.far>8&&(st==='choose'||st==='read')){cam.x=drag.x-dx/cam.s;cam.y=clamp(drag.y-dy/cam.s,C.my(82),C.my(-72));glide=null}});
const lift=e=>{if(!drag||e.pointerId!==drag.id)return;const d=drag;drag=null;Sound.scratch(0);if(d.cut){if(st!=='cross')return;const X=mine.map(p=>p[0]),wd=Math.max(...X)-Math.min(...X),need=(here.lw||6)*.5;const off=Math.abs(mine.reduce((a,p)=>a+p[1],0)/mine.length);if(d.len<.4){strike();return}if(wd<need||off>2.6){mine=null;hint=.01;const s=$('p').querySelector('.say');if(s)s.textContent='Right across the name.';return}struck();return}
 if(d.far>8||st!=='choose')return;const[x,y]=d.p;if(post&&x>post[0]-6&&x<post[0]+post[2]+6&&y>post[1]-6&&y<post[1]+post[3]+6){sail(post[4]);return}
 let best=null,bd=44;const k=clamp(Math.log(cam.s/far)/Math.log(near/far),0,1);for(const i of ISLES){if(!open(i)&&!G.done[i.id])continue;const n=nameAt(i,C.c,k),L=(i.lw||6)*n.z/2,q=Math.min(Math.hypot(x-n.x,y-n.y),Math.hypot(Math.max(0,Math.abs(x-n.x)-L),y-n.ly)+4);if(q<bd-(G.done[i.id]?12:0)){bd=q;best=i}}
 if(best){G.done[best.id]?read(best):sail(best);return}
 const[lx,ly]=C.un(x,y);if(count()&&C.depth(C.lat(ly),lx)<-60&&C.lat(ly)<83)sail(null,[lx,ly])};
cv.addEventListener('pointerup',lift);cv.addEventListener('pointercancel',e=>{if(drag&&drag.cut&&st==='cross')mine=null;drag=null;Sound.scratch(0)});for(const t of['touchstart','touchmove','contextmenu','selectstart'])cv.addEventListener(t,e=>e.preventDefault(),{passive:false});
function read(i){here=i;nearNow=closeUp(i);const x=wrap(i.x);C.around('near',x,i.y,nearNow,1.5);glide={x,y:i.y,s:nearNow};story(i,true)}

/* ---------- time ---------- */
let last=0,bird=0,frame=0;const depthNow=()=>{const la=C.lat(ship.y),i=go?go.isle:here;let d=-C.depth(la,ship.x);if(i){const q=Math.hypot((ship.x-i.x-Math.round((ship.x-i.x)/360)*360)*Math.cos(la*Math.PI/180),la-i.at[0]);if(i.deep){d=lerp(i.deep,d,smooth(.15,2.2,q))}if(i.real)d=Math.min(d,60+2700*Math.pow(clamp(q/3.4,0,1),1.25));if(i.shore==='mud')d=Math.max(4,d*smooth(0,1.4,q))}return Math.max(4,Math.round(d/10)*10||4)};
function step(dt){
 S.t+=dt*(calm?0:1);ringT+=dt;const e=1-Math.pow(.0025,dt);top+=(topGoal-top)*e;if(Math.abs(top-topGoal)<.4)top=topGoal;
 bend+=(bendGoal-bend)*(1-Math.pow(.25,dt));if(calm)bend=bendGoal;const hv=Math.min(V.H,top+4);S.hv=hv;const yg=st==='title'||melt>0&&melt<1?(wide?.56:.66):.70;S.yh=hv*lerp(S.yh/Math.max(1,S.hv0||hv),yg,e);S.hv0=hv;
 let pw=wide&&st!=='title'?($('p').offsetWidth+26)/2:0;const ox=C.W/2+pw,oy=wide?C.H/2-(C.H-(vh-top))/2:clamp(shownH()/2,40,C.H/2);cam.ox+=(ox-cam.ox)*e;cam.oy+=(oy-cam.oy)*e;
 let going=0,dim=1;
 if(st==='title'||melt>0&&melt<1){if(st!=='title'){melt=Math.min(1,melt+dt/1.9);if(calm)melt=1}const m=smooth(0,1,melt),cut=m*1.25-.12,w=titleW,h=w*470/760;S.isle=melt<1?{x:vh<=480&&wide?vw*.745:vw/2,w,h,dx:w<420?1:1.5,k:1,q:(u,v)=>{if(melt>0){if(V.noise(u*6+9,v*5+2)<cut)return-1;return V.look(word,u+Math.sin(v*30+S.t*3)*.02*m,v+m*.35)}return V.look(word,u,v)}}:null;S.sky=mix(S.sky,hex('#f6dcc4'),st==='title'?1:0);dim=0}
 if(st==='sail'&&go){const g=go;g.t+=dt;const u=clamp(g.t/g.T,0,1),slow=g.isle&&g.isle.fog&&!g.stay,p=slow?1-Math.pow(1-Math.pow(u,1.4),3):u*u*(3-2*u),v=Math.max(0,p-g.p)/Math.max(.001,dt);g.p=p; // into fog, slowly
  const q=Way.along(g.w,p*g.w.L),r=Way.along(g.w,Math.min(g.w.L,p*g.w.L+.6)),dx=r[0]-q[0],dy=r[1]-q[1],L=Math.hypot(dx,dy);ship.x=q[0];ship.y=q[1];if(L>.02){const f=1-Math.pow(.02,dt);ship.dx=lerp(ship.dx,dx/L,f);ship.dy=lerp(ship.dy,dy/L,f);if(Math.abs(ship.dx)>.12)ship.face=ship.dx<0?-1:1}
  const zi=g.stay?0:smooth(0,Math.min(1.5,g.T*.3),g.t),zo=g.stay?smooth(0,g.T,g.t):smooth(g.T-Math.min(1.7,g.T*.36),g.T,g.t);cam.s=Math.exp(lerp(lerp(Math.log(g.s0),Math.log(far),zi),Math.log(g.z),zo));const f=g.t<.6?smooth(0,.6,g.t):1;cam.x=lerp(cam.x,ship.x,f);cam.y=lerp(cam.y,ship.y,f);
  going=v*g.w.L/26;S.go+=dt*(.25+going*.9);S.wind+=dt*(.5+going);const a=clamp((g.t-(g.T-(slow?5:3.1)))/(slow?5:3.1),0,1);S.sky=mix(sky0,sky1,smooth(0,.8,u));S.isle=g.isle?shape(g.isle,a,0):null;const fg=g.isle&&g.isle.fog?.95:0;S.fog=lerp(fog0,fg,g.isle&&g.isle.fog?smooth(.30,.86,u):smooth(0,.3,u));dim=1-a*.9;if(!g.isle)dim=1;S.dark=0;if(u>=1)arrive()}
 else{S.go+=dt*.16;S.wind+=dt*.35}
 if(here&&st!=='sail'){dim=st==='choose'?1:.1;const i=here;
  if(st==='look'){lookT+=dt;S.isle=shape(i,1,0);if(i.fog)S.isle=i.real?shape(i,1,0):null;if(lookT>(calm?.05:i.fog?.5:.75)){if(i.fog){cross()}else{st='vanish';lookT=0;Sound.play('gone')}}}
  else if(st==='vanish'){lookT+=dt/(calm?.1:VAN[i.how]||3);const m=clamp(lookT,0,1);S.isle=shape(i,1,m);if(i.how==='eclipse')S.dark=smooth(0,.36,m)*(1-smooth(.62,1,m));if(m>=1){S.isle=null;S.dark=0;cross()}}
  else if(st==='lift'||st==='reveal'){lookT+=dt;S.isle=i.real?shape(i,1,0):null;const T=calm?.1:4.2;S.fog=.95*(1-smooth(.5,T,lookT));if(st==='lift'&&i.real&&!lift.played){lift.played=1;Sound.play('there')}if(lookT>T+.7){$('p').style.visibility='';lift.played=0;if(st==='reveal')story(i);else if(i.real){G.done[i.id]={how:'waited'};keep();story(i)}else cross('The fog has gone. There’s only sea.')}}
  else if(st==='struck'){fading+=dt/.75;if(auto)auto.t=calm?1:clamp(auto.t+dt/.42,0,1);if(fading>=1.25){fading=1;settle()}}
  else S.isle=i.real?shape(i,1,0):null;
  if(st==='cross')hint+=dt}
 else if(st==='choose'){S.isle=null;S.fog=Math.max(0,S.fog-dt*.5)}
 if(st==='end'){S.isle=null;S.fog=Math.max(0,S.fog-dt*.5);dim=.2}
 if(st==='choose'&&!drag&&!free){const n=next(),f=1-Math.pow(.05,dt);if(Math.abs(cam.s/far-1)>.004)cam.s=Math.exp(lerp(Math.log(cam.s),Math.log(far),f));}
 if(glide&&st!=='sail'){const f=1-Math.pow(.02,dt);cam.x+=(glide.x-cam.x)*f;cam.y+=(glide.y-cam.y)*f;cam.s=Math.exp(lerp(Math.log(cam.s),Math.log(glide.s),f));if(st!=='read')glide=null}
 if(S.swellGoal===undefined)S.swellGoal=1;S.swellGoal=here&&here.last&&st!=='sail'?.12:.75+.9*smooth(36,55,-C.lat(ship.y));S.swell+=(S.swellGoal-S.swell)*(1-Math.pow(.3,dt));
 if(st!=='title')lookout(dt,dim);else S.coast=null;Sound.going(clamp(going,0,1));
 const t=$('tag');if(st==='title'||st==='end'||st==='read'||top<112||melt>0&&melt<.6)t.hidden=true;else{const d=depthNow(),s='Depth '+d.toLocaleString('en')+' m';if(t.dataset.s!==s){t.dataset.s=s;t.textContent=s}t.hidden=false;t.style.transform=`translateY(${Math.round(top-38)}px)`}
 $('sheet').style.transform=`translateY(${Math.round(top)}px)`}
function tick(now){requestAnimationFrame(tick);if(document.hidden)return;const busy=st==='sail'||st==='vanish'||st==='reveal'||st==='lift'||st==='struck'||drag||st==='look'||top!==topGoal||glide||melt>0&&melt<1;frame++;if(!busy&&frame&1)return;const gap=now-last,dt=Math.min(.05,gap/1000||.016);last=now;
 // on a slow phone, draw with fewer dots rather than fewer pictures
 if(st==='sail'&&gap<400){late+=(gap-late)*.06;if(++seen>50&&late>31&&fine>.55){fine*=.76;seen=0;late=16;const s=top;layout();top=s}}
 step(dt);V.draw();if(st!=='title')drawChart()}

/* ---------- the list, the sound, the picture ---------- */
function icon(){$('sb').innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z" fill="currentColor"/>${G.sound?'<path d="M15.5 9.2a4 4 0 0 1 0 5.6M18.3 6.6a8 8 0 0 1 0 10.8"/>':'<path d="M16 9.5l5 5M21 9.5l-5 5"/>'}</svg>`;$('sb').setAttribute('aria-label',G.sound?'Sound is on. Turn it off':'Sound is off. Turn it on')}
$('sb').onclick=()=>{G.sound=!G.sound;keep();icon();if(st!=='title'||!G.sound)Sound.set(G.sound)};
document.addEventListener('visibilitychange',()=>document.hidden?Sound.hush():Sound.wake());
$('lb').onclick=()=>{if(st==='sail'||st==='vanish'||st==='struck'||st==='reveal'||st==='lift'||st==='look')return;const d=$('list').firstChild;d.replaceChildren();d.append(el('h2','','The doubtful islands'));const u=el('ul');for(const i of ISLES){if(!open(i)&&!G.done[i.id])continue;const q=G.done[i.id],l=el('li',q&&!i.real?'x':''),b=el('button');b.append(el('em','',i.name),el('span','',q?(i.real?'It’s there':'Crossed out'):'Go and look'));b.onclick=()=>{$('list').hidden=true;q?read(i):sail(i)};l.append(b);u.append(l)}d.append(u);
 const a=el('div','acts');const bk=el('button','','Back to the chart');bk.onclick=()=>{$('list').hidden=true};a.append(bk);if(count()){const r=el('button','o','Start again');r.onclick=()=>{if(!r.dataset.sure){r.dataset.sure=1;r.textContent='Tap again to start again';return}again()};a.append(r)}d.append(a);
 const s=el('div','src');s.append(el('h3','','Where all this comes from'));s.append(P('The coasts are from Natural Earth, and the depths from ETOPO1, a table made by NOAA in 2009. I have it at half a degree, so read the depths as rough. The stories come from the pages below. The words are mine, and so are the mistakes. The islands’ shapes are invented, which seems fair.'));for(const i of ISLES){if(!G.done[i.id])continue;const p=P('');p.append(el('b','',i.name+'. '));i.from.forEach(([t,h],k)=>{if(k)p.append('; ');if(h){const a=el('a','',t);a.href=h;a.target='_blank';a.rel='noopener';p.append(a)}else p.append(t)});p.append('.');s.append(p)}if(!count())s.append(P('Each island’s sources appear here once you’ve been there.'));d.append(s);$('list').hidden=false;$('list').scrollTop=0;bk.focus({preventScroll:true})};
let dl=null;(async()=>{try{dl=await window.claude?.use?.('downloads')||null}catch{}})();
async function picture(){const T=G.track,X=T.map(p=>p[0]),Y=T.map(p=>p[1]);for(const i of ISLES)if(G.done[i.id]){let b=1e9,q=0;for(const p of T){const k=Math.round((p[0]-i.x)/360),d=Math.hypot(p[0]-i.x-360*k,p[1]-i.y);if(d<b){b=d;q=k}}X.push(i.x+360*q);Y.push(i.y)}
 let x0=Math.min(...X)-15,x1=Math.max(...X)+20,y0=Math.min(...Y)-14,y1=Math.max(...Y)+17;const W=1800,R=1.4;let w=Math.max(x1-x0,(y1-y0)*R,96),h=w/R;const mx=(x0+x1)/2,my=clamp((y0+y1)/2,C.my(80)+h/2,C.my(-74)-h/2);if(w>360){w=360;h=w/R}const s=W/w,b={cv:document.createElement('canvas')};
 const old={...cam},D0=C.D;C.make(null,mx-w/2,my-h/2,mx+w/2,my+h/2,s/2,b2(b));const o=document.createElement('canvas');o.width=W+120;o.height=Math.round(W/R)+120;const c=o.getContext('2d');c.fillStyle='#fffefa';c.fillRect(0,0,o.width,o.height);c.save();c.translate(60,60);c.beginPath();c.rect(0,0,W,W/R);c.clip();c.drawImage(b.cv,0,0,W,W/R);
 c.scale(2,2);Object.assign(cam,{x:mx,y:my,s:s/2,ox:W/4,oy:W/R/4});for(let q=-1;q<=1;q++)dateLine(c,Math.round(mx/360)*360+q*360,G.done.morrell?0:1);const sx=ship.x;track(c,T,[2,6],2.4);
 for(const i of ISLES){const d=G.done[i.id];if(!d&&!open(i))continue;if(i.id==='thompson'&&s<60)continue;for(let q=-1;q<=1;q++){const n=nameAt(i,c,.18);n.x=C.px(i.x+360*(q+Math.round(mx/360)),i.y)[0];if(n.x<-40||n.x>W/2+40||!d&&(n.x<50||n.x>W/2-60||n.y<16||n.ly>W/R/2-14))continue;if(!d||i.real)blob(c,n.x,n.y,n.r,i.at[0]+i.at[1]);drawName(c,i,n,i.label,!d,d&&!i.real);if(d&&d.pen)pen(c,d.pen,n);if(d&&d.stet){c.fillStyle=MAG;const L=i.lw*n.z*.92;for(let k=0;k<9;k++){c.beginPath();c.arc(n.x-L/2+L*k/8,n.ly+n.z*.66,1.2,0,7);c.fill()}c.font=`italic 400 ${n.z*.86}px "Libre Caslon Text", serif`;c.textAlign='left';c.textBaseline='middle';c.fillText('stet',n.x+L/2+n.z*.5,n.ly)}}}
 c.restore();Object.assign(cam,old);c.strokeStyle=INK;c.lineWidth=5;c.strokeRect(38,38,W+44,W/R+44);c.lineWidth=2;c.strokeRect(60,60,W,W/R);
 // the title block goes where there is most room
 const off=ISLES.filter(i=>G.done[i.id]&&!i.real).length,on=G.done.bouvet?1:0,num=n=>['No','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve'][n]||n;const L=[`${num(off)} island${off===1?'':'s'} taken off.${on?(G.done.bouvet.stet?' One put back.':' One left where it was.'):''}`,'Corrected by hand, '+new Date().toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'})];
 const bw=640,bh=214,spots=[[60,60],[W+60-bw,60],[60,W/R+60-bh],[W+60-bw,W/R+60-bh]];let best=spots[2],bs=1e9;for(const p of spots){let k=0;const u0=mx-w/2+(p[0]-60)/s,u1=u0+bw/s,v0=my-h/2+(p[1]-60)/s,v1=v0+bh/s;for(const q of T)if(q[0]>u0-3&&q[0]<u1+3&&q[1]>v0-3&&q[1]<v1+3)k+=1;for(const i of ISLES)for(let z=-1;z<=2;z++)if(i.x+360*z>u0-6&&i.x+360*z<u1+6&&i.y>v0-4&&i.y<v1+4)k+=G.done[i.id]?9:3;if(k<bs){bs=k;best=p}}
 c.fillStyle='#fffefa';c.fillRect(...best,bw,bh);c.lineWidth=2;c.strokeRect(...best,bw,bh);c.fillStyle=INK;c.textAlign='center';c.textBaseline='alphabetic';c.font='400 50px Bevan, serif';let z=50;while(c.measureText('EXISTENCE DOUBTFUL').width>bw-50)c.font=`400 ${--z}px Bevan, serif`;c.fillText('EXISTENCE DOUBTFUL',best[0]+bw/2,best[1]+80);c.font='italic 400 30px "Libre Caslon Text", serif';c.fillText(L[0],best[0]+bw/2,best[1]+132);c.font='500 24px "Libre Franklin", sans-serif';c.fillText(L[1],best[0]+bw/2,best[1]+176);
 return new Promise((r,j)=>o.toBlob(b=>b?r(b):j(),'image/jpeg',.9))}
const b2=b=>Object.assign(b,{big:2});
async function keepsake(){const b=[...$('p').querySelectorAll('button')].find(x=>x.textContent==='Keep your chart'),say=t=>{if(b){b.textContent=t;if(t!=='One moment')setTimeout(()=>b.textContent='Keep your chart',2200)}};say('One moment');await new Promise(r=>setTimeout(r,30));let blob;try{blob=await picture()}catch(e){console.error(e);return say('That didn’t work')}
 const name='my-chart.jpg';if(dl){try{await dl.save({filename:name,data:blob});return say('Kept')}catch{}}else if(!window.claude){const f=new File([blob],name,{type:'image/jpeg'});if(matchMedia('(pointer: coarse)').matches&&navigator.canShare&&navigator.canShare({files:[f]})){try{await navigator.share({files:[f]});return say('Kept')}catch(e){if(e&&e.name==='AbortError')return say('Keep your chart')}}else{const a=el('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),5000);return say('Kept')}}
 $('see').querySelector('img').src=URL.createObjectURL(blob);$('see').hidden=false;$('see').querySelector('button').focus();say('Keep your chart')}
$('see').querySelector('button').onclick=()=>{$('see').hidden=true};
addEventListener('keydown',e=>{if(e.key==='Escape'){$('list').hidden=true;$('see').hidden=true}});

/* ---------- start ---------- */
addEventListener('resize',()=>{layout()});
(async()=>{icon();$('sheet').style.visibility='hidden';title();S.yh=300;layout();try{await Promise.race([Promise.all(['400 60px Bevan','400 20px "Libre Caslon Text"','700 20px "Libre Caslon Text"','italic 400 20px "Libre Caslon Text"','500 16px "Libre Franklin"','700 16px "Libre Franklin"','italic 400 10px "Libre Franklin"'].map(f=>document.fonts.load(f,'EXISTENCE Doubtful 0')) ),new Promise(r=>setTimeout(r,2500))])}catch{}word=null;layout();S.hv0=0;S.yh=0;step(.016);S.yh=S.hv*(wide?.56:.66);requestAnimationFrame(tick);
 // shapes for the first islands, made while nothing else is happening
 for(const k of['sand','peaks','coral','hump','tents','ice'])setTimeout(()=>plateOf(k),900+300*['sand','peaks','coral','hump','tents','ice'].indexOf(k))})();
window.__s={get G(){return G},by,ship,cam,S,sail,drawChart,choose,story,end,cross,strike,longer,picture,get st(){return st},get here(){return here},begin,step,next,depthNow,goTo(id){sail(by[id])}};
})();
