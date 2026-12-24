// What the town sounds like. A rumour is a short tune. Whoever passes it on hums it in their own
// voice, and what they change in the story they also change in the tune.
(function(){
const MO=[0,2,4,7,9],SAD=[0,2,3,7,8]; // five notes; and the same, worried
const TUNE={train:[0,2,3,3],gold:[4,3,4,5],sugar:[3,2,1,0],sing:[0,1,2,4,3],ill:[2,2,1],film:[0,2,4,5],wish:[5,4,2,3],like:[2,3,2,0]};
const LEN={train:[1,1,1,2],gold:[1,1,1,2],sugar:[1,1,1,2],sing:[1,1,1,1,2],ill:[1,.6,2],film:[1,1,1,2],wish:[1.5,.5,1,2],like:[1,.6,1,2]};
const deg=(d,S)=>S[((d%5)+5)%5]+12*Math.floor(d/5);
// [semitone, length, slide] for each note
function tune(f){let d=TUNE[f.k].slice(),l=LEN[f.k].slice(),S=f.why==='worry'?SAD:MO,k=1;if(f.mis){d.reverse()}
 for(let i=0;i<(f.lv||0);i++){d.splice(d.length-1,0,d[d.length-1]+1+i);l.splice(l.length-1,0,.6)} // it grows
 let n=d.map((x,i)=>[deg(x,S),l[i]||1,0]);
 if(f.why==='love')n=n.map((x,i)=>[x[0],x[1]*(i===n.length-1?1.7:1.15),i?-2:-3]);if(f.why==='crime')n=n.map(x=>[x[0]-5,x[1]*.75,0]);if(f.why==='money'){const e=n[n.length-1];n.push([e[0],.45,0],[e[0],.45,0])}if(f.why==='film'){const e=n[n.length-1];n.push([e[0]+7,1.8,-3])}if(f.why==='odd')n.splice(2,0,[n[1][0]+1,.6,0],[n[1][0]-6,.6,0]);if(f.why==='worry')k=1.2;
 return n.map(x=>[x[0],x[1]*k,x[2]])}
const VOICE=id=>{const p=Town.P[id],h=(p.i*37%11)/11;return p.kid?{b:285*(1+h*.12),g:.75}:p.g==='f'?{b:192*(1+h*.24),g:.9}:{b:128*(1+h*.27),g:1.1}};
function make(ac,out){const M=ac.createGain();M.gain.value=.8;const lp=ac.createBiquadFilter();lp.type='lowpass';lp.frequency.value=1900;lp.Q.value=.3;M.connect(lp);lp.connect(out);
 const n=ac.sampleRate*2.2|0,ir=ac.createBuffer(2,n,ac.sampleRate);for(let c=0;c<2;c++){const a=ir.getChannelData(c);let y=0;for(let i=0;i<n;i++){const t=i/n;y+=((Math.random()*2-1)-y)*(.34*(1-t)+.05);a[i]=y*Math.pow(1-t,2.6)}}const rv=ac.createConvolver();rv.buffer=ir;const wet=ac.createGain();wet.gain.value=.55;rv.connect(wet);wet.connect(lp);
 const env=(g,t,a,h,r,v)=>{g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+a);g.gain.setValueAtTime(v,t+Math.max(a,h));g.gain.setTargetAtTime(0,t+Math.max(a,h),r)};
 // one hummed note
 function note(fq,t,len,v,slide=0,pan=0,soft=0){const o=ac.createOscillator(),o2=ac.createOscillator(),g=ac.createGain(),g2=ac.createGain(),f=ac.createBiquadFilter(),vb=ac.createOscillator(),vg=ac.createGain(),p=ac.createStereoPanner();o.type='triangle';o2.type='sine';f.type='lowpass';f.frequency.setValueAtTime(fq*2.2,t);f.frequency.linearRampToValueAtTime(fq*(soft?2.6:4),t+.09);f.frequency.linearRampToValueAtTime(fq*2.2,t+len+.1);g2.gain.value=.35;p.pan.value=pan;
  for(const[x,m]of[[o,1],[o2,2]]){if(slide){x.frequency.setValueAtTime(fq*m*Math.pow(2,slide/12),t);x.frequency.exponentialRampToValueAtTime(fq*m,t+Math.min(.16,len*.6))}else x.frequency.value=fq*m;x.start(t);x.stop(t+len+1.2)}vb.frequency.value=4.6;vg.gain.setValueAtTime(0,t);vg.gain.linearRampToValueAtTime(fq*.006,t+Math.min(.5,len));vb.connect(vg);vg.connect(o.frequency);vb.start(t);vb.stop(t+len+1.2);
  o.connect(f);o2.connect(g2);g2.connect(f);f.connect(g);env(g,t,soft?.14:.045,len*.82,soft?.3:.1,v);g.connect(p);p.connect(M);const s=ac.createGain();s.gain.value=soft?.6:.3;p.connect(s);s.connect(rv)}
 const U=.25;
 function hum(ns,base,t,v,pan=0,u=U,soft=0){for(const[s,l,sl]of ns){note(base*Math.pow(2,s/12),t,l*u*.94,v,sl,pan,soft);t+=l*u}return t}
 let nb=null;const noise=()=>{if(!nb){nb=ac.createBuffer(1,ac.sampleRate*4,ac.sampleRate);const a=nb.getChannelData(0);let y=0;for(let i=0;i<a.length;i++){y+=((Math.random()*2-1)-y)*.12;a[i]=y*2.2}for(let i=0;i<4000;i++){const k=i/4000;a[i]=a[i]*k+a[a.length-4000+i]*(1-k)}}const s=ac.createBufferSource();s.buffer=nb;s.loop=true;return s};
 return{
 say(f,id,t,pan=-.12){const v=VOICE(id);return hum(tune(f),v.b,t,.24*v.g,pan)},
 whisper(f,id,t){return hum(tune(f).map(x=>[x[0],x[1]*1.15,x[2]]),196,t,.13,0,U,1)},
 reply(id,q,t){const v=VOICE(id),a=Town.P[id].i%3;return hum(q?[[0,.8,0],[4,1.3,-2]]:[[[4,.8,0],[0,1.3,0]],[[2,1.6,-2]],[[0,.5,0],[2,.5,0],[0,1,0]]][a],v.b,t,.2*v.g,.14)},
 crowd(f,ids,t){const T=tune({...f,why:null,mis:false,lv:Math.min(2,f.lv||0)}),B=[98,196,147,196,98,220].slice(0,Math.max(2,Math.min(6,1+(ids.length/4|0))));B.forEach((b,i)=>{hum(T.map(x=>[x[0],x[1]*1.5,0]),b,t+i*U*2,.085,(i%2?1:-1)*(.15+i*.09),U,1)});return t+6*U},
 song(f,id,t){const v=VOICE(id),T=tune({k:f.k,lv:0}),A=[0,0,5,2].flatMap((sh,i)=>T.map((x,j)=>[x[0]+(sh===5?7:0),x[1]*(j===T.length-1?2:1.1),j?0:-2]));this.pad(v.b,t,A.reduce((a,x)=>a+x[1],0)*.34+1,.05);return hum(A,v.b,t+.5,.24*v.g,0,.34)},
 pad(b,t,len,v=.05){for(const s of[0,7,12])note(b*Math.pow(2,s/12)*(b>200?.5:1),t,len,v,0,(s-6)/30,1)},
 dawn(f,t){const T=f?tune({...f,why:null,lv:Math.min(1,f.lv||0)}):[[0,1,0],[4,1,0],[7,2,0]];this.pad(98,t,4.6,.06);return hum(T.map(x=>[x[0],x[1]*1.9,0]),196,t+.9,.1,.1,U,1)},
 train(t){note(185,t,.7,.07,-1,-.3,1);note(233,t,.7,.06,-1,-.3,1);note(185,t+1.1,1.5,.07,-1,-.2,1);note(233,t+1.1,1.5,.06,-1,-.2,1);const s=noise(),f=ac.createBiquadFilter(),g=ac.createGain();f.type='lowpass';f.frequency.value=260;s.connect(f);f.connect(g);g.connect(M);g.gain.setValueAtTime(0,t);let q=t+.2,d=.2;for(let i=0;i<13;i++){g.gain.setTargetAtTime(.34*(1-i/16),q,.03);g.gain.setTargetAtTime(.03,q+d*.35,.05);q+=d;d*=1.13}g.gain.setTargetAtTime(0,q,.3);s.start(t);s.stop(q+2)},
 // the air: a little wind by day, a low pulse of insects at night
 air(){const s=noise(),f=ac.createBiquadFilter(),g=ac.createGain(),l=ac.createOscillator(),lg=ac.createGain();f.type='bandpass';f.frequency.value=230;f.Q.value=.5;g.gain.value=.05;l.frequency.value=.07;lg.gain.value=.024;l.connect(lg);lg.connect(g.gain);s.connect(f);f.connect(g);g.connect(M);s.start();l.start();
  const o=ac.createOscillator(),og=ac.createGain(),am=ac.createOscillator(),ag=ac.createGain(),n2=ac.createGain();o.frequency.value=1180;og.gain.value=.5;am.frequency.value=5.2;ag.gain.value=.5;am.connect(ag);ag.connect(og.gain);o.connect(og);og.connect(n2);n2.gain.value=0;n2.connect(M);o.start();am.start();return{night(d){n2.gain.setTargetAtTime(.0055*d,ac.currentTime,1.5);g.gain.setTargetAtTime(.05-.02*d,ac.currentTime,1.5)}}},
 M}}
let ac=null,K=null,air=null,on=false;
const Hum={tune,make,get on(){return on},
 start(){if(!ac){const A=window.AudioContext||window.webkitAudioContext;if(!A)return false;ac=new A();const c=ac.createDynamicsCompressor();c.threshold.value=-14;c.ratio.value=3;c.attack.value=.02;c.connect(ac.destination);K=make(ac,c);air=K.air()}ac.resume();on=true;return true},
 stop(){on=false;if(ac)ac.suspend()},night(d){if(on&&air)air.night(d)},
 play(what,...a){if(!on||!ac)return 0;const t=ac.currentTime+.06;const e=K[what](...a,t);return e?Math.max(0,e-t):0}};
document.addEventListener('visibilitychange',()=>{if(ac&&on)document.hidden?ac.suspend():ac.resume()});
window.Hum=Hum;
})();
