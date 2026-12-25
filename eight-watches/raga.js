// Eight ragas, one for each watch of the day. Phrases are written by hand from published guides; the program chooses, times and plays them.
// Notes: S r R g G m M P d D n N.  low octave: N.   high octave: S'
// after a note:  - hold a little (each one adds time)   ~ slow swing on the note   / long slide into the next    (x) before a note: a touch of x first
(function(root){
const SR=22050,TAU=Math.PI*2,RAT={S:1,r:16/15,R:9/8,g:6/5,G:5/4,m:4/3,M:45/32,P:3/2,d:8/5,D:5/3,n:16/9,N:15/8},ORD='SrRgGmMPdDnN';
const RAGAS=[
{id:'lalit',h:3,name:'Lalit',dv:'ललित',notes:'SrGmMdN',vadi:'m',drone:'m',noUp:'',
 low:["N. r/S---","N. r G m---","d. N. r S---","N. r G- r S---"],
 mid:["N. r G m-- M m/G---","m M m G-- M G/r S---","G m M m/G---","G M d-- M m---"],
 high:["M d N S'---","M d N- S' r' S'---","N r' N d-- M d M m---","G M d N d-- M m--- G--"],
 end:["S' N d-- M d M m-- G---","M d M m-- G M G/r S----","m M m/G-- r S----"],show:["N. r G m---","m M m/G---","M d N S'---"]},
{id:'bhairav',h:6,name:'Bhairav',dv:'भैरव',notes:'SrGmPdN',vadi:'d',drone:'P',noUp:'',
 low:["S- (G)r~~~ S---","S N. (N.)d.~~ N. S---","(N.)d.~~~ N. S (G)r~~ S---","N. S G m/r~~~ S---"],
 mid:["S G m-- P---","G m (N)d~~~ P---","G m P- G m/r~~~ S---","G m (N)d~~ P- m G m/r~~~ S---"],
 high:["m P (N)d~~ N S'----","(N)d N S' (G')r'~~ S'---","S' N (N)d~~~ P---","G m (N)d~~ (N)d~~~ P---"],
 end:["P m G- m/r~~~~ S----","G m (N)d~~ P-- G m/r~~~~ S-----"],show:["G m (N)d~~~ P---","G m/r~~~ S---","m P (N)d~~ N S'---"]},
{id:'todi',h:9,name:'Miyan ki Todi',dv:'मियाँ की तोड़ी',notes:'SrgMPdN',vadi:'d',drone:'P',noUp:'',
 low:["d. N. S- r/g-- r S---","N. S r/g-- r g r S---","S r/g--- r/S---","S N. d.-- N. S---"],
 mid:["S r g- M/g-- r g r S---","r g M P---","M P d-- P---","M d P- M/g-- r g r S---","g M d---- P---"],
 high:["M d N S'---","d N S' r'/g'-- r' S'---","S' N d--- P---","N d-- M/g-- r g r S---"],
 end:["S' N d-- P- M/g--- r g r S----","M P d- M/g--- r/S-----"],show:["d. N. S r/g--- r S---","M P d--- M/g--","r g r S---"]},
{id:'sarang',h:12,name:'Brindavani Sarang',dv:'वृंदावनी सारंग',notes:'SRmPnN',vadi:'R',drone:'P',noUp:'n',
 low:["N. S R--- S--","S N. S R- m/R--- S--","P. N. S R-- N. S---","n. P. N. S---"],
 mid:["R m P-- m/R---","S R m P---","m P n P- m/R-- N. S---","R m P n/P- m/R---","S R m/R- P m/R---"],
 high:["m P N S'---","P N S' R'--- S'---","R' N S' n/P---","m P N S' R' N S'---"],
 end:["S' n/P-- m/R--- N. S----","P m/R-- m/R N. S-----"],show:["N. S R m/R--- ","m P n/P- m/R---","m P N S'---"]},
{id:'bhimpalasi',h:15,name:'Bhimpalasi',dv:'भीमपलासी',notes:'SRgmPDn',vadi:'m',drone:'P',noUp:'RD',
 low:["n. S---","P. n. S (m)g-- R S---","n. S m--- (m)g-- R S---","n. S (m)g- R S---"],
 mid:["n. S g m---","S g m-- P m/g-- m g R S---","g m P---","g m P n- D P---","m P/g-- m/g-- R S---"],
 high:["P n S'----","g m P n S'---","P n S' (m')g'-- R' S'---","S' n D P--- m---"],
 end:["S' n D P-- m P/g-- m g/R S----","P m/g--- m g/R S-----"],show:["n. S m---","g m P n- D P---","m P/g-- m g R S---"]},
{id:'yaman',h:18,name:'Yaman',dv:'यमन',notes:'SRGMPDN',vadi:'G',drone:'P',noUp:'',
 low:["N. R/G--- R- S---","N. D. N. R S---","D. N. R/G---","N. R/G-- R G N. R S----"],
 mid:["N. R G M/G---","G M P---","P M/G-- R G-- N. R S---","N. R G M D- P---","G M P- M/G-- R---"],
 high:["M D N---","G M D N S'----","N R'/G'-- R' S'---","S' N D- P--- M/G---"],
 end:["N D P M/G--- R- N. R S----","P M/G-- R- N. R S-----"],show:["N. R/G---","P M/G-- R N. R S---","M D N S'---"]},
{id:'bageshri',h:21,name:'Bageshri',dv:'बागेश्री',notes:'SRgmPDn',vadi:'m',drone:'m',noUp:'RP*',
 low:["S n. D.-- n. S---","D. n. S m----","S m-- (m)g-- R S---","n. D. n. S---"],
 mid:["S g m---","g m D-- n D-- m---","m P D- m/g-- R S---","S m-- D m--- g--"],
 high:["g m D n S'----","D n S' (m')g'-- R' S'---","S' n/D--- m---","m D n- D S'---"],
 end:["S' n D-- m P D- m/g--- R S----","n/D-- m-- (m)g--- R S-----"],show:["D. n. S m---","m D n/D-- m---","m P D- m/g-- R S---"]},
{id:'malkauns',h:0,name:'Malkauns',dv:'मालकौंस',notes:'Sgmdn',vadi:'m',drone:'m',noUp:'',
 low:["S n. d.--- n. S----","d. n. S g m----","g m- g/S----","m. d. n. S---"],
 mid:["S g m---- g/S---","g m d--- m----","m g m d n-- d m----","g m n/d-- m---"],
 high:["d n S'----","g m d n S'----","S' g'-- S' n/d---- m---","S' m'-- g'/S'---"],
 end:["S' n/d--- m-- g m/g- S-----","n d m-- g m/g/S------"],show:["g m d m/g m g S---","d. n. S g m---","m d n S'---"]}];
function parse(s){const out=[];for(const tk of s.trim().split(/\s+/)){const re=/(\(([SrRgGmMPdDnN])([.']?)\))?([SrRgGmMPdDnN])([.']?)([-~]*)(\/?)/g;let m;while((m=re.exec(tk))&&m[0]){const o=c=>c==='.'?-1:c==="'"?1:0;out.push({n:m[4],o:o(m[5]),hold:(m[6].match(/-/g)||[]).length,sw:(m[6].match(/~/g)||[]).length,slide:!!m[7],kan:m[2]?{n:m[2],o:o(m[3])}:null})}}return out}
const lg=x=>Math.log2(RAT[x.n])+x.o,step=x=>ORD.indexOf(x.n)+12*x.o;
const sm=x=>{x=Math.max(0,Math.min(1,x));return x*x*x*(x*(6*x-15)+10)};
// a phrase becomes a timed list, then one continuous curve of pitch and loudness
function plan(s,rnd,pace=1){const a=parse(s);let t=0;const L=[];a.forEach((x,i)=>{const last=i===a.length-1;let d=.36+.1*rnd();if(x.hold)d=.34+.56*x.hold*(.9+.25*rnd());if(x.sw)d=.35+.62*x.sw*(.93+.15*rnd());if(last)d+=.35;d*=pace;L.push({...x,t,d,v:lg(x)});t+=d});return{L,len:t+.8}}
function curve(P){const{L}=P,tr=L.map((x,i)=>i?(L[i-1].slide?Math.min(.85,L[i-1].d*.7):Math.min(.27,L[i-1].d*.55)):0);
 return t=>{let i=L.length-1;while(i>0&&t<L[i].t)i--;const x=L[i],u=t-x.t;let v=x.v;if(i<L.length-1){const w=tr[i+1],s0=x.d-w;if(u>s0)v+=(L[i+1].v-x.v)*sm((u-s0)/w)}
 if(x.kan&&u<.34)v+=(lg(x.kan)-x.v)*(1-sm((u-.08)/.24));else if(i===0&&!x.kan&&u<.3)v-=.035*(1-sm(u/.28));
 if(x.sw){const rest=x.d-(i<L.length-1?tr[i+1]:0),e=sm((u-.28)/.35)*sm((rest-u)/.3);v+=.034*e*(Math.sin(TAU*1.3*(u-.28)))}
 else if(x.hold>1||i===L.length-1){const rest=x.d-(i<L.length-1?tr[i+1]:0),e=sm((u-.9)/1.3)*sm((rest-u)/.5),z=TAU*(4.1*u+.22*Math.sin(1.7*u+x.t)+.13*Math.sin(3.1*u));v+=.0048*e*(1+.35*Math.sin(.9*u+x.t))*Math.sin(z)}return v}}
function loud(P){const{L,len}=P,e=L[L.length-1];return t=>{let a=sm(t/.34)*sm((len-.03-t)/1.25);for(let i=1;i<L.length;i++){const x=L[i],q=(t-x.t)/.085,same=L[i-1].v===x.v;a*=1-(same?.5:.07)*Math.exp(-q*q)}let i=L.length-1;while(i>0&&t<L[i].t)i--;const u=(t-L[i].t)/L[i].d;a*=.80+.20*Math.sin(Math.PI*Math.min(1,u*1.1))*(L[i].hold>1?1:.5);return a}}
// a low bamboo-flute voice: almost a pure tone, a little warmth, a little air
function flute(P,sa,rnd){const n=Math.ceil(P.len*SR),o=new Float32Array(n),pc=curve(P),am=loud(P);let ph=0,f=sa*Math.pow(2,pc(0)),a=0,df=0,da=0,n1=0,n2=0,n3=0,w1=0,w2=0,sh=0;const H=32,ka=1-Math.exp(-TAU*900/SR),kb=1-Math.exp(-TAU*260/SR);
 for(let i=0;i<n;i++){if(i%H===0){const t=(i+H)/SR;w1+=.012*((rnd()*2-1)-w1);sh=1+.45*w1;const F=sa*Math.pow(2,pc(t)+.0022*w1),A=am(t)*sh;df=(F-f)/H;da=(A-a)/H}f+=df;a+=da;ph+=f/SR;if(ph>=1)ph-=1;const p=TAU*ph,w=rnd()*2-1;n1+=ka*(w-n1);n2+=ka*(n1-n2);n3+=kb*(n2-n3);
  const hi=Math.max(0,Math.min(1,(f/sa-.75)/1.5)),b=a*a;
  o[i]=a*.74*Math.sin(p)+b*((.34-.14*hi)*Math.sin(2*p+.5)+(.150-.095*hi)*Math.sin(3*p+1.2)+(.062-.046*hi)*Math.sin(4*p+.8)+(.030-.025*hi)*Math.sin(5*p+2)+.012*(1-hi)*Math.sin(6*p))+a*.09*(n2-n3)}return o}
// the same voice from a real flute. M holds straightened recordings, {midi:{d,N,L}}: N samples to a wave, L waves, all starting at the same point of the wave.
// Two neighbours are read at one shared place in the wave, so sliding from one to the other never cancels.
function real(P,sa,rnd,M){const n=Math.ceil(P.len*SR),o=new Float32Array(n),pc=curve(P),am=loud(P),K=Object.keys(M).map(Number).sort((a,b)=>a-b),H=32,ka=1-Math.exp(-TAU*900/SR),kb=1-Math.exp(-TAU*260/SR);let ph=Math.floor(rnd()*900),f=sa*Math.pow(2,pc(0)),a=0,df=0,da=0,w1=0,A0=K[0],B0=K[0],w=0,n1=0,n2=0,n3=0;
 const rd=(m,p)=>{const z=M[m],x=(p%z.L)*z.N,i=Math.floor(x),u=x-i,d=z.d,l=d.length,y0=d[(i-1+l)%l],y1=d[i%l],y2=d[(i+1)%l],y3=d[(i+2)%l];return y1+.5*u*(y2-y0+u*(2*y0-5*y1+4*y2-y3+u*(3*(y1-y2)+y3-y0)))};
 for(let i=0;i<n;i++){if(i%H===0){const t=(i+H)/SR;w1+=.012*((rnd()*2-1)-w1);const F=sa*Math.pow(2,pc(t)+.0012*w1),A=am(t)*(1+.25*w1);df=(F-f)/H;da=(A-a)/H;const q=69+12*Math.log2(f/440);A0=B0=K[K.length-1];w=0;if(q<=K[0])A0=B0=K[0];else for(let j=1;j<K.length;j++)if(q<K[j]){A0=K[j-1];B0=K[j];w=sm(((q-A0)/(B0-A0)-.2)/.6);break}}
  f+=df;a+=da;ph+=f/SR;const y=w<=0?rd(A0,ph):w>=1?rd(B0,ph):(1-w)*rd(A0,ph)+w*rd(B0,ph),z=rnd()*2-1,t=i/SR;n1+=ka*(z-n1);n2+=ka*(n1-n2);n3+=kb*(n2-n3);o[i]=a*(2.35*y+(.03+.16*Math.exp(-t/.16))*(n2-n3))}return o}
// one tanpura string: stroked, not plucked, with a dark shimmer that opens and closes slowly
function string(f,len,rnd,seed=0){const n=Math.ceil(len*SR),o=new Float32Array(n),K=Math.min(26,Math.floor(3000/f)),env=new Float64Array(Math.ceil(n/64)+2);for(let k=1;k<=K;k++){const T=3.6/(1+.07*k),base=1/Math.pow(k,.8)*Math.exp(-f*k/2100);for(let j=0;j<env.length;j++){const t=j*64/SR,ctr=2.5+8*Math.exp(-t/1.5)*sm(t/.5+.1),g=Math.exp(-Math.pow((k-ctr)/(2.2+ctr*.5),2));env[j]=base*(.55+.9*g)*Math.exp(-t/T)*sm(t/(.05+.012*k))}
  for(const[dt,gn]of[[1,.62],[1.0011,.38]]){const w=TAU*f*k*dt/SR,c=2*Math.cos(w),p0=k*k*.9+seed+dt*7;let s1=Math.sin(-w+p0),s2=Math.sin(-2*w+p0);for(let i=0;i<n;i++){const s=c*s1-s2;s2=s1;s1=s;const j=i>>6,u=(i&63)/64;o[i]+=gn*(env[j]*(1-u)+env[j+1]*u)*s}}}
 for(let i=0;i<n;i++)o[i]*=sm((n-i)/SR/1.6);let m=0;for(const v of o)m=Math.max(m,Math.abs(v));for(let i=0;i<n;i++)o[i]/=m;return o}
// the order of an alap: begin around Sa, open upwards, touch the high Sa, come home
function* alap(R,rnd){const bag={},pick=z=>{if(!bag[z]||!bag[z].length)bag[z]=R[z].slice().sort(()=>rnd()-.5);return bag[z].pop()};for(let round=0;;round++){const pl=round===0?['low','low','low','mid','low','mid','mid','mid','high','mid','high','high','end']:['low','mid','low','mid','mid','high','mid','high','high','high','end'];for(const z of pl){const s=pick(z);yield{s,z,gap:(z==='end'?4.2:1.7)+rnd()*1.4}}}}
const api={SR,RAT,ORD,RAGAS,parse,plan,curve,loud,flute,real,string,alap,lg,step};if(typeof module!=='undefined')module.exports=api;else root.Raga=api})(this);
