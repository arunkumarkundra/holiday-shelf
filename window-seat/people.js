// People, drawn as they are in Banyan Halt: 64 units tall, feet at x, y. dim(k, warm) says how much of the night is on them.
(function(){'use strict';
const TAU=Math.PI*2,SKIN=['#8a5638','#a8693f','#754630','#b97a4c','#94603c'];let c,DIM=0,AMB='#0c1533';const memo=new Map();
const mix=(a,b,t)=>{const h=s=>[1,3,5].map(i=>parseInt(s.slice(i,i+2),16)),x=h(a),y=h(b);return'#'+x.map((v,i)=>Math.round(v+(y[i]-v)*t).toString(16).padStart(2,'0')).join('')};
const tone=f=>{if(!DIM||f[0]!=='#')return f;const k=f+DIM+AMB;let q=memo.get(k);if(!q){q=mix(f,AMB,DIM);memo.set(k,q)}return q};
const R=(x,y,w,h,f)=>{c.fillStyle=tone(f);c.fillRect(x,y,w,h)},RR=(x,y,w,h,r,f)=>{c.fillStyle=tone(f);c.beginPath();c.roundRect(x,y,w,h,r);c.fill()},O=(x,y,r,f)=>{c.fillStyle=tone(f);c.beginPath();c.arc(x,y,r,0,TAU);c.fill()},E=(x,y,a,b,f)=>{c.fillStyle=tone(f);c.beginPath();c.ellipse(x,y,a,b,0,0,TAU);c.fill()},L=(P,w,f)=>{c.strokeStyle=tone(f);c.lineWidth=w;c.lineCap='round';c.lineJoin='round';c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.stroke()},G=(P,f)=>{c.fillStyle=tone(f);c.beginPath();P.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();c.fill()};
function person(k,l,x,y,o={}){c=k;const p={i:l.i||0,kid:l.sm&&l.sm<.75},sm=l.sm||1,sk=SKIN[p.i*7%5],dk=mix(sk,'#2a120a',.28),t=o.t||0,dir=o.dir||1,w=o.walk?Math.sin(t*9+p.i):0,wide=l.wide?1.16:1,br=Math.sin(t*1.6+p.i*2)*.35;
 c.save();c.translate(x,y);c.scale(sm*dir,sm);if(!o.flat)E(0,0,11*wide,2.6,'rgba(30,12,20,.22)');
 if(o.pose==='sleep'){c.restore();c.save();c.translate(x,y);c.scale(sm,sm);R(-21,-11,42,3,'#7a5233');L([[-20,-10],[-20,0]],2,'#5e3d25');L([[20,-10],[20,0]],2,'#5e3d25');RR(-20,-15,12,5,2.5,'#f4eee2');O(-13,-18,5.6,sk);c.fillStyle=tone(l.hc);c.beginPath();c.arc(-14.5,-18.4,5.8,Math.PI*.6,Math.PI*1.75);c.fill();RR(-8,-20+br,28,10,4.5,mix(l.sari||l.top,'#e8d9c8',.35));c.restore();return}
 const sit=o.pose==='sit',up=sit?9:0,bot=l.bot||l.top,sho=-35+up+br,hip=-20+up;
 if(l.bend)c.rotate(.07);
 // legs or skirts
 if(sit){RR(-7*wide,-11,17,6.5,3,l.sari||bot);L([[8,-8],[8.5,-1]],4,l.sari||bot);R(-9,-5,14,2,'#6b4630');L([[-7,-4],[-7,0]],1.6,'#5e3d25');L([[3,-4],[3,0]],1.6,'#5e3d25')}
 else if(l.dress||l.sari||l.lungi){const s=w*2.2,q=l.sari||(l.dress?l.top:bot),h=l.lungi?-7:-3;L([[-3+s,h],[-3+s,-1]],2.6,sk);L([[3-s,h],[3-s,-1]],2.6,sk);G([[-5.4*wide,hip-1],[5.4*wide,hip-1],[8*wide+s*.5,h],[-8*wide+s*.5,h]],q);if(l.lungi)L([[-7*wide,h-2.4],[7*wide,h-2.4]],1.3,mix(q,'#7a1f2b',.55));if(l.sari)L([[-7.6,h-1.4],[7.6,h-1.4]],1.8,mix(q,'#f2c14e',.7))}
 else{L([[-2.6,hip],[-2.6+w*5,-2]],4.4,bot);L([[2.6,hip],[2.6-w*5,-2]],4.4,mix(bot,'#1a1020',.12));L([[-2.6+w*5,-1],[0+w*5,-1]],2.4,'#3a2a26');L([[2.6-w*5,-1],[5.2-w*5,-1]],2.4,'#3a2a26')}
 // far arm, body
 const a=o.pose==='wave'?1:0,wk=o.pose==='work'?Math.sin(t*5+p.i)*1.8:0;L([[-5*wide,sho+3],[-7.6*wide-w*1.5,sho+9],[-6.4*wide-w*3,sho+15]],3.3,mix(l.top,'#1a1020',.15));O(-6.4*wide-w*3,sho+15.6,1.9,dk);
 RR(-6.4*wide,sho,12.8*wide,17,4.6,l.top);c.save();c.beginPath();c.roundRect(-6.4*wide,sho,12.8*wide,17,4.6);c.clip();R(-7*wide,sho,4,18,'rgba(30,10,30,.12)');
 if(l.sari){G([[-7,sho+17],[-7,sho+11],[5,sho-1],[9,sho-1],[9,sho+5]],l.sari);L([[-7,sho+11],[5,sho-1]],1.1,mix(l.sari,'#f2c14e',.7))}if(l.apron)RR(-4*wide,sho+5,9*wide,14,1.5,l.apron);if(l.belt)R(-8,sho+12.4,16,2.4,'#4a2f1b');if(l.tie)G([[-1,sho],[1.4,sho],[1.8,sho+8],[0,sho+10],[-1.6,sho+8]],l.tie);c.restore();
 if(l.apron&&!sit&&!l.dress)RR(-4*wide,hip-1,9*wide,8,1.5,l.apron);if(l.cloth)L([[-5,sho+1],[-4,sho+10]],3,l.cloth);if(l.bag){L([[-5,sho+1],[5,sho+13]],1.4,l.bag);RR(3,sho+11,8,7.5,1.5,l.bag)}
 // near arm
 let hx=6.6*wide+w*3,hy=sho+15.4;if(a){hx=9.5+Math.sin(t*7)*1.6;hy=sho-9}else if(o.pose==='work'){hx=10;hy=sho+11+wk}else if(o.pose==='read'||o.pose==='talk'){hx=8.6;hy=sho+9+(o.pose==='talk'?Math.sin(t*3.2)*1.4:0)}
 L([[5*wide,sho+3],[(5*wide+hx)/2+2,(sho+3+hy)/2],[hx,hy]],3.3,l.top);O(hx,hy+.4,2,sk);
 if(o.pose==='read')G([[hx-3,hy-3],[hx+3,hy-5],[hx+4,hy+1],[hx-2,hy+3]],'#b5493c');if(l.umb&&!sit)L([[-9,sho+13],[-11,-1]],2.4,l.umb);if(o.soup){RR(hx-1,hy-3,9,7,2,'#a9b1b5');R(hx-2,hy-4,11,1.6,'#d3d9db')}if(o.spade)L([[hx,hy-6],[hx+3,-1]],1.8,'#7a5233');
 // head
 const y0=sho-6.4;R(-1.8,sho-3,3.6,4.4,dk);const hb=l.hair;c.fillStyle=tone(l.hc);
 if(hb==='long'||hb==='long-m'){RR(-6.6,y0-5.4,11,hb==='long'?15:11,4.5,l.hc)}if(hb==='plait'){L([[-4.6,y0+2],[-6.8,y0+9],[-5.6,y0+16]],2.9,l.hc);O(-5.4,y0+17,1.7,'#d8374a')}if(hb==='plaits'){for(const q of[-6,5.4]){L([[q,y0+1],[q*1.08,y0+9]],2.5,l.hc);O(q*1.08,y0+10,1.8,'#d8374a')}}if(hb==='bun')O(-6,y0+1,3.4,l.hc);
 O(.4,y0,6.1,sk);O(-5,y0+.8,1.4,dk);
 c.fillStyle=tone(l.hc);c.beginPath();if(hb==='thin'){c.arc(.2,y0,6.3,Math.PI*.86,Math.PI*1.2)}else if(hb==='bald'){c.arc(0,y0+.5,6.4,Math.PI*.82,Math.PI*1.1)}else if(hb==='scarf'){c.arc(-.4,y0,6.9,Math.PI*.62,Math.PI*1.86)}else c.arc(-.2,y0-.2,6.5,Math.PI*.8,Math.PI*(hb==='side'?1.97:1.86));c.fill();
 if(hb==='scarf')G([[-6.4,y0+2],[-1.6,y0+5],[-2,sho+6],[-7,sho+5]],l.hc);if(hb==='cap'){c.beginPath();c.roundRect(-6,y0-7.4,11.6,4.6,2);c.fillStyle=tone('#f7f4ec');c.fill()}if(hb==='quiff')E(3,y0-6.2,4,2.4,l.hc);if(l.hat){RR(-6.2,y0-8.6,12.2,5,2,l.hat);R(3,y0-4.8,6,1.5,mix(l.hat,'#000000',.3))}
 if(l.beard){c.fillStyle=tone(l.beard);c.beginPath();c.arc(1.4,y0+1.4,5.2,.05*Math.PI,.72*Math.PI);c.fill()}
 const bl=(t*.37+p.i*.61)%1>.965;for(const q of[1.4,4.6])bl?L([[q-.6,y0-.2],[q+.6,y0-.2]],.6,'#2a120a'):O(q,y0-.3,.82,'#2a120a');
 if(o.mouth)E(3.4,y0+3,1.3,1+Math.abs(Math.sin(t*9))*1.1,'#5a1a1a');else L([[2.2,y0+2.7],[3.4,y0+3.2],[4.6,y0+2.6]],.75,'#5a1a1a');if(l.ms)L([[1.2,y0+1.8],[3.2,y0+1.2],[5.4,y0+1.8]],1.25,l.hc);
 if(l.gl){c.strokeStyle=tone('#2b2230');c.lineWidth=.65;for(const q of[1.2,5]){c.beginPath();c.arc(q,y0-.3,1.75,0,TAU);c.stroke()}L([[-.5,y0-.4],[-4.6,y0-.8]],.6,'#2b2230')}
 if(l.sari&&!p.kid)O(3.2,y0-3.2,.7,'#a01226');c.restore()}
// the people of the Halt who are on the platform tonight
const LOOK={paati:{top:'#c2487c',sari:'#2f6f73',hair:'bun',hc:'#f1efe9',sm:.88,bend:1,i:1},constable:{top:'#b08d57',bot:'#b08d57',hair:'bun',hc:'#1d1715',hat:'#6b4b2a',belt:1,i:2},master:{top:'#f7f5ef',bot:'#f7f5ef',hair:'short',hc:'#8c8782',ms:1,hat:'#23304a',i:3},kittu:{top:'#c0392b',bot:'#d8d2c4',lungi:1,hair:'quiff',hc:'#1b1513',cloth:'#c0392b',i:4},raju:{top:'#efe9dc',bot:'#3f6b8a',lungi:1,hair:'short',hc:'#241c1a',cloth:'#c9543f',i:5},librarian:{top:'#f4efe2',bot:'#efe9da',lungi:1,hair:'bald',hc:'#d9d5ce',gl:1,ms:1,i:6},sarala:{top:'#30557a',sari:'#c9606a',hair:'bun',hc:'#3a302c',i:7},girl:{top:'#f3efe4',bot:'#2c5d8f',hair:'plaits',hc:'#221c1a',sm:.7,i:8},boy:{top:'#f3efe4',bot:'#2c5d8f',hair:'short',hc:'#3a2a22',sm:.64,i:9}};
// anybody
const pick=(a,h)=>a[h*a.length|0],SARI=['#b5493c','#2f6f73','#d8a13a','#7b5ea7','#c2487c','#3f7f78','#8c2f39','#4f86a6'],SHIRT=['#e6e2d2','#7a9fc0','#c9d8cf','#e0a526','#6b8f71','#b9c0c9','#d98a6a'],hs=Things.hash;
const any=s=>{const f=hs(s)<.5,hc=pick(['#221c1a','#2a211e','#1b1513','#6b6460','#d9d5ce'],hs(s+1));return f?{top:pick(SHIRT,hs(s+2)),sari:pick(SARI,hs(s+3)),hair:pick(['bun','plait','long'],hs(s+4)),hc,i:s%97}:{top:pick(SHIRT,hs(s+2)),bot:pick(['#3b3a36','#4b5563','#e9e4d5','#37536b'],hs(s+3)),lungi:hs(s+5)<.35?1:0,hair:pick(['short','side','quiff','thin'],hs(s+4)),hc,ms:hs(s+6)<.6?1:0,i:s%97}};
window.People={person,LOOK,any,dim(k,amb='#0c1533'){DIM=Math.round(k*24)/24;AMB=amb},R,RR,O,E,L,G,use(k){c=k},M:1.65/49}})();
