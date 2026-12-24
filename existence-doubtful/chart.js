// The chart: real coasts, real depths, and islands that somebody once reported.
const Chart=(()=>{'use strict';
const rad=Math.PI/180,clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t;
const my=lat=>-Math.log(Math.tan(Math.PI/4+clamp(lat,-80,84.9)*rad/2))/rad,lat=y=>(2*Math.atan(Math.exp(-y*rad))-Math.PI/2)/rad; // y grows downwards, in degrees of the equator
/* ---------- unpacking ---------- */
const V={};['!','#'].concat([...Array(89).keys()].map(i=>i+37).filter(c=>c!==92&&c!==96).map(c=>String.fromCharCode(c))).forEach((c,i)=>V[c]=i);
let at=0;const big=s=>{const v=V[s[at]]*7921+V[s[at+1]]*89+V[s[at+2]]-352484;at+=3;return v},one=s=>s[at]==='~'?(at++,big(s)):V[s[at++]]-44;
const GW=720,GH=360,Z=new Int16Array(GW*GH);at=0;for(let j=0;j<GH;j++)for(let i=0;i<GW;i++){const a=i?Z[j*GW+i-1]:j?Z[(j-1)*GW]:0,b=j?Z[(j-1)*GW+i]:a;Z[j*GW+i]=((a+b)>>1)+one(SEA.topo)}
const cell=(la,lo)=>{const j=clamp(Math.round((la+89.75)*2),0,GH-1),i=((Math.round((lo+179.75)*2)%GW)+GW)%GW;return Z[j*GW+i]*20};
function depth(la,lo){const y=clamp((la+89.75)*2,0,GH-1.001),x=(lo+179.75)*2,j=y|0,i=Math.floor(x),v=y-j,u=x-i,a=((i%GW)+GW)%GW,b=(a+1)%GW;return 20*((Z[j*GW+a]*(1-u)+Z[j*GW+b]*u)*(1-v)+(Z[(j+1)*GW+a]*(1-u)+Z[(j+1)*GW+b]*u)*v)}
const land=new Path2D();{at=0;const s=SEA.coast,q=SEA.q;while(at<s.length){const n=big(s);let x=big(s),y=big(s);land.moveTo(x*q,-y*q);for(let i=1;i<n;i++){x+=one(s);y+=one(s);land.lineTo(x*q,-y*q)}land.closePath()}}
// a line where the sea is so deep, as closed rings (marching squares)
function contour(level){const P=new Path2D(),L=level/20,G=(i,j)=>i<-1||i>GW||j<0||j>=GH?-9999:Z[j*GW+(i+GW)%GW]-L,X=i=>i/2-179.75,Y=j=>my(j/2-89.75),S=new Map(),E=new Map();
 const cut=(i,j,k,l)=>{const a=G(i,j),b=G(k,l),t=a===b?.5:clamp(a/(a-b),.02,.98);const x=X(lerp(clamp(i,-1,GW),clamp(k,-1,GW),t)),y=Y(lerp(clamp(j,0,GH-1),clamp(l,0,GH-1),t));return[x,y]};
 const seg=(a,b)=>{const ka=a[2],kb=b[2];let f=E.get(ka),g=S.get(kb);if(f&&g){E.delete(ka);S.delete(kb);if(f===g){P.moveTo(f.p[0][0],f.p[0][1]);for(const q of f.p)P.lineTo(q[0],q[1]);P.closePath()}else{f.p=f.p.concat(g.p);E.set(g.e,f);f.e=g.e}}else if(f){E.delete(ka);f.p.push(b);f.e=kb;E.set(kb,f)}else if(g){S.delete(kb);g.p.unshift(a);g.s=ka;S.set(ka,g)}else{const h={p:[a,b],s:ka,e:kb};S.set(ka,h);E.set(kb,h)}};
 for(let j=-1;j<GH;j++)for(let i=-2;i<=GW;i++){const a=G(i,j)>0,b=G(i+1,j)>0,c=G(i+1,j+1)>0,d=G(i,j+1)>0,k=a|b<<1|c<<2|d<<3;if(!k||k===15)continue;
  const B=()=>[...cut(i,j,i+1,j),`h${i},${j}`],R=()=>[...cut(i+1,j,i+1,j+1),`v${i+1},${j}`],T=()=>[...cut(i,j+1,i+1,j+1),`h${i},${j+1}`],W=()=>[...cut(i,j,i,j+1),`v${i},${j}`];
  ({1:()=>seg(W(),B()),2:()=>seg(B(),R()),3:()=>seg(W(),R()),4:()=>seg(R(),T()),5:()=>{seg(W(),T());seg(R(),B())},6:()=>seg(B(),T()),7:()=>seg(W(),T()),8:()=>seg(T(),W()),9:()=>seg(T(),B()),10:()=>{seg(B(),W());seg(T(),R())},11:()=>seg(T(),R()),12:()=>seg(R(),W()),13:()=>seg(R(),B()),14:()=>seg(B(),W())})[k]()}
 return P}
const C={shelf:contour(-200),slope:contour(-2500)};
/* ---------- drawing ---------- */
const INK='#14304a',MAG='#b3127c',LAND='#f3dea0',PAPER='#fffefa';
let cv,c,W=0,H=0,D=1;const cam={x:150,y:20,s:5,ox:0,oy:0};const bases={};
const px=(x,y)=>[cam.ox+(x-cam.x)*cam.s,cam.oy+(y-cam.y)*cam.s],un=(X,Y)=>[cam.x+(X-cam.ox)/cam.s,cam.y+(Y-cam.oy)/cam.s];
function fit(canvas,w,h,q=1){cv=canvas;D=Math.max(1,Math.min(2.5,devicePixelRatio||1)*q);W=w;H=h;cv.width=Math.round(w*D);cv.height=Math.round(h*D);c=cv.getContext('2d');cam.ox=W/2;cam.oy=H/2;for(const k in bases)bases[k].s=0}
const rnd=(i,j,k)=>{let h=(i*374761393+j*668265263+k*1274126177)|0;h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296};
const SEAS=[['NORTH PACIFIC OCEAN',-160,33,15],['SOUTH PACIFIC OCEAN',-125,-24,15],['NORTH ATLANTIC OCEAN',-42,36,13],['SOUTH ATLANTIC OCEAN',-14,-27,13],['INDIAN OCEAN',79,-25,15],['SOUTHERN OCEAN',60,-62,13],['SOUTHERN OCEAN',-140,-65,13],['ARCTIC OCEAN',170,79,15],['Coral Sea',152.5,-15.2,11],['Tasman Sea',160,-38,11],['Bay of Bengal',88.2,13.5,10.5],['Arabian Sea',64,14.5,11],['Gulf of Mexico',-90,25.4,9.5],['Caribbean Sea',-75.2,15,9.5],['Bering Sea',-177,58.3,11],['Weddell Sea',-44,-71,11]];
const LANDS=[['AFRICA',19,7,14],['AUSTRALIA',134,-25,12.5],['SOUTH AMERICA',-59,-11,12],['NORTH AMERICA',-101,46,13],['ASIA',95,45,16],['EUROPE',22,50,11],['ANTARCTICA',25,-75.5,14],['GREENLAND',-41,74,11]];
function make(name,x0,y0,x1,y1,s,to){const b=to||(bases[name]=bases[name]||{cv:document.createElement('canvas')}),BW=(x1-x0)*s,BH=(y1-y0)*s,D=to?(to.big||1):Math.min(Chart.D,Math.sqrt(8.5e6/(BW*BH)));Object.assign(b,{x0,y0,x1,y1,s});b.cv.width=Math.round(BW*D);b.cv.height=Math.round(BH*D);const g=b.cv.getContext('2d'),bx=(x0+x1)/2,by=(y0+y1)/2;
 g.setTransform(D,0,0,D,0,0);g.fillStyle=PAPER;g.fillRect(0,0,BW,BH);const X=x=>BW/2+(x-bx)*s,Y=y=>BH/2+(y-by)*s;
 for(let k=Math.floor((x0+180)/360);k<=Math.floor((x1+180)/360);k++){g.setTransform(D*s,0,0,D*s,D*X(k*360),D*Y(0));g.fillStyle='#e6f3f7';g.fill(C.slope,'evenodd');g.fillStyle='#c4e3ee';g.fill(C.shelf,'evenodd');g.lineWidth=.6/s;g.strokeStyle='#8fbfd0';g.stroke(C.shelf);g.lineWidth=.45/s;g.strokeStyle='#bcd9e3';g.stroke(C.slope);g.fillStyle=LAND;g.fill(land,'evenodd')}
 g.setTransform(D,0,0,D,0,0);
 // lines of latitude and longitude
 const step=s>14?5:10;g.lineWidth=.6;g.strokeStyle='rgba(20,48,74,.20)';g.beginPath();for(let x=Math.ceil(x0/step)*step;x<=x1;x+=step){g.moveTo(X(x),0);g.lineTo(X(x),BH)}for(let a=-75;a<=80;a+=step){const y=Y(my(a));g.moveTo(0,y);g.lineTo(BW,y)}g.stroke();
 for(let k=Math.floor((x0+180)/360);k<=Math.floor((x1+180)/360);k++){g.setTransform(D*s,0,0,D*s,D*X(k*360),D*Y(0));g.lineWidth=1.05/s;g.lineJoin='round';g.strokeStyle='#4b3f22';g.stroke(land)}
 g.setTransform(D,0,0,D,0,0);g.textAlign='center';g.textBaseline='middle';
 // the depths, in metres, from the table
 let q=1;while(q*s<44)q*=2;const qy=q*.62,busy=[];const say=(t,x,y,z,col,sp,ital,w=400)=>{g.font=`${ital?'italic ':''}${w} ${z}px "Libre Caslon Text", Georgia, serif`;g.fillStyle=col;try{g.letterSpacing=sp+'px'}catch{}g.fillText(t,x+sp/2,y);const m=g.measureText(t).width;try{g.letterSpacing='0px'}catch{}busy.push([x-m/2-5,y-z*.8,x+m/2+5,y+z*.8])};
 const big=clamp(s/5.2,.8,2);for(const[t,lo,la,z]of SEAS)for(let k=-1;k<=1;k++){const x=X(lo+360*k),y=Y(my(la));if(x>-200&&x<BW+200)say(t,x,y,z*big,'#3d7f9c',(/[a-z]/.test(t)?.4:3.2)*big,true)}
 for(const[t,lo,la,z]of LANDS)for(let k=-1;k<=1;k++){const x=X(lo+360*k),y=Y(my(la));if(x>-200&&x<BW+200)say(t,x,y,z*big,'#8a7433',3.4*big,false)}
 for(const[lo,la,r]of ROSES)for(let k=-1;k<=1;k++){const q=r*1.25*clamp(s/5.2,.8,1.7),x=X(lo+360*k),y=Y(my(la));busy.push([x-q,y-q,x+q,y+q])}
 g.font=`italic 400 9.5px "Libre Franklin", sans-serif`;g.fillStyle='#54788a';const mark=(la,lo,x,y)=>{const d=cell(la,lo);if(d>-20||depth(la,lo)>-20)return;const t=String(-d);for(const b of busy)if(x>b[0]-10&&x<b[2]+10&&y>b[1]-4&&y<b[3]+4)return;g.fillText(t,x,y)};
 for(const[la,lo]of PINS)for(let k=-1;k<=1;k++){const x=X(lo+360*k),y=Y(my(la));if(s>14&&x>0&&x<BW){mark(la,lo,x,y);busy.push([x-22,y-8,x+22,y+8])}}
 for(let j=Math.floor(y0/qy);j<=y1/qy;j++)for(let i=Math.floor(x0/q);i<=x1/q;i++){const ii=((i%(360/q))+360/q)%(360/q),x=(i+.5+(rnd(ii,j,1)-.5)*.62+(j&1?.22:-.22))*q,y=(j+.5+(rnd(ii,j,2)-.5)*.5)*qy,la=lat(y);if(la<-78||la>84)continue;mark(la,x,X(x),Y(y))}
 for(const[lo,la,r]of ROSES)for(let k=-1;k<=1;k++){const x=X(lo+360*k),y=Y(my(la));if(x>-200&&x<BW+200)rose(g,x,y,r*clamp(s/5.2,.8,1.7))}}
const PINS=[[-19.25,159.75]],ROSES=[[-148,-2,30],[-118,-44,34],[-28,8,24],[-22,-43,26],[88,-38,34],[163,-2,22],[-150,48,28],[-33,53,22]];
function rose(g,x,y,r){g.save();g.translate(x,y);g.strokeStyle=g.fillStyle=MAG;g.globalAlpha=.78;g.lineWidth=.8;for(const k of[1,.90,.62]){g.beginPath();g.arc(0,0,r*k,0,7);g.stroke()}g.beginPath();for(let a=0;a<360;a+=5){const l=a%30?(a%10?.94:.90):.84,t=a*rad;g.moveTo(Math.sin(t)*r,-Math.cos(t)*r);g.lineTo(Math.sin(t)*r*l,-Math.cos(t)*r*l)}for(let a=0;a<360;a+=11.25){const t=a*rad,l=a%45?(a%22.5?.53:.44):0;g.moveTo(Math.sin(t)*r*.62,-Math.cos(t)*r*.62);g.lineTo(Math.sin(t)*r*l,-Math.cos(t)*r*l)}g.stroke();
 for(let a=0;a<4;a++){g.rotate(Math.PI/2);g.beginPath();g.moveTo(0,-r*.62);g.lineTo(r*.07,-r*.10);g.lineTo(0,0);g.fill()}
 // a star for true north
 g.beginPath();for(let k=0;k<10;k++){const a=k*Math.PI/5,q=k%2?r*.055:r*.14;g.lineTo(Math.sin(a)*q,-r*1.14-Math.cos(a)*q)}g.fill();g.restore()}
/* ---------- each frame ---------- */
const holds=(b,s)=>b&&Math.abs(b.s/s-1)<.002&&un(0,0)[0]>=b.x0-.01&&un(W,0)[0]<=b.x1+.01&&un(0,0)[1]>=b.y0-.01&&un(0,H)[1]<=b.y1+.01;
const around=(name,x,y,s,k=1.75)=>make(name,x-W*k/2/s,y-H*k/2/s,x+W*k/2/s,y+H*k/2/s,s);
function put(b,a){ // only the part that shows
 const k=cam.s,p=b.cv.width/(b.x1-b.x0),[u0,v0]=un(0,0),[u1,v1]=un(W,H),x0=Math.max(b.x0,u0),y0=Math.max(b.y0,v0),x1=Math.min(b.x1,u1),y1=Math.min(b.y1,v1);if(x1<=x0||y1<=y0)return;const[X,Y]=px(x0,y0);c.globalAlpha=a;c.drawImage(b.cv,(x0-b.x0)*p,(y0-b.y0)*p,(x1-x0)*p,(y1-y0)*p,X,Y,(x1-x0)*k,(y1-y0)*k);c.globalAlpha=1}
function ground(far,near){c.setTransform(D,0,0,D,0,0);c.fillStyle=PAPER;c.fillRect(0,0,W,H);c.imageSmoothingQuality='low';const t=Math.log(cam.s/far)/Math.log(near/far),a=clamp((t-.62)/.30,0,1),f=a*a*(3-2*a);
 if(f<1){if(!holds(bases.far,far)&&t<.5||!bases.far||!bases.far.s)around('far',cam.x,cam.y,far,t>.5?2.2:1.75);put(bases.far,1)}
 if(f>0){const b=bases.near;if(!b||Math.abs(b.s/near-1)>.002||t>.98&&!holds(b,near))around('near',cam.x,cam.y,near);put(bases.near,f)}}
return{cam,px,un,my,lat,cell,depth,fit,ground,make,around,rose,lerp,clamp,INK,MAG,LAND,PAPER,Z,GW,GH,get c(){return c},get W(){return W},get H(){return H},get D(){return D}}})();
